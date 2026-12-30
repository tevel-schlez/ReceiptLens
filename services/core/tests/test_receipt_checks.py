"""Every scenario of VAL-03 to VAL-06, and the initial settings (ADR 4, ADR 6).

The settings in `SETTINGS` are made up, so that these tests do not depend on the initial ones. Those are tested at the end.
"""

from dataclasses import replace
from datetime import date, timedelta

import pytest

from receiptlens_core.amounts import DECIMAL_PLACES, Amount
from receiptlens_core.arithmetic import RuleResult, normalise, validate_arithmetic
from receiptlens_core.expense_category import ExpenseCategory
from receiptlens_core.extraction import ExtractionResult, FieldName, FieldState, FieldValue
from receiptlens_core.iso_4217 import OFFICIAL_NAMES
from receiptlens_core.posting_policy import PostingOutcome, check_receipt, decide_posting, record_decision
from receiptlens_core.receipt_checks import (
    INITIAL_SETTINGS,
    CheckSettings,
    CurrencyCheck,
    CurrencySource,
    ReceiptCurrency,
    ReviewReason,
    check_separators,
    check_total,
    determine_currency,
    normalise_date,
)

SETTINGS = CheckSettings(
    default_currency="IDR",
    ambiguous_markers={"$": "USD"},
    plausible_ranges={"IDR": (1_000, 9_000)},
    day_first=True,
    max_receipt_age=timedelta(days=100),
)
TODAY = date(2027, 5, 1)
MISSING = ("not_printed", "unreadable", "not_extracted")


def value(text: str) -> dict[str, str]:
    return {"state": text} if text in MISSING else {"state": "read", "text": text}


def receipt(*lines: dict[str, str], **fields: str) -> ExtractionResult:
    names = [name for name in FieldName if name is not FieldName.LINE_ITEMS]
    line_names = ("description", "quantity", "unit_price", "line_discount", "line_amount")
    items = [
        {name: value(line.get(name, "not_printed")) for name in line_names} | {"is_sub_item": False, "is_voided": False}
        for line in lines
    ]
    return ExtractionResult.model_validate(
        {name: value(fields.pop(name, "not_printed")) for name in names}
        | {"line_items": {"state": "read", "items": items} if items else {"state": "not_printed"}}
        | fields  # a misspelt Field fails validation
    )


# VAL-03

NO_CURRENCY = CurrencyCheck(None)
DEFAULT_CURRENCY = CurrencyCheck(ReceiptCurrency("IDR", CurrencySource.DEFAULT))


def with_unit_price(unit_price: str) -> ExtractionResult:
    """Every other amount is clear, so only the unit price can stop the default currency."""
    return receipt({"unit_price": unit_price, "line_amount": "5.000"}, total="5.000")


@pytest.mark.parametrize(
    "printed",
    [
        receipt(currency_marker="Rp", total="45.500"),  # EXT-02 allows both forms
        receipt(total="Rp 45.500"),
        receipt({"line_amount": "Rp45.500"}, total="45.500"),
        receipt(currency_marker="not_extracted", total="Rp 45.500"),
        receipt(discount="Rp -", total="45.500"),  # not beside a number, but still clear
    ],
)
def test_val_03_clear_marker(printed: ExtractionResult):
    settings = replace(SETTINGS, default_currency="ILS")
    assert determine_currency(printed, settings) == CurrencyCheck(ReceiptCurrency("IDR", CurrencySource.PRINTED))


@pytest.mark.parametrize(
    ("total", "amount"),
    [
        ("45.500 Rupiah", Amount(45_500, "IDR")),
        ("RUPIAH 45.500", Amount(45_500, "IDR")),
        ("45.50 Shekels", Amount(4_550, "ILS")),
        ("45.50 sheqel", Amount(4_550, "ILS")),
        ('45.50 ש"ח', Amount(4_550, "ILS")),
        ("45.50 ש״ח", Amount(4_550, "ILS")),
        ("45.50 שקלים", Amount(4_550, "ILS")),
    ],
)
def test_val_03_the_name_of_a_supported_currency_is_a_clear_marker(total: str, amount: Amount):
    printed, other = receipt(total=total), {"IDR": "ILS", "ILS": "IDR"}[amount.currency]
    result = determine_currency(printed, replace(SETTINGS, default_currency=other))
    assert result == CurrencyCheck(ReceiptCurrency(amount.currency, CurrencySource.PRINTED))
    assert normalise(printed, amount.currency).total == amount


