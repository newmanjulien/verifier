"""Small pool of paired plain-text subjects and messages."""

import random

MESSAGES = (
    ("Email address check",
     "Hello,\n\nI'm checking whether email can be delivered to this address. "
     "No reply is needed.\n\nThank you,"),
    ("A quick delivery check",
     "Hi,\n\nThis is a brief email delivery check for this address. "
     "You don't need to respond.\n\nBest wishes,"),
    ("Checking this email address",
     "Hello,\n\nI'm sending this message to check delivery to this email address. "
     "There's no action needed from you.\n\nThank you,"),
    ("Email delivery test",
     "Hi there,\n\nThis message is a test of email delivery to this address. "
     "No response is required.\n\nBest,"),
    ("A brief address check",
     "Hello,\n\nI'm checking if this email address accepts messages. "
     "You can leave this message unanswered.\n\nThank you for your time,"),
    ("Checking email delivery",
     "Hi,\n\nI'm using this short message to check email delivery. "
     "No reply or other action is needed.\n\nKind regards,"),
    ("Delivery check for this address",
     "Hello,\n\nThis email checks whether a message can reach this address. "
     "You don't need to confirm receipt.\n\nThank you,"),
    ("A short email test",
     "Hi there,\n\nI'm sending a short test message to check this email address. "
     "Feel free to leave it unanswered.\n\nBest wishes,"),
    ("Email contact check",
     "Hello,\n\nI'm checking delivery to this contact email address. "
     "This is only a delivery check; no reply is needed.\n\nKind regards,"),
    ("Testing delivery to this address",
     "Hi,\n\nThis is a test message to see whether email can be delivered here. "
     "You don't need to take any action.\n\nThank you,"),
    ("A simple email check",
     "Hello,\n\nI'm sending this email as a simple address delivery check. "
     "There's no need to reply.\n\nBest,"),
    ("Address delivery test",
     "Hi there,\n\nThis message is part of a check of email delivery to this address. "
     "No confirmation is needed from you.\n\nThank you for your time,"),
)


def generate_content():
    subject, body = random.choice(MESSAGES)
    return subject, body + "\n"
