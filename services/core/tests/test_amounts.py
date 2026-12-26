"""VAL-02 scenarios, and the IDR rounding rule of ADR 6."""

from fractions import Fraction

import pytest

from receiptlens_core.amounts import Amount, parse_amount, parse_quantity


@pytest.mark.parametrize(
    ("text", "currency", "value"),
    [
        ("100", "IDR", 100),  # no separator
        ("100", "ILS", 10000),  # no separator, currency with decimal places
        ("25.000", "IDR", 25000),  # one separator followed by three digits
        ("25,000", "IDR", 25000),
        ("25 000", "IDR", 25000),
        ("1.234.567", "IDR", 1234567),  # repeated separator
        ("25.50", "ILS", 2550),  # one or two digits after the separator
        ("25,50", "ILS", 2550),
        ("25.5", "ILS", 2550),
        ("Rp 42000.00", "IDR", 42000),  # zero decimal part in IDR
        ("1,234.50", "ILS", 123450),  # two kinds of separator
        ("1.234,50", "ILS", 123450),
        ("Rp 12.000", "IDR", 12000),  # currency marker
        ("@ 12.000", "IDR", 12000),
        ("Rp.12.000", "IDR", 12000),
        ("-5,000", "IDR", -5000),  # a printed rounding or discount can be negative
        ("-Rp 5,000", "IDR", -5000),
        ("(5,000)", "IDR", -5000),
        ("1,260-", "IDR", -1260),
        ("1,400 -", "IDR", -1400),
        ("25.000\n", "IDR", 25000),  # line breaks and other whitespace around the amount
        ("Rp\n25.000", "IDR", 25000),
        ("\tRp  25.000 ", "IDR", 25000),
        ("25\u00a0000", "IDR", 25000),  # a no-break space between the thousands
    ],
)
def test_supported_formats(text: str, currency: str, value: int):
    assert parse_amount(text, currency) == Amount(value, currency)


@pytest.mark.parametrize(
    "text", ["12.34.5", "", "Rp", "abc", "1.234.50", "1,234.567", "1.23.456", "1234.567", "1Rp200", "12.0000", "---", "-", "¤500", "500¤", "Rp ¤500", "25\n000"]
)
def test_unsupported_format_is_unreadable(text: str):
    assert parse_amount(text, "IDR") is None


@pytest.mark.parametrize(
    ("text", "value"),
    [
        ("Rp 5272.73", 5273),  # VAL-02, fractional part in IDR
        ("5272.49", 5272),
        ("5272.50", 5273),  # half up, also from an even number
        ("5273.5", 5274),
        ("-5272.50", -5273),
        ("90071992547409.93", 90071992547410),  # a float would lose this digit
    ],
)
def test_idr_rounds_half_up_to_whole_rupiah(text: str, value: int):
    assert parse_amount(text, "IDR") == Amount(value, "IDR")


def test_decimal_places_are_a_setting():
    two = {"IDR": 2}
    assert parse_amount("Rp 5272.73", "IDR", two) == Amount(527273, "IDR")
    assert parse_amount("45,500", "IDR", two) == Amount(4550000, "IDR")


@pytest.mark.parametrize(
    ("text", "value"),
    [("2", 2), ("1X", 1), ("2 x", 2), ("x1", 1), ("1.00", 1), ("0,5", Fraction(1, 2)), (".5", Fraction(1, 2)), ("1Prs", 1)],
)
def test_quantity(text: str, value: Fraction):
    assert parse_quantity(text) == value


def test_quantity_without_exactly_one_number_is_unreadable():
    assert parse_quantity("x") is None
    assert parse_quantity("2 x 3") is None