@pytest.mark.parametrize("default", ["IDR", "ILS"])
def test_val_03_no_marker(default: str):
    settings = replace(SETTINGS, default_currency=default)
    result = determine_currency(receipt(currency_marker="not_printed", total="45.500"), settings)
    assert result == CurrencyCheck(ReceiptCurrency(default, CurrencySource.DEFAULT))


def test_val_03_not_extracted_is_no_proof_that_no_marker_is_printed():
    assert determine_currency(receipt(currency_marker="not_extracted", total="45.500"), SETTINGS) == NO_CURRENCY


@pytest.mark.parametrize(
    "printed",
    [
        receipt(currency_marker="Rp", total="₪ 45.50"),
        receipt(subtotal="Rp 45.500", total="45.50 ILS"),
        receipt({"unit_price": "Rp 5.000"}, currency_marker="₪"),
    ],
)
def test_val_03_conflicting_markers(printed: ExtractionResult):
    assert determine_currency(printed, SETTINGS) == CurrencyCheck(None, (ReviewReason.CURRENCY_CONFLICT,))


@pytest.mark.parametrize("meaning", ["IDR", "ILS"])
def test_val_03_ambiguous_marker_uses_the_configured_meaning(meaning: str):
    settings = replace(SETTINGS, ambiguous_markers={"$": meaning})
    result = determine_currency(receipt(currency_marker="$", total="45.50"), settings)
    assert result == CurrencyCheck(ReceiptCurrency(meaning, CurrencySource.CONFIGURED_MEANING))


@pytest.mark.parametrize(
    "printed",
    [
        receipt(currency_marker="€", total="45.50"),
        receipt(currency_marker="EUR", total="45.50"),
        receipt(currency_marker="£", total="45.50"),
        receipt(currency_marker="GBP", total="45.50"),
        receipt(currency_marker="USD", total="45.50"),
        receipt(currency_marker="JPY", total="45.500"),  # any ISO 4217 code
        receipt(total="USD 45.50"),
        receipt(currency_marker="Euro", total="45.50"),
        receipt(currency_marker="Pound Sterling", total="45.50"),
        receipt(currency_marker="US Dollar", total="45.50"),
        receipt(total="45.50 US  dollars"),
        receipt(total="45.50 euros"),
        receipt({"unit_price": "5.000 GBP", "line_amount": "5.000"}, total="5.000"),
        receipt({"unit_price": "Euro 5.000", "line_amount": "5.000"}, total="5.000"),
        receipt({"unit_price": "5.000 baht", "line_amount": "5.000"}, total="5.000"),
        receipt(total="€ 45.500"),
        receipt({"unit_price": "€ 5.000", "line_amount": "5.000"}, total="5.000"),
        receipt(currency_marker="not_extracted", total="45,50€"),
        receipt(currency_marker="$", total="45.50"),  # the settings say that `$` means USD
    ],
)
def test_val_03_unsupported_currency(printed: ExtractionResult):
    assert determine_currency(printed, SETTINGS) == CurrencyCheck(None, (ReviewReason.UNSUPPORTED_CURRENCY,))


@pytest.mark.parametrize("position", ["marker Field", "{} 5.000", "5.000 {}"])
def test_val_03_every_official_currency_name_is_recognised(position: str):
    wrong: dict[str, CurrencyCheck] = {}
    for code, name in OFFICIAL_NAMES.items():
        for printed_name in (name, name.upper()):
            printed = (
                receipt(currency_marker=printed_name, total="5.000")
                if position == "marker Field"
                else with_unit_price(position.format(printed_name))
            )
            expected = CurrencyCheck(None, (ReviewReason.UNSUPPORTED_CURRENCY,))
            if code in DECIMAL_PLACES:
                expected = CurrencyCheck(ReceiptCurrency(code, CurrencySource.PRINTED))
            elif code in ("VED", "VES"):  # they share one name
                expected = NO_CURRENCY
            if (result := determine_currency(printed, SETTINGS)) != expected:
                wrong[f"{code} {printed_name}"] = result
    assert wrong == {}


@pytest.mark.parametrize(
    "unit_price",
    [
        "5.000 Swiss Francs",
        "Pa'anga 5.000",  # with a straight apostrophe
        "5.000 Pounds Sterling",
        "5.000 Thai Baht",  # only one currency is called baht, so the country changes nothing
        "5.000 South Korean Won",
        "TOTAL Rial Omani 5.000",
        "Convertible Marks 5.000",
        "TOTAL CFA Franc BEAC 5.000",
    ],
)
def test_val_03_other_forms_of_an_official_name(unit_price: str):
    result = determine_currency(with_unit_price(unit_price), SETTINGS)
    assert result == CurrencyCheck(None, (ReviewReason.UNSUPPORTED_CURRENCY,))


