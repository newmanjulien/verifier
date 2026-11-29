"""Verified's small CLI: poll every account, then send through one healthy burner."""

import argparse
import csv
import random
import time
from datetime import datetime, timezone
from pathlib import Path

import dns.exception

from config import (CONTACTS_FILE, CSV_FIELDS, MAX_DELAY_SECONDS, MAX_EMAILS_PER_RUN,
                    MIN_DELAY_SECONDS, load_accounts, select_account)
from email_sender import send_contact
from imap_checker import check_accounts, poll_account
from prefilter import check_email, load_rows, save_rows


def run_summary(rows, sender, polled, failed, updates, dropped, sent, attempts, alerts, errors):
    print("\n--- Run Summary ---")
    print(f"Selected sender: {sender}")
    print(f"Accounts polled: {polled}; failed: {len(failed)}")
    print(f"IMAP updates: {updates}; pre-filtered drops: {dropped}")
    print(f"Emails sent: {sent}; SMTP attempts: {attempts}")
    print(f"Verified: {sum(row['Status'] == 'verified' for row in rows)}")
    print(f"Soft bounces: {sum(row['Status'] == 'bounced_soft' for row in rows)}")
    print(f"Unknown sends needing review: "
          f"{sum(row['Status'] in ('sending', 'send_unknown') for row in rows)}")
    print(f"Remaining pending: {sum(not row['Status'] for row in rows)}")
    print(f"DNS retries: {sum(not row['Status'] and row['Detail'] == 'dns_temporary' for row in rows)}")
    print(f"Account alerts: {len(alerts)}; run errors: {errors}")
    for alert in alerts:
        print(alert)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--poll-only", action="store_true", help="Poll without sending")
    modes.add_argument("--check-accounts", action="store_true", help="Check all IMAP/SMTP logins only")
    parser.add_argument("--account", type=int, metavar="N", help="GMAIL_N sender, or poll-only target")
    parser.add_argument("--contacts", type=Path, default=CONTACTS_FILE,
                        help="Working state CSV (also supports isolated test state)")
    args = parser.parse_args(argv)
    if args.check_accounts and args.account is not None:
        parser.error("--check-accounts always checks every configured account")

    rows, alerts, failed, health = [], [], set(), {}
    sender = "none (poll only)" if args.poll_only else "none"
    polled = updates = dropped = sent = attempts = errors = 0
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
        selected = select_account(accounts, args.account)
        if not args.poll_only:
            sender = selected["address"]
        # Only the pre-filter converts raw lists. Never overwrite headerless input.
        with args.contacts.open(newline="", encoding="utf-8-sig") as handle:
            if next(csv.reader(handle), None) != CSV_FIELDS:
                raise ValueError("Use a prepared state CSV with the exact seven-column header")
        rows = load_rows(args.contacts)
        targets = [selected] if args.poll_only and args.account is not None else accounts
        for account in targets:
            result = poll_account(rows, account, args.contacts)
            polled += 1
            updates += result["updates"]
            health[account["address"]] = result["healthy"]
            alerts.extend(result["alerts"])
            if not result["healthy"]:
                failed.add(account["address"])
        if not args.poll_only and health.get(selected["address"], False):
            used_domains = set()
            for row in rows:
                if sent >= MAX_EMAILS_PER_RUN:
                    break
                if row["Status"] or any(row[field] for field in ("SentFrom", "SentAt", "MessageID")):
                    continue
                domain = row["Email"].rsplit("@", 1)[-1]
                if domain in used_domains:
                    continue
                status, detail = check_email(row["Email"])
                row.update(Status=status, Detail=detail)
                if detail == "dns_temporary":
                    save_rows(args.contacts, rows)
                    continue
                row["CheckedAt"] = datetime.now(timezone.utc).isoformat()
                if status:
                    save_rows(args.contacts, rows)
                    dropped += 1
                    continue
                if attempts:
                    time.sleep(random.randint(MIN_DELAY_SECONDS, MAX_DELAY_SECONDS))
                result = send_contact(rows, row, selected, used_domains, args.contacts)
                attempts += 1
                if result["status"] == "sent":
                    sent += 1
                    print(f"Sent email to {row['Email']}", flush=True)
                else:
                    print(f"SMTP result for {row['Email']}: {result['status'] or 'pending'}", flush=True)
                if result["stop"]:
                    failed.add(selected["address"])
                    alerts.append(result["alert"])
                    break
        elif not args.poll_only:
            print(f"Skipping sends: {sender} is unhealthy", flush=True)
    except (OSError, ValueError, csv.Error, dns.exception.DNSException) as error:
        errors += 1
        print(f"RUN_ERROR: {error}", flush=True)
    run_summary(rows, sender, polled, failed, updates, dropped, sent, attempts, alerts, errors)
    return int(bool(failed or errors))


if __name__ == "__main__":
    raise SystemExit(main())
