"""Read-only Gmail polling, response evidence, and account health. No send CLI."""

import imaplib
import re
import smtplib
import ssl
from datetime import datetime, timedelta, timezone
from email import policy
from email.parser import BytesParser, Parser
from email.utils import getaddresses

from config import (BLOCK_WINDOW_HOURS, CONNECTION_TIMEOUT, CONTACTS_FILE,
                    IMAP_HOST, IMAP_LOOKBACK_DAYS, IMAP_PORT,
                    MAX_CONSECUTIVE_BLOCKS, SETTLE_HOURS, SMTP_HOST, SMTP_PORT)
from email_sender import account_alert, recipient_status, sending_limit
from prefilter import save_rows

MESSAGE_IDS = re.compile(r"<[^<>\s]+>")
ADDRESSES = re.compile(r"[a-z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-z0-9.-]+", re.I)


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
    """Return matched evidence only; never use a message's claimed Date."""
    references, direct = set(), set()
    for field in ("In-Reply-To", "References"):
        for value in message.get_all(field, []):
            references.update(MESSAGE_IDS.findall(str(value)))
            if field == "In-Reply-To":
                direct.update(MESSAGE_IDS.findall(str(value)))
    texts, reports = [], []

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
        elif kind == "text/plain":
            texts.append(part.get_content())

    read_parts(message)
    body = "\n".join(texts)
    senders = {address.lower() for _, address in getaddresses(message.get_all("From", []))}
    bounce = bool(reports) or any(address.split("@", 1)[0] in
                                        ("mailer-daemon", "postmaster") for address in senders)
    limit = bounce and sending_limit(0, body)
    auto = (str(message.get("Auto-Submitted", "no")).strip().lower() not in ("", "no")
            or message.get("X-Autoreply") is not None
            or str(message.get("Precedence", "")).lower() == "auto_reply"
            or bool(re.search(r"\b(out of (?:the )?office|automatic reply|auto.?reply|vacation)\b",
                              str(message.get("Subject", "")), re.I)))

    def eligible(ids):
        return {mid for mid in ids if mid in by_id
                and all(utc_time(row["SentAt"]) <= received for row in by_id[mid])}

    threaded = eligible(direct) or eligible(references)
    events = []

    def add(ids, status, detail, diagnostic):
        for mid in eligible(ids):
            events.append({"id": mid, "time": received, "status": status, "detail": detail,
                           "limit": bounce and (limit or sending_limit(0, diagnostic)),
                           "diagnostic": diagnostic})

    if reports:
        for report in reports:
            recipients = [report.get(field) for field in ("Final-Recipient", "Original-Recipient")
                          if report.get(field)]
            code = str(report.get("Status", ""))
            # Success/delay-free delivery reports are not human replies or blocks.
            if not recipients or not code.startswith(("4.", "5.")):
                continue
            recipients = {str(value).split(";", 1)[-1].strip().lower() for value in recipients}
            candidates = eligible(set().union(*(by_recipient.get(value, set())
                                                for value in recipients)))
            if references:
                candidates &= threaded
            elif len(candidates) != 1:
                continue
            diagnostic = str(report.get("Diagnostic-Code", ""))
            status, detail = recipient_status(0, code + " " + diagnostic)
            if limit or sending_limit(0, code + " " + diagnostic):
                status = "blocked"
                detail = "dsn_limit"
            add(candidates, status, detail.replace("smtp_", "dsn_"),
                code + " " + diagnostic + ("\n" + body if limit else ""))
    else:
        candidates = threaded
        if not candidates:
            addresses = set(ADDRESSES.findall(body.lower())) if bounce else senders
            possible = set().union(*(by_recipient.get(address, set()) for address in addresses))
            possible = eligible(possible)
            # Without thread evidence, an address mention must identify one attempt.
            if len(possible) == 1:
                candidates = possible
        if bounce:
            status, detail = recipient_status(0, body)
            if limit:
                status = "blocked"
            add(candidates, status, detail.replace("smtp_", "dsn_"), body)
        else:
            add(candidates, "auto_reply" if auto else "replied", "", "")
    return events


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
    recent = [event for event in newest_events(events).values()
              if now - timedelta(hours=BLOCK_WINDOW_HOURS) <= event["time"] <= now]
    recent.sort(key=lambda event: (event["time"], event["id"]))
    limits = [event for event in recent if event["limit"]]
    if limits:
        return "sending limit", limits[-1]["diagnostic"]
    domains = set()
    for event in recent:
        if event["status"] == "blocked":
            domains.update(row["Email"].rsplit("@", 1)[-1] for row in by_id[event["id"]])
        else:
            domains.clear()
    if len(domains) >= MAX_CONSECUTIVE_BLOCKS:
        return "consecutive blocked domains", recent[-1]["diagnostic"]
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


def poll_account(rows, account, path=CONTACTS_FILE, now=None):
    """Persist this account's available updates; return health for the caller.

    Persistence errors propagate. A failed account must not be substituted as
    sender. The caller continues other polls and exits nonzero on any alert.
    """
    now = now or datetime.now(timezone.utc)
    by_id, by_recipient = attempt_indexes(rows, account["address"])
    since_time = now - timedelta(days=IMAP_LOOKBACK_DAYS)
    since = since_time.strftime("%d-%b-%Y")
    imap, events, recovered, errors = None, [], set(), []
    complete = False
    try:
        imap = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT, timeout=CONNECTION_TIMEOUT,
                                ssl_context=ssl.create_default_context())
        require_ok(imap.login(account["address"], account["password"]), "LOGIN")
        folders = discover_folders(imap)
        for folder in (b"INBOX", folders["spam"]):
            for message, received in scan_folder(imap, folder, since):
                if since_time <= received <= now:
                    events.extend(response_events(message, received, by_id, by_recipient))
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
        errors.append(("IMAP polling incomplete", str(error)))
    finally:
        if imap is not None:
            try:
                imap.logout()
            except (OSError, imaplib.IMAP4.error):
                pass
    latest = newest_events(events)
    updates = 0
    for mid, attempts in by_id.items():
        for row in attempts:
            before = row.copy()
            if row["Status"] in ("sending", "send_unknown"):
                row.update(Status="sent" if mid in recovered else "send_unknown",
                           Detail="" if mid in recovered else "smtp_unknown")
            if mid in latest and (complete or row["Status"] in
                                  ("sent", "sending", "send_unknown", "verified")):
                event = latest[mid]
                row.update(Status=event["status"], Detail=event["detail"])
            elif complete and row["Status"] == "sent" and (
                    now - utc_time(row["SentAt"]) >= timedelta(hours=SETTLE_HOURS)):
                row.update(Status="verified", Detail="")
            if complete:
                row["CheckedAt"] = now.isoformat()
            updates += row != before
    reason, diagnostic = breaker_reason(events, by_id, now)
    if reason:
        errors.append((reason, diagnostic))
    save_rows(path, rows)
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
