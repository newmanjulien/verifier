"""Small, shared configuration; no credentials are needed for DNS filtering."""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
CONTACTS_FILE = BASE_DIR / "contacts.csv"
CSV_FIELDS = ["Email", "Status", "SentFrom", "SentAt", "MessageID", "CheckedAt", "Detail"]

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465
IMAP_HOST = "imap.gmail.com"
IMAP_PORT = 993
CONNECTION_TIMEOUT = 30
MAX_EMAILS_PER_RUN = 1
MAX_DNS_CHECKS_PER_RUN = 10
DOMAIN_COOLDOWN_HOURS = 24
MIN_DELAY_SECONDS = 45
MAX_DELAY_SECONDS = 150
SETTLE_HOURS = 72
IMAP_LOOKBACK_DAYS = 14
MAX_BLOCKED_DOMAINS = 3
BLOCK_WINDOW_HOURS = 24


def load_accounts(env=None):
    if env is None:
        load_dotenv(BASE_DIR / ".env")
        env = os.environ
    accounts = []
    for number in range(1, 6):
        prefix = f"GMAIL_{number}"
        address = env.get(f"{prefix}_ADDRESS", "").strip().lower()
        password = env.get(f"{prefix}_PASSWORD", "").strip()
        if bool(address) != bool(password):
            raise ValueError(f"Set both {prefix}_ADDRESS and {prefix}_PASSWORD")
        if address:
            accounts.append({"number": number, "address": address, "password": password})
    if not accounts:
        raise ValueError("Configure at least one Gmail address/password pair")
    return accounts


def select_account(accounts, path=BASE_DIR / "contacts.sender"):
    """Reserve the next numbered account before a sending run starts."""
    if not accounts:
        raise ValueError("No accounts configured")
    last = int(path.read_text().strip()) if path.exists() else 0
    selected = next((account for account in accounts if account["number"] > last), accounts[0])
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(f"{selected['number']}\n")
    temporary.replace(path)
    return selected
