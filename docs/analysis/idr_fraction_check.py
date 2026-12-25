"""How often do CORD amounts have a fractional part, and does the number of IDR decimal places matter? (ADR 6)

Labels of the open `dev` split only; no model is run. Fetch them first with
`python data/fetch_cord.py --split dev`.

The rules run on `dev_validation` and on the `dev` receipts with a meaningful fraction. For every other
receipt both sides of each rule only grow by the same factor, so the setting cannot change a Rule Result,
except the Line Rule of a weighed item, whose calculated amount is rounded (VAL-10).
Running the rules on all of `dev` is the gold-label run, which is separate (#17).

Usage: uv run python docs/analysis/idr_fraction_check.py
"""

import json
import re
from collections import Counter
from pathlib import Path

from receiptlens_core.arithmetic import RuleResult, normalise, validate_arithmetic
from receiptlens_core.extraction import ExtractionResult

RAW = Path(__file__).resolve().parents[2] / "data" / "raw" / "cord-v2"
SUB_TOTAL = {
    "subtotal": "subtotal_price",
    "discount": "discount_price",
    "tax": "tax_price",
    "service_charge": "service_price",
    "other_charge": "othersvc_price",
}
LINE = {
    "description": "nm",
    "quantity": "cnt",
    "unit_price": "unitprice",
    "line_discount": "discountprice",
    "line_amount": "price",
}
LINE_AMOUNTS = ("unitprice", "discountprice", "price")


def as_list(value):
    return value if isinstance(value, list) else [] if value is None else [value]


def group(parse, name):
    return parse.get(name) if isinstance(parse.get(name), dict) else {}


def lines(parse):
    """Line Items, then their Sub-items, as (CORD item, is_sub_item)."""
    items = [i for i in as_list(parse.get("menu")) if isinstance(i, dict)]
    subs = [s for i in items for s in as_list(i.get("sub")) if isinstance(s, dict)]
    return [(i, False) for i in items] + [(s, True) for s in subs]


def amount_texts(parse):
    """(Field, text) for every amount in the domain model. Payment amounts are out of scope (domain-model.md §8)."""
    for item, _ in lines(parse):
        yield from ((key, str(t)) for key in LINE_AMOUNTS for t in as_list(item.get(key)))
    yield from ((key, str(t)) for key in SUB_TOTAL.values() for t in as_list(group(parse, "sub_total").get(key)))
    yield from (("total_price", str(t)) for t in as_list(group(parse, "total").get("total_price")))


def decimal_part(text):
    """One or two digits after the last dot or comma, or None."""
    match = re.search(r"\d[.,](\d{1,2})\D*$", text)
    return match[1] if match else None


def to_result(parse):
    """CORD labels as a perfect Extraction. A Field without a label is Not Printed; of several values the first counts."""

    def value(group, key):
        texts = as_list(group.get(key))
        return {"state": "read", "text": str(texts[0])} if texts else {"state": "not_printed"}

    items = [
        {name: value(item, key) for name, key in LINE.items()} | {"is_sub_item": sub, "is_voided": False}
        for item, sub in lines(parse)
    ]
    return ExtractionResult.model_validate(
        {name: {"state": "not_printed"} for name in ("merchant_name", "receipt_date", "currency_marker", "printed_rounding")}
        | {name: value(group(parse, "sub_total"), key) for name, key in SUB_TOTAL.items()}
        | {"total": value(group(parse, "total"), "total_price")}
        | {"line_items": {"state": "read", "items": items} if items else {"state": "not_printed"}}
    )


def outcome(parse, places):
    """`pass`, `fail` or `uncheckable`, as the Posting Policy combines the three rules (POL-04, POL-06)."""
    r = validate_arithmetic(normalise(to_result(parse), "IDR", {"IDR": places}))
    results = (r.line_rule, r.subtotal_rule, r.total_rule)
    if RuleResult.FAIL in results:
        return "fail"
    return "pass" if r.total_rule is RuleResult.PASS and r.subtotal_rule is not RuleResult.UNCHECKABLE else "uncheckable"


def load(split):
    with (RAW / f"{split}.jsonl").open(encoding="utf-8") as rows:
        for row in map(json.loads, rows):
            yield f"{split}/{row['row_idx']}", json.loads(row["ground_truth"])["gt_parse"]


def main():
    dev = {split: dict(load(split)) for split in ("dev_validation", "dev_train")}
    fractional = {}
    for split, receipts in dev.items():
        zero_only = 0
        for name, parse in receipts.items():
            parts = [(key, text, decimal_part(text)) for key, text in amount_texts(parse)]
            meaningful = [(key, text) for key, text, part in parts if part and int(part)]
            if meaningful:
                fractional[name] = (parse, meaningful)
            elif any(part for *_, part in parts):
                zero_only += 1
        count = sum(name in receipts for name in fractional)
        print(f"{split}: {len(receipts)} receipts, {count} with a meaningful fraction, {zero_only} with only zero decimals")

    for label, receipts in (
        ("dev_validation", dev["dev_validation"]),
        ("dev receipts with a meaningful fraction", {name: parse for name, (parse, _) in fractional.items()}),
    ):
        for places in (0, 2):
            print(f"{label}, {places} decimal places: {dict(Counter(outcome(p, places) for p in receipts.values()))}")

    print("\nReceipts with a meaningful fraction (outcome with 0 -> 2 decimal places):")
    for name, (parse, meaningful) in fractional.items():
        print(f"  {name}: {outcome(parse, 0)} -> {outcome(parse, 2)}  {meaningful}")


if __name__ == "__main__":
    main()
