"""Prepare CSV state using syntax and DNS only; never connect to Gmail."""

import argparse
import csv
import re
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

import dns.exception
import dns.resolver

from config import CSV_FIELDS

LOCAL_PART = re.compile(r"[a-z0-9!#$%&'*+/=?^_`{|}~.-]+\Z")
DOMAIN = re.compile(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+"
                    r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z")
BAD_STATUSES = {"invalid_syntax", "null_mx", "no_mx"}


def valid_syntax(address):
    if len(address) > 254 or address.count("@") != 1:
        return False
    local, domain = address.split("@")
    return bool(len(local) <= 64 and LOCAL_PART.fullmatch(local)
                and not local.startswith(".") and not local.endswith(".")
                and ".." not in local and DOMAIN.fullmatch(domain))


@lru_cache(maxsize=None)
def check_domain(domain):
    try:
        try:
            answers = dns.resolver.resolve(domain, "MX", lifetime=5)
        except dns.resolver.NoAnswer:
            for record_type in ("A", "AAAA"):
                try:
                    dns.resolver.resolve(domain, record_type, lifetime=5)
                    return "", ""
                except dns.resolver.NoAnswer:
                    continue
            return "no_mx", "no_mx_or_address"
        if any(record.preference == 0 and str(record.exchange) == "." for record in answers):
            return "null_mx", "null_mx"
        if any(str(record.exchange) != "." for record in answers):
            return "", ""
        return "no_mx", "no_mail_exchange"
    except dns.resolver.NXDOMAIN:
        return "no_mx", "nxdomain"
    except (dns.exception.Timeout, dns.resolver.NoNameservers):
        return "", "dns_temporary"


def check_email(address, domain_results=None):
    address = address.strip().lower()
    if not valid_syntax(address):
        return "invalid_syntax", "invalid_syntax"
    domain = address.rsplit("@", 1)[1]
    return check_domain(domain) if domain_results is None else domain_results[domain]


def load_rows(path):
    rows, seen = [], set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle)
        first = next(reader, None)
        if first is None:
            return rows
        headers = [value.strip().lower() for value in first]
        has_header = "email" in headers
        is_state = has_header and any(field.lower() in headers for field in CSV_FIELDS[1:])
        if has_header:
            indexes = {field: headers.index(field.lower()) for field in CSV_FIELDS
                       if field.lower() in headers}
        else:
            indexes = {"Email": 0}

        def add(values):
            if not values:
                return
            if not has_header and len(values) != 1:
                raise ValueError("Headerless input must contain one email per row")
            row = {field: values[indexes[field]] if field in indexes
                   and indexes[field] < len(values) else "" for field in CSV_FIELDS}
            row["Email"] = row["Email"].strip().lower()
            # Never discard an existing attempt while deduplicating a raw list.
            if is_state or row["Email"] not in seen:
                rows.append(row)
                seen.add(row["Email"])

        if not has_header:
            add(first)
        for values in reader:
            add(values)
    return rows


def spread_domains(rows):
    groups = {}
    for row in rows:
        domain = row["Email"].rsplit("@", 1)[-1]
        groups.setdefault(domain, deque()).append(row)
    queues = deque(groups.values())
    spread = []
    while queues:
        queue = queues.popleft()
        spread.append(queue.popleft())
        if queue:
            queues.append(queue)
    return spread


def save_rows(path, rows):
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--drop-bad", action="store_true")
    parser.add_argument("--spread-domains", action="store_true")
    args = parser.parse_args()
    try:
        if args.input.resolve() == args.output.resolve() or (
                args.output.exists() and args.input.samefile(args.output)):
            raise ValueError("Use a separate output file; the input is preserved")
        rows = load_rows(args.input)
        pending = [row for row in rows if not row["Status"]
                   and not any(row[field] for field in ("SentFrom", "SentAt", "MessageID"))]
        domains = sorted({row["Email"].rsplit("@", 1)[1] for row in pending
                          if valid_syntax(row["Email"])})
        print(f"Checking {len(pending):,} pending addresses across {len(domains):,} domains...",
              flush=True)
        with ThreadPoolExecutor(max_workers=20) as pool:
            results = dict(zip(domains, pool.map(check_domain, domains)))
        checked_at = datetime.now(timezone.utc).isoformat()
        for row in pending:
            row["Status"], row["Detail"] = check_email(row["Email"], results)
            if row["Detail"] != "dns_temporary":
                row["CheckedAt"] = checked_at
        rejected = sum(row["Status"] in BAD_STATUSES for row in rows)
        temporary = sum(row["Detail"] == "dns_temporary" for row in pending)
        eligible = sum(not row["Status"] and not row["Detail"]
                       and not any(row[field] for field in ("SentFrom", "SentAt", "MessageID"))
                       for row in rows)
        if args.drop_bad:
            rows = [row for row in rows if row["Status"] not in BAD_STATUSES]
        if args.spread_domains:
            rows = spread_domains(rows)
        save_rows(args.output, rows)
        print("--- Pre-filter Summary ---")
        print(f"Saved: {len(rows):,}; rejected: {rejected:,}; DNS retry: {temporary:,}")
        print(f"DNS-eligible pending: {eligible:,} (~{(eligible + 149) // 150:,} weeks at 150/week)")
        print(f"Output: {args.output}")
    except (OSError, ValueError, csv.Error, dns.exception.DNSException) as error:
        parser.exit(1, f"Pre-filter failed: {error}\n")


if __name__ == "__main__":
    main()
