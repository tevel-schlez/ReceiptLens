"""Amounts and their normalisation from printed text (VAL-02, ADR 6). Integers only, no floats."""

import re
from collections.abc import Mapping
from dataclasses import dataclass
from fractions import Fraction
from unicodedata import category

from receiptlens_core.iso_4217 import OFFICIAL_NAMES

# ADR 6. Changing a value here needs no parser change. Only a currency listed here is supported.
DECIMAL_PLACES: Mapping[str, int] = {"IDR": 0, "ILS": 2}

_SYMBOLS_OF = {"IDR": r"Rp\.?", "ILS": "₪|NIS", "EUR": "€", "GBP": "£"}
# Names besides the official one: the shekel as it is usually printed, and a name without its country when only one
# current currency has it. `gold`, `mark` and `sum` are not here, because alone they are ordinary words. Only
# `Zimbabwe Gold`, `Convertible Mark` and `Uzbekistan Sum` are official.
_OTHER_NAMES = {
    "IDR": "INDONESIAN RUPIAH", "ILS": "(?:NEW )?(?:ISRAELI )?SHE[KQ]EL|שקל(?:ים)?|ש[\"״]ח",
    "GBP": "(?:POUNDS )?STERLING", "CNY": "YUAN|RENMINBI", "AMD": "DRAM", "AWG": "FLORIN", "BRL": "REAL",
    "CVE": "ESCUDO", "CZK": "KORUNA", "ETB": "BIRR", "GHS": "CEDI", "LAK": "KIP", "MGA": "ARIARY", "MYR": "RINGGIT",
    "MZN": "METICAL", "NIO": "CORDOBA", "TRY": "LIRA", "XCG": "GUILDER",
}
# Names of several currencies. Like `$`, they give a currency only through a configured meaning.
_SHARED_NAMES = (
    "BOL[IÍ]VAR(?: SOBERANO)?|COL[OÓ]N|DINAR|DIRHAM|DOLLAR|FRANC|KRONA|KRONE|KRONER|KRONOR|KWACHA|LEU|MANAT|PESO|POUND"
    "|RIAL|RIYAL|RUBLE|RUPEE|SHILLING"
)
# Two official names end with the whole name of another currency.
_NOT_AFTER = {"KRW": "(?<!NORTH KOREAN )", "SDG": "(?<!SOUTH )"}


def _names(code: str) -> str:
    if code in ("VED", "VES"):  # both are called Bolívar Soberano
        return code
    names = [_NOT_AFTER.get(code, "") + OFFICIAL_NAMES[code].upper().replace("’", "['’]")]
    if code in _OTHER_NAMES:
        names.append(_OTHER_NAMES[code])  # after the official name, so `Cordoba Oro` is not read as `Cordoba`
    return rf"(?:{'|'.join(names)})S?"


# Every marker we recognise (VAL-03). A currency that is not supported is reported as `unsupported_currency`.
CURRENCY_MARKERS: Mapping[str, str] = {
    code: "|".join(filter(None, [code, _names(code), _SYMBOLS_OF.get(code)])) for code in OFFICIAL_NAMES
}

_LETTER = r"[^\W\d_]"
_SYMBOLS = "".join(char for char in map(chr, range(0x10000)) if category(char) == "Sc")
_SUPPORTED = "|".join(CURRENCY_MARKERS[currency] for currency in DECIMAL_PLACES)
# A currency name and up to three words before it are one marker: `Swiss Franc`, `South Korean Won`. A word that is itself
# a marker does not join the next one, so `Euro Rupiah` stays a conflict.
_ANY_MARKER = "|".join([*CURRENCY_MARKERS.values(), rf"(?:{_SHARED_NAMES})S?"])
_WORDS_BEFORE = rf"(?:(?!(?:{_ANY_MARKER}) ){_LETTER}+ ){{0,3}}"
# Names of one currency come first, so `CFA Franc BEAC` is not read as `CFA Franc`.
_NAME = "|".join(
    rf"{_WORDS_BEFORE}(?:{names})(?!{_LETTER})"
    for names in ("|".join(map(_names, OFFICIAL_NAMES)), rf"(?:{_SHARED_NAMES})S?")
)
# A currency name with one letter replaced, added or missing, such as `Eurc`: an Unreadable marker (ADR 6). We never guess
# which currency it was. Only `Euro` and names of five letters or more count, because the other short names are too close
# to ordinary words: `ROTI` to Loti, `KING` to Kina. `ROUND` and `ROYAL` are printed on receipts in dev_train.
_LONG_NAMES = {"EURO", "BOLIVAR", "CORDOBA", "SHEKEL"} | {
    word for name in OFFICIAL_NAMES.values() if len(word := name.upper().split()[-1]) >= 5
} - {"BCEAO", "OMANI", "SOBERANO", "URUGUAYO"}
_ONE_LETTER_OFF = "|".join(
    f"{name[:i]}{_LETTER}?{name[i + skip :]}" for name in sorted(_LONG_NAMES) for i in range(len(name) + 1) for skip in (0, 1)
)
_DAMAGED_NAME = rf"{_WORDS_BEFORE}(?!(?:ROUND|ROYAL)S?(?!{_LETTER}))(?:{_ONE_LETTER_OFF})S?(?!{_LETTER})"
_WORD = rf"(?:{_LETTER}|[{_SYMBOLS}])+(?:[\"״]{_LETTER}+)?"  # `Rp`, `€`, `US$`, `ש״ח`

