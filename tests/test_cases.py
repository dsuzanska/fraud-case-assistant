import json

from cases import CASES_FILE, CATEGORIES, load_cases


def test_case_ids_are_unique():
    raw = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    assert len(load_cases()) == len(raw) == 25


def test_every_case_is_complete():
    for case in load_cases().values():
        assert case["customer"] and case["note"]
        assert case["label"] in CATEGORIES


def test_every_category_has_cases():
    labels = {case["label"] for case in load_cases().values()}
    assert labels == set(CATEGORIES)
