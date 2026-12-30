"""Currency, separators, Plausible Range and receipt date (VAL-03 to VAL-06, ADR 4, ADR 6). No AI and no clock."""

import re
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date, timedelta
from enum import StrEnum
from typing import Literal

from receiptlens_core.amounts import (
    DECIMAL_PLACES,
    Amount,
    field_markers,
    is_ambiguous,
    is_readable,
    printed_markers,
    recognised_currencies,
)
from receiptlens_core.arithmetic import NoAmount
from receiptlens_core.extraction import ExtractionResult, FieldState, FieldValue


class ReviewReason(StrEnum):
    """Every reason, in the order of the glossary (Needs Review). `missing_date` never blocks Auto-posted (POL-03)."""

    EXTRACTION_FAILED = "extraction_failed"
    SCHEMA_INVALID = "schema_invalid"
    MISSING_TOTAL = "missing_total"
    ARITHMETIC_FAILED = "arithmetic_failed"
    ARITHMETIC_UNCHECKABLE = "arithmetic_uncheckable"
    ARITHMETIC_NOT_APPLICABLE = "arithmetic_not_applicable"
    UNREADABLE_LINE_AMOUNT = "unreadable_line_amount"
    LINE_RULE_FAILED = "line_rule_failed"
    DUPLICATE = "duplicate"
    NO_CATEGORY = "no_category"
    CURRENCY_CONFLICT = "currency_conflict"
    UNSUPPORTED_CURRENCY = "unsupported_currency"
    INCONSISTENT_SEPARATORS = "inconsistent_separators"
    TOTAL_OUT_OF_RANGE = "total_out_of_range"
    RISKY_REPAIR = "risky_repair"
    REPAIRED_AMOUNT = "repaired_amount"
    PROCESSING_FAILED = "processing_failed"
    MISSING_DATE = "missing_date"


class CurrencySource(StrEnum):
    PRINTED = "printed"
    CONFIGURED_MEANING = "configured_meaning"  # of an ambiguous marker
    DEFAULT = "default"


@dataclass(frozen=True)
class ReceiptCurrency:
    code: str  # ISO 4217
    source: CurrencySource


@dataclass(frozen=True)
class CurrencyCheck:
    """Without a currency, `normalise` gives no Amount. The Total Rule is then `uncheckable`, so the Receipt Needs Review
    (POL-04) even when no reason is listed here."""

    currency: ReceiptCurrency | None
    reasons: tuple[ReviewReason, ...] = ()


@dataclass(frozen=True)
class CheckSettings:
    """The configurable values of ADR 4 and ADR 6. A deployment can use others than `INITIAL_SETTINGS`."""

    default_currency: str
    ambiguous_markers: Mapping[str, str]  # printed symbol or name to currency, such as `$` or `Dollar`
    plausible_ranges: Mapping[str, tuple[int, int]]  # lowest and highest total per currency, in its smallest unit
    day_first: bool  # the order of an ambiguous date, such as 03/04/2027
    max_receipt_age: timedelta


# Shay's decisions of 2026-12-25. The group approved the ADR 6 settings later, but has not confirmed the ADR 4 settings
# (`day_first` and `max_receipt_age`). The reasons and limitations are in the two ADRs.
INITIAL_SETTINGS = CheckSettings(
    default_currency="IDR",  # an assumption for a Receipt without a marker, not a guarantee
    ambiguous_markers={},  # `$`, `Dollar` and `Peso` are Unreadable
    plausible_ranges={
        "IDR": (1_000, 5_000_000),  # chosen with the open labels
        "ILS": (100, 1_000_000),  # ₪1 to ₪10,000 in agorot; provisional, there is no ILS evaluation data
    },
    day_first=True,
    max_receipt_age=timedelta(days=365),  # a same-day upload with its year misread one too early can pass
)


def _amount_texts(result: ExtractionResult) -> list[str]:
    """Every printed amount that was read. A quantity is not an amount."""
    fields = [f for line in result.line_items.items for f in (line.unit_price, line.line_discount, line.line_amount)]
    fields += [result.subtotal, result.discount, result.tax, result.service_charge]
    fields += [result.other_charge, result.printed_rounding, result.total]
    return [field.text for field in fields if field.text is not None]


def determine_currency(result: ExtractionResult, settings: CheckSettings) -> CurrencyCheck:
    """VAL-03. The marker can be in its own Field or beside any amount (EXT-02)."""
    meanings = {marker.upper(): code for marker, code in settings.ambiguous_markers.items()}

    def currencies(markers: list[str]) -> tuple[set[str], set[str]]:
        clear = {code for marker in markers for code in recognised_currencies(marker)}
        return clear, {meanings[m.upper()] for m in markers if m.upper() in meanings}

    marker = result.currency_marker
    # One list for each text that prints a marker. The marker Field prints one even when it holds no word at all.
    printed = [] if marker.text is None else [field_markers(marker.text)]
    printed += [markers for text in _amount_texts(result) if (markers := printed_markers(text))]
    clear, configured = currencies([m for markers in printed for m in markers])
    found = clear | configured

    reasons: list[ReviewReason] = []
    if len(found) > 1:
        reasons.append(ReviewReason.CURRENCY_CONFLICT)
    if found - DECIMAL_PLACES.keys():
        reasons.append(ReviewReason.UNSUPPORTED_CURRENCY)

    unreadable = marker.state is FieldState.UNREADABLE or any(
        not any(currencies(markers)) or any(is_ambiguous(m) and m.upper() not in meanings for m in markers)  # also `Rp $`
        for markers in printed
    )
    if reasons or unreadable:
        return CurrencyCheck(None, tuple(reasons))
    if clear:
        return CurrencyCheck(ReceiptCurrency(clear.pop(), CurrencySource.PRINTED))
    if configured:
        return CurrencyCheck(ReceiptCurrency(configured.pop(), CurrencySource.CONFIGURED_MEANING))
    if marker.state is FieldState.NOT_EXTRACTED:
        return CurrencyCheck(None)  # nobody looked for a marker, so there may be one
    return CurrencyCheck(ReceiptCurrency(settings.default_currency, CurrencySource.DEFAULT))


