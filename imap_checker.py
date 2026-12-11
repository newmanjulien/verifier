"""Read-only Gmail polling, response evidence, and account health. No send CLI."""

import imaplib
import re
import smtplib
import ssl
import time
from datetime import datetime, timedelta, timezone
from email import policy
from email.parser import BytesParser, Parser
from email.utils import getaddresses

from config import (BLOCK_WINDOW_HOURS, CONNECTION_TIMEOUT,
                    IMAP_HOST, IMAP_LOOKBACK_DAYS, IMAP_PORT,
                    MAX_CONSECUTIVE_BLOCKED, SETTLE_HOURS, SMTP_HOST, SMTP_PORT)
from email_sender import account_alert, recipient_status, sending_limit
from prefilter import save_rows

MESSAGE_IDS = re.compile(r"<[^<>\s]+>")
IMAP_POLL_ATTEMPTS = 3
IMAP_RETRY_DELAY_SECONDS = 3
TRANSIENT_IMAP_MARKERS = ("system error", "tryagain", "unavailable", "temporary")


def is_transient_imap_error(error):
    if isinstance(error, (OSError, imaplib.IMAP4.abort)):
        return True
    if isinstance(error, imaplib.IMAP4.error):
        text = str(error).lower()
        return any(marker in text for marker in TRANSIENT_IMAP_MARKERS)
    return False


def utc_time(value):
    result = datetime.fromisoformat(value)
    if result.tzinfo is None:
        raise ValueError("Attempt timestamps must include a timezone")
    return result.astimezone(timezone.utc)


def attempt_indexes(rows, address):
    by_id, by_recipient = {}, {}
    for row in rows:
        if row["SentFrom"].lower() == address.lower() and row["MessageID"] and row["SentAt"]:
            by_id.setdefault(row["MessageID"], []).append(row)
            by_recipient.setdefault(row["Email"].lower(), set()).add(row["MessageID"])
    return by_id, by_recipient


def response_events(message, received, by_id, by_recipient):
    """Return exact evidence and IDs needing bounce review; use received time."""
    references, direct = set(), set()
    for field in ("In-Reply-To", "References"):
        for value in message.get_all(field, []):
            references.update(MESSAGE_IDS.findall(str(value)))
            if field == "In-Reply-To":
                direct.update(MESSAGE_IDS.findall(str(value)))
    reports = []

    def read_parts(part):
        kind = part.get_content_type()
        if kind == "message/delivery-status":
            reports.extend(part.get_payload())
        elif kind == "message/rfc822":
            for original in part.get_payload():
                references.update(MESSAGE_IDS.findall(str(original.get("Message-ID", ""))))
        elif kind == "text/rfc822-headers":
            original = Parser(policy=policy.default).parsestr(part.get_content())
            references.update(MESSAGE_IDS.findall(str(original.get("Message-ID", ""))))
        elif part.is_multipart():
            for child in part.iter_parts():
                read_parts(child)

    read_parts(message)
    senders = {address.lower() for _, address in getaddresses(message.get_all("From", []))}
    daemon = any(address.split("@", 1)[0] in ("mailer-daemon", "postmaster")
                 for address in senders)
    auto = str(message.get("Auto-Submitted", "no")).strip().lower() not in ("", "no")

    def eligible(ids):
        return {mid for mid in ids if mid in by_id
                and all(utc_time(row["SentAt"]) <= received for row in by_id[mid])}

    threaded = eligible(direct) or eligible(references)
    events, review_ids = [], set()

    def add(ids, status, detail, diagnostic):
        for mid in eligible(ids):
            events.append({"id": mid, "time": received, "status": status, "detail": detail,
                           "limit": bool(reports) and sending_limit(0, diagnostic),
                           "diagnostic": diagnostic})

    if reports:
        for report in reports:
            recipients = [report.get(field) for field in ("Final-Recipient", "Original-Recipient")
                          if report.get(field)]
            code = str(report.get("Status", "")).strip()
            # Success reports and per-message metadata are not failure evidence.
            if code.startswith("2.") or (not recipients and not code):
                continue
            recipients = {str(value).split(";", 1)[-1].strip().lower() for value in recipients}
            recipient_ids = eligible(set().union(*(by_recipient.get(value, set())
                                                   for value in recipients)))
            candidates = recipient_ids & threaded
            if len(candidates) != 1 or not code.startswith(("4.", "5.")):
                review_ids.update(recipient_ids or threaded)
                continue
            diagnostic = str(report.get("Diagnostic-Code", ""))
            status, detail = recipient_status(0, code + " " + diagnostic)
            if sending_limit(0, code + " " + diagnostic):
                status = "blocked"
                detail = "dsn_limit"
            add(candidates, status, detail.replace("smtp_", "dsn_"),
                code + " " + diagnostic)
    elif daemon:
        review_ids.update(threaded)
    elif len(threaded) == 1:
        add(threaded, "auto_reply" if auto else "replied", "", "")
    return events, review_ids


