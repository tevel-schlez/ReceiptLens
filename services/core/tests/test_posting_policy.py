"""Every scenario of POL-01 to POL-08 that the Core can decide.

Three scenarios need the API or the Ledger, which do not exist yet: a Duplicate at upload and the status response for an
unsupported currency (POL-05), and no posting while a Receipt waits in the Review Queue (POL-06).
"""

from dataclasses import replace
from datetime import date, timedelta
from itertools import product
from typing import cast

import pytest

from receiptlens_core.arithmetic import RuleResult, TaxTreatment
from receiptlens_core.expense_category import ExpenseCategory
from receiptlens_core.extraction import (
    ExtractionResult,
    ExtractorFailure,
    FieldState,
    FieldValue,
    LineItem,
    LineItems,
    Provenance,
)
from receiptlens_core.posting_policy import (
    CheckedReceipt,
    DecisionRecord,
    PostingDecision,
    PostingOutcome,
    Repair,
    RepairClassification,
    RepairSource,
    check_receipt,
    decide_posting,
    record_decision,
)
from receiptlens_core.receipt_checks import CheckSettings, ReviewReason

R = ReviewReason
ELIGIBLE = PostingDecision(PostingOutcome.ELIGIBLE)
SETTINGS = CheckSettings(  # made up for these tests, as in test_receipt_checks.py
    default_currency="IDR",
    ambiguous_markers={},
    plausible_ranges={"IDR": (1_000, 9_000_000)},
    day_first=True,
    max_receipt_age=timedelta(days=100),
)
TODAY = date(2027, 5, 1)
MISSING = ("not_printed", "unreadable", "not_extracted")


def field(text: str) -> FieldValue:
    return FieldValue(state=FieldState(text)) if text in MISSING else FieldValue(state=FieldState.READ, text=text)


NOT_PRINTED = field("not_printed")
LINE = LineItem(
    description=field("Kopi"),
    quantity=field("2"),
    unit_price=field("12.000"),
    line_discount=NOT_PRINTED,
    line_amount=field("24.000"),
    is_sub_item=False,
    is_voided=False,
)
GOOD = ExtractionResult(
    merchant_name=field("Kopi Kenangan"),
    receipt_date=field("25/04/2027"),
    currency_marker=field("Rp"),
    line_items=LineItems(state=FieldState.READ, items=[LINE]),
    subtotal=field("24.000"),
    discount=NOT_PRINTED,
    tax=NOT_PRINTED,
    service_charge=NOT_PRINTED,
    other_charge=NOT_PRINTED,
    printed_rounding=NOT_PRINTED,
    total=field("24.000"),
)


def checked(
    line: dict[str, str] | None = None,
    category: ExpenseCategory | None = ExpenseCategory.MEALS,
    repair: Repair | None = None,
    voided_amount: str | None = None,
    no_lines: FieldState | None = None,
    **fields: str,
) -> CheckedReceipt:
    """The good receipt above with some printed values changed, after every real check of the Core.

    `voided_amount` adds a Voided Line Item with that line amount. `no_lines` is the state of the Line Items as a whole.
    """
    items = [LineItem.model_validate(dict(LINE) | {name: field(text) for name, text in (line or {}).items()})]
    if voided_amount is not None:
        items.append(LINE.model_copy(update={"line_amount": field(voided_amount), "is_voided": True}))
    changed = {name: field(text) for name, text in fields.items()}
    lines = LineItems(state=no_lines) if no_lines else LineItems(state=FieldState.READ, items=items)
    result = ExtractionResult.model_validate(dict(GOOD) | changed | {"line_items": lines})
    return check_receipt(result, TODAY, SETTINGS, category, repair)


def repaired(classification: RepairClassification, source: RepairSource) -> CheckedReceipt:
    return checked(repair=Repair(classification, source))


