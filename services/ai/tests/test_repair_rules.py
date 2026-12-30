"""REP-06, REP-08 and REP-14 to REP-16, through the whole Repair Loop and the Posting Policy. No model is called."""

from collections.abc import Sequence
from datetime import date
from typing import Any
from unittest.mock import Mock

import pytest
from receiptlens_ai.repair import (
    RepairLimit,
    RepairLoopResult,
    ValidatedExtraction,
    arithmetic_eligible,
    repair_triggers,
    run_repair_loop,
    validate_result,
)
from receiptlens_ai.vlm_extractor import VLMExtractor
from receiptlens_core.expense_category import ExpenseCategory
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractionResult,
    ExtractorDescriptor,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    FieldState,
    Provenance,
    RawExtraction,
    UnreadableField,
)
from receiptlens_core.posting_policy import (
    PostingDecision,
    PostingOutcome,
    RepairClassification,
    RepairSource,
    check_receipt,
    decide_posting,
)
from receiptlens_core.receipt_checks import (
    INITIAL_SETTINGS,
    CurrencySource,
    ReceiptCurrency,
    ReviewReason,
)

PROVENANCE = Provenance(extractor_id="stub", version="test")
NOT_PRINTED = {"state": "not_printed"}
UNREADABLE = {"state": "unreadable"}
Value = str | dict[str, str] | None


def value(text: Value) -> dict[str, str]:
    """Text is read, None is Not Printed, and a dict is used as it is."""
    if text is None:
        return NOT_PRINTED
    return text if isinstance(text, dict) else {"state": "read", "text": text}


def line(amount: Value = "35.000", quantity: Value = "1", unit_price: Value = "35.000", **changes: Any) -> dict[str, Any]:
    return {
        "description": value("Kopi"),
        "quantity": value(quantity),
        "unit_price": value(unit_price),
        "line_discount": NOT_PRINTED,
        "line_amount": value(amount),
        "is_sub_item": False,
        "is_voided": False,
    } | changes


def receipt(
    lines: Sequence[dict[str, Any]] | dict[str, str] = (line(),),
    subtotal: Value = "35.000",
    tax: Value = "3.500",
    total: Value = "38.500",
    **fields: Value,
) -> ValidatedExtraction:
    """35.000 and tax 3.500 give 38.500, so without changes every rule passes."""
    data: dict[str, Any] = {name.value: NOT_PRINTED for name in FieldName}
    data |= {"merchant_name": value("Warung"), "receipt_date": value("20/12/2026")}
    data["line_items"] = lines if isinstance(lines, dict) else {"state": "read", "items": list(lines)}
    data |= {name: value(text) for name, text in (fields | {"subtotal": subtotal, "tax": tax, "total": total}).items()}
    return validate_result(ExtractionResult.model_validate(data), INITIAL_SETTINGS)


def answer(validated: ValidatedExtraction) -> Extracted:
    return Extracted(raw=RawExtraction.model_validate(validated.extraction.model_dump()), provenance=PROVENANCE)


def loop(
    first: ValidatedExtraction, *answers: ValidatedExtraction | ExtractorFailure, blind: bool = False, limit: int | None = None
) -> RepairLoopResult:
    """Repair Attempts, or Blind Extractions if `blind`. By default one call for each answer."""
    outputs: list[ExtractorOutput] = [a if isinstance(a, ExtractorFailure) else answer(a) for a in answers]
    extractor = Mock(spec=VLMExtractor)
    extractor.descriptor = ExtractorDescriptor(
        extractor_id="stub", version="test", declared_fields=frozenset(FieldName), supports_repair_attempts=True
    )
    (extractor.extract_once if blind else extractor.repair_once).side_effect = outputs
    return run_repair_loop(
        extractor=extractor,
        request=ExtractionRequest(image=b"not used", media_type="image/png"),
        first=first,
        settings=INITIAL_SETTINGS,
        repair_limit=RepairLimit(limit=len(answers) if limit is None else limit),
        blind_enabled=blind,
        repair_enabled=not blind,
        min_occurrences=2,
        max_candidates_per_field=3,
    )


def posting(result: RepairLoopResult) -> PostingDecision:
    """The real receipt checks and Posting Policy on the final result."""
    receipt = check_receipt(
        result.current.extraction, date(2026, 12, 30), INITIAL_SETTINGS, ExpenseCategory.MEALS, result.repair
    )
    assert receipt.arithmetic == result.current.arithmetic  # both sides see the same currency and Rule Results
    return decide_posting(receipt)


def named(result: RepairLoopResult) -> list[str]:
    """What each Repair Attempt named."""
    names: list[str] = []
    for call in result.calls:
        trigger = call.trigger
        assert trigger is not None
        if isinstance(trigger, UnreadableField):
            names.append(trigger.field)
        else:
            names.append(trigger.rule if trigger.line_index is None else f"{trigger.rule}[{trigger.line_index}]")
    return names


