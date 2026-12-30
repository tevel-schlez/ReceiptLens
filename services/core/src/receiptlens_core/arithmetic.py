"""Arithmetic Validation: the Line, Subtotal and Total Rules (VAL-07 to VAL-13, ADR 2). No AI, no Tolerance."""

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from fractions import Fraction
from math import floor
from typing import Literal

from receiptlens_core.amounts import DECIMAL_PLACES, Amount, is_readable, parse_amount, parse_quantity
from receiptlens_core.extraction import ExtractionResult, FieldState, FieldValue

Missing = Literal[FieldState.NOT_PRINTED, FieldState.UNREADABLE, FieldState.NOT_EXTRACTED]
NoAmount = Missing | Literal[FieldState.READ]  # `read`: a clear number, but the Receipt has no currency (VAL-03)


class RuleResult(StrEnum):
    PASS = "pass"
    FAIL = "fail"
    NOT_APPLICABLE = "not_applicable"
    UNCHECKABLE = "uncheckable"


class TaxTreatment(StrEnum):
    """In the order in which VAL-13 records them."""

    ADDED = "added"
    INCLUDED = "included"
    LINES_INCLUDE_TAX = "lines_include_tax"
    LINES_INCLUDE_TAX_AND_SERVICE = "lines_include_tax_and_service"


@dataclass(frozen=True)
class NormalisedLineItem:
    quantity: Fraction | Missing
    unit_price: Amount | NoAmount
    line_discount: Amount | NoAmount
    line_amount: Amount | NoAmount
    is_voided: bool


@dataclass(frozen=True)
class NormalisedReceipt:
    line_items: tuple[NormalisedLineItem, ...] | Missing
    subtotal: Amount | NoAmount
    discount: Amount | NoAmount
    tax: Amount | NoAmount
    service_charge: Amount | NoAmount
    other_charge: Amount | NoAmount
    printed_rounding: Amount | NoAmount
    total: Amount | NoAmount


@dataclass(frozen=True)
class ArithmeticResult:
    line_rule: RuleResult
    line_results: tuple[RuleResult, ...]  # one per Line Item, in order
    subtotal_rule: RuleResult
    total_rule: RuleResult
    tax_treatment: TaxTreatment | None
    tax_unverified: bool  # the rules passed without using the printed tax


def normalise(
    result: ExtractionResult, currency: str | None, decimal_places: Mapping[str, int] = DECIMAL_PLACES
) -> NormalisedReceipt:
    """Turn printed text into Amounts. Text that cannot be normalised becomes Unreadable (VAL-02).

    Without a currency (VAL-03) a clear amount stays `read` but gives no Amount, so a rule that needs it is `uncheckable`.
    """

    def amount(field: FieldValue) -> Amount | NoAmount:
        if field.state is not FieldState.READ:
            return field.state
        if currency is None:
            return FieldState.READ if is_readable(field.text or "") else FieldState.UNREADABLE
        return parse_amount(field.text or "", currency, decimal_places) or FieldState.UNREADABLE

    def quantity(field: FieldValue) -> Fraction | Missing:
        if field.state is not FieldState.READ:
            return field.state
        parsed = parse_quantity(field.text or "")
        return FieldState.UNREADABLE if parsed is None else parsed

    lines = result.line_items
    return NormalisedReceipt(
        line_items=lines.state
        if lines.state is not FieldState.READ
        else tuple(
            NormalisedLineItem(
                quantity=quantity(line.quantity),
                unit_price=amount(line.unit_price),
                line_discount=amount(line.line_discount),
                line_amount=amount(line.line_amount),
                is_voided=line.is_voided,
            )
            for line in lines.items
        ),
        subtotal=amount(result.subtotal),
        discount=amount(result.discount),
        tax=amount(result.tax),
        service_charge=amount(result.service_charge),
        other_charge=amount(result.other_charge),
        printed_rounding=amount(result.printed_rounding),
        total=amount(result.total),
    )


def _or_zero(value: Amount | NoAmount) -> int | None:
    """VAL-08: Not Printed counts as 0. None means the value is unknown."""
    if isinstance(value, Amount):
        return value.value
    return 0 if value is FieldState.NOT_PRINTED else None


def _discount(value: Amount | NoAmount) -> int | None:
    """A discount is printed with or without a minus sign; the rules subtract its size."""
    size = _or_zero(value)
    return None if size is None else abs(size)


