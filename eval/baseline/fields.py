"""The Baseline's regular expressions: OCR text to the total and the receipt date.

Values are returned as printed (EXT-02). The only change is removing a space that OCR put beside a
separator (`30, 000`). Turning them into Amounts and dates happens elsewhere, for every extractor alike.
"""

import re
from typing import NamedTuple

_TOTAL = r"T?[O0]TA[L1I|](?![A-Z])"  # also `Otal`, `T0TAL` and `Tota|`

# Strongest first. A weaker label is used only when no stronger one has an amount.
TOTAL_LABELS = [
    re.compile(pattern, re.IGNORECASE)
    for pattern in (
        rf"\b(?:GRAND\s*{_TOTAL}|{_TOTAL}\s+(?:DUE|PAYABLE|BAYAR)|AMOUNT\s+DUE|JUMLAH\s+{_TOTAL})",
        rf"\b(?:{_TOTAL}|JUMLAH\b)",
        r"\b(?:TL|DUE?|JML\.?\s+RUPIAH)\b",  # not in Shay's list; seen on the development photos
        r"\bT?[O0]TA(?![A-Z])",  # the final L is missing: `Tota`, `OTA`
    )
]
# None of these may stand before the amount on a total line.
NOT_THE_TOTAL = re.compile(
    r"S[UO]?B\W{0,3}T[O0]?T"
    r"|\b(?:TAX|PAJAK|PPN|PB\s?1|SERVICE|CASH|TUNAI|CHANGE|KEMBALI|DIS[CK]|POTONGAN)"
    r"|(?:T?[O0]TA[L1I|]?|JUMLAH)\W*(?:ITEM|QTY|PCS)",
    re.IGNORECASE,
)
AMOUNT = re.compile(
    r"(?<!\d)(?<!\d[.,])(?:RP\.?\s*|IDR\s*)?"
    r"(?:\d{1,3}(?:\s?[.,]\s?\d{3})+(?:\s?[.,]\s?\d{2})?"  # 45.500, 1,591,600.00
    r"|\d{1,3}(?:\s\d{3})+"  # 154 000
    r"|\d+\s?[.,]\s?\d{2}"  # 45.50
    r"|\d{3,9})"  # 45500; one or two digits are more often a count
    r"(?!\d|[.,]\d|\s*%)",
    re.IGNORECASE,
)

_MONTH = (
    r"(?:jan(?:uar[iy])?|feb(?:ruar[iy])?|mar(?:ch|et)?|apr(?:il)?|may|mei|june?|juni|july?|juli|aug(?:ust)?"
    r"|agu(?:stus)?|agt|sept?(?:ember)?|o[ck]t(?:ober)?|nov(?:ember)?|de[cs](?:ember)?)"
)
_YEAR = r"(?:19|20)\d{2}"
_DAY = r"(?:0?[1-9]|[12]\d|3[01])"
_START, _END = r"(?<![\w/.\-])", r"(?![\d/\-]|[.,]\d)"  # not inside a phone, reference or amount
DATE = re.compile(
    rf"{_START}(?:{_YEAR}([/.\-])(?:0?[1-9]|1[0-2])\1{_DAY}"  # 2025-12-25
    rf"|(?P<first>{_DAY})(?:(?P<sep>[/.\-])(?P<second>{_DAY})(?P=sep){_YEAR}|(?P<sep2>[/\-])(?P<second2>{_DAY})(?P=sep2)\d{{2}})"
    rf"|{_DAY}[\s/.\-]*{_MONTH}[\s/.,\-]*(?:{_YEAR}|\d{{2}})"  # 25 Dec 2025
    rf"|{_MONTH}\s*{_DAY},?\s+{_YEAR}){_END}",  # December 25, 2025
    re.IGNORECASE,
)
DATE_LABEL = re.compile(r"\b(?:DATE|TANGGAL|TGL)\b", re.IGNORECASE)


class TotalMatch(NamedTuple):
    text: str
    label: str


class DateMatch(NamedTuple):
    text: str
    ambiguous: bool  # day and month could be swapped, so the order is not known


def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def find_total(text: str) -> TotalMatch | None:
    """The amount beside the strongest total label. Of equal labels the last wins: a receipt adds up downwards."""
    lines = _lines(text)
    for pattern in TOTAL_LABELS:
        for number in reversed(range(len(lines))):
            line = lines[number]
            if not (label := pattern.search(line)):
                continue
            amount = AMOUNT.search(line, label.end())
            if NOT_THE_TOTAL.search(line[: amount.start()] if amount else line):
                continue
            if amount is None and number + 1 < len(lines) and not re.search(r"[A-Za-z]{3}", lines[number + 1]):
                amount = AMOUNT.search(lines[number + 1])  # only a line without words of its own
            if amount:
                return TotalMatch(re.sub(r"(?<=\d)\s*([.,])\s*(?=\d)", r"\1", amount[0]), label[0])
    return None


def find_date(text: str) -> DateMatch | None:
    """The first date on or just below a date label, otherwise the first date."""
    lines = _lines(text)
    near = [part for n, line in enumerate(lines) if DATE_LABEL.search(line) for part in lines[n : n + 2]]
    for line in near + lines:
        for match in DATE.finditer(line):
            first, second = int(match["first"] or 0), int(match["second"] or match["second2"] or 0)
            if first > 12 and second > 12:
                continue  # no month
            return DateMatch(match[0], ambiguous=0 < first <= 12 and second <= 12 and first != second)
    return None
