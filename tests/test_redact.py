import pytest

from cases import load_cases
from redact import redact


@pytest.mark.parametrize(
    "note, expected",
    [
        ("Anna Berger called.", "[CUSTOMER] called."),
        ("Ms Berger called.", "Ms [CUSTOMER] called."),
        ("Paid to AT61 1904 3002 3457 3201.", "Paid to [IBAN]."),
        ("Paid to AT611904300234573201 today.", "Paid to [IBAN] today."),
        ("Paid to DE89 3704 0044 0532 0130 00.", "Paid to [IBAN]."),
        ("AT61 1904 3002 3457 3201 EUR 500", "[IBAN] EUR 500"),
        ("Card 4111 1111 1111 1111 blocked.", "Card [CARD] blocked."),
        ("Card 4111-1111-1111-1111 blocked.", "Card [CARD] blocked."),
        ("Write to a.berger@example.com.", "Write to [EMAIL]."),
        ("Call +43 660 1234567.", "Call [PHONE]."),
        ("Call 0664/9876543.", "Call [PHONE]."),
    ],
)
def test_personal_data_is_replaced(note, expected):
    assert redact(note, "Anna Berger") == expected


def test_amounts_dates_and_times_stay():
    note = "EUR 48,500.00 on 2026-11-03 at 02:14, limit raised to 10000."
    assert redact(note, "Anna Berger") == note


def test_no_customer_name_is_left_in_any_case():
    for case in load_cases().values():
        text = redact(case["note"], case["customer"])
        for name in case["customer"].split():
            assert name not in text
        assert "@" not in text
