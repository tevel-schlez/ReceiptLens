"""What finished VLM runs used, and whether they are comparable. Calls no model.

    uv run python eval/run_report.py <run folder> [<run folder> ...]

Reads the audit file, in which every model call has its own record: first tries, Retries, Fallback, Blind Extractions and
Repair Attempts, failed or not. An unknown token count or cost is counted as unknown, never as 0.

`rules_pass` counts the Receipts whose Total Rule passes while no other rule fails or is uncheckable. This is not Auto-post
Coverage: that also needs an Expense Category and the other conditions of the Posting Policy.
"""

import json
import sys
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from math import fsum, isclose
from pathlib import Path
from typing import Any, NamedTuple, cast


class Call(NamedTuple):
    step: str
    model: str
    response_model: str | None
    output: dict[str, Any]


def read_lines(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def read_audit(run_folder: Path) -> list[dict[str, Any]]:
    """The audit records of a finished run, in the order of its predictions. Another run's file is refused."""
    if not (run_folder / "run.json").exists():
        raise ValueError(f"{run_folder} is not a finished run")
    audits = read_lines(run_folder / "audit.jsonl")
    predictions = read_lines(run_folder / "predictions.jsonl")
    if [a["image_sha256"] for a in audits] != [p["input"]["image_sha256"] for p in predictions]:
        raise ValueError(f"the audit file does not describe the Receipts of {run_folder}")
    if [a["final_output"] for a in audits] != [p["output"] for p in predictions]:
        raise ValueError(f"the audit file of {run_folder} belongs to another run on the same Receipts")
    if any(a["configuration"] != audits[0]["configuration"] for a in audits):
        raise ValueError(f"the audit file of {run_folder} has more than one configuration")
    return audits


def calls(audit: Mapping[str, Any]) -> list[Call]:
    """Every model call for one Receipt, in order."""
    found = [
        Call(
            "fallback" if t["role"] == "fallback" else "first_try" if t["number"] == 1 else "retry",
            t["model"], t["response_model"], t["output"],
        )
        for t in audit["first_tries"]
    ]  # fmt: skip
    return found + [
        Call(c["source"], c["output"]["provenance"]["model"], c["response_model"], c["output"]) for c in audit["repair_calls"]
    ]


def usage(made: Sequence[Call]) -> dict[str, Any]:
    """Sums over the known values, with the number of calls whose value is unknown."""
    used = [call.output["provenance"] for call in made]

    def known(name: str) -> list[float]:
        return [p[name] for p in used if p[name] is not None]

    return {
        "calls": len(made),
        "failed": dict(Counter(call.output["kind"] for call in made if "kind" in call.output)),
        "input_tokens": sum(known("input_tokens")),
        "output_tokens": sum(known("output_tokens")),
        "calls_with_unknown_tokens": sum(p["input_tokens"] is None or p["output_tokens"] is None for p in used),
        "cost_usd": fsum(known("cost_usd")),
        "calls_with_unknown_cost": len(used) - len(known("cost_usd")),
        "latency_seconds": fsum(known("latency_seconds")),
    }


def rules_pass(rules: Mapping[str, Any] | None) -> bool:
    if rules is None:  # the Extraction failed
        return False
    others = {rules["line_rule"], rules["subtotal_rule"]}
    return rules["total_rule"] == "pass" and others <= {"pass", "not_applicable"}


def _distinct(values: Iterable[Any]) -> list[Any]:
    return [json.loads(text) for text in sorted({json.dumps(value, sort_keys=True) for value in values})]


def report(run_folder: Path) -> dict[str, Any]:
    audits = read_audit(run_folder)
    run = json.loads((run_folder / "run.json").read_text(encoding="utf-8"))
    saved = run_folder / "metrics.json"
    metrics: dict[str, Any] = json.loads(saved.read_text(encoding="utf-8")) if saved.exists() else {}
    scores = read_lines(run_folder / "scores.jsonl")
    per_receipt = [calls(audit) for audit in audits]
    made = [call for group in per_receipt for call in group]
    total = usage(made)

    if run["cost_usd"] is not None and not isclose(run["cost_usd"], total["cost_usd"], abs_tol=1e-9):
        raise ValueError(f"{run_folder}: the calls cost {total['cost_usd']} USD, but run.json says {run['cost_usd']}")

    contexts = [call.output["provenance"]["context"] for call in made]
    failures = [call.output for call in made if "kind" in call.output]
    return {
        "run": run_folder.name,
        "git_sha": run["git_sha"],
        "split": run["split"],
        "dataset_sha256": run["dataset_sha256"],
        "configuration": audits[0]["configuration"] if audits else None,
        "models": _distinct({"requested": c.model, "reported_by_provider": c.response_model} for c in made),
        "sampling": _distinct(json.loads(context)["sampling"] for context in contexts if context),
        "prompt_versions": _distinct(c.output["provenance"]["prompt_version"] for c in made),
        "total_exact_match": run["all"],
        "overall_coverage": metrics.get("overall_coverage"),
        "auto_post": metrics.get("auto_post"),
        "latency_seconds": run["latency_seconds"],
        "mean_cost_per_receipt_usd": run["mean_cost_per_receipt_usd"],
        "receipts_with_unknown_cost": run["receipts_with_unknown_cost"],
        "usage": total,
        "usage_by_step": {
            step: usage([c for c in made if c.step == step])
            for step in ("first_try", "retry", "fallback", "blind_extraction", "repair_attempt")
        },
        "receipts": {
            "all": len(audits),
            "with_retry": sum(any(c.step == "retry" for c in group) for group in per_receipt),
            "with_fallback": sum(any(c.step == "fallback" for c in group) for group in per_receipt),
            "saved_by_retry_or_fallback": sum(len(a["first_tries"]) > 1 and "kind" not in a["first_tries"][-1]["output"] for a in audits),
            "with_a_try_that_could_not_start": sum(a["first_not_started"] is not None for a in audits),
            "with_repair_calls": sum(bool(a["repair_calls"]) for a in audits),
            "repaired": sum(a["repair_classification"] is not None for a in audits),
            "failed": sum("kind" in a["final_output"] for a in audits),
            "rules_pass": sum(rules_pass(a["final_rule_results"]) for a in audits),
        },
        "rules_pass_with_wrong_total": [
            s["receipt"] for a, s in zip(audits, scores, strict=True) if rules_pass(a["final_rule_results"]) and s["outcome"] == "wrong"
        ],
        "failure_details": dict(Counter(f"{f['kind']}: {f['detail'][:80]}" for f in failures)),
        "output_tokens_max": max((c.output["provenance"]["output_tokens"] or 0 for c in made), default=0),
    }


def _flat(value: Any, prefix: str = "") -> dict[str, Any]:
    if not isinstance(value, dict):
        return {prefix: value}
    return {k: v for name, part in cast(dict[str, Any], value).items() for k, v in _flat(part, f"{prefix}.{name}".strip(".")).items()}


def differences(reports: Sequence[Mapping[str, Any]]) -> dict[str, list[Any]]:
    """The conditions in which the runs differ, with the value of each run. In a fair comparison only what is tested differs."""
    conditions = [
        _flat({name: r[name] for name in ("git_sha", "split", "dataset_sha256", "sampling", "configuration")}) for r in reports
    ]
    names = dict.fromkeys(name for run in conditions for name in run)
    values = {name: [run.get(name) for run in conditions] for name in names}
    return {name: found for name, found in values.items() if any(value != found[0] for value in found)}


def main(arguments: Sequence[str]) -> None:
    if not arguments:
        raise SystemExit("usage: run_report.py <run folder> [<run folder> ...]")
    reports = [report(Path(folder)) for folder in arguments]
    print(json.dumps({"differences": differences(reports), "runs": reports}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
