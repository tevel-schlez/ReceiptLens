"""EXT-03 and EXT-04 at the model boundary, and the request types of the Extractor interface."""

import pytest
from pydantic import ValidationError

from receiptlens_core.extraction import (
    ExtractorDescriptor,
    FieldName,
    FieldState,
    RawExtraction,
    RepairRequest,
    complete,
    validate_raw,
)

BASELINE = ExtractorDescriptor(
    extractor_id="baseline:tesseract-regex",
    version="test",
    declared_fields=frozenset({FieldName.TOTAL, FieldName.RECEIPT_DATE}),
    supports_repair_attempts=False,
)
TOTAL = {"state": "read", "text": "Rp 49.500"}
DATE = {"state": "read", "text": "03/04/2026"}


def test_undeclared_fields_become_not_extracted():
    result = complete(validate_raw({"total": TOTAL, "receipt_date": DATE}, BASELINE), BASELINE)
    assert result.total.text == "Rp 49.500"
    for name in set(FieldName) - BASELINE.declared_fields:
        assert getattr(result, name).state is FieldState.NOT_EXTRACTED


def test_missed_field_stays_unreadable():
    raw = validate_raw({"total": {"state": "unreadable"}, "receipt_date": DATE}, BASELINE)
    assert complete(raw, BASELINE).total.state is FieldState.UNREADABLE


@pytest.mark.parametrize(
    "raw",
    [
        {"total": TOTAL, "receipt_date": DATE, "subtotal": TOTAL},  # undeclared Field
        {"total": TOTAL},  # declared Field missing
        {"total": TOTAL, "receipt_date": None},
        {"total": {"state": "not_extracted"}, "receipt_date": DATE},
        {"total": {"state": "read"}, "receipt_date": DATE},  # read without text
        {"total": {"state": "not_printed", "text": "0"}, "receipt_date": DATE},
        {"total": TOTAL, "receipt_date": DATE, "confidence": 0.9},  # unknown key
        "Rp 49.500",
    ],
)
def test_output_that_breaks_the_contract_is_rejected(raw: object):
    with pytest.raises(ValueError):
        validate_raw(raw, BASELINE)


def test_line_items_are_never_an_empty_list():
    lines = ExtractorDescriptor(
        extractor_id="fake", version="test", declared_fields=frozenset({FieldName.LINE_ITEMS}), supports_repair_attempts=False
    )
    with pytest.raises(ValueError):
        validate_raw({"line_items": {"state": "read", "items": []}}, lines)
    assert complete(validate_raw({"line_items": {"state": "not_printed"}}, lines), lines).line_items.items == []


def test_complete_refuses_output_that_was_not_validated():
    with pytest.raises(ValueError):
        complete(RawExtraction(), BASELINE)


def test_repair_request_has_no_place_for_a_target_value():
    trigger = {"kind": "violated_rule", "rule": "total_rule", "fields_involved": ["total"]}
    RepairRequest.model_validate({"image": b"x", "media_type": "image/png", "trigger": trigger})
    with pytest.raises(ValidationError):
        RepairRequest.model_validate({"image": b"x", "media_type": "image/png", "trigger": trigger | {"expected": 49500}})