# Name: (receipt, results of the Line, Subtotal and Total Rules)
ELIGIBLE_RECEIPTS: dict[str, tuple[CheckedReceipt, str]] = {
    "every rule passes": (checked(), "pass pass pass"),
    "no subtotal printed": (checked(subtotal="not_printed"), "pass not_applicable pass"),
    "no quantity or unit price printed": (
        checked({"quantity": "not_printed", "unit_price": "not_printed"}),
        "not_applicable pass pass",
    ),
    "only a line amount printed": (
        checked({"quantity": "not_printed", "unit_price": "not_printed"}, subtotal="not_printed"),
        "not_applicable not_applicable pass",
    ),
    "only a unit price Unreadable": (checked({"unit_price": "unreadable"}), "uncheckable pass pass"),
    "only a quantity Unreadable": (
        checked({"quantity": "unreadable"}, subtotal="not_printed"),
        "uncheckable not_applicable pass",
    ),
    "amount of a Voided Line Item Unreadable": (checked(voided_amount="unreadable"), "uncheckable pass pass"),
} | {
    f"repair {classification} from {source}": (repaired(classification, source), "pass pass pass")
    for classification, source in product(
        (RepairClassification.NON_POSTED_FIELD, RepairClassification.TWO_RULES), RepairSource
    )
}

