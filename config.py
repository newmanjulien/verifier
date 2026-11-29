"""Small, shared configuration; no credentials are needed for DNS filtering."""

import os
import time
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
MAX_EMAILS_PER_RUN = 3
MIN_DELAY_SECONDS = 45
MAX_DELAY_SECONDS = 150
SETTLE_HOURS = 72
IMAP_LOOKBACK_DAYS = 14
MAX_CONSECUTIVE_BLOCKS = 3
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


def select_account(accounts, timestamp=None):
    if not accounts:
        raise ValueError("No accounts configured")
    hour = int((time.time() if timestamp is None else timestamp) // 3600)
    return accounts[hour % len(accounts)]
