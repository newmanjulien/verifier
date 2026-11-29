"""Small plain-text pools; recipient-facing wording can be adjusted later."""

import random

SUBJECTS = ("Hello", "A quick hello", "Good wishes")
GREETINGS = ("Hello,", "Hi there,", "Hi,")
LINES = ("Just sending a quick hello. Hope your week is going well.",
         "Wishing you a pleasant day.",
         "Hope all is well with you. Have a good week.")
SIGNOFFS = ("Best wishes,", "All the best,", "Take care,")


def generate_content(name=""):
    subject = random.choice(SUBJECTS)
    body = "\n\n".join((random.choice(GREETINGS), random.choice(LINES),
                         random.choice(SIGNOFFS)))
    if name:
        body += f"\n{name}"
    return subject, body + "\n"