# Name: (receipt, results of the Line, Subtotal and Total Rules, every Review Reason that applies)
BLOCKED_RECEIPTS: dict[str, tuple[CheckedReceipt, str, set[ReviewReason]]] = {
    # POL-04. A repair that did not make the rules pass has no classification (REP-08), so it arrives as `repair=None`.
    # These receipts are then also its result: only the reasons that remain (POL-07).
    "Subtotal Rule fails": (checked(subtotal="25.000", total="25.000"), "pass fail pass", {R.ARITHMETIC_FAILED}),
    "Total Rule fails": (checked(total="30.000"), "pass pass fail", {R.ARITHMETIC_FAILED}),
    "both rules fail": (checked(subtotal="25.000", total="30.000"), "pass fail fail", {R.ARITHMETIC_FAILED}),
    "Total Rule uncheckable": (checked(tax="unreadable"), "pass pass uncheckable", {R.ARITHMETIC_UNCHECKABLE}),
    "both rules uncheckable": (
        checked(subtotal="unreadable"),
        "pass uncheckable uncheckable",
        {R.ARITHMETIC_UNCHECKABLE},
    ),
    "one rule fails and the other is uncheckable": (
        checked(subtotal="25.000", discount="unreadable"),
        "pass fail uncheckable",
        {R.ARITHMETIC_FAILED, R.ARITHMETIC_UNCHECKABLE},
    ),
    "Line Rule fails without a subtotal": (
        checked({"quantity": "3"}, subtotal="not_printed"),
        "fail not_applicable uncheckable",
        {R.LINE_RULE_FAILED, R.ARITHMETIC_UNCHECKABLE},
    ),
    "line amount Unreadable": (
        checked({"line_amount": "unreadable"}),
        "uncheckable uncheckable pass",
        {R.UNREADABLE_LINE_AMOUNT, R.ARITHMETIC_UNCHECKABLE},
    ),
    "line amount Not Extracted": (
        checked({"line_amount": "not_extracted"}),
        "uncheckable uncheckable pass",
        {R.UNREADABLE_LINE_AMOUNT, R.ARITHMETIC_UNCHECKABLE},
    ),
    "a normal and a Voided line amount Unreadable": (
        checked({"line_amount": "unreadable"}, voided_amount="unreadable"),
        "uncheckable uncheckable pass",
        {R.UNREADABLE_LINE_AMOUNT, R.ARITHMETIC_UNCHECKABLE},
    ),
    "Line Items Unreadable as a whole": (
        checked(no_lines=FieldState.UNREADABLE),
        "uncheckable uncheckable pass",
        {R.UNREADABLE_LINE_AMOUNT, R.ARITHMETIC_UNCHECKABLE},
    ),
    "Line Items Not Extracted as a whole, as with the Baseline": (  # nobody tried to read them
        checked(no_lines=FieldState.NOT_EXTRACTED, subtotal="not_extracted"),
        "uncheckable uncheckable uncheckable",
        {R.ARITHMETIC_UNCHECKABLE},
    ),
    "Line Items Not Printed as a whole": (  # VAL-11: although the subtotal and total agree
        checked(no_lines=FieldState.NOT_PRINTED),
        "not_applicable uncheckable pass",
        {R.ARITHMETIC_UNCHECKABLE},
    ),
    "neither a subtotal nor Line Items printed": (  # VAL-12
        checked(subtotal="not_printed", no_lines=FieldState.NOT_PRINTED),
        "not_applicable not_applicable not_applicable",
        {R.ARITHMETIC_NOT_APPLICABLE},
    ),
    "neither a subtotal nor Line Items printed, and tax Unreadable": (
        checked(subtotal="not_printed", tax="unreadable", no_lines=FieldState.NOT_PRINTED),
        "not_applicable not_applicable uncheckable",
        {R.ARITHMETIC_UNCHECKABLE},
    ),
    # POL-05
    "total Not Printed": (
        checked(total="not_printed"),
        "pass pass uncheckable",
        {R.MISSING_TOTAL, R.ARITHMETIC_UNCHECKABLE},
    ),
    "total Unreadable": (
        checked(total="unreadable"),
        "pass pass uncheckable",
        {R.MISSING_TOTAL, R.ARITHMETIC_UNCHECKABLE},
    ),
    "unsupported currency": (
        checked(currency_marker="€"),
        "uncheckable uncheckable uncheckable",
        {R.UNSUPPORTED_CURRENCY, R.ARITHMETIC_UNCHECKABLE},
    ),
    "two supported currencies": (
        checked(currency_marker="₪", total="Rp 24.000"),
        "uncheckable uncheckable uncheckable",
        {R.CURRENCY_CONFLICT, R.ARITHMETIC_UNCHECKABLE},
    ),
    "a supported and an unsupported currency": (
        checked(currency_marker="€", total="Rp 24.000"),
        "uncheckable uncheckable uncheckable",
        {R.CURRENCY_CONFLICT, R.UNSUPPORTED_CURRENCY, R.ARITHMETIC_UNCHECKABLE},
    ),
    "damaged currency name": (  # an Unreadable marker has no reason of its own (ADR 6)
        checked({"unit_price": "Eurc 12.000"}, currency_marker="not_printed"),
        "uncheckable uncheckable uncheckable",
        {R.ARITHMETIC_UNCHECKABLE},
    ),
    "scale error": (
        checked({"unit_price": "12", "line_amount": "24"}, subtotal="24", total="24"),
        "pass pass pass",
        {R.TOTAL_OUT_OF_RANGE},
    ),
    # POL-06
    "Line Rule fails and the others pass": (checked({"quantity": "3"}), "fail pass pass", {R.LINE_RULE_FAILED}),
    "inconsistent separators": (
        checked({"line_amount": "24,000"}),
        "pass pass pass",
        {R.INCONSISTENT_SEPARATORS},
    ),
    "no Expense Category": (checked(category=None), "pass pass pass", {R.NO_CATEGORY}),
    # POL-02
    "no total and no Expense Category": (
        checked(category=None, total="not_printed"),
        "pass pass uncheckable",
        {R.MISSING_TOTAL, R.ARITHMETIC_UNCHECKABLE, R.NO_CATEGORY},
    ),
} | {
    f"repair {classification} from {source}": (repaired(classification, source), "pass pass pass", {reason})
    for (classification, reason), source in product(
        {
            RepairClassification.ONE_RULE: R.REPAIRED_AMOUNT,
            RepairClassification.SEVERAL_FIELDS: R.REPAIRED_AMOUNT,
            RepairClassification.RISKY: R.RISKY_REPAIR,
        }.items(),
        RepairSource,
    )
}