ELIGIBLE = PostingDecision(PostingOutcome.ELIGIBLE)


def review(*reasons: ReviewReason) -> PostingDecision:
    return PostingDecision(PostingOutcome.NEEDS_REVIEW, reasons)


BROKEN = receipt(subtotal="36.000")  # breaks the Subtotal Rule and the Total Rule


# REP-16: what a repair may change


@pytest.mark.parametrize(
    "also",
    [
        {},
        {"total": "38,500"},
        {"total": "Rp 38.500"},
        {"total": "38500"},
        {"tax": "3,500"},
        {"lines": [line("35,000", unit_price="Rp35.000", quantity="1.00")]},
        {"lines": [line(description=value("KOPI "), is_sub_item=True)]},
        {"merchant_name": "WARUNG"},
        {"merchant_name": UNREADABLE},
        {"receipt_date": "2026-12-20"},
        {"currency_marker": "Rp"},
    ],
    ids=str,
)
def test_rep_16_the_same_values_in_other_words_change_nothing(also: dict[str, Any]) -> None:
    repaired = receipt(**also)

    result = loop(BROKEN, repaired)

    # Only the subtotal is new. Everything else is the First Extraction, also its text.
    assert result.current == receipt()
    assert [change.path for change in result.changes] == ["subtotal"]
    assert result.classification is RepairClassification.TWO_RULES
    # `38,500` beside `35.000` would otherwise Need Review with `inconsistent_separators`.
    assert posting(result) == ELIGIBLE
    # The complete answer is kept for the audit.
    assert result.calls[0].output == answer(repaired)
    assert result.calls[0].validated == repaired


def test_rep_16_another_value_of_the_total_is_risky() -> None:
    result = loop(receipt(subtotal="36.000", total="38.600"), receipt())
    assert result.classification is RepairClassification.RISKY
    assert posting(result) == review(ReviewReason.RISKY_REPAIR)


def test_rep_16_text_that_is_no_amount_equals_only_itself() -> None:
    broken = receipt(subtotal="36.000", other_charge="3.5.0")
    # The same unclear text again is no change. The Total Rule stays `uncheckable`, so nothing is posted.
    same = loop(broken, receipt(other_charge="3.5.0"))
    assert [change.path for change in same.changes] == ["subtotal"]
    assert not arithmetic_eligible(same.current)
    # Another unclear text is not assumed to be equal.
    other = loop(broken, receipt(other_charge="3,5,0"))
    assert [change.path for change in other.changes] == ["subtotal", "other_charge"]


@pytest.mark.parametrize("blind", [False, True], ids=["repair_attempt", "blind_extraction"])
@pytest.mark.parametrize(
    "currency",
    [
        {"currency_marker": "$"},  # ambiguous
        {"currency_marker": "USD"},
        {"currency_marker": "₪"},  # supported, but another one
        {"currency_marker": UNREADABLE},
        {"total": "$ 38.500"},
        {"subtotal": "€ 35.000"},
        {"currency_marker": "Rp", "total": "USD 38.500"},  # a conflict
    ],
    ids=str,
)
def test_rep_16_nothing_is_applied_from_a_call_with_another_currency(currency: dict[str, Any], blind: bool) -> None:
    other = receipt(**currency)

    result = loop(BROKEN, other, other, blind=blind)

    assert result.current == BROKEN
    assert result.changes == ()
    assert result.repair is None
    assert result.repair_limit_used == 2  # the calls still count
    assert all(call.validated == other and not call.applied_changes for call in result.calls)
    assert posting(result).outcome is PostingOutcome.NEEDS_REVIEW


@pytest.mark.parametrize("blind", [False, True])
@pytest.mark.parametrize("marker", ["$", "USD", UNREADABLE, "Rp $"], ids=str)
def test_rep_16_without_a_clear_currency_no_repair_call_is_made(marker: Value, blind: bool) -> None:
    result = loop(receipt(currency_marker=marker), blind=blind, limit=3)
    assert result.calls == ()
    assert result.repair_limit_used == 0
    assert posting(result).outcome is PostingOutcome.NEEDS_REVIEW


@pytest.mark.parametrize("blind", [False, True], ids=["repair_attempt", "blind_extraction"])
def test_rep_16_a_missing_marker_uses_the_default_currency_and_permits_repair(blind: bool) -> None:
    assert BROKEN.extraction.currency_marker.state is FieldState.NOT_PRINTED
    assert BROKEN.currency.currency == ReceiptCurrency("IDR", CurrencySource.DEFAULT)

    result = loop(BROKEN, receipt(), receipt(), blind=blind)

    assert result.calls
    assert result.classification is RepairClassification.TWO_RULES
    assert posting(result).outcome is PostingOutcome.ELIGIBLE