def newest_events(events):
    latest = {}
    # Tie handling is deterministic even if folder order changes on the next poll.
    rank = {"auto_reply": 0, "replied": 1, "bounced_soft": 2, "bounced_hard": 3, "blocked": 4}
    for event in events:
        prior = latest.get(event["id"])
        key = (event["time"], rank[event["status"]], event["limit"], event["detail"])
        if prior is None or key > (prior["time"], rank[prior["status"]],
                                   prior["limit"], prior["detail"]):
            latest[event["id"]] = event
    return latest


def breaker_reason(events, by_id, now):
    blocked = [event for event in events if event["status"] == "blocked" or event["limit"]]
    latest_blocked = newest_events(blocked)
    recent_limits = [event for event in latest_blocked.values()
                     if event["limit"] and now - timedelta(hours=BLOCK_WINDOW_HOURS) <= event["time"] <= now]
    if recent_limits:
        recent_limits.sort(key=lambda event: (event["time"], event["id"]))
        return "sending limit", recent_limits[-1]["diagnostic"]
    ordered = sorted(
        (row for attempts in by_id.values() for row in attempts),
        key=lambda row: (utc_time(row["SentAt"]), row["MessageID"]),
    )
    tail = ordered[-MAX_CONSECUTIVE_BLOCKED:]
    if len(tail) == MAX_CONSECUTIVE_BLOCKED and all(row["Status"] == "blocked" for row in tail):
        domains = {row["Email"].rsplit("@", 1)[-1].lower() for row in tail}
        if len(domains) >= MAX_CONSECUTIVE_BLOCKED:
            last_row = tail[-1]
            event = latest_blocked.get(last_row["MessageID"])
            diagnostic = event["diagnostic"] if event else last_row["Detail"]
            return f"{MAX_CONSECUTIVE_BLOCKED} consecutive blocked sends", diagnostic
    return "", ""


def require_ok(result, command):
    status, data = result
    if status != "OK":
        raise imaplib.IMAP4.error(f"{command}: {status} {data!r}")
    return data


def discover_folders(imap):
    folders = {}
    for line in require_ok(imap.list(), "LIST"):
        if not isinstance(line, bytes):
            raise imaplib.IMAP4.error("Incomplete LIST response")
        match = re.match(rb'\(([^)]*)\)\s+(?:"(?:[^"\\]|\\.)*"|NIL)\s+(.+)$', line)
        if not match:
            raise imaplib.IMAP4.error(f"Unrecognized LIST response: {line!r}")
        flags = match[1].lower().split()
        for flag, name in ((b"\\junk", "spam"), (b"\\sent", "sent")):
            if flag in flags:
                folders[name] = match[2]
    if not all(name in folders for name in ("spam", "sent")):
        raise imaplib.IMAP4.error("LIST missing Gmail Junk/Sent special-use folders")
    return folders


