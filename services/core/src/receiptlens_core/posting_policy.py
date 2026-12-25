"""The Posting Policy: its inputs, its decision and the Decision Record (POL-01 to POL-08, ADR 2). No AI."""

from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from typing import Literal

from receiptlens_core.arithmetic import (
    ArithmeticResult,
    NormalisedReceipt,
    RuleResult,
    normalise,
    validate_arithmetic,
)
from receiptlens_core.extraction import (
    ExtractionResult,
    ExtractorFailure,
    FieldState,
)
from receiptlens_core.receipt_checks import (
    CheckSettings,
    CurrencyCheck,
    ReviewReason,
    check_separators,
    check_total,
    determine_currency,
    normalise_date,
)

POLICY_VERSION = "v1"  # as in the Decision Record example of the glossary


class ExpenseCategory(StrEnum):
    """In the order that settles a tie on a mixed Receipt (CAT-06)."""

    MEALS = "meals"
    GROCERIES = "groceries"
    HOUSEHOLD = "household"
    HEALTH_PERSONAL = "health_personal"
    OFFICE = "office"
    ELECTRONICS = "electronics"
    CLOTHING = "clothing"
    TRANSPORT = "transport"
    OTHER = "other"


class RepairClassification(StrEnum):
    """How well the repaired value is confirmed (REP-08)."""

    NON_POSTED_FIELD = "non_posted_field"
    TWO_RULES = "two_rules"
    ONE_RULE = "one_rule"
    SEVERAL_FIELDS = "several_fields"
    RISKY = "risky"


class RepairSource(StrEnum):
    """Which step produced the repaired value (REP-09). It never changes the decision."""

    BLIND_EXTRACTION = "blind_extraction"
    REPAIR_ATTEMPT = "repair_attempt"


@dataclass(frozen=True)
class Repair:
    classification: RepairClassification
    source: RepairSource


@dataclass(frozen=True)
class CheckedReceipt:
    """Everything the Posting Policy may use about a Receipt that was extracted (POL-01)."""

    amounts: NormalisedReceipt  # holds the state of each line amount
    arithmetic: ArithmeticResult
    currency: CurrencyCheck
    separators: Literal[ReviewReason.INCONSISTENT_SEPARATORS] | None
    total: Literal[ReviewReason.MISSING_TOTAL, ReviewReason.TOTAL_OUT_OF_RANGE] | None
    receipt_date: date | Literal[ReviewReason.MISSING_DATE]
    expense_category: ExpenseCategory | None  # None: no valid category (CAT-05)
    repair: Repair | None  # None: no repair was needed, or none made the needed rules pass (REP-08)


class PostingOutcome(StrEnum):
    ELIGIBLE = "eligible"  # for Auto-posted; the Receipt becomes `auto_posted` when its posting is written (LED-03)
    NEEDS_REVIEW = "needs_review"


@dataclass(frozen=True)
class PostingDecision:
    outcome: PostingOutcome
    review_reasons: tuple[ReviewReason, ...] = ()


@dataclass(frozen=True)
class DecisionRecord:
    """POL-08. After a failed Extraction there are no Rule Results and no repair."""

    decision: PostingDecision
    arithmetic: ArithmeticResult | None  # the Rule Results and the Tax Treatment
    repair: Repair | None
    has_valid_date: bool
    policy_version: str


def check_receipt(
    result: ExtractionResult,
    today: date,
    settings: CheckSettings,
    expense_category: ExpenseCategory | None,
    repair: Repair | None,
) -> CheckedReceipt:
    """Run every check of VAL-02 to VAL-13. This decides nothing."""
    currency = determine_currency(result, settings)
    amounts = normalise(result, currency.currency.code if currency.currency else None)
    return CheckedReceipt(
        amounts=amounts,
        arithmetic=validate_arithmetic(amounts),
        currency=currency,
        separators=check_separators(result),
        total=check_total(amounts.total, settings),
        receipt_date=normalise_date(result.receipt_date, today, settings),
        expense_category=expense_category,
        repair=repair,
    )


