"""Every scenario of VAL-01 and VAL-07 to VAL-13."""

import pytest

from receiptlens_core.arithmetic import (
    ArithmeticResult,
    RuleResult,
    TaxTreatment,
    normalise,
    validate_arithmetic,
)
from receiptlens_core.extraction import ExtractionResult

PASS, FAIL = RuleResult.PASS, RuleResult.FAIL
NOT_APPLICABLE, UNCHECKABLE = RuleResult.NOT_APPLICABLE, RuleResult.UNCHECKABLE
MISSING = ("not_printed", "unreadable", "not_extracted")


def value(text: str) -> dict[str, str]:
    return {"state": text} if text in MISSING else {"state": "read", "text": text}


def line(
    amount: str,
    quantity: str = "not_printed",
    unit_price: str = "not_printed",
    discount: str = "not_printed",
    voided: bool = False,
    sub_item: bool = False,
) -> dict[str, object]:
    return {
        "description": value("Coffee"),
        "quantity": value(quantity),
        "unit_price": value(unit_price),
        "line_discount": value(discount),
        "line_amount": value(amount),
        "is_sub_item": sub_item,
        "is_voided": voided,
    }


def check(lines: list[dict[str, object]] | str, currency: str = "IDR", **amounts: str) -> ArithmeticResult:
    names = ("subtotal", "discount", "tax", "service_charge", "other_charge", "printed_rounding", "total")
    receipt = {name: value(amounts.pop(name, "not_printed")) for name in names}
    assert not amounts
    result = ExtractionResult.model_validate(
        {
            "merchant_name": value("not_printed"),
            "receipt_date": value("not_printed"),
            "currency_marker": value("not_printed"),
            "line_items": {"state": lines} if isinstance(lines, str) else {"state": "read", "items": lines},
            **receipt,
        }
    )
    return validate_arithmetic(normalise(result, currency))


def test_val_01_repeated_validation():
    first, second = (check([line("24.000")], subtotal="24.000", total="24.000") for _ in range(2))
    assert first == second


def test_val_07_contradiction():
    assert check([line("24.000", "3", "12.000")], total="24.000").line_results == (FAIL,)


def test_val_07_nothing_to_compare():
    assert check([line("24.000")], total="24.000").line_results == (NOT_APPLICABLE,)


def test_val_07_unreadable_unit_price():
    result = check([line("24.000", "2", "unreadable")], total="24.000")
    assert result.line_results == (UNCHECKABLE,)
    assert result.total_rule is PASS  # POL-03: only a unit price is Unreadable


def test_val_08_no_tax_printed():
    assert check([line("24.000")], subtotal="24.000", total="24.000").total_rule is PASS


def test_val_08_unreadable_tax():
    result = check([line("24.000")], subtotal="24.000", tax="unreadable", total="24.000")
    assert (result.subtotal_rule, result.total_rule) == (PASS, UNCHECKABLE)


def test_unreadable_tax_leaves_a_failing_subtotal_uncheckable():
    result = check([line("26.400")], subtotal="24.000", tax="unreadable", total="26.400")
    assert result.subtotal_rule is UNCHECKABLE  # the lines may include the tax


@pytest.mark.parametrize("state", MISSING)
def test_val_08_missing_total(state: str):
    assert check([line("24.000")], subtotal="24.000", total=state).total_rule is UNCHECKABLE


def test_val_08_line_items_not_extracted():
    result = check("not_extracted", subtotal="24.000", total="24.000")
    assert (result.line_rule, result.subtotal_rule) == (UNCHECKABLE, UNCHECKABLE)


def test_baseline_result_is_uncheckable():
    fields = {n: "not_extracted" for n in ("subtotal", "discount", "tax", "service_charge", "other_charge", "printed_rounding")}
    result = check("not_extracted", total="Rp 49.500", **fields)
    assert (result.line_rule, result.subtotal_rule, result.total_rule) == (UNCHECKABLE,) * 3


def test_val_09_difference_of_one():
    assert check([line("24.001")], subtotal="24.000", total="24.000").subtotal_rule is FAIL
    assert check([line("24.000")], subtotal="24.000", total="24.001").total_rule is FAIL


def test_val_10_one_failing_line():
    result = check([line("24.000", "2", "12.000"), line("24.000", "3", "12.000")], total="48.000")
    assert (result.line_results, result.line_rule) == ((PASS, FAIL), FAIL)