FAILURES = {
    kind: ExtractorFailure(kind=kind, detail="", provenance=Provenance(extractor_id="test", version="1"))
    for kind in ("error", "timeout", "schema_invalid")
}
NO_VALID_DATE = [
    *MISSING,
    "25/5/23",  # two-digit year
    "31/02/2027",  # not a calendar date
    "2027 April 25th",  # a format that is not accepted
    "25/04/2999",  # in the future
    "25/04/2020",  # older than the limit
]


def without_date(receipt: CheckedReceipt) -> CheckedReceipt:
    return replace(receipt, receipt_date=R.MISSING_DATE)


# The inputs above. These tests do not call `decide_posting`.


@pytest.mark.parametrize("name", ELIGIBLE_RECEIPTS | BLOCKED_RECEIPTS)
def test_the_receipts_give_the_rule_results_they_are_meant_to(name: str):
    receipt, expected = (ELIGIBLE_RECEIPTS | BLOCKED_RECEIPTS)[name][:2]
    rules = receipt.arithmetic
    assert " ".join((rules.line_rule, rules.subtotal_rule, rules.total_rule)) == expected


def test_the_receipts_cover_every_reason_that_the_policy_sets():
    covered = set[ReviewReason]().union(*(reasons for _, _, reasons in BLOCKED_RECEIPTS.values()))
    outside = {R.DUPLICATE, R.PROCESSING_FAILED}  # set at upload and after the last Delivery Attempt (POL-05)
    assert set(R) - covered - outside == {R.EXTRACTION_FAILED, R.SCHEMA_INVALID, R.MISSING_DATE}  # tested on their own


@pytest.mark.parametrize("name", BLOCKED_RECEIPTS)
def test_check_receipt_keeps_what_each_check_reports(name: str):
    receipt, _, reasons = BLOCKED_RECEIPTS[name]
    from_currency = {R.CURRENCY_CONFLICT, R.UNSUPPORTED_CURRENCY}
    from_total = {R.MISSING_TOTAL, R.TOTAL_OUT_OF_RANGE}
    assert set(receipt.currency.reasons) == reasons & from_currency
    assert ({receipt.total} - {None}) == reasons & from_total
    assert (receipt.separators is not None) == (R.INCONSISTENT_SEPARATORS in reasons)
    assert (receipt.expense_category is None) == (R.NO_CATEGORY in reasons)
    assert receipt.receipt_date == date(2027, 4, 25)


@pytest.mark.parametrize("printed", NO_VALID_DATE)
def test_a_receipt_without_a_valid_date_differs_only_in_its_date(printed: str):
    assert checked(receipt_date=printed) == without_date(checked())


# POL-03: eligible for Auto-posted


@pytest.mark.parametrize("name", ELIGIBLE_RECEIPTS)
def test_pol_03_eligible(name: str):
    assert decide_posting(ELIGIBLE_RECEIPTS[name][0]) == ELIGIBLE


@pytest.mark.parametrize("printed", NO_VALID_DATE)
def test_pol_03_a_missing_or_unreadable_date_alone_does_not_block(printed: str):
    assert decide_posting(checked(receipt_date=printed)) == ELIGIBLE


@pytest.mark.parametrize("name", ELIGIBLE_RECEIPTS)
def test_pol_03_no_eligible_receipt_is_blocked_by_its_date(name: str):
    assert decide_posting(without_date(ELIGIBLE_RECEIPTS[name][0])) == ELIGIBLE


# POL-02, POL-04 to POL-07: Needs Review, with every reason that applies


@pytest.mark.parametrize("classification", RepairClassification)
def test_pol_06_a_classification_given_as_plain_text_gives_the_same_decision(classification: RepairClassification):
    # Saved outputs hold plain text, and the AI service may have a type of its own.
    text = cast(RepairClassification, classification.value)
    for source in RepairSource:
        assert decide_posting(repaired(text, source)) == decide_posting(repaired(classification, source))


@pytest.mark.parametrize("value", ["unknown", "Two_Rules", "", None])
def test_pol_06_an_unknown_classification_is_a_risky_repair(value: str | None):
    receipt = repaired(cast(RepairClassification, value), RepairSource.REPAIR_ATTEMPT)
    assert decide_posting(receipt) == PostingDecision(PostingOutcome.NEEDS_REVIEW, (R.RISKY_REPAIR,))