@pytest.mark.parametrize("marker", ["Euro Rupiah", "EUR Rupiah", "US Dollar Rupiah", "Rp Euro", "Rupiah Swiss Franc"])
def test_val_03_two_names_in_a_row_are_two_markers(marker: str):
    result = determine_currency(receipt(currency_marker=marker, total="5.000"), SETTINGS)
    assert result == CurrencyCheck(None, (ReviewReason.CURRENCY_CONFLICT, ReviewReason.UNSUPPORTED_CURRENCY))


def test_val_03_an_ambiguous_name_before_another_name_is_a_marker_too():
    settings = replace(SETTINGS, ambiguous_markers={"Dollar": "USD"})
    result = determine_currency(receipt(currency_marker="Dollar Rupiah", total="5.000"), settings)
    assert result == CurrencyCheck(None, (ReviewReason.CURRENCY_CONFLICT, ReviewReason.UNSUPPORTED_CURRENCY))


def test_val_03_a_supported_name_with_its_country():
    printed = receipt(total="Indonesian Rupiah 5.000")
    assert determine_currency(printed, SETTINGS) == CurrencyCheck(ReceiptCurrency("IDR", CurrencySource.PRINTED))
    assert normalise(printed, "IDR").total == Amount(5000, "IDR")


@pytest.mark.parametrize("marker", ["€", "$"])
def test_val_03_an_unsupported_marker_beside_a_supported_one_gives_both_reasons(marker: str):
    result = determine_currency(receipt(currency_marker=marker, total="Rp 45.500"), SETTINGS)
    assert result == CurrencyCheck(None, (ReviewReason.CURRENCY_CONFLICT, ReviewReason.UNSUPPORTED_CURRENCY))


@pytest.mark.parametrize("total", ["45.500", "Rp 45.500"])
@pytest.mark.parametrize("marker", ["unreadable", "xyz", "corp", "¤", "X$", "#", "Dollar"])
def test_val_03_a_marker_that_gives_no_currency_is_unreadable(marker: str, total: str):
    assert determine_currency(receipt(currency_marker=marker, total=total), SETTINGS) == NO_CURRENCY


@pytest.mark.parametrize(
    "unit_price",
    ["¤ 5.000", "X$ 5.000", "5.000¤", "¤ total 5.000", "xyz 5.000", "xyz5.000", "5.000 xyz", "Ro. 5.000", "xyz: 5.000", "-xyz 5.000"]
    + ["Dollar 5.000", "5.000 POUNDS", "5.000/peso", "5.000 pesos"]  # names of several currencies
    + ["5.000 British Pounds", "Bahraini Dollar 5.000"]  # not an official name, and several currencies share the last word
    + ["5.000 Bolívar Soberano"]  # the official name of two currencies, VED and VES
    + ["R 5.000", "-R5.000", "TOTAL R 5.000"],  # a tax code stands after the number
)
def test_val_03_unknown_text_in_the_marker_position_gives_no_currency(unit_price: str):
    assert determine_currency(with_unit_price(unit_price), SETTINGS) == NO_CURRENCY


@pytest.mark.parametrize(
    "unit_price",
    [
        "TOTAL 5.000",
        "5.000 each",
        "ALL ITEMS 5.000",  # ALL is also the code of the Albanian lek, but it does not stand beside the number
        "5.000 T",  # a tax code
        "x 5.000",
        "1 L 5.000",
        "Dollar store: 5.000",  # a name, but not beside the number
        "GOLD 5.000",  # alone, these three are ordinary words and not official names
        "5.000 mark",
        "SUM 5.000",
        'סה"כ 5.000',  # total
        "TAX 5.000",
        "5.000 vat",
        "Pb1 10% 5.000",  # printed like this in dev_train
        "2 x 5.000",
        "@ 5.000",
        "5.000/pcs",
        "GRAND TOTAL 5.000",
        "DISKON 10% 5.000",
        # ordinary words one letter away from a currency name
        "ROUND 5.000",  # Pound
        "5.000 rounds",
        "Royal 5.000",  # Riyal
        "DEAL 5.000",  # Real
        "ROTI 5.000",  # Loti
        "5.000 King",  # Kina
        "LESS 5.000",  # Leu
        "500 gram 5.000",  # Dram
        "Teh Manis 5.000",  # Omani
        "Royal Cheese Tart 5.000",
        "5.000 Frankfurter",  # starts like a damaged Franc
        "Collar shirt 5.000",  # Dollar, but not where a currency name ends
    ],
)
def test_val_03_ordinary_text_beside_an_amount_is_not_a_marker(unit_price: str):
    assert determine_currency(with_unit_price(unit_price), SETTINGS) == DEFAULT_CURRENCY


