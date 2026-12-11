"""Small, shared configuration; no credentials are needed for DNS filtering."""

import json
import os
import re
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
LISTS_DIR = BASE_DIR / "lists"
ACTIVE_LISTS = [
    "contacts.csv",
]
LIST_SELECTION_MODE = "round_robin"  # "round_robin" or "sequential"
SENDER_FILE = BASE_DIR / "contacts.sender"
CONTACTS_FILE = LISTS_DIR / "contacts.csv"
CSV_FIELDS = ["Email", "Status", "SentFrom", "SentAt", "MessageID", "CheckedAt", "Detail"]

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465
IMAP_HOST = "imap.gmail.com"
IMAP_PORT = 993
CONNECTION_TIMEOUT = 30
MAX_EMAILS_PER_RUN = 2
MAX_DNS_CHECKS_PER_RUN = 10
DOMAIN_COOLDOWN_HOURS = 24
MIN_DELAY_SECONDS = 45
MAX_DELAY_SECONDS = 150
SETTLE_HOURS = 72
IMAP_LOOKBACK_DAYS = 14
MAX_CONSECUTIVE_BLOCKED = 3
BLOCK_WINDOW_HOURS = 24

ACCOUNT_VAR = re.compile(r"^GMAIL_([1-9]\d*)_(ADDRESS|PASSWORD)$")


def load_accounts(env=None):
    if env is None:
        load_dotenv(BASE_DIR / ".env")
        env = os.environ
    values = {}
    raw_json = env.get("GMAIL_SECRETS_JSON", "").strip()
    if raw_json:
        parsed = json.loads(raw_json)
        if not isinstance(parsed, dict):
            raise ValueError("GMAIL_SECRETS_JSON must be a JSON object")
        for key, value in parsed.items():
            if ACCOUNT_VAR.match(key) and isinstance(value, str):
                values[key] = value
    for key, value in env.items():
        if ACCOUNT_VAR.match(key):
            values[key] = value
    numbers = sorted({int(ACCOUNT_VAR.match(key).group(1)) for key in values})
    accounts = []
    for number in numbers:
        prefix = f"GMAIL_{number}"
        address = values.get(f"{prefix}_ADDRESS", "").strip().lower()
        password = values.get(f"{prefix}_PASSWORD", "").strip()
        if bool(address) != bool(password):
            raise ValueError(f"Set both {prefix}_ADDRESS and {prefix}_PASSWORD")
        if address:
            accounts.append({"number": number, "address": address, "password": password})
    if not accounts:
        raise ValueError("Configure at least one Gmail address/password pair")
    return accounts


def select_account(accounts, path=SENDER_FILE):
    """Reserve the next numbered account before a sending run starts."""
    if not accounts:
        raise ValueError("No accounts configured")
    last = int(path.read_text().strip()) if path.exists() else 0
    selected = next((account for account in accounts if account["number"] > last), accounts[0])
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(f"{selected['number']}\n")
    temporary.replace(path)
    return selected