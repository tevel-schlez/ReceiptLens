"""EXT-03 and EXT-04 at the model boundary, and the request types of the Extractor interface."""

from typing import Any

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


def test_an_undeclared_field_with_null_is_absent():
    raw = validate_raw({"total": TOTAL, "receipt_date": DATE, "subtotal": None, "line_items": None}, BASELINE)
    assert raw == validate_raw({"total": TOTAL, "receipt_date": DATE}, BASELINE)
    result = complete(raw, BASELINE)
    assert (result.subtotal.state, result.line_items.state) == (FieldState.NOT_EXTRACTED, FieldState.NOT_EXTRACTED)


def test_the_schema_descriptions_say_nothing_about_null():
    """DSPy sends the docstrings to the VLM as part of the schema, and the prompt forbids null."""
    schema = RawExtraction.model_json_schema()
    texts = [part["description"] for part in (schema, *schema["$defs"].values()) if "description" in part]
    assert texts == ["What an extractor returns."]


def test_missed_field_stays_unreadable():
    raw = validate_raw({"total": {"state": "unreadable"}, "receipt_date": DATE}, BASELINE)
    assert complete(raw, BASELINE).total.state is FieldState.UNREADABLE


@pytest.mark.parametrize(
    "raw",
    [
        {"total": TOTAL, "receipt_date": DATE, "subtotal": TOTAL},  # undeclared Field
        {"total": TOTAL},  # declared Field missing
        {"total": TOTAL, "receipt_date": None},  # null is absent, so this declared Field is missing
        {"total": {"state": "not_extracted"}, "receipt_date": DATE},
        {"total": {"state": "read"}, "receipt_date": DATE},  # read without text
        {"total": {"state": "not_printed", "text": "0"}, "receipt_date": DATE},
        {"total": {"state": "not_printed", "text": ""}, "receipt_date": DATE},
        {"total": TOTAL, "receipt_date": DATE, "confidence": 0.9},  # unknown key
        "Rp 49.500",
    ],
)
def test_output_that_breaks_the_contract_is_rejected(raw: object):
    with pytest.raises(ValueError):
        validate_raw(raw, BASELINE)


@pytest.mark.parametrize("blank", ["", " ", "\t\r\n", "\u00a0\u3000"])
def test_text_that_was_read_is_never_blank(blank: str):
    with pytest.raises(ValidationError, match="blank"):
        validate_raw({"total": {"state": "read", "text": blank}, "receipt_date": DATE}, BASELINE)
    item: dict[str, object] = {"is_sub_item": False, "is_voided": False, "description": {"state": "read", "text": blank}}
    item |= {name: {"state": "not_printed"} for name in ("quantity", "unit_price", "line_discount", "line_amount")}
    with pytest.raises(ValidationError, match="blank"):
        validate_raw({"line_items": {"state": "read", "items": [item]}}, LINES)


def test_text_is_kept_as_printed():
    raw = validate_raw({"total": {"state": "read", "text": " Rp 49.500 "}, "receipt_date": DATE}, BASELINE)
    assert complete(raw, BASELINE).total.text == " Rp 49.500 "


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


def repair_request(**trigger: Any) -> RepairRequest:
    return RepairRequest.model_validate({"image": b"x", "media_type": "image/png", "trigger": trigger})


def violated(rule: str, *paths: str, **other: Any) -> RepairRequest:
    return repair_request(kind="violated_rule", rule=rule, fields_involved=list(paths), **other)


def test_repair_request_has_no_place_for_a_target_value():
    violated("total_rule", "total")
    with pytest.raises(ValidationError):
        violated("total_rule", "total", expected=49500)


LINE_FIELDS = ("description", "quantity", "unit_price", "line_discount", "line_amount")


@pytest.mark.parametrize("path", [*FieldName, *(f"line_items[{n}].{name}" for n in (0, 12) for name in LINE_FIELDS)])
def test_a_repair_request_names_every_real_field(path: str):
    violated("subtotal_rule", path)
    repair_request(kind="unreadable_field", field=path)


@pytest.mark.parametrize(
    "path",
    [
        "total=45000",  # REP-06: the target value
        "total 45000",
        "total\n",
        "The total should be 45000",
        "",
        "tip",  # no such Field
        "line_items[0].tip",
        "line_items[0].is_voided",  # a flag, not a Field
        "line_items[0]",
        "line_items[].line_amount",
        "line_items[-1].line_amount",
        "line_items[01].line_amount",  # a second spelling of line 1
        "line_items[\u0661].line_amount",  # a digit, but not an ASCII one
        "line_items[0].line_amount=45000",
        "subtotal.line_amount",
    ],
)
def test_a_repair_request_accepts_only_field_paths(path: str):
    with pytest.raises(ValidationError, match="pattern"):
        violated("subtotal_rule", "subtotal", path)
    with pytest.raises(ValidationError, match="pattern"):
        repair_request(kind="unreadable_field", field=path)


def test_a_line_rule_names_its_line():
    violated("line_rule", "line_items[2].quantity", "line_items[2].line_amount", line_index=2)
    violated("line_rule", "line_items[0].line_amount", line_index=0)


@pytest.mark.parametrize(
    ("rule", "paths", "line"),
    [
        ("line_rule", ["line_items[2].line_amount"], {}),
        ("line_rule", ["line_items[2].line_amount"], {"line_index": None}),
        ("line_rule", ["line_items[2].line_amount"], {"line_index": -1}),
        ("line_rule", ["line_items[2].line_amount"], {"line_index": 1}),
        ("line_rule", ["line_items[2].quantity", "line_items[1].line_amount"], {"line_index": 2}),
        ("line_rule", ["line_items[21].line_amount"], {"line_index": 2}),
        ("line_rule", ["total"], {"line_index": 2}),  # no part of the Line Rule (VAL-10)
        ("line_rule", [], {"line_index": 2}),
        ("subtotal_rule", ["line_items[2].line_amount"], {"line_index": 2}),
        ("total_rule", ["total"], {"line_index": 0}),
        ("total_rule", [], {}),
    ],
)
def test_the_line_and_the_fields_must_fit_the_rule(rule: str, paths: list[str], line: dict[str, int | None]):
    with pytest.raises(ValidationError):
        violated(rule, *paths, **line)