@pytest.mark.parametrize("field", ["unit_price", "line_discount", "line_amount"])
@pytest.mark.parametrize(
    "printed",
    [
        "Eurc 5.000",
        "5.000 Eurc",
        "EUFO 5.000",
        "Euroc: 5.000",
        "Dolllar 5.000",
        "Doilar 5.000",
        "5.000 Dollers",
        "US Dollor 5.000",
        "Swiss Frane 5.000",
        "5.000 Swiss Frane",
        "POUNO 5.000",
        "Ringgtt 5.000",
        "5.000 shekal",
        "Rupiab 5.000",  # not even when the damaged name looks like the default currency
        "Patanga 5.000",  # Pa'anga
    ],
)
def test_val_03_a_damaged_currency_name_is_an_unreadable_marker(field: str, printed: str):
    assert determine_currency(receipt({field: printed}, total="5.000"), SETTINGS) == NO_CURRENCY


def test_val_03_a_damaged_name_needs_review_even_beside_a_clear_marker():
    printed = receipt({"unit_price": "Eurc 5.000"}, total="Rp 5.000")
    assert determine_currency(printed, SETTINGS) == NO_CURRENCY


def test_val_03_a_damaged_name_does_not_make_a_clear_total_missing():
    printed = receipt(total="Eurc 5.000")
    assert determine_currency(printed, SETTINGS) == NO_CURRENCY
    assert check_total(normalise(printed, None).total, SETTINGS) is None


def test_val_03_an_item_description_is_not_searched_for_markers():
    printed = receipt({"description": "Eurc 5.000", "line_amount": "5.000"}, total="5.000")
    assert determine_currency(printed, SETTINGS) == DEFAULT_CURRENCY


@pytest.mark.parametrize("unit_price", ["Bamt 5.000", "Pesa 5.000", "Dcllor 5.000"])
def test_val_03_known_limit_short_names_and_two_wrong_letters_are_not_detected(unit_price: str):
    assert determine_currency(with_unit_price(unit_price), SETTINGS) == DEFAULT_CURRENCY


def test_val_03_another_spelling_can_get_a_configured_meaning():
    settings = replace(SETTINGS, ambiguous_markers={"Dolar": "USD"})
    result = determine_currency(with_unit_price("Dolar 5.000"), settings)
    assert result == CurrencyCheck(None, (ReviewReason.UNSUPPORTED_CURRENCY,))


def test_val_03_an_ambiguous_symbol_without_a_configured_meaning_gives_no_currency():
    settings = replace(SETTINGS, ambiguous_markers={})
    assert determine_currency(receipt(currency_marker="$", total="45.500"), settings) == NO_CURRENCY
    assert determine_currency(receipt(total="$ 45.500"), settings) == NO_CURRENCY


@pytest.mark.parametrize(
    "printed",
    [
        receipt(currency_marker="Rp $", total="45.500"),
        receipt(currency_marker="Rp Dollar", total="45.500"),
        receipt(currency_marker="Peso Rupiah", total="45.500"),
        receipt({"unit_price": "Rp $5.000"}, total="45.500"),
        receipt(total="Rp ¥45.500"),
    ],
)
def test_val_03_a_clear_marker_does_not_hide_an_ambiguous_one_beside_it(printed: ExtractionResult):
    assert determine_currency(printed, replace(SETTINGS, ambiguous_markers={})) == NO_CURRENCY


def test_val_03_a_configured_meaning_that_agrees_with_the_clear_marker_is_no_conflict():
    settings = replace(SETTINGS, ambiguous_markers={"$": "IDR"})
    result = determine_currency(receipt(currency_marker="Rp $", total="45.500"), settings)
    assert result == CurrencyCheck(ReceiptCurrency("IDR", CurrencySource.PRINTED))


@pytest.mark.parametrize(("name", "printed"), [("dollar", "Dollar"), ("Peso", "PESO")])
def test_val_03_a_shared_name_uses_only_its_configured_meaning(name: str, printed: str):
    result = determine_currency(receipt(total=f"{printed} 45.50"), replace(SETTINGS, ambiguous_markers={name: "ILS"}))
    assert result == CurrencyCheck(ReceiptCurrency("ILS", CurrencySource.CONFIGURED_MEANING))


def test_val_03_the_configured_meaning_of_dollar_is_not_used_for_another_dollar():
    settings = replace(SETTINGS, ambiguous_markers={"Dollar": "ILS"})
    singapore = determine_currency(receipt(total="Singapore Dollar 45.50"), settings)
    assert singapore == CurrencyCheck(None, (ReviewReason.UNSUPPORTED_CURRENCY,))
    assert determine_currency(receipt(total="Bahraini Dollar 45.50"), settings) == NO_CURRENCY


