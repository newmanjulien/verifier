"""Verified's small CLI: poll the selected account (or all accounts with --poll-only), then send through one healthy burner."""

import argparse
import csv
import random
import re
import time
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from pathlib import Path

import dns.exception

from config import (ACTIVE_LISTS, DNS_RETRY_COOLDOWN_HOURS,
                    DOMAIN_COOLDOWN_HOURS, LIST_SELECTION_MODE, LISTS_DIR,
                    MAX_DELAY_SECONDS, MAX_DNS_CHECKS_PER_RUN,
                    MAX_EMAILS_PER_RUN, MIN_DELAY_SECONDS, SENDER_FILE,
                    load_accounts, select_account)
from email_sender import send_contact
from imap_checker import check_accounts, poll_account, utc_time
from prefilter import check_email, load_rows, save_rows

REUSABLE_STATUSES = {
    "verified",
    "replied",
    "auto_reply",
    "bounced_hard",
    "invalid_syntax",
    "null_mx",
    "no_mx",
}
CONFIRMED_STATUSES = {"verified", "replied", "auto_reply"}
FIRST_ONLY = re.compile(r"^[a-z]+$")
FIRST_DOT_LAST = re.compile(r"^([a-z]+)\.[a-z]+$")


def load_list_files(contacts_override=None):
    """Return (rows_by_path, active_paths, sender_file)."""
    if contacts_override is not None:
        path = contacts_override
        return {path: load_rows(path)}, [path], path.with_suffix(".sender")
    if LIST_SELECTION_MODE not in ("round_robin", "sequential"):
        raise ValueError(
            f"LIST_SELECTION_MODE must be 'round_robin' or 'sequential', got {LIST_SELECTION_MODE!r}"
        )
    if not LISTS_DIR.is_dir():
        raise ValueError(f"Lists directory not found: {LISTS_DIR}")
    csv_paths = sorted(p for p in LISTS_DIR.glob("*.csv") if p.is_file())
    if not csv_paths:
        raise ValueError(f"No CSV files found in {LISTS_DIR}")
    rows_by_path = {path: load_rows(path) for path in csv_paths}
    active_paths, seen = [], set()
    for name in ACTIVE_LISTS:
        candidate = Path(name)
        if not candidate.is_absolute():
            candidate = LISTS_DIR / candidate.name if candidate.parent == Path(LISTS_DIR.name) else LISTS_DIR / candidate
        if candidate not in rows_by_path:
            raise ValueError(f"Active list not found in {LISTS_DIR}: {name}")
        if candidate not in seen:
            active_paths.append(candidate)
            seen.add(candidate)
    return rows_by_path, active_paths, SENDER_FILE


def sync_cross_list_duplicates(rows_by_path, active_paths):
    """Copy known terminal results across lists so duplicates aren't re-sent."""
    known = {}
    for path, rows in rows_by_path.items():
        for row in rows:
            if row["Status"] in REUSABLE_STATUSES:
                email = row["Email"].strip().lower()
                known.setdefault(email, (path.name, row))
    synced = 0
    dirty_paths = set()
    now_iso = datetime.now(timezone.utc).isoformat()
    for path in active_paths:
        for row in rows_by_path[path]:
            if row["Status"] or any(row[f] for f in ("SentFrom", "SentAt", "MessageID")):
                continue
            match = known.get(row["Email"].strip().lower())
            if not match:
                continue
            source_name, source = match
            row.update(
                Status=source["Status"],
                CheckedAt=source["CheckedAt"] or now_iso,
                Detail=source["Detail"] or f"from:{source_name}",
            )
            dirty_paths.add(path)
            synced += 1
    for path in dirty_paths:
        save_rows(path, rows_by_path[path])
    return synced


def skip_verified_twins(rows_by_path, active_paths):
    """Skip unambiguous pending first@ / first.last@ twins of confirmed addresses in the same list."""
    skipped = 0
    dirty_paths = set()
    now_iso = datetime.now(timezone.utc).isoformat()
    for path in active_paths:
        groups = defaultdict(lambda: {"first": [], "dot": []})
        for row in rows_by_path[path]:
            email = row["Email"].strip().lower()
            if "@" not in email:
                continue
            local, domain = email.rsplit("@", 1)
            dot_match = FIRST_DOT_LAST.match(local)
            if dot_match:
                groups[(dot_match.group(1), domain)]["dot"].append(row)
            elif FIRST_ONLY.match(local):
                groups[(local, domain)]["first"].append(row)
        for pair in groups.values():
            if len(pair["first"]) != 1 or len(pair["dot"]) != 1:
                continue
            first_row = pair["first"][0]
            dot_row = pair["dot"][0]
            if first_row["Status"] in CONFIRMED_STATUSES and not (
                dot_row["Status"] or any(dot_row[f] for f in ("SentFrom", "SentAt", "MessageID"))
            ):
                dot_row.update(
                    Status="skipped_twin",
                    CheckedAt=now_iso,
                    Detail=f"matched:{first_row['Email'].strip().lower()}",
                )
                dirty_paths.add(path)
                skipped += 1
            elif dot_row["Status"] in CONFIRMED_STATUSES and not (
                first_row["Status"] or any(first_row[f] for f in ("SentFrom", "SentAt", "MessageID"))
            ):
                first_row.update(
                    Status="skipped_twin",
                    CheckedAt=now_iso,
                    Detail=f"matched:{dot_row['Email'].strip().lower()}",
                )
                dirty_paths.add(path)
                skipped += 1
    for path in dirty_paths:
        save_rows(path, rows_by_path[path])
    return skipped


