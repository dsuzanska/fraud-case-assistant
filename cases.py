"""Load the invented fraud cases."""

import json
from pathlib import Path

CASES_FILE = Path(__file__).parent / "data" / "cases.json"

CATEGORIES = {
    "card_misuse": "A card or its data was used by someone else",
    "phishing": "The customer was tricked into giving away login data, card data or TANs",
    "account_takeover": "Someone else got into the online banking of the customer",
    "payment_scam": "The customer made the payment, but was deceived about the reason",
    "application_fraud": "An account, card or loan was requested with false or stolen identity data",
    "no_fraud": "There is a normal explanation, no fraud",
    "unclear": "The note does not say enough, more information is needed",
}


def load_cases():
    """Return all cases as a dictionary: case id -> case."""
    cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    return {case["id"]: case for case in cases}