@pytest.mark.parametrize(
    ("marker", "reasons"),
    [
        ("Euro", (ReviewReason.UNSUPPORTED_CURRENCY,)),  # we know the currency, but do not support it
        ("USD", (ReviewReason.UNSUPPORTED_CURRENCY,)),
        ("unreadable", ()),  # we do not know the currency: only `arithmetic_uncheckable` (POL-04)
        ("xyz", ()),
        ("Dollar", ()),
        ("not_extracted", ()),
    ],
)
def test_val_03_only_a_recognised_currency_is_reported_as_unsupported(marker: str, reasons: tuple[ReviewReason, ...]):
    printed = receipt({"line_amount": "45.500"}, currency_marker=marker, total="45.500")
    assert determine_currency(printed, SETTINGS) == CurrencyCheck(None, reasons)
    assert validate_arithmetic(normalise(printed, None)).total_rule is RuleResult.UNCHECKABLE


def test_val_03_without_a_currency_a_clear_amount_stays_read_and_no_rule_can_be_checked():
    line = {"quantity": "2", "unit_price": "1.000", "line_amount": "2.000"}
    printed = receipt(line, currency_marker="unreadable", subtotal="2.000", total="2.000")
    assert validate_arithmetic(normalise(printed, "IDR")).total_rule is RuleResult.PASS
    amounts = normalise(printed, None)
    assert (amounts.subtotal, amounts.total) == (FieldState.READ,) * 2
    assert isinstance(amounts.line_items, tuple)
    assert amounts.line_items[0].line_amount is FieldState.READ  # so `unreadable_line_amount` would be wrong too
    assert amounts.tax is FieldState.NOT_PRINTED
    rules = validate_arithmetic(amounts)  # POL-04 sends an `uncheckable` Total Rule to review
    assert (rules.line_rule, rules.subtotal_rule, rules.total_rule) == (RuleResult.UNCHECKABLE,) * 3


@pytest.mark.parametrize(
    ("marker", "total"),
    [
        ("€", "45.50"),
        ("not_printed", "€ 45.50"),
        ("unreadable", "45.500"),
        ("xyz", "45.500"),
        ("not_printed", "xyz 45.500"),
        ("not_printed", "-45.500 US$"),
        ("not_printed", "Euro 45.50"),
        ("not_printed", "45.50 dollars"),
        ("not_printed", "US Dollar 45.50"),
        ("not_printed", "45.50 Pounds Sterling"),
        ("not_printed", "45.50 Swiss  Francs"),
        ("not_extracted", "45.500"),
        ("€", "Rp. 45.500"),  # a conflict
    ],
)
def test_val_08_a_clear_total_without_a_currency_is_not_missing(marker: str, total: str):
    printed = receipt(currency_marker=marker, total=total)
    assert determine_currency(printed, SETTINGS).currency is None
    assert check_total(normalise(printed, None).total, SETTINGS) is None


@pytest.mark.parametrize("currency", ["IDR", None])
@pytest.mark.parametrize("total", ["not_printed", "unreadable", "not_extracted", "12.34.5", "1071.000", "TOTAL"])
def test_val_08_a_missing_or_unreadable_total_is_reported_with_and_without_a_currency(total: str, currency: str | None):
    assert check_total(normalise(receipt(total=total), currency).total, SETTINGS) is ReviewReason.MISSING_TOTAL


# VAL-04


def test_val_04_mixed_thousands_separators():
    printed = receipt({"line_amount": "25.000"}, total="10,000")
    assert check_separators(printed) is ReviewReason.INCONSISTENT_SEPARATORS


def test_val_04_is_reported_without_a_currency_too():  # POL-07: every reason that applies
    printed = receipt({"line_amount": "€ 25.000"}, total="€ 10,000")
    assert determine_currency(printed, SETTINGS).currency is None
    assert check_separators(printed) is ReviewReason.INCONSISTENT_SEPARATORS


def test_val_04_plain_number_beside_a_separated_one():
    assert check_separators(receipt({"line_amount": "100"}, total="1.000")) is None


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [
        ("42.000", "42000.00", ReviewReason.INCONSISTENT_SEPARATORS),  # the dot has two meanings
        ("25.50", "10,50", ReviewReason.INCONSISTENT_SEPARATORS),  # two decimal separators
        ("25 000", "25.000", ReviewReason.INCONSISTENT_SEPARATORS),
        ("25 000", "25\u00a0000", None),  # a no-break space is a space
        ("1,234.50", "42000.00", None),
        ("100", "42000", None),  # no separator at all
        ("1,234.50", "1.234,50", ReviewReason.INCONSISTENT_SEPARATORS),
        ("Rp.25.000", "(1.234.567)", None),
        ("25,000", "1071.000", None),  # Unreadable (VAL-02), so its dot has no meaning
    ],
)
def test_val_04_separator_meanings(first: str, second: str, expected: ReviewReason | None):
    assert check_separators(receipt(subtotal=first, total=second)) is expected