def test_rep_16_the_same_currency_from_another_source_is_accepted() -> None:
    # IDR by default in the First Extraction, and printed in the repair.
    assert loop(BROKEN, receipt(currency_marker="Rp")).classification is RepairClassification.TWO_RULES
    assert loop(receipt(subtotal="36.000", currency_marker="IDR"), receipt()).classification is RepairClassification.TWO_RULES


def test_rep_16_candidate_values_with_different_text() -> None:
    first = receipt([line("36.000")])
    result = loop(
        first,
        receipt([line("35.000")]),
        receipt([line("35,000", description=value("KOPI SUSU"))]),
        blind=True,
    )
    assert result.current == receipt()
    assert result.classification is RepairClassification.TWO_RULES
    assert result.source is RepairSource.BLIND_EXTRACTION
    assert posting(result) == ELIGIBLE


# REP-08: every repair that makes the needed rules pass has a classification

NO_SUBTOTAL: dict[str, Any] = {"subtotal": None}


@pytest.mark.parametrize(
    ("first", "repaired", "expected"),
    [
        pytest.param(receipt([line(quantity="2")]), receipt(), RepairClassification.NON_POSTED_FIELD, id="quantity"),
        pytest.param(receipt([line(unit_price="36.000")]), receipt(), RepairClassification.NON_POSTED_FIELD, id="unit price"),
        pytest.param(BROKEN, receipt(), RepairClassification.TWO_RULES, id="subtotal"),
        pytest.param(receipt([line("36.000")]), receipt(), RepairClassification.TWO_RULES, id="line amount"),
        pytest.param(receipt(tax="3.600"), receipt(), RepairClassification.ONE_RULE, id="tax"),
        pytest.param(receipt([line("36.000")], tax="3.600"), receipt(), RepairClassification.SEVERAL_FIELDS, id="two amounts"),
        pytest.param(
            receipt([line("36.000", quantity="2")]), receipt(), RepairClassification.SEVERAL_FIELDS, id="amount and quantity"
        ),
        pytest.param(
            receipt([line(quantity="2", unit_price="36.000")]),
            receipt(),
            RepairClassification.SEVERAL_FIELDS,
            id="unit price and quantity",
        ),
        pytest.param(receipt(total="38.600"), receipt(), RepairClassification.RISKY, id="total"),
        pytest.param(receipt(total=UNREADABLE), receipt(), RepairClassification.RISKY, id="unreadable total"),
        pytest.param(
            receipt(subtotal=UNREADABLE, service_charge=UNREADABLE), receipt(), RepairClassification.RISKY, id="not printed"
        ),
        pytest.param(receipt([line(), line()]), receipt([line(), line(is_voided=True)]), RepairClassification.RISKY, id="voided"),
        pytest.param(
            receipt([line(), line(is_voided=True)], subtotal="70.000", total="73.500"),
            receipt([line(), line()], subtotal="70.000", total="73.500"),
            RepairClassification.RISKY,
            id="no longer voided",
        ),
        pytest.param(receipt(UNREADABLE), receipt(), RepairClassification.RISKY, id="line items recovered"),
        pytest.param(
            receipt([line(quantity="2")], **NO_SUBTOTAL),
            receipt(**NO_SUBTOTAL),
            RepairClassification.RISKY,
            id="quantity that changes the Total Rule",
        ),
    ],
)
def test_rep_08_classification_and_ap_8(
    first: ValidatedExtraction, repaired: ValidatedExtraction, expected: RepairClassification
) -> None:
    assert not arithmetic_eligible(first)

    result = loop(first, repaired)

    assert arithmetic_eligible(result.current)
    assert result.classification is expected
    assert result.repair is not None
    assert result.repair.source is RepairSource.REPAIR_ATTEMPT
    # AP-8: only these two can be Auto-posted.
    assert posting(result) == {
        RepairClassification.NON_POSTED_FIELD: ELIGIBLE,
        RepairClassification.TWO_RULES: ELIGIBLE,
        RepairClassification.ONE_RULE: review(ReviewReason.REPAIRED_AMOUNT),
        RepairClassification.SEVERAL_FIELDS: review(ReviewReason.REPAIRED_AMOUNT),
        RepairClassification.RISKY: review(ReviewReason.RISKY_REPAIR),
    }[expected]


# REP-14: Unreadable Fields as triggers