# Labels, tax codes and units of up to three letters that are not currency markers. Add one when a receipt prints it.
ORDINARY_WORDS = frozenset("X TAX TX VAT GST PPN PB NET SUB SUM QTY PCS PC EA PER KG GR".split())


@dataclass(frozen=True)
class Amount:
    value: int  # in the smallest unit of the currency
    currency: str


def _words(text: str) -> list[re.Match[str]]:
    """The words, currency symbols and whole currency names of a text with single spaces."""
    return list(re.finditer(rf"{_NAME}|{_DAMAGED_NAME}|{_WORD}", text, re.IGNORECASE))


def field_markers(text: str) -> list[str]:
    """The markers in the currency marker Field, where every word is one."""
    return [word[0] for word in _words(" ".join(text.split()))]


def printed_markers(text: str) -> list[str]:
    """What stands in the currency-marker position of a printed amount (VAL-03).

    That is a word of two or three letters or a currency name directly beside the number, also a name with one wrong
    letter (`Eurc 5.000`), or one letter directly before it (`R 5.000`). Another longer word is a label (`TOTAL`), and one letter after a number is a tax code or a unit. A
    currency symbol or a marker of a supported currency counts anywhere (`Rp -`).
    """
    text = " ".join(text.split())
    found: list[str] = []
    for word in _words(text):
        before, after = text[: word.start()], text[word.end() :]
        beside = re.search(r"\d[\W_]*$", before) or re.match(r"[\W_]*\d", after)
        short = len(word[0]) in (2, 3) or (len(word[0]) == 1 and not re.search(r"\d", before))
        marker = (short and word[0].upper() not in ORDINARY_WORDS) or re.fullmatch(
            f"{_NAME}|{_DAMAGED_NAME}", word[0], re.IGNORECASE
        )
        clear = re.search(rf"[{_SYMBOLS}]", word[0]) or re.fullmatch(_SUPPORTED, word[0], re.IGNORECASE)
        if clear or (beside and marker):
            found.append(word[0])
    return found


def recognised_currencies(marker: str) -> set[str]:
    """The ISO 4217 code of a marker, or nothing. Words before a name change nothing: `Thai Baht` is `Baht`."""
    forms = CURRENCY_MARKERS.items()
    return {code for code, form in forms if re.fullmatch(rf"{_WORDS_BEFORE}(?:{form})", marker, re.IGNORECASE)}


def is_ambiguous(marker: str) -> bool:
    """A symbol or name of several currencies, such as `$` or `Dollar`. Only a configured meaning makes it readable."""
    shared = re.fullmatch(rf"{_WORDS_BEFORE}(?:{_SHARED_NAMES})S?", marker, re.IGNORECASE)
    return not recognised_currencies(marker) and bool(shared or re.search(rf"[{_SYMBOLS}]", marker))


def _to_int(digits: str) -> int | None:
    """None for more digits than Python converts (4,300), which a model stuck on one digit can return."""
    try:
        return int(digits)
    except ValueError:
        return None


def _read_number(text: str, markers: str) -> tuple[bool, int, int] | None:
    """Whether it is negative, all its digits as one integer and how many are decimals, or None when it fits no supported
    format."""
    # Spaces, tabs and no-break spaces are one space. Markers become line breaks. A line break is removed only
    # at the ends and no format accepts one, so neither `1Rp200` nor `25` above `000` is joined into one number.
    body = re.sub(rf"{markers}|@", "\n", re.sub(r"[^\S\r\n]+", " ", text), flags=re.IGNORECASE).strip()
    negative = re.fullmatch(r"-(.+)|(.+)-|\((.+)\)", body, re.DOTALL)
    if negative:
        body = (negative[1] or negative[2] or negative[3]).strip()

    if re.fullmatch(r"\d+|\d{1,3}([., ])\d{3}(?:\1\d{3})*", body):
        digits = _to_int(re.sub(r"\D", "", body))
        return None if digits is None else (negative is not None, digits, 0)
    match = re.fullmatch(r"(\d+|\d{1,3}([., ])\d{3}(?:\2\d{3})*)([.,])(\d{1,2})", body)
    if match is None or match[2] == match[3]:  # the same separator cannot mean both thousands and decimals
        return None
    digits = _to_int(re.sub(r"\D", "", match[1]) + match[4])
    return None if digits is None else (negative is not None, digits, len(match[4]))


def is_readable(text: str) -> bool:
    """Whether the printed number is clear although the currency of the Receipt is unknown (VAL-03)."""
    markers = "|".join(rf"{re.escape(marker)}\.?" for marker in printed_markers(text))
    return _read_number(text, markers or "@") is not None


def parse_amount(
    text: str, currency: str, decimal_places: Mapping[str, int] = DECIMAL_PLACES
) -> Amount | None:
    """Printed text to an Amount, or None when it fits no supported format (the Field is Unreadable)."""
    number = _read_number(text, CURRENCY_MARKERS[currency])
    if number is None:
        return None
    negative, digits, decimals = number
    unit = 10**decimals
    # Half up, on the size of the amount, so 0.50 and -0.50 round to the same size.
    value = (2 * digits * 10 ** decimal_places[currency] + unit) // (2 * unit)
    return Amount(-value if negative else value, currency)


def parse_quantity(text: str) -> Fraction | None:
    """`2`, `2x`, `x2`, `1.00` or `0,5` to an exact number, or None when there is not exactly one."""
    numbers = re.findall(r"\d+(?:[.,]\d+)?|[.,]\d+", text)
    try:
        return Fraction(numbers[0].replace(",", ".")) if len(numbers) == 1 else None
    except ValueError:  # too many digits, as in _to_int
        return None