def test_val_04_a_quantity_is_not_an_amount():
    assert check_separators(receipt({"quantity": "0.335", "line_amount": "3,367"}, total="3,367")) is None


# VAL-05


@pytest.mark.parametrize(
    ("unit_price", "amount", "expected"),
    [("1.000", "2.000", None), ("1", "2", ReviewReason.TOTAL_OUT_OF_RANGE)],  # the second is read 1,000 times too small
)
def test_val_05_scale_error(unit_price: str, amount: str, expected: ReviewReason | None):
    line = {"quantity": "2", "unit_price": unit_price, "line_amount": amount}
    amounts = normalise(receipt(line, subtotal=amount, total=amount), "IDR")
    rules = validate_arithmetic(amounts)
    assert (rules.line_rule, rules.subtotal_rule, rules.total_rule) == (RuleResult.PASS,) * 3
    assert isinstance(amounts.total, Amount)
    assert check_total(amounts.total, SETTINGS) is expected


def test_val_05_zero_total():
    settings = replace(SETTINGS, plausible_ranges={"IDR": (-5, 5)})  # even if the range would allow it
    assert check_total(Amount(0, "IDR"), settings) is ReviewReason.TOTAL_OUT_OF_RANGE
    assert check_total(Amount(-1, "IDR"), settings) is ReviewReason.TOTAL_OUT_OF_RANGE


@pytest.mark.parametrize(("total", "plausible"), [(999, False), (1_000, True), (9_000, True), (9_001, False)])
def test_val_05_the_range_includes_its_lowest_and_highest_total(total: int, plausible: bool):
    assert check_total(Amount(total, "IDR"), SETTINGS) is (None if plausible else ReviewReason.TOTAL_OUT_OF_RANGE)


def test_val_05_a_currency_without_a_range_is_an_error():
    with pytest.raises(KeyError):  # never a silent pass
        check_total(Amount(4_550, "ILS"), SETTINGS)


# VAL-06


def read(text: str) -> FieldValue:
    return FieldValue(state=FieldState.READ, text=text)


@pytest.mark.parametrize(("day_first", "expected"), [(True, date(2027, 4, 3)), (False, date(2027, 3, 4))])
def test_val_06_ambiguous_date(day_first: bool, expected: date):
    assert normalise_date(read("03/04/2027"), TODAY, replace(SETTINGS, day_first=day_first)) == expected


@pytest.mark.parametrize(
    "field",
    [
        FieldValue(state=FieldState.NOT_PRINTED),
        FieldValue(state=FieldState.UNREADABLE),
        FieldValue(state=FieldState.NOT_EXTRACTED),
        read("31/04/2027"),  # invalid
        read("29/02/2027"),  # not a leap year
        read("13/13/2027"),
        read("hello"),
        read("02/05/2027"),  # tomorrow
        read("20/01/2027"),  # 101 days old
    ],
)
def test_val_06_no_valid_date(field: FieldValue):
    assert normalise_date(field, TODAY, SETTINGS) is ReviewReason.MISSING_DATE


@pytest.mark.parametrize("day_first", [True, False])
@pytest.mark.parametrize("printed", ["25/5/23", "25/04/27", "04-25-27", "25.4.27", "27-04-25", "25 Apr 27", "25-APR-27", "April 25, 27"])
def test_val_06_the_century_of_a_two_digit_year_is_not_guessed(printed: str, day_first: bool):
    assert normalise_date(read(printed), TODAY, replace(SETTINGS, day_first=day_first)) is ReviewReason.MISSING_DATE


@pytest.mark.parametrize(
    ("printed", "expected"),
    [("01/05/2027", date(2027, 5, 1)), ("21/01/2027", date(2027, 1, 21))],  # today, and exactly 100 days old
)
def test_val_06_limits(printed: str, expected: date):
    assert normalise_date(read(printed), TODAY, SETTINGS) == expected