def test_val_10_an_uncheckable_line_outweighs_a_passing_one():
    result = check([line("24.000", "2", "12.000"), line("24.000", "2", "unreadable")], total="48.000")
    assert (result.line_results, result.line_rule) == ((PASS, UNCHECKABLE), UNCHECKABLE)


def test_val_10_a_failing_line_outweighs_an_uncheckable_one():
    result = check([line("24.000", "2", "unreadable"), line("24.000", "3", "12.000")], total="48.000")
    assert (result.line_results, result.line_rule) == ((UNCHECKABLE, FAIL), FAIL)


def test_val_10_lines_that_do_not_apply_are_ignored():
    assert check([line("24.000", "2", "12.000"), line("5.000")], total="29.000").line_rule is PASS


@pytest.mark.parametrize("discount", ["4.000", "-4.000"])
def test_val_10_line_discount(discount: str):
    assert check([line("20.000", "2", "12.000", discount)], total="20.000").line_rule is PASS


@pytest.mark.parametrize(
    ("quantity", "unit_price", "discount", "amount", "expected"),
    [
        ("0,335", "10.050", "not_printed", "3.367", PASS),  # 3366.75 rounds up
        ("0,335", "10.050", "not_printed", "3.366", FAIL),
        ("0,225", "10.050", "not_printed", "2.261", PASS),  # 2261.25 rounds down
        ("0,225", "10.050", "not_printed", "2.262", FAIL),
        ("0,250", "10.050", "not_printed", "2.513", PASS),  # 2512.50 is half, so it rounds up
        ("0,250", "10.050", "not_printed", "2.512", FAIL),
        ("0,250", "10.050", "not_printed", "2512.50", PASS),  # printed and calculated amounts round the same way
        ("0,250", "-10.050", "not_printed", "-2.513", PASS),  # -2512.50: half up on the size, as in VAL-02
        ("0,250", "-10.050", "not_printed", "-2.512", FAIL),
        ("0,250", "-10.050", "not_printed", "-2512.50", PASS),
        ("0,250", "10.050", "5.025", "-2.513", PASS),  # negative because of the line discount
        ("0,335", "-10.050", "not_printed", "-3.367", PASS),  # -3366.75
        ("0,225", "-10.050", "not_printed", "-2.261", PASS),  # -2261.25
        ("0,335", "10.050", "367", "3.000", PASS),  # with a line discount
    ],
)
def test_val_10_weighed_item_is_rounded_half_up(quantity: str, unit_price: str, discount: str, amount: str, expected: RuleResult):
    assert check([line(amount, quantity, unit_price, discount)], total=amount).line_results == (expected,)


@pytest.mark.parametrize(("amount", "expected"), [("3.37", PASS), ("3.36", FAIL), ("3", FAIL)])
def test_val_10_rounds_to_the_decimal_places_of_the_currency(amount: str, expected: RuleResult):
    result = check([line(amount, "0.335", "10.05")], currency="ILS", total=amount)  # 3.36675
    assert result.line_results == (expected,)


def test_val_11_lines_equal_subtotal():
    result = check([line("10.000"), line("14.000", sub_item=True)], subtotal="24.000", total="24.000")
    assert result.subtotal_rule is PASS


def test_val_11_voided_line_is_left_out():
    result = check([line("24.000"), line("18.000", voided=True)], subtotal="24.000", total="24.000")
    assert result.subtotal_rule is PASS


def test_val_11_line_prices_include_tax():
    result = check([line("26.400")], subtotal="24.000", tax="2.400", total="26.400")
    assert (result.subtotal_rule, result.tax_treatment) == (PASS, TaxTreatment.LINES_INCLUDE_TAX)
    assert not result.tax_unverified


def test_val_11_line_prices_include_tax_and_service():
    result = check([line("27.600")], subtotal="24.000", tax="2.400", service_charge="1.200", total="27.600")
    assert result.tax_treatment is TaxTreatment.LINES_INCLUDE_TAX_AND_SERVICE
    assert result.total_rule is PASS


def test_val_11_no_subtotal_printed():
    assert check([line("24.000")], total="24.000").subtotal_rule is NOT_APPLICABLE


def test_val_11_no_line_items_printed():
    result = check("not_printed", subtotal="24.000", total="24.000")
    assert (result.line_rule, result.subtotal_rule, result.total_rule) == (NOT_APPLICABLE, UNCHECKABLE, PASS)