def iter_active_candidates(rows_by_path, active_paths, mode, account_number):
    """Yield (path, row) for pending rows across active lists."""
    if not active_paths:
        return
    ordered = list(active_paths)
    if mode == "round_robin" and len(ordered) > 1:
        offset = (account_number - 1) % len(ordered)
        ordered = ordered[offset:] + ordered[:offset]
        queues = deque(
            (path, iter(rows_by_path[path])) for path in ordered
        )
        while queues:
            path, iterator = queues.popleft()
            for row in iterator:
                if row["Status"] or any(row[f] for f in ("SentFrom", "SentAt", "MessageID")):
                    continue
                yield path, row
                queues.append((path, iterator))
                break
    else:
        for path in ordered:
            for row in rows_by_path[path]:
                if row["Status"] or any(row[f] for f in ("SentFrom", "SentAt", "MessageID")):
                    continue
                yield path, row


def run_summary(rows_by_path, active_paths, sender, polled, failed, updates, synced,
                skipped_twins, dropped, sent, attempts, alerts, errors):
    rows = [row for list_rows in rows_by_path.values() for row in list_rows]
    active_set = set(active_paths)
    print("\n--- Run Summary ---")
    print(f"Selected sender: {sender}")
    print(f"Active lists: {', '.join(p.name for p in active_paths) if active_paths else 'none'}")
    print(f"Accounts polled: {polled}; failed: {len(failed)}")
    print(f"IMAP updates: {updates}; cross-list synced: {synced}; "
          f"skipped twins: {skipped_twins}; pre-filtered drops: {dropped}")
    print(f"Emails sent: {sent}; SMTP attempts: {attempts}")
    print(f"Verified: {sum(row['Status'] == 'verified' for row in rows)}")
    print(f"Skipped twins (total): {sum(row['Status'] == 'skipped_twin' for row in rows)}")
    print(f"Soft bounces: {sum(row['Status'] == 'bounced_soft' for row in rows)}")
    print(f"Bounce reviews: {sum(row['Status'] == 'bounce_review' for row in rows)}")
    print(f"Unknown sends needing review: "
          f"{sum(row['Status'] in ('sending', 'send_unknown') for row in rows)}")
    print(f"Remaining pending: {sum(not row['Status'] for row in rows)}")
    print(f"DNS retries: {sum(not row['Status'] and row['Detail'] == 'dns_temporary' for row in rows)}")
    if len(rows_by_path) > 1:
        print("Per-list breakdown:")
        for path, list_rows in rows_by_path.items():
            state = "active" if path in active_set else "paused"
            verified = sum(r["Status"] == "verified" for r in list_rows)
            pending = sum(not r["Status"] for r in list_rows)
            in_flight = sum(r["Status"] in ("sent", "sending", "send_unknown") for r in list_rows)
            print(f"  - {path.name} ({state}): {verified} verified, {in_flight} in-flight, {pending} pending")
    print(f"Account alerts: {len(alerts)}; run errors: {errors}")
    for alert in alerts:
        print(alert)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--poll-only", action="store_true", help="Poll without sending")
    modes.add_argument("--check-accounts", action="store_true", help="Check all IMAP/SMTP logins only")
    parser.add_argument("--contacts", type=Path, default=None,
                        help="Single working state CSV override (also supports isolated test state)")
    args = parser.parse_args(argv)

    rows_by_path, active_paths = {}, []
    alerts, failed, health = [], set(), {}
    sender = "none (poll only)" if args.poll_only else "none"
    polled = updates = synced = skipped_twins = dropped = sent = attempts = errors = 0
    try:
        accounts = load_accounts()
        if args.check_accounts:
            results = check_accounts(accounts)
            print("\n--- Run Summary ---")
            for result in results:
                print(f"{result['address']}: {'OK' if result['healthy'] else 'FAILED'}")
            print(f"Accounts checked: {len(results)}; failed: "
                  f"{sum(not result['healthy'] for result in results)}")
            return int(any(not result["healthy"] for result in results))

        rows_by_path, active_paths, sender_file = load_list_files(args.contacts)
        all_rows = [row for list_rows in rows_by_path.values() for row in list_rows]
        row_owner = {id(row): path for path, list_rows in rows_by_path.items() for row in list_rows}

        def save_changed(changed_rows):
            dirty = {row_owner[id(row)] for row in changed_rows}
            for path in dirty:
                save_rows(path, rows_by_path[path])

        if not args.poll_only:
            selected = select_account(accounts, sender_file)
            sender = selected["address"]
        accounts_to_poll = accounts if args.poll_only else [selected]
        for account in accounts_to_poll:
            result = poll_account(all_rows, account, save_changed=save_changed)
            polled += 1
            updates += result["updates"]
            health[account["address"]] = result["healthy"]
            alerts.extend(result["alerts"])
            if not result["healthy"]:
                failed.add(account["address"])

        if len(rows_by_path) > 1 and active_paths:
            synced = sync_cross_list_duplicates(rows_by_path, active_paths)
        if active_paths:
            skipped_twins = skip_verified_twins(rows_by_path, active_paths)

        if not args.poll_only and not active_paths:
            print("Skipping sends: ACTIVE_LISTS is empty", flush=True)
        elif not args.poll_only and health.get(selected["address"], False):
            now = datetime.now(timezone.utc)
            cutoff = now - timedelta(hours=DOMAIN_COOLDOWN_HOURS)
            dns_retry_cutoff = now - timedelta(hours=DNS_RETRY_COOLDOWN_HOURS)
            used_domains = {row["Email"].rsplit("@", 1)[-1].lower() for row in all_rows
                            if row["SentAt"] and utc_time(row["SentAt"]) >= cutoff}
            attempted_emails = {row["Email"].strip().lower() for row in all_rows
                                if row["Status"] or any(row[f] for f in ("SentFrom", "SentAt", "MessageID"))}
            dns_checks, dirty_paths = {"new": 0, "retry": 0}, set()
            mode = "sequential" if args.contacts is not None else LIST_SELECTION_MODE
            try:
                for path, row in iter_active_candidates(
                        rows_by_path, active_paths, mode, selected["number"]):
                    if attempts >= MAX_EMAILS_PER_RUN or all(
                            count >= MAX_DNS_CHECKS_PER_RUN for count in dns_checks.values()):
                        break
                    email = row["Email"].strip().lower()
                    if email in attempted_emails:
                        continue
                    domain = email.rsplit("@", 1)[-1]
                    if domain in used_domains:
                        continue
                    check_kind = "retry" if row["Detail"] == "dns_temporary" else "new"
                    if check_kind == "retry" and row["CheckedAt"] and utc_time(row["CheckedAt"]) >= dns_retry_cutoff:
                        continue
                    if dns_checks[check_kind] >= MAX_DNS_CHECKS_PER_RUN:
                        continue
                    status, detail = check_email(row["Email"])
                    dns_checks[check_kind] += 1
                    before = row.copy()
                    row.update(Status=status, Detail=detail,
                               CheckedAt=datetime.now(timezone.utc).isoformat())
                    if row != before:
                        dirty_paths.add(path)
                    if detail == "dns_temporary":
                        continue
                    if status:
                        dropped += 1
                        attempted_emails.add(email)
                        continue
                    if attempts:
                        time.sleep(random.randint(MIN_DELAY_SECONDS, MAX_DELAY_SECONDS))
                    result = send_contact(rows_by_path[path], row, selected, used_domains, path)
                    dirty_paths.discard(path)  # The durable send write includes earlier DNS results for this file.
                    attempts += 1
                    if result["status"]:
                        attempted_emails.add(email)
                    if result["status"] == "sent":
                        sent += 1
                        print(f"[{path.name}] Sent email to {row['Email']}", flush=True)
                    else:
                        print(f"[{path.name}] SMTP result for {row['Email']}: {result['status'] or 'pending'}",
                              flush=True)
                    if result["stop"]:
                        failed.add(selected["address"])
                        alerts.append(result["alert"])
                        break
            finally:
                for path in dirty_paths:
                    save_rows(path, rows_by_path[path])
        elif not args.poll_only:
            print(f"Skipping sends: {sender} is unhealthy", flush=True)
    except (OSError, ValueError, csv.Error, dns.exception.DNSException) as error:
        errors += 1
        print(f"RUN_ERROR: {error}", flush=True)
    run_summary(rows_by_path, active_paths, sender, polled, failed, updates, synced,
                skipped_twins, dropped, sent, attempts, alerts, errors)
    return int(bool(failed or errors))


if __name__ == "__main__":
    raise SystemExit(main())