def check_separators(result: ExtractionResult) -> Literal[ReviewReason.INCONSISTENT_SEPARATORS] | None:
    """VAL-04. In an amount that VAL-02 accepts, three digits follow a thousands separator and one or two a decimal one."""
    thousands: set[str] = set()
    decimal: set[str] = set()
    for text in _amount_texts(result):
        if not is_readable(text):
            continue  # Unreadable, so its separators have no meaning
        for separator, digits in re.findall(r"(?<=\d)([.,]|\s+)(\d+)", text):
            (thousands if len(digits) == 3 else decimal).add(separator.strip() or " ")
    if len(thousands) > 1 or len(decimal) > 1 or thousands & decimal:
        return ReviewReason.INCONSISTENT_SEPARATORS
    return None


def check_total(
    total: Amount | NoAmount, settings: CheckSettings
) -> Literal[ReviewReason.MISSING_TOTAL, ReviewReason.TOTAL_OUT_OF_RANGE] | None:
    """VAL-05 and the missing total of VAL-08. A total that is `read` is clear and only has no currency (VAL-03).

    A currency without a configured range raises KeyError: skipping the check would hide a scale error.
    """
    if total is FieldState.READ:
        return None
    if not isinstance(total, Amount):
        return ReviewReason.MISSING_TOTAL
    lowest, highest = settings.plausible_ranges[total.currency]
    return None if total.value > 0 and lowest <= total.value <= highest else ReviewReason.TOTAL_OUT_OF_RANGE


_MONTHS = (
    "january januari", "february februari", "march maret", "april", "may mei", "june juni", "july juli",
    "august agustus agt", "september", "october oktober", "november nopember", "december desember",
)
_WEEKDAYS = "monday tuesday wednesday thursday friday saturday sunday senin selasa rabu kamis jumat jum'at jum\u2019at sabtu minggu"
_WEEKDAY = "|".join(name[:end] for name in _WEEKDAYS.split() for end in range(3, len(name) + 1))  # also `Fri` and `Jum`
_TIME = r"(?:[01]?\d|2[0-3])[:.][0-5]\d(?:[:.][0-5]\d)?(?: ?[ap]m)?"  # 14:30, 14.30, 14:30:59, 2:30 PM
_EXTRA, _GAP = rf"(?:(?:{_WEEKDAY})\.?|{_TIME})", r"(?: ?[,-] ?| )"
# A weekday and a time before or after the date. They are dropped and not compared with the date.
_AROUND_DATE = re.compile(rf"^(?:{_EXTRA}{_GAP}){{1,2}}|(?:{_GAP}{_EXTRA}){{1,2}}$")


def _month(name: str) -> int:
    """`apr`, `April` and `Mei` to a number, or 0."""
    known = (n for n, names in enumerate(_MONTHS, 1) if any(full.startswith(name) for full in names.split()))
    return next(known, 0) if len(name) >= 3 else 0


def _calendar_date(text: str, day_first: bool) -> date | None:
    text = _AROUND_DATE.sub("", " ".join(text.lower().split()))
    if m := re.fullmatch(r"(\d{4})([/.-])(\d{1,2})\2(\d{1,2})", text):  # 2027-04-25
        year, readings = m[1], [(m[3], m[4])]
    elif m := re.fullmatch(r"(\d{1,2})([/.-])(\d{1,2})\2(\d{4})", text):  # 25/04/2027 or 04/25/2027
        year, readings = m[4], [(m[3], m[1]), (m[1], m[3])]
        if not day_first:
            readings.reverse()
    elif m := re.fullmatch(r"(\d{1,2})[ /.-]*([a-z]+)[ /.,-]*(\d{4})", text):  # 25 Apr 2027
        year, readings = m[3], [(_month(m[2]), m[1])]
    elif m := re.fullmatch(r"([a-z]+)\.? ?(\d{1,2}),? (\d{4})", text):  # April 25, 2027
        year, readings = m[3], [(_month(m[1]), m[2])]
    else:
        return None
    for month, day in readings:  # an ambiguous date is valid in both orders, so the configured one wins
        try:
            return date(int(year), int(month), int(day))
        except ValueError:
            continue
    return None


def normalise_date(field: FieldValue, today: date, settings: CheckSettings) -> date | Literal[ReviewReason.MISSING_DATE]:
    """VAL-06. `today` is an input, so that the same Receipt always gives the same result (VAL-01).

    A year of two digits is Unreadable: its century is not guessed.
    """
    printed = None if field.text is None else _calendar_date(field.text, settings.day_first)
    if printed is None or printed > today or today - printed > settings.max_receipt_age:
        return ReviewReason.MISSING_DATE
    return printed