def select_readonly(imap, folder):
    require_ok(imap.select(folder, readonly=True), "SELECT")


def scan_folder(imap, folder, since):
    select_readonly(imap, folder)
    data = require_ok(imap.uid("search", None, "SINCE", since), "SEARCH")
    if not data or data[0] is None:
        raise imaplib.IMAP4.error("Incomplete SEARCH response")
    for uid in data[0].split():
        fetched = require_ok(imap.uid("fetch", uid, "(INTERNALDATE BODY.PEEK[])"), "FETCH")
        parts = [part for part in fetched if isinstance(part, tuple)]
        if len(parts) != 1:
            raise imaplib.IMAP4.error(f"Incomplete FETCH for UID {uid!r}")
        header, body = parts[0]
        match = re.search(rb'INTERNALDATE "([^"]+)"', header)
        if not match:
            raise imaplib.IMAP4.error("FETCH missing INTERNALDATE")
        received = datetime.strptime(match[1].decode().strip(), "%d-%b-%Y %H:%M:%S %z")
        yield BytesParser(policy=policy.default).parsebytes(body), received.astimezone(timezone.utc)


def poll_account(rows, account, path=None, now=None, save_changed=None):
    """Persist this account's available updates; return health for the caller.

    Pass either `path` (single CSV) or `save_changed` (callback receiving the
    list of updated row dicts so multi-CSV callers only write dirty files).
    Persistence errors propagate. A failed account must not be substituted as
    sender. The caller continues other polls and exits nonzero on any alert.
    """
    if path is None and save_changed is None:
        raise ValueError("Provide either path or save_changed to persist poll updates")
    now = now or datetime.now(timezone.utc)
    by_id, by_recipient = attempt_indexes(rows, account["address"])
    since_time = now - timedelta(days=IMAP_LOOKBACK_DAYS)
    for attempts in by_id.values():
        for row in attempts:
            since_time = min(since_time, utc_time(row["CheckedAt"] or row["SentAt"]))
    since = since_time.strftime("%d-%b-%Y")
    events, recovered, errors = [], set(), []
    complete = False
    unmatched = 0
    review_ids = set()
    for attempt in range(1, IMAP_POLL_ATTEMPTS + 1):
        imap = None
        events, recovered, review_ids, unmatched = [], set(), set(), 0
        retry = False
        try:
            imap = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT, timeout=CONNECTION_TIMEOUT,
                                    ssl_context=ssl.create_default_context())
            require_ok(imap.login(account["address"], account["password"]), "LOGIN")
            folders = discover_folders(imap)
            for folder in (b"INBOX", folders["spam"]):
                for message, received in scan_folder(imap, folder, since):
                    if since_time <= received <= now:
                        matched, needs_review = response_events(message, received, by_id, by_recipient)
                        events.extend(matched)
                        unmatched += bool(needs_review)
                        review_ids.update(needs_review)
            uncertain = [mid for mid, attempts in by_id.items()
                         if any(row["Status"] in ("sending", "send_unknown") for row in attempts)]
            if uncertain:
                select_readonly(imap, folders["sent"])
                for mid in uncertain:
                    if not MESSAGE_IDS.fullmatch(mid):
                        raise ValueError("Cannot safely search malformed stored Message-ID")
                    quoted = '"' + mid.replace("\\", "\\\\").replace('"', '\\"') + '"'
                    data = require_ok(imap.uid("search", None, "HEADER", "Message-ID", quoted),
                                      "Sent SEARCH")
                    if not data or data[0] is None:
                        raise imaplib.IMAP4.error("Incomplete Sent SEARCH response")
                    # HEADER SEARCH is a substring search: confirm the exact header.
                    for uid in data[0].split():
                        fetched = require_ok(imap.uid("fetch", uid,
                                                     "(BODY.PEEK[HEADER.FIELDS (MESSAGE-ID)])"),
                                             "Sent FETCH")
                        parts = [part for part in fetched if isinstance(part, tuple)]
                        if len(parts) != 1:
                            raise imaplib.IMAP4.error("Incomplete Sent FETCH response")
                        sent = BytesParser(policy=policy.default).parsebytes(parts[0][1])
                        headers = [value.strip() for name, value in sent.raw_items()
                                   if name.lower() == "message-id"]
                        if headers == [mid]:
                            recovered.add(mid)
                            break
            complete = True
        except (OSError, imaplib.IMAP4.error, ValueError, TypeError, LookupError) as error:
            if attempt < IMAP_POLL_ATTEMPTS and is_transient_imap_error(error):
                retry = True
            else:
                errors.append(("IMAP polling incomplete", str(error)))
        finally:
            if imap is not None:
                try:
                    imap.logout()
                except (OSError, imaplib.IMAP4.error):
                    pass
        if retry:
            time.sleep(IMAP_RETRY_DELAY_SECONDS * attempt)
            continue
        break
    latest = newest_events(events)
    changed_rows = []
    for mid, attempts in by_id.items():
        for row in attempts:
            before = row.copy()
            if row["Status"] in ("sending", "send_unknown"):
                row.update(Status="sent" if mid in recovered else "send_unknown",
                           Detail="" if mid in recovered else "smtp_unknown")
            if mid in latest and (complete or row["Status"] in
                                  ("sent", "sending", "send_unknown", "verified", "bounce_review")):
                event = latest[mid]
                row.update(Status=event["status"], Detail=event["detail"])
            elif complete and mid not in review_ids and row["Status"] == "sent" and (
                    now - utc_time(row["SentAt"]) >= timedelta(hours=SETTLE_HOURS)):
                row.update(Status="verified", Detail="")
            elif complete and mid in review_ids and row["Status"] == "sent":
                row.update(Status="bounce_review", Detail="unmatched_dsn")
            if complete:
                row["CheckedAt"] = now.isoformat()
            if row != before:
                changed_rows.append(row)
    updates = len(changed_rows)
    reason, diagnostic = breaker_reason(events, by_id, now)
    if reason:
        errors.append((reason, diagnostic))
    if changed_rows:
        if save_changed is not None:
            save_changed(changed_rows)
        else:
            save_rows(path, rows)
    if unmatched:
        print(f"{account['address']}: {unmatched} unmatched apparent bounce(s); "
              f"review inbox/spam manually; settling withheld for {len(review_ids)} attempt(s)",
              flush=True)
    alerts = [account_alert(account, reason, error) for reason, error in errors]
    return {"complete": complete, "healthy": complete and not alerts,
            "updates": updates, "alerts": alerts,
            "unknown": sum(row["Status"] == "send_unknown" for attempts in by_id.values()
                           for row in attempts)}


def check_accounts(accounts):
    """Authenticate both protocols for every account; no CSV access or mail."""
    results = []
    for account in accounts:
        errors = []
        for protocol in ("IMAP", "SMTP"):
            connection = None
            try:
                if protocol == "IMAP":
                    connection = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT,
                                                  timeout=CONNECTION_TIMEOUT,
                                                  ssl_context=ssl.create_default_context())
                    require_ok(connection.login(account["address"], account["password"]), "LOGIN")
                else:
                    connection = smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=CONNECTION_TIMEOUT,
                                                 context=ssl.create_default_context())
                    connection.login(account["address"], account["password"])
            except (OSError, imaplib.IMAP4.error, smtplib.SMTPException) as error:
                errors.append(account_alert(account, f"{protocol} login failed", error))
            finally:
                if connection is not None:
                    try:
                        connection.logout() if protocol == "IMAP" else connection.close()
                    except (OSError, imaplib.IMAP4.error, smtplib.SMTPException):
                        pass
        results.append({"address": account["address"], "healthy": not errors, "alerts": errors})
    return results