@pytest.mark.parametrize("day_first", [True, False])
@pytest.mark.parametrize(
    "printed",
    [
        "25/04/2027",
        "04/25/2027",
        "25-04-2027",
        "25.4.2027",
        "2027-04-25",
        "25 Apr 2027",
        "25-APRIL-2027",
        "April 25, 2027",
        " 25  April\u00a02027 ",
    ],
)
def test_val_06_a_date_with_one_reading_ignores_the_configured_order(printed: str, day_first: bool):
    assert normalise_date(read(printed), TODAY, replace(SETTINGS, day_first=day_first)) == date(2027, 4, 25)


@pytest.mark.parametrize(
    ("name", "month"),
    [("Januari", 1), ("Maret", 3), ("Mei", 5), ("Juni", 6), ("Juli", 7), ("Agustus", 8), ("Agt", 8), ("Sept", 9), ("Okt", 10), ("Nop", 11), ("Nopember", 11), ("Des", 12)],
)
def test_val_06_indonesian_month_names(name: str, month: int):
    settings = replace(SETTINGS, max_receipt_age=timedelta(days=400))
    assert normalise_date(read(f"17 {name} 2027"), date(2027, 12, 31), settings) == date(2027, month, 17)


@pytest.mark.parametrize("day_first", [True, False])
@pytest.mark.parametrize(
    "printed",
    [
        "25/12/2026 14:30",  # these four are from the review of PR #26
        "2026-12-25 10:00",
        "Fri 25 Dec 2026",
        "25 Nop 2026",
        "25/12/2026 14.30",
        "25-12-2026 - 14:30:59",
        "25.12.2026, 2:30 PM",
        "14:30 25/12/2026",
        "Friday, December 25, 2026",
        "Fri. 25/12/2026 14:30",
        "14:30 Fri 25 Dec 2026",
        "2026-12-25 Fri 14:30",
        "25/12/2026 14:30 Fri",
        "Jumat, 25 Desember 2026",
        "Jum'at 25/12/2026",
        "JUM\u2019AT, 25-DES-2026 14:30",
    ],
)
def test_val_06_a_weekday_and_a_time_around_the_date_change_nothing(printed: str, day_first: bool):
    settings = replace(INITIAL_SETTINGS, day_first=day_first)
    expected = date(2026, 11 if "Nop" in printed else 12, 25)
    assert normalise_date(read(printed), date(2026, 12, 30), settings) == expected


@pytest.mark.parametrize(
    "weekday",
    "Mon Tue Tues Wed Thu Thurs Fri Sat Sun Monday Tuesday Wednesday Thursday Friday Saturday Sunday "
    "Sen Sel Rab Kam Jum Sab Min Senin Selasa Rabu Kamis Jumat Jum'at Sabtu Minggu".split(),
)
def test_val_06_the_weekday_is_not_checked_against_the_date(weekday: str):
    assert normalise_date(read(f"{weekday}, 25/04/2027"), TODAY, SETTINGS) == date(2027, 4, 25)  # a Sunday


@pytest.mark.parametrize(
    "printed",
    [
        "25/12/26 14:30",  # a two-digit year stays Unreadable
        "Fri 25 Dec 26",
        "Fri 25-12-26 14:30",
        "25 Dec 26 20:26",
        "25 Dec 20:26",  # no year: the time must not become one
        "25 Dec 2014:30",
        "25/12/20 26:00",
        "25/12 2026",
        "Fri 14:30",
        "14:30",
        "10.12 2026",
        "Fri 2026",
        "25/12/202614:30",  # nothing between the year and the time
        "25/12/2026 24:30",  # not a time
        "25/12/2026 14:60",
        "25/12/2026 1430",
        "25/12/2026 14.300",  # an amount
        "25/12/2026 Rp 14.30",
        "Fr 25 Dec 2026",
        "Friend 25 Dec 2026",
        "Kasir 25/12/2026",
        "25 Fri Dec 2026",
        "24/12/2026 25/12/2026",  # two dates
        "24/12/2026 14:30 25/12/2026",
    ],
)
def test_val_06_text_that_is_still_not_a_date(printed: str):
    for day_first in (True, False):
        settings = replace(INITIAL_SETTINGS, day_first=day_first, max_receipt_age=timedelta(days=36_500))
        assert normalise_date(read(printed), date(2026, 12, 30), settings) is ReviewReason.MISSING_DATE


def test_val_06_leap_day():
    assert normalise_date(read("29/02/2028"), date(2028, 3, 1), SETTINGS) == date(2028, 2, 29)


def test_val_06_the_other_order_is_not_tried_when_the_configured_one_is_in_the_future():
    assert normalise_date(read("03/04/2027"), date(2027, 3, 10), SETTINGS) is ReviewReason.MISSING_DATE


# The initial settings (Shay, 2026-12-25; ADR 4, ADR 6)