def _line_rule(line: NormalisedLineItem) -> RuleResult:
    if FieldState.NOT_PRINTED in (line.quantity, line.unit_price, line.line_amount):
        return RuleResult.NOT_APPLICABLE
    discount = _discount(line.line_discount)
    if (
        not isinstance(line.quantity, Fraction)
        or not isinstance(line.unit_price, Amount)
        or not isinstance(line.line_amount, Amount)
        or discount is None
    ):
        return RuleResult.UNCHECKABLE
    # VAL-10: a weighed item rarely gives a whole number of smallest units. Round half up, then compare exactly.
    exact = line.quantity * line.unit_price.value - discount
    size = floor(abs(exact) + Fraction(1, 2))  # on the size of the amount, as parse_amount does
    calculated = -size if exact < 0 else size
    return RuleResult.PASS if calculated == line.line_amount.value else RuleResult.FAIL


def validate_arithmetic(receipt: NormalisedReceipt) -> ArithmeticResult:
    lines = receipt.line_items
    line_results: tuple[RuleResult, ...] = ()
    if isinstance(lines, tuple):
        line_results = tuple(_line_rule(line) for line in lines)
        by_severity = (RuleResult.FAIL, RuleResult.UNCHECKABLE, RuleResult.PASS)
        line_rule = next((r for r in by_severity if r in line_results), RuleResult.NOT_APPLICABLE)
        amounts = [_or_zero(line.line_amount) for line in lines if not line.is_voided]
        known = [a for a in amounts if a is not None]
        line_sum = sum(known) if len(known) == len(amounts) else None
    else:
        not_printed = lines is FieldState.NOT_PRINTED
        line_rule = RuleResult.NOT_APPLICABLE if not_printed else RuleResult.UNCHECKABLE
        line_sum = None

    tax, service = _or_zero(receipt.tax), _or_zero(receipt.service_charge)

    def in_lines(treatment: TaxTreatment) -> int | None:
        """The tax and service charge that this treatment says the line amounts already include."""
        if treatment is TaxTreatment.LINES_INCLUDE_TAX:
            return tax
        if treatment is TaxTreatment.LINES_INCLUDE_TAX_AND_SERVICE:
            return None if tax is None or service is None else tax + service
        return 0

    # Subtotal Rule (VAL-11)
    subtotal = receipt.subtotal
    fits_subtotal: set[TaxTreatment] = set()
    if subtotal is FieldState.NOT_PRINTED:
        subtotal_rule = RuleResult.NOT_APPLICABLE
    elif not isinstance(subtotal, Amount) or line_sum is None:  # also when no Line Items are printed
        subtotal_rule = RuleResult.UNCHECKABLE
    else:
        included = {t: in_lines(t) for t in TaxTreatment}
        fits_subtotal = {
            t for t, extra in included.items() if extra is not None and line_sum == subtotal.value + extra
        }
        if fits_subtotal:
            subtotal_rule = RuleResult.PASS
        else:
            subtotal_rule = RuleResult.UNCHECKABLE if None in included.values() else RuleResult.FAIL

    # Total Rule (VAL-12), under a treatment that also satisfies the Subtotal Rule (VAL-13)
    treatment: TaxTreatment | None = None
    discount, other = _discount(receipt.discount), _or_zero(receipt.other_charge)
    rounding = _or_zero(receipt.printed_rounding)
    base = subtotal.value if isinstance(subtotal, Amount) else None
    if subtotal is FieldState.NOT_PRINTED and line_rule is not RuleResult.FAIL:
        base = line_sum
    nothing_to_compare = subtotal is FieldState.NOT_PRINTED and lines is FieldState.NOT_PRINTED
    if (
        not isinstance(receipt.total, Amount)
        or (base is None and not nothing_to_compare)
        or discount is None
        or service is None
        or other is None
        or rounding is None
        or tax is None
    ):
        total_rule = RuleResult.UNCHECKABLE
    elif base is None:  # VAL-07: the receipt prints neither a subtotal nor Line Items
        total_rule = RuleResult.NOT_APPLICABLE
    else:
        for candidate in TaxTreatment:
            if fits_subtotal and candidate not in fits_subtotal:
                continue
            tax_and_service = service + (0 if candidate is TaxTreatment.INCLUDED else tax)
            if subtotal is FieldState.NOT_PRINTED:
                tax_and_service -= in_lines(candidate) or 0
            if base - discount + other + rounding + tax_and_service == receipt.total.value:
                treatment = candidate
                break
        total_rule = RuleResult.FAIL if treatment is None else RuleResult.PASS
    if subtotal_rule is RuleResult.FAIL:
        treatment = None  # no treatment satisfies both rules

    tax_unused = treatment is TaxTreatment.INCLUDED or (
        subtotal is FieldState.NOT_PRINTED
        and treatment in (TaxTreatment.LINES_INCLUDE_TAX, TaxTreatment.LINES_INCLUDE_TAX_AND_SERVICE)
    )
    return ArithmeticResult(
        line_rule=line_rule,
        line_results=line_results,
        subtotal_rule=subtotal_rule,
        total_rule=total_rule,
        tax_treatment=treatment,
        tax_unverified=tax_unused and isinstance(receipt.tax, Amount),
    )
