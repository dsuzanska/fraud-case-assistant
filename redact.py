"""Replace personal data in a case note with placeholders."""

import re

# The order matters: an IBAN also contains long numbers that look like a card
# or a phone number, so it has to be replaced first.
PATTERNS = [
    ("[EMAIL]", re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+")),
    ("[IBAN]", re.compile(r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){2,7}(?: ?\d{1,3})?\b")),
    ("[CARD]", re.compile(r"\b\d(?:[ -]?\d){12,18}\b")),
    ("[PHONE]", re.compile(r"(?<![\w.,])(?:\+|0)\d(?:[ /-]?\d){6,13}\b")),
]


def redact(note, customer):
    """Return the note without the customer's name, e-mail, IBAN, card and phone number."""
    for placeholder, pattern in PATTERNS:
        note = pattern.sub(placeholder, note)

    # Full name first, then its parts, so "Anna Berger" becomes one placeholder.
    for name in [customer, *customer.split()]:
        note = re.sub(rf"\b{re.escape(name)}\b", "[CUSTOMER]", note, flags=re.IGNORECASE)
    return note