def decide_posting(receipt: CheckedReceipt | ExtractorFailure) -> PostingDecision:
    """POL-01 to POL-07."""
    if isinstance(receipt, ExtractorFailure):
        reason = (
            ReviewReason.SCHEMA_INVALID
            if receipt.kind == "schema_invalid"
            else ReviewReason.EXTRACTION_FAILED
        )
        return PostingDecision(PostingOutcome.NEEDS_REVIEW, (reason,))

    reasons: list[ReviewReason] = []

    def add(reason: ReviewReason) -> None:
        if reason not in reasons:
            reasons.append(reason)

    # Currency, separators, total and category.
    for reason in receipt.currency.reasons:
        add(reason)

    if receipt.separators is not None:
        add(receipt.separators)

    if receipt.total is not None:
        add(receipt.total)

    if receipt.expense_category is None:
        add(ReviewReason.NO_CATEGORY)

    # Unreadable line amounts. A whole-field NOT_EXTRACTED state is
    # deliberately different from a NOT_EXTRACTED amount in a line list.
    lines = receipt.amounts.line_items

    if lines is FieldState.UNREADABLE:
        add(ReviewReason.UNREADABLE_LINE_AMOUNT)
    elif isinstance(lines, tuple):
        for line in lines:
            if not line.is_voided and line.line_amount in (
                FieldState.UNREADABLE,
                FieldState.NOT_EXTRACTED,
            ):
                add(ReviewReason.UNREADABLE_LINE_AMOUNT)
                break

    # Arithmetic rules.
    arithmetic = receipt.arithmetic

    if arithmetic.line_rule is RuleResult.FAIL:
        add(ReviewReason.LINE_RULE_FAILED)

    if (
        arithmetic.subtotal_rule is RuleResult.FAIL
        or arithmetic.total_rule is RuleResult.FAIL
    ):
        add(ReviewReason.ARITHMETIC_FAILED)

    if (
        arithmetic.subtotal_rule is RuleResult.UNCHECKABLE
        or arithmetic.total_rule is RuleResult.UNCHECKABLE
    ):
        add(ReviewReason.ARITHMETIC_UNCHECKABLE)

    # Only the Total Rule: the other two may be `not_applicable` on an
    # eligible Receipt.
    if arithmetic.total_rule is RuleResult.NOT_APPLICABLE:
        add(ReviewReason.ARITHMETIC_NOT_APPLICABLE)

    # Repair classification. The source does not affect the decision.
    if receipt.repair is not None:
        classification = receipt.repair.classification

        if classification in (
            RepairClassification.ONE_RULE,
            RepairClassification.SEVERAL_FIELDS,
        ):
            add(ReviewReason.REPAIRED_AMOUNT)
        elif classification is RepairClassification.RISKY:
            add(ReviewReason.RISKY_REPAIR)

    # A missing date is recorded only if another reason already
    # requires review. It never blocks eligibility by itself.
    if receipt.receipt_date is ReviewReason.MISSING_DATE and reasons:
        add(ReviewReason.MISSING_DATE)

    if reasons:
        return PostingDecision(PostingOutcome.NEEDS_REVIEW, tuple(reasons))

    return PostingDecision(PostingOutcome.ELIGIBLE)


def record_decision(receipt: CheckedReceipt | ExtractorFailure, decision: PostingDecision) -> DecisionRecord:
    """POL-08. Copies what explains the decision."""
    if isinstance(receipt, ExtractorFailure):
        return DecisionRecord(decision, None, None, has_valid_date=False, policy_version=POLICY_VERSION)
    return DecisionRecord(
        decision,
        receipt.arithmetic,
        receipt.repair,
        has_valid_date=receipt.receipt_date is not ReviewReason.MISSING_DATE,
        policy_version=POLICY_VERSION,
    )