@pytest.mark.parametrize("name", BLOCKED_RECEIPTS)
def test_pol_04_to_06_needs_review_with_every_reason(name: str):
    receipt, _, reasons = BLOCKED_RECEIPTS[name]
    decision = decide_posting(receipt)
    assert decision.outcome is PostingOutcome.NEEDS_REVIEW
    assert sorted(decision.review_reasons) == sorted(reasons)  # any order, but no reason twice


@pytest.mark.parametrize("name", BLOCKED_RECEIPTS)
def test_pol_07_a_missing_date_is_added_to_the_other_reasons(name: str):
    receipt, _, reasons = BLOCKED_RECEIPTS[name]
    decision = decide_posting(without_date(receipt))
    assert decision.outcome is PostingOutcome.NEEDS_REVIEW
    assert sorted(decision.review_reasons) == sorted(reasons | {R.MISSING_DATE})


@pytest.mark.parametrize(
    ("kind", "reason"),
    [("error", R.EXTRACTION_FAILED), ("timeout", R.EXTRACTION_FAILED), ("schema_invalid", R.SCHEMA_INVALID)],
)
def test_pol_07_a_failed_extraction_carries_only_its_own_reason(kind: str, reason: ReviewReason):
    assert decide_posting(FAILURES[kind]) == PostingDecision(PostingOutcome.NEEDS_REVIEW, (reason,))


def test_pol_04_an_unreadable_line_amount_alone_is_not_arithmetic_uncheckable():
    """The Rule Results are put in by hand: today VAL-11 and VAL-12 always give an `uncheckable` rule for such a line."""
    receipt = replace(checked({"line_amount": "unreadable"}), arithmetic=checked().arithmetic)
    assert decide_posting(receipt) == PostingDecision(PostingOutcome.NEEDS_REVIEW, (R.UNREADABLE_LINE_AMOUNT,))


@pytest.mark.parametrize("total_rule", RuleResult)
def test_pol_04_only_a_total_rule_that_passes_is_eligible(total_rule: RuleResult):
    good = checked()
    decision = decide_posting(replace(good, arithmetic=replace(good.arithmetic, total_rule=total_rule)))
    assert (decision == ELIGIBLE) == (total_rule is RuleResult.PASS)


# POL-01


def test_pol_01_the_same_input_gives_the_same_decision():
    receipts = [case[0] for case in (ELIGIBLE_RECEIPTS | BLOCKED_RECEIPTS).values()]
    for receipt in [*receipts, *map(without_date, receipts), *FAILURES.values()]:
        assert decide_posting(receipt) == decide_posting(receipt)


# POL-08


def test_pol_08_the_record_keeps_what_explains_the_decision():
    repair = Repair(RepairClassification.TWO_RULES, RepairSource.REPAIR_ATTEMPT)
    receipt = checked(repair=repair)
    record = record_decision(receipt, ELIGIBLE)
    assert record == DecisionRecord(
        ELIGIBLE, receipt.arithmetic, repair, has_valid_date=True, policy_version="v1"
    )
    assert record.arithmetic is not None
    assert (record.arithmetic.total_rule, record.arithmetic.tax_treatment) == (RuleResult.PASS, TaxTreatment.ADDED)


@pytest.mark.parametrize("printed", NO_VALID_DATE)
def test_pol_08_the_record_says_that_no_valid_date_was_found(printed: str):
    record = record_decision(checked(receipt_date=printed), ELIGIBLE)
    assert not record.has_valid_date
    assert record.decision.review_reasons == ()  # an Undated Receipt carries no Review Reason


def test_pol_08_a_failed_extraction_has_no_rule_results():
    decision = PostingDecision(PostingOutcome.NEEDS_REVIEW, (R.EXTRACTION_FAILED,))
    record = record_decision(FAILURES["timeout"], decision)
    assert record == DecisionRecord(decision, None, None, has_valid_date=False, policy_version="v1")