def test_initial_default_currency_is_used_only_without_a_marker():
    assert determine_currency(receipt(total="45.500"), INITIAL_SETTINGS) == DEFAULT_CURRENCY
    assert determine_currency(receipt(currency_marker="unreadable", total="45.500"), INITIAL_SETTINGS) == NO_CURRENCY
    assert determine_currency(receipt(currency_marker="not_extracted", total="45.500"), INITIAL_SETTINGS) == NO_CURRENCY


@pytest.mark.parametrize("marker", ["$", "Dollar", "Peso", "Rp $"])
def test_initially_no_ambiguous_marker_has_a_meaning(marker: str):
    assert determine_currency(receipt(currency_marker=marker, total="45.500"), INITIAL_SETTINGS) == NO_CURRENCY


@pytest.mark.parametrize("marker", ["€", "USD", "US Dollar"])
def test_a_recognised_unsupported_currency_stays_separate_from_an_ambiguous_marker(marker: str):
    result = determine_currency(receipt(currency_marker=marker, total="45.500"), INITIAL_SETTINGS)
    assert result == CurrencyCheck(None, (ReviewReason.UNSUPPORTED_CURRENCY,))


@pytest.mark.parametrize(
    ("printed", "currency", "plausible"),
    [
        ("Rp 999", "IDR", False), ("Rp 1.000", "IDR", True), ("Rp 5.000.000", "IDR", True), ("Rp 5.000.001", "IDR", False),
        ("₪0.99", "ILS", False), ("₪1", "ILS", True), ("₪10,000", "ILS", True), ("₪10,000.01", "ILS", False),
    ],
)  # fmt: skip
def test_initial_plausible_ranges(printed: str, currency: str, plausible: bool):
    total = normalise(receipt(total=printed), currency).total
    assert isinstance(total, Amount)
    assert check_total(total, INITIAL_SETTINGS) is (None if plausible else ReviewReason.TOTAL_OUT_OF_RANGE)


def test_every_supported_currency_has_an_initial_plausible_range():
    assert INITIAL_SETTINGS.plausible_ranges.keys() == DECIMAL_PLACES.keys()


def test_initially_an_ambiguous_date_is_read_day_first():
    assert normalise_date(read("03/04/2027"), TODAY, INITIAL_SETTINGS) == date(2027, 4, 3)
    assert normalise_date(read("04/25/2027"), TODAY, INITIAL_SETTINGS) == date(2027, 4, 25)


@pytest.mark.parametrize(("age", "kept"), [(364, True), (365, True), (366, False)])
def test_initial_maximum_receipt_age(age: int, kept: bool):
    printed = TODAY - timedelta(days=age)
    assert normalise_date(read(printed.isoformat()), TODAY, INITIAL_SETTINGS) == (printed if kept else ReviewReason.MISSING_DATE)


@pytest.mark.parametrize(
    ("misread", "uploaded", "expected"),
    [
        ("25/12/2025", date(2026, 12, 25), date(2025, 12, 25)),  # accepted limitation: bought and uploaded today, read as last year
        ("24/12/2025", date(2026, 12, 25), ReviewReason.MISSING_DATE),  # bought yesterday
        ("25/12/2027", date(2028, 12, 25), ReviewReason.MISSING_DATE),  # 366 days, because of 29 February 2028
        ("29/02/2027", date(2028, 2, 29), ReviewReason.MISSING_DATE),  # no such day
    ],
)
def test_a_year_misread_one_too_early_passes_only_exactly_365_days_later(
    misread: str, uploaded: date, expected: date | ReviewReason
):
    assert normalise_date(read(misread), uploaded, INITIAL_SETTINGS) == expected


def test_a_receipt_older_than_the_limit_is_undated_and_still_eligible():
    line = {"quantity": "1", "unit_price": "45.500", "line_amount": "45.500"}
    printed = receipt(line, receipt_date="29/04/2026", total="45.500")
    checked = check_receipt(printed, TODAY, INITIAL_SETTINGS, ExpenseCategory.MEALS, repair=None)
    decision = decide_posting(checked)
    assert (decision.outcome, decision.review_reasons) == (PostingOutcome.ELIGIBLE, ())
    assert not record_decision(checked, decision).has_valid_date


def test_the_initial_settings_can_be_configured():
    settings = replace(INITIAL_SETTINGS, default_currency="ILS", max_receipt_age=timedelta(days=30))
    assert determine_currency(receipt(total="45.50"), settings) == CurrencyCheck(ReceiptCurrency("ILS", CurrencySource.DEFAULT))
    assert normalise_date(read("31/03/2027"), TODAY, settings) is ReviewReason.MISSING_DATE