def test_val_11_unreadable_line_amount():
    assert check([line("unreadable")], subtotal="24.000", total="24.000").subtotal_rule is UNCHECKABLE


def test_val_12_tax_added():
    result = check([line("24.000")], subtotal="24.000", tax="2.400", total="26.400")
    assert (result.total_rule, result.tax_treatment) == (PASS, TaxTreatment.ADDED)


def test_val_12_tax_already_included():
    result = check([line("24.000")], subtotal="24.000", tax="2.400", total="24.000")
    assert (result.total_rule, result.tax_treatment) == (PASS, TaxTreatment.INCLUDED)


def test_val_12_no_subtotal_printed():
    assert check([line("24.000")], total="24.000").total_rule is PASS


def test_val_12_every_charge():
    result = check(
        [line("24.000")],
        subtotal="24.000",
        discount="-1.000",
        service_charge="1.200",
        other_charge="500",
        printed_rounding="-50",
        tax="2.400",
        total="27.050",
    )
    assert result.total_rule is PASS


def test_val_12_neither_treatment_fits():
    assert check([line("24.000")], subtotal="24.000", tax="2.400", total="28.000").total_rule is FAIL


def test_val_12_line_failure_without_a_subtotal():
    result = check([line("24.000", "3", "12.000")], total="24.000")
    assert (result.line_rule, result.total_rule) == (FAIL, UNCHECKABLE)


def test_val_12_unreadable_subtotal():
    result = check([line("24.000")], subtotal="unreadable", total="24.000")
    assert (result.subtotal_rule, result.total_rule) == (UNCHECKABLE, UNCHECKABLE)


def test_val_13_rules_need_different_treatments():
    result = check([line("26.400")], subtotal="24.000", tax="2.400", total="24.000")
    assert (result.subtotal_rule, result.total_rule, result.tax_treatment) == (PASS, FAIL, None)


@pytest.mark.parametrize("subtotal", ["24.000", "not_printed"])
def test_val_13_tax_drops_out_of_the_equation(subtotal: str):
    result = check([line("24.000")], subtotal=subtotal, tax="2.400", total="24.000")
    assert (result.total_rule, result.tax_unverified) == (PASS, True)
    assert result.tax_treatment is TaxTreatment.INCLUDED  # without a subtotal, `lines_include_tax` fits too


def test_val_13_line_prices_include_tax_and_service_without_a_subtotal():
    result = check([line("27.600")], tax="2.400", service_charge="1.200", total="27.600")
    assert (result.total_rule, result.tax_treatment) == (PASS, TaxTreatment.LINES_INCLUDE_TAX_AND_SERVICE)
    assert result.tax_unverified


def test_val_13_a_tax_that_is_not_printed_is_not_unverified():
    result = check([line("25.200")], service_charge="1.200", total="25.200")
    assert (result.total_rule, result.tax_treatment) == (PASS, TaxTreatment.LINES_INCLUDE_TAX_AND_SERVICE)
    assert not result.tax_unverified


def test_failed_subtotal_rule_records_no_treatment():
    result = check([line("20.000")], subtotal="24.000", total="24.000")
    assert (result.subtotal_rule, result.total_rule, result.tax_treatment) == (FAIL, PASS, None)


def test_val_12_neither_a_subtotal_nor_line_items_printed():
    result = check("not_printed", tax="2.400", total="24.000")
    assert (result.line_rule, result.subtotal_rule, result.total_rule) == (NOT_APPLICABLE, NOT_APPLICABLE, NOT_APPLICABLE)
    assert (result.tax_treatment, result.tax_unverified) == (None, False)


@pytest.mark.parametrize("state", ["unreadable", "not_extracted"])
@pytest.mark.parametrize(
    "name",
    ["line_items", "subtotal", "discount", "tax", "service_charge", "other_charge", "printed_rounding", "total"],
)
def test_val_12_an_unknown_value_is_uncheckable_also_without_a_subtotal_and_line_items(name: str, state: str):
    amounts = {"total": "24.000"} | ({} if name == "line_items" else {name: state})
    assert check(state if name == "line_items" else "not_printed", **amounts).total_rule is UNCHECKABLE


def test_val_08_a_total_that_is_not_printed_is_uncheckable_also_without_a_subtotal_and_line_items():
    assert check("not_printed").total_rule is UNCHECKABLE
