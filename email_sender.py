"""One durable SMTP attempt. No CLI or automatic retries."""

import base64
import re
import smtplib
import ssl
from datetime import datetime, timezone
from email.message import EmailMessage
from email.utils import format_datetime, make_msgid

from config import CONTACTS_FILE, CONNECTION_TIMEOUT, SMTP_HOST, SMTP_PORT
from content import generate_content
from prefilter import save_rows, valid_syntax


def build_message(account, recipient):
    subject, body = generate_content()
    message = EmailMessage()
    message["From"] = account["address"]
    message["To"] = recipient
    message["Subject"] = subject
    message["Date"] = format_datetime(datetime.now(timezone.utc))
    message["Message-ID"] = make_msgid(domain="gmail.com")
    message.set_content(body)
    return message


def recipient_status(code, response):
    text = response.decode("utf-8", errors="replace") if isinstance(response, bytes) else str(response)
    match = re.search(r"\b([245]\.\d{1,3}\.\d{1,3})\b", text)
    enhanced = match.group(1) if match else ""
    if enhanced.startswith("5.7.") or "message blocked" in text.lower():
        status = "blocked"
    elif enhanced.startswith("4.") or enhanced == "5.2.2" or 400 <= code < 500:
        status = "bounced_soft"
    elif enhanced.startswith("5.1.") or enhanced == "5.4.1" or any(
            word in text.lower() for word in (
                "user unknown", "address not found", "no such user",
                "recipient address rejected: access denied")):
        status = "bounced_hard"
    else:
        # A generic 550 alone does not establish that the address is nonexistent.
        status = "blocked"
    return status, "smtp_" + (enhanced or str(code))


def sending_limit(code, response):
    text = response.decode("utf-8", errors="replace") if isinstance(response, bytes) else str(response)
    return (code == 454 or "5.4.5" in text or (code == 421 and "4.7.0" in text)
            or bool(re.search(r"\b421[ -]+4\.7\.0\b", text))
            or any(phrase in text.lower() for phrase in
                   ("you have reached a limit for sending mail", "daily sending quota",
                    "daily user sending limit", "daily sending limit exceeded")))


def safe_diagnostic(account, error):
    text = str(error)
    password, address = account["password"], account["address"]
    for secret in (password, base64.b64encode(password.encode()).decode(),
                   base64.b64encode(address.encode()).decode(),
                   base64.b64encode(f"\0{address}\0{password}".encode()).decode()):
        if secret:
            text = text.replace(secret, "[redacted]")
    return text


def account_alert(account, reason, error):
    line = f"ACCOUNT_ALERT: {account['address']} — {reason}: {safe_diagnostic(account, error)}"
    print(line, flush=True)
    return line


def send_contact(rows, row, account, used_domains, path=CONTACTS_FILE, save_fn=None):
    """Caller must check DNS and account health; share used_domains for the run.

    `rows` and `path` belong to the specific CSV file that owns `row` (or pass
    `save_fn` to customize durable persistence). Persistence exceptions
    propagate and must stop the run. A saved sending/send_unknown attempt must
    never be retried here.
    """
    if row["Status"] or any(row[field] for field in ("SentFrom", "SentAt", "MessageID")):
        raise ValueError("Only a pending row without an attempt can be sent")
    if row["Detail"] == "dns_temporary" or not valid_syntax(row["Email"]):
        raise ValueError("Resolve syntax/DNS checks before sending")
    domain = row["Email"].rsplit("@", 1)[1].lower()
    if domain in used_domains:
        raise ValueError("Recipient domain already attempted this run")
    persist = save_fn or (lambda: save_rows(path, rows))
    message = build_message(account, row["Email"])
    row.update(Status="sending", SentFrom=account["address"],
               SentAt=datetime.now(timezone.utc).isoformat(),
               MessageID=str(message["Message-ID"]), CheckedAt="", Detail="")
    persist()  # No connection or submission unless intent is durable.
    used_domains.add(domain)
    smtp = None
    error_text, stop = "", False
    try:
        try:
            smtp = smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT,
                                   timeout=CONNECTION_TIMEOUT,
                                   context=ssl.create_default_context())
            smtp.login(account["address"], account["password"])
        except (OSError, smtplib.SMTPException) as error:
            row.update(Status="", Detail="smtp_auth" if isinstance(error, smtplib.SMTPAuthenticationError)
                       else "smtp_connect")
            error_text, stop = str(error), True
        else:
            try:
                refused = smtp.send_message(message, from_addr=account["address"],
                                            to_addrs=[row["Email"]])
                if refused:
                    raise smtplib.SMTPRecipientsRefused(refused)
                row.update(Status="sent", Detail="")
            except smtplib.SMTPRecipientsRefused as error:
                code, response = next(iter(error.recipients.values()))
                if sending_limit(code, response):
                    row.update(Status="", Detail=f"smtp_limit_{code}")
                else:
                    row["Status"], row["Detail"] = recipient_status(code, response)
                error_text, stop = str(error), row["Status"] in ("", "blocked")
            except (smtplib.SMTPSenderRefused, smtplib.SMTPDataError) as error:
                reason = "limit" if sending_limit(error.smtp_code, error.smtp_error) else "refused"
                row.update(Status="", Detail=f"smtp_{reason}_{error.smtp_code}")
                error_text, stop = str(error), True
            except (OSError, smtplib.SMTPException) as error:
                row.update(Status="send_unknown", Detail="smtp_unknown")
                error_text, stop = str(error), True
        if not row["Status"]:  # Confirmed non-submission can be tried in a later slot.
            row.update(SentFrom="", SentAt="", MessageID="")
        persist()  # Save acceptance before any connection cleanup.
    finally:
        if smtp is not None:
            try:
                smtp.close()
            except (OSError, smtplib.SMTPException):
                pass
    alert = account_alert(account, row["Detail"], error_text) if stop else ""
    return {"status": row["Status"], "error": safe_diagnostic(account, error_text),
            "stop": stop, "alert": alert}