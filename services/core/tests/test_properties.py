"""The randomised properties of the verification plan (§4.3) for VAL-02, VAL-09 to VAL-13 and POL-01 to POL-07.

shortcut: seeded `random` instead of Hypothesis, so there is no new dependency and a failing case is not shrunk. Move to
Hypothesis with the Ledger state machine, which needs it.
"""

from collections.abc import Iterator
from dataclasses import replace
from datetime import date
from fractions import Fraction
from random import Random
from typing import Literal

import pytest

from receiptlens_core.amounts import (
    Amount,
    field_markers,
    is_readable,
    parse_amount,
    parse_quantity,
    printed_markers,
)
from receiptlens_core.arithmetic import (
    NormalisedLineItem,
    NormalisedReceipt,
    RuleResult,
    TaxTreatment,
    validate_arithmetic,
)
from receiptlens_core.expense_category import ExpenseCategory
from receiptlens_core.extraction import FieldState
from receiptlens_core.posting_policy import (
    CheckedReceipt,
    PostingOutcome,
    Repair,
    RepairClassification,
    RepairSource,
    decide_posting,
)
from receiptlens_core.receipt_checks import CurrencyCheck, ReviewReason

CASES = 2_000
NOT_PRINTED: Literal[FieldState.NOT_PRINTED] = FieldState.NOT_PRINTED


def printed(random: Random, value: int, currency: str) -> str:
    """One of the supported ways to print an Amount (VAL-02)."""
    decimals = {"IDR": random.choice(("", "00")), "ILS": f"{abs(value) % 100:02}"}[currency]
    whole = abs(value) if currency == "IDR" else abs(value) // 100
    thousands = random.choice(("", ".", ",", " "))
    text = f"{whole:,}".replace(",", thousands)
    if decimals:
        text += random.choice([s for s in ".," if s != thousands]) + decimals
    text = random.choice(("", {"IDR": "Rp ", "ILS": "₪"}[currency])) + text
    return random.choice(("-{}", "{}-", "({})")).format(text) if value < 0 else text


@pytest.mark.parametrize("currency", ["IDR", "ILS"])
def test_val_02_a_printed_amount_is_read_back_exactly(currency: str):
    random = Random(202702)
    for _ in range(CASES):
        value = random.randint(-(10 ** random.randint(1, 10)), 10 ** random.randint(1, 10))
        text = printed(random, value, currency)
        assert parse_amount(text, currency) == Amount(value, currency), text


def test_val_02_no_text_raises_an_error():
    random = Random(202703)
    alphabet = "0123456789" * 3 + ".,-()  \t\n@xX%$€₪Rp" + "٣²½−\u00a0\u200f\x00שEuro"
    texts = ["".join(random.choices(alphabet, k=random.randint(0, 14))) for _ in range(CASES)]
    for text in [*texts, "9" * 5_000]:
        for currency in ("IDR", "ILS"):
            amount = parse_amount(text, currency)
            assert amount is None or type(amount.value) is int, text[:20]
        quantity = parse_quantity(text)
        assert quantity is None or isinstance(quantity, Fraction), text[:20]
        assert is_readable(text) in (True, False)
        assert len(field_markers(text) + printed_markers(text)) <= 2 * len(text)


def idr(value: int) -> Amount:
    return Amount(value, "IDR")


def size(amount: object) -> int:
    return amount.value if isinstance(amount, Amount) else 0


def passing_receipts(seed: int) -> Iterator[NormalisedReceipt]:
    """Receipts whose Rules pass, under every Tax Treatment, with and without a subtotal."""
    random = Random(seed)
    # A tax or service charge of 1 is left out: see test_val_09_a_tax_of_one_can_hide_a_difference_of_one.
    def optional(low: int, high: int) -> Amount | Literal[FieldState.NOT_PRINTED]:
        return random.choice((NOT_PRINTED, idr(random.randint(low, high))))

    for case in range(CASES):
        lines: list[NormalisedLineItem] = []
        for _ in range(random.randint(1, 5)):
            quantity, price = Fraction(random.randint(1, 4)), idr(random.randint(1, 50_000))
            amount = idr(int(quantity) * price.value)
            has_price = random.random() < 0.5
            lines.append(
                NormalisedLineItem(
                    quantity=quantity if has_price else NOT_PRINTED,
                    unit_price=price if has_price else NOT_PRINTED,
                    line_discount=NOT_PRINTED,
                    line_amount=amount,
                    is_voided=random.random() < 0.1,
                )
            )
        line_sum = sum(size(line.line_amount) for line in lines if not line.is_voided)
        tax, service = optional(2, 9_000), optional(2, 9_000)
        discount, other, rounding = optional(1, 500), optional(1, 500), optional(-99, 99)
        treatment = list(TaxTreatment)[case % 4]
        subtotal = line_sum - {
            TaxTreatment.LINES_INCLUDE_TAX: size(tax),
            TaxTreatment.LINES_INCLUDE_TAX_AND_SERVICE: size(tax) + size(service),
        }.get(treatment, 0)
        total = subtotal - size(discount) + size(other) + size(rounding) + size(service)
        total += 0 if treatment is TaxTreatment.INCLUDED else size(tax)
        yield NormalisedReceipt(
            line_items=tuple(lines),
            subtotal=random.choice((idr(subtotal), NOT_PRINTED)),
            discount=discount,
            tax=tax,
            service_charge=service,
            other_charge=other,
            printed_rounding=rounding,
            total=idr(total),
        )


