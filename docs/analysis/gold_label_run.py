"""The gold-label run (#17): the ADR 2 rules on the CORD labels of the open `dev` split. No model is run.

Shay's prediction is committed (ccd6d8c). Run this once, after Shay approves it.

Usage: uv run python docs/analysis/gold_label_run.py eval/runs/gold-dev-<date>
"""

import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

from idr_fraction_check import RAW, load, outcome, to_result
from receiptlens_core.amounts import Amount
from receiptlens_core.arithmetic import normalise, validate_arithmetic
from receiptlens_core.extraction import FieldState

SPLITS = ("dev_validation", "dev_train")


def measure(parse):
    receipt = normalise(to_result(parse), "IDR")
    rules = validate_arithmetic(receipt)
    lines = receipt.line_items if isinstance(receipt.line_items, tuple) else ()
    amounts = [0 if line.line_amount is FieldState.NOT_PRINTED else line.line_amount for line in lines]
    known = [a.value if isinstance(a, Amount) else a for a in amounts if a == 0 or isinstance(a, Amount)]
    comparable = isinstance(receipt.subtotal, Amount) and len(known) == len(amounts)
    return {
        "outcome": outcome(parse, 0),
        "line_rule": rules.line_rule,
        "subtotal_rule": rules.subtotal_rule,
        "total_rule": rules.total_rule,
        "tax_treatment": rules.tax_treatment,
        "subtotal_printed": receipt.subtotal is not FieldState.NOT_PRINTED,
        # for the "8 of 66 tax-inclusive" claim in m1-decisions.md; Sub-items included, as in VAL-11
        "lines_equal_subtotal": sum(known) == receipt.subtotal.value if comparable else None,
    }


def summary(results):
    unequal = [r for r in results if r["lines_equal_subtotal"] is False]
    return {
        "receipts": len(results),
        "outcomes": Counter(r["outcome"] for r in results),
        "tax_treatment_of_passes": Counter(str(r["tax_treatment"]) for r in results if r["outcome"] == "pass"),
        "subtotal_printed": sum(r["subtotal_printed"] for r in results),
        "lines_differ_from_subtotal": Counter(f"{r['outcome']}, {r['tax_treatment']}" for r in unequal),
    }


# Self-check on made-up receipts
_added = {"menu": [{"price": "10.000"}, {"price": "14.000"}], "sub_total": {"subtotal_price": "24.000"}, "total": {"total_price": "24.000"}}
_inclusive = {"menu": [{"price": "26.400"}], "sub_total": {"subtotal_price": "24.000", "tax_price": "2.400"}, "total": {"total_price": "26.400"}}
_no_total = {"menu": [{"price": "10.000"}], "total": {}}
assert [measure(p)["outcome"] for p in (_added, _inclusive, _no_total)] == ["pass", "pass", "uncheckable"]
assert [measure(p)["lines_equal_subtotal"] for p in (_added, _inclusive, _no_total)] == [True, False, None]
assert measure(_inclusive)["tax_treatment"] == "lines_include_tax"


def main(out):
    out.mkdir(parents=True)  # fails when the run exists: a finished run is never overwritten
    results = {split: {name: measure(parse) for name, parse in load(split)} for split in SPLITS}
    with (out / "results.jsonl").open("w", encoding="utf-8", newline="\n") as file:
        for split in SPLITS:
            file.writelines(json.dumps({"receipt": name} | r) + "\n" for name, r in results[split].items())
    git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout.strip()
    run = {
        "git_sha": git("rev-parse", "HEAD"),
        "uncommitted_files": git("status", "--porcelain").splitlines(),
        "dataset_sha256": {s: hashlib.sha256((RAW / f"{s}.jsonl").read_bytes()).hexdigest() for s in SPLITS},
        **{split: summary(list(results[split].values())) for split in SPLITS},
        "dev": summary([r for split in SPLITS for r in results[split].values()]),
    }
    (out / "run.json").write_text(json.dumps(run, indent=2) + "\n", encoding="utf-8", newline="\n")
    print((out / "run.json").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
