"""EXT-03 and EXT-04 at the model boundary, and the request types of the Extractor interface."""

import pytest
from pydantic import ValidationError

from receiptlens_core.extraction import (
    ExtractorDescriptor,
    FieldName,
    FieldState,
    RawExtraction,
    RawState,
    RawValue,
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
LINES = ExtractorDescriptor(
    extractor_id="fake", version="test", declared_fields=frozenset({FieldName.LINE_ITEMS}), supports_repair_attempts=False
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
    with pytest.raises(ValueError):
        validate_raw({"line_items": {"state": "read", "items": []}}, LINES)
    assert complete(validate_raw({"line_items": {"state": "not_printed"}}, LINES), LINES).line_items.items == []


@pytest.mark.parametrize("flag", ["is_sub_item", "is_voided"])
def test_line_item_without_a_flag_is_rejected(flag: str):
    item: dict[str, object] = {"is_sub_item": False, "is_voided": True}
    for name in ("description", "quantity", "unit_price", "line_discount", "line_amount"):
        item[name] = {"state": "not_printed"}
    raw = validate_raw({"line_items": {"state": "read", "items": [item]}}, LINES)
    assert complete(raw, LINES).line_items.items[0].is_voided
    del item[flag]
    with pytest.raises(ValidationError, match=flag):
        validate_raw({"line_items": {"state": "read", "items": [item]}}, LINES)


@pytest.mark.parametrize(
    "raw",
    [
        RawExtraction(),  # declared Fields missing
        RawExtraction.model_construct(  # read without text
            total=RawValue.model_construct(state=RawState.READ), receipt_date=RawValue(state=RawState.UNREADABLE)
        ),
    ],
)
def test_a_defect_in_our_code_is_not_a_schema_error(raw: RawExtraction):
    # Adapters report a ValueError as `schema_invalid`, so an internal error must be another type.
    with pytest.raises(RuntimeError):
        complete(raw, BASELINE)


def test_repair_request_has_no_place_for_a_target_value():
    trigger = {"kind": "violated_rule", "rule": "total_rule", "fields_involved": ["total"]}
    RepairRequest.model_validate({"image": b"x", "media_type": "image/png", "trigger": trigger})
    with pytest.raises(ValidationError):
        RepairRequest.model_validate({"image": b"x", "media_type": "image/png", "trigger": trigger | {"expected": 49500}})