def test_val_12_a_receipt_that_adds_up_passes():
    for receipt in passing_receipts(202704):
        result = validate_arithmetic(receipt)
        assert result.total_rule is RuleResult.PASS, receipt
        assert result.subtotal_rule in (RuleResult.PASS, RuleResult.NOT_APPLICABLE), receipt
        assert result == validate_arithmetic(receipt)


def test_val_09_a_total_that_is_off_by_one_fails():
    for receipt in passing_receipts(202705):
        assert isinstance(receipt.total, Amount)
        for difference in (1, -1):
            wrong = replace(receipt, total=idr(receipt.total.value + difference))
            assert validate_arithmetic(wrong).total_rule is RuleResult.FAIL, wrong


def test_val_09_a_tax_of_one_can_hide_a_difference_of_one():
    """The one exception: both totals are right, each under another Tax Treatment."""
    line = NormalisedLineItem(NOT_PRINTED, NOT_PRINTED, NOT_PRINTED, idr(100), is_voided=False)
    receipt = NormalisedReceipt((line,), idr(100), NOT_PRINTED, idr(1), NOT_PRINTED, NOT_PRINTED, NOT_PRINTED, idr(100))
    assert validate_arithmetic(receipt).tax_treatment is TaxTreatment.INCLUDED
    assert validate_arithmetic(replace(receipt, total=idr(101))).tax_treatment is TaxTreatment.ADDED


def test_val_07_the_total_rule_gives_the_result_that_the_printed_values_ask_for():
    """The expected result comes from VAL-07, VAL-08 and VAL-12, and not from the code."""
    random = Random(202709)
    unknown = (FieldState.UNREADABLE, FieldState.NOT_EXTRACTED)
    charges = ("discount", "tax", "service_charge", "other_charge", "printed_rounding")
    seen: set[RuleResult] = set()
    for receipt in passing_receipts(202710):
        for name in random.sample(("line_items", "subtotal", "total", *charges), random.randint(0, 3)):
            receipt = replace(receipt, **{name: random.choice((NOT_PRINTED, NOT_PRINTED, *unknown))})
        if (
            not isinstance(receipt.total, Amount)
            or receipt.subtotal in unknown
            or (receipt.subtotal is NOT_PRINTED and receipt.line_items in unknown)
            or any(getattr(receipt, name) in unknown for name in charges)
        ):
            expected = {RuleResult.UNCHECKABLE}
        elif receipt.subtotal is NOT_PRINTED and receipt.line_items is NOT_PRINTED:
            expected = {RuleResult.NOT_APPLICABLE}
        else:
            expected = {RuleResult.PASS, RuleResult.FAIL}
        result = validate_arithmetic(receipt).total_rule
        seen.add(result)
        assert result in expected, receipt
    assert seen == set(RuleResult)


def test_val_11_the_order_of_the_line_items_does_not_matter():
    random = Random(202706)
    for receipt in passing_receipts(202707):
        assert isinstance(receipt.line_items, tuple) and isinstance(receipt.total, Amount)
        if random.random() < 0.5:  # also for receipts that fail
            receipt = replace(receipt, total=idr(receipt.total.value + random.randint(2, 99)))
        shuffled = replace(receipt, line_items=tuple(random.sample(receipt.line_items, len(receipt.line_items))))
        before, after = validate_arithmetic(receipt), validate_arithmetic(shuffled)
        assert replace(after, line_results=()) == replace(before, line_results=()), receipt


def checked_receipts(seed: int) -> Iterator[CheckedReceipt]:
    """Results of the checks in random combinations, about one in four of them eligible."""
    random = Random(seed)

    def usually[T](good: T, *others: T) -> T:
        return good if random.random() < 0.85 else random.choice(others)

    for amounts in passing_receipts(seed):
        arithmetic = validate_arithmetic(amounts)
        no_reason = CurrencyCheck(None, ())
        yield CheckedReceipt(
            amounts=amounts,
            arithmetic=usually(
                arithmetic,
                replace(arithmetic, line_rule=RuleResult.FAIL),
                replace(arithmetic, subtotal_rule=RuleResult.UNCHECKABLE),
                replace(arithmetic, total_rule=RuleResult.FAIL),
            ),
            currency=usually(no_reason, CurrencyCheck(None, (ReviewReason.CURRENCY_CONFLICT,))),
            separators=usually(None, ReviewReason.INCONSISTENT_SEPARATORS),
            total=usually(None, ReviewReason.MISSING_TOTAL, ReviewReason.TOTAL_OUT_OF_RANGE),
            receipt_date=random.choice((date(2027, 4, 25), ReviewReason.MISSING_DATE)),
            expense_category=usually(ExpenseCategory.MEALS, None),
            repair=random.choice(
                (None, *(Repair(c, RepairSource.REPAIR_ATTEMPT) for c in RepairClassification))
            ),
        )


def test_pol_01_and_pol_03_neither_the_date_nor_the_repair_source_changes_the_outcome():
    outcomes: set[PostingOutcome] = set()
    for receipt in checked_receipts(202708):
        decision = decide_posting(receipt)
        outcomes.add(decision.outcome)
        assert decide_posting(receipt) == decision
        for receipt_date in (date(2026, 12, 25), ReviewReason.MISSING_DATE):
            assert decide_posting(replace(receipt, receipt_date=receipt_date)).outcome is decision.outcome
        if receipt.repair:
            other_source = replace(receipt.repair, source=RepairSource.BLIND_EXTRACTION)
            assert decide_posting(replace(receipt, repair=other_source)) == decision
    assert outcomes == set(PostingOutcome)
