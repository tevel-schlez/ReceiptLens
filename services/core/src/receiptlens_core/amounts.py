"""Amounts and their normalisation from printed text (VAL-02, ADR 6). Integers only, no floats."""

import re
from collections.abc import Mapping
from dataclasses import dataclass
from fractions import Fraction

# ADR 6. Changing a value here needs no parser change.
DECIMAL_PLACES: Mapping[str, int] = {"IDR": 0, "ILS": 2}

_MARKERS: Mapping[str, str] = {"IDR": r"Rp\.?|IDR", "ILS": r"₪|ILS|NIS"}


@dataclass(frozen=True)
class Amount:
    value: int  # in the smallest unit of the currency
    currency: str


def parse_amount(
    text: str, currency: str, decimal_places: Mapping[str, int] = DECIMAL_PLACES
) -> Amount | None:
    """Printed text to an Amount, or None when it fits no supported format (the Field is Unreadable)."""
    # Spaces, tabs and no-break spaces are one space. Markers become line breaks. A line break is removed only
    # at the ends and no format accepts one, so neither `1Rp200` nor `25` above `000` is joined into one number.
    body = re.sub(rf"{_MARKERS[currency]}|@", "\n", re.sub(r"[^\S\r\n]+", " ", text), flags=re.IGNORECASE).strip()
    negative = re.fullmatch(r"-(.+)|(.+)-|\((.+)\)", body, re.DOTALL)
    if negative:
        body = (negative[1] or negative[2] or negative[3]).strip()

    if re.fullmatch(r"\d+", body):
        whole, fraction = body, ""
    elif re.fullmatch(r"\d{1,3}([., ])\d{3}(?:\1\d{3})*", body):
        whole, fraction = body, ""
    elif match := re.fullmatch(r"(\d+|\d{1,3}([., ])\d{3}(?:\2\d{3})*)([.,])(\d{1,2})", body):
        if match[2] == match[3]:  # the same separator cannot mean both thousands and decimals
            return None
        whole, fraction = match[1], match[4]
    else:
        return None

    digits = int(re.sub(r"\D", "", whole) + fraction)
    unit = 10 ** len(fraction)
    # Half up, on the size of the amount, so 0.50 and -0.50 round to the same size.
    value = (2 * digits * 10 ** decimal_places[currency] + unit) // (2 * unit)
    return Amount(-value if negative else value, currency)


def parse_quantity(text: str) -> Fraction | None:
    """`2`, `2x`, `x2`, `1.00` or `0,5` to an exact number, or None when there is not exactly one."""
    numbers = re.findall(r"\d+(?:[.,]\d+)?|[.,]\d+", text)
    return Fraction(numbers[0].replace(",", ".")) if len(numbers) == 1 else None