@pytest.mark.parametrize(
    ("first", "order"),
    [
        pytest.param(receipt(subtotal=UNREADABLE), ["subtotal"], id="blocks both rules, named once"),
        pytest.param(
            receipt([line("36.000"), line()], subtotal=UNREADABLE), ["line_rule[0]", "subtotal"], id="violated rule first"
        ),
        pytest.param(receipt(subtotal=UNREADABLE, tax=UNREADABLE), ["subtotal", "tax"], id="subtotal before tax"),
        pytest.param(
            receipt([line(), line(UNREADABLE)], subtotal=UNREADABLE),
            ["line_items[1].line_amount", "subtotal"],
            id="line amount before subtotal",
        ),
        pytest.param(receipt(UNREADABLE), ["line_items"], id="line items as a whole"),
        pytest.param(
            receipt(
                discount=UNREADABLE, service_charge=UNREADABLE, other_charge=UNREADABLE, printed_rounding=UNREADABLE,
                total=UNREADABLE, tax=UNREADABLE,
            ),
            ["discount", "tax", "service_charge", "other_charge", "printed_rounding", "total"],
            id="order of the Total Rule",
        ),
        pytest.param(receipt(UNREADABLE, subtotal=None), ["line_items"], id="line items without a subtotal"),
        pytest.param(
            receipt([line(quantity=UNREADABLE, unit_price=UNREADABLE, line_discount=UNREADABLE)], subtotal="36.000"),
            ["subtotal_rule", "total_rule"],
            id="quantity, unit price and line discount are never named",
        ),
    ],
)
def test_rep_14_order_of_the_triggers(first: ValidatedExtraction, order: list[str]) -> None:
    result = loop(first, *[first] * len(order))
    assert named(result) == order
    assert result.current == first


# REP-15: acceptance


def test_rep_15_an_unreadable_field_is_resolved_when_it_is_read() -> None:
    result = loop(receipt(subtotal=UNREADABLE), receipt(subtotal="36.000"), receipt())
    assert named(result) == ["subtotal", "subtotal_rule"]  # accepted although its rule still fails
    assert result.calls[0].applied_changes
    assert result.classification is RepairClassification.TWO_RULES  # against the First Extraction, not the first repair


@pytest.mark.parametrize(
    ("first", "repaired"),
    [
        pytest.param(receipt(subtotal="36.000", total="39.500"), receipt(total="39.500"), id="pass to fail"),
        pytest.param(receipt(subtotal="36.000", total="39.500"), receipt(total=UNREADABLE), id="pass to uncheckable"),
        pytest.param(
            receipt(subtotal="36.000"), receipt([line(unit_price=None)]), id="pass to not applicable, and Not Printed"
        ),
        pytest.param(receipt(tax="3.600"), receipt(tax=None, total="35.000"), id="read tax to Not Printed"),
        pytest.param(BROKEN, receipt([line("20.000", unit_price="20.000"), line("15.000", unit_price="15.000")]), id="line added"),
        pytest.param(receipt([line(), line()]), receipt(), id="line removed"),
        pytest.param(receipt(NOT_PRINTED), receipt(), id="lines that were Not Printed"),
        pytest.param(BROKEN, receipt(UNREADABLE), id="lines lost"),
        pytest.param(BROKEN, BROKEN, id="not resolved"),
    ],
)
def test_rep_15_not_accepted(first: ValidatedExtraction, repaired: ValidatedExtraction) -> None:
    result = loop(first, repaired, limit=1)
    assert result.current == first
    assert result.changes == ()
    assert result.repair is None
    assert posting(result).outcome is PostingOutcome.NEEDS_REVIEW


# REP-06: rounds


def test_rep_06_an_accepted_repair_starts_a_new_round() -> None:
    first = receipt([line("36.000"), line()], subtotal="80.000", total="90.000")
    subtotal_fixed = receipt([line("36.000"), line()], subtotal="71.000", total="90.000")

    result = loop(first, first, subtotal_fixed, first)

    # The Line Rule was named in the first round without success. After the accepted repair it is named again, before the
    # Total Rule, which the first round had not reached.
    assert named(result) == ["line_rule[0]", "subtotal_rule", "line_rule[0]"]
    assert [bool(call.applied_changes) for call in result.calls] == [False, True, False]
    assert result.current.extraction.subtotal.text == "71.000"


def test_rep_06_a_failed_call_moves_on_to_the_next_trigger() -> None:
    failure = ExtractorFailure(kind="timeout", detail="test", provenance=PROVENANCE)
    result = loop(BROKEN, failure, receipt())
    assert named(result) == ["subtotal_rule", "total_rule"]
    assert result.classification is RepairClassification.TWO_RULES


def test_rep_06_without_a_trigger_no_repair_attempt_is_made() -> None:
    first = receipt(NOT_PRINTED)  # a subtotal without Line Items (VAL-11)
    assert repair_triggers(first) == ()
    result = loop(first, limit=3)
    assert result.calls == ()
    assert result.repair_limit_used == 0
    assert posting(result) == review(ReviewReason.ARITHMETIC_UNCHECKABLE)
