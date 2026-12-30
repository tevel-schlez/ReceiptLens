"""The Repair Limit sweep of ADR 10, from the saved answers of one run. Calls no model.

    uv run python eval/repair_sweep.py <run folder>

The Repair Loop makes its calls one after the other. The next trigger and the switch to Repair Attempts depend only on the
calls so far, never on how many are left. So a smaller limit only cuts off the later calls. The real Repair Loop runs again
with the limits 0 to L and gets the saved answers. At limit L the result must equal the saved one, or the sweep is refused.

What this does not show:
- What a new live run at a smaller limit would give. Its answers can differ, even at temperature 0.
- Another switching threshold, `min_occurrences`, prompt or model. They change which calls are made, so they need a run.
- A measured latency. It is the latency of the run without the later calls.
- Auto-post figures. They need Expense Categories.
"""

import json
import math
import sys
from collections.abc import Mapping, Sequence
from dataclasses import asdict
from pathlib import Path
from typing import Any, NamedTuple

from receiptlens_ai.pipeline import EvaluationConfig, check_settings, switch_policy
from receiptlens_ai.repair import RepairLimit, run_repair_loop, validate_extraction
from receiptlens_ai.retry_fallback import FailedCall, FailurePolicy, SingleCallResult, StartGate
from receiptlens_ai.vlm_extractor import VLMExtractor
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorDescriptor,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    RepairRequest,
    validate_raw,
)

import harness
from field_f1 import field_level_f1
from run_report import calls, read_audit, rules_pass, usage


def _output(saved: Mapping[str, Any]) -> ExtractorOutput:
    return (ExtractorFailure if "kind" in saved else Extracted).model_validate(saved)


class SavedAnswers(VLMExtractor):
    """Gives the saved answers of the repair calls in order. It has no model, so it cannot make a call."""

    def __init__(self, saved_calls: Sequence[Mapping[str, Any]]) -> None:
        self._saved = list(saved_calls)
        self._next = 0

    @property
    def descriptor(self) -> ExtractorDescriptor:
        return ExtractorDescriptor(
            extractor_id="vlm:saved", version="1", declared_fields=frozenset(FieldName), supports_repair_attempts=True
        )

    def _answer(self, source: str, trigger: Mapping[str, Any] | None) -> SingleCallResult:
        if self._next == len(self._saved):
            raise ValueError("the Repair Loop asks for a call that the run did not make")
        saved = self._saved[self._next]
        self._next += 1
        if (saved["source"], saved["trigger"]) != (source, trigger):
            raise ValueError(f"the Repair Loop asks for another call than call {saved['number']} of the run")
        output = _output(saved["output"])
        if isinstance(output, ExtractorFailure):
            # The run made another call after this one, or it stopped here.
            more = self._next < len(self._saved)
            return FailedCall(failure=output, policy=FailurePolicy(more, False, False))
        return output

    def extract_once(self, request: ExtractionRequest, gate: StartGate | None = None) -> SingleCallResult:
        return self._answer("blind_extraction", None)

    def repair_once(self, request: RepairRequest) -> SingleCallResult:
        return self._answer("repair_attempt", request.trigger.model_dump(mode="json"))


class Replayed(NamedTuple):
    output: ExtractorOutput
    repair_calls: int
    rules: Mapping[str, Any] | None
    classification: str | None


def replay(audit: Mapping[str, Any], config: EvaluationConfig, limit: int) -> Replayed:
    """What the pipeline returns for this Receipt with this Repair Limit."""
    first = _output(audit["first_tries"][-1]["output"])
    if isinstance(first, ExtractorFailure):
        return Replayed(first, 0, None, None)
    extractor = SavedAnswers(audit["repair_calls"])
    settings = check_settings(config)
    result = run_repair_loop(
        extractor=extractor,
        request=ExtractionRequest(image=b"", media_type=audit["media_type"]),
        first=validate_extraction(first.raw, extractor.descriptor, settings),
        settings=settings,
        repair_limit=RepairLimit(limit),
        blind_enabled=config.blind_enabled,
        repair_enabled=config.repair_enabled,
        min_occurrences=config.min_occurrences,
        max_candidates_per_field=config.max_candidates_per_field,
        switch_policy=switch_policy(config),
    )
    raw = validate_raw(result.current.extraction.model_dump(mode="json"), extractor.descriptor)
    output = Extracted(raw=raw, provenance=first.provenance)
    return Replayed(output, len(result.calls), asdict(result.current.arithmetic), result.classification)


def _require_same(receipt: str, audit: Mapping[str, Any], replayed: Replayed) -> None:
    raw = replayed.output.raw.model_dump(mode="json") if isinstance(replayed.output, Extracted) else None
    if (raw, replayed.repair_calls, replayed.classification) != (
        audit["final_output"].get("raw"), len(audit["repair_calls"]), audit["repair_classification"]
    ):  # fmt: skip
        raise ValueError(f"{receipt}: the saved answers do not give the saved result, so the repair rules have changed")


def _p95(values: Sequence[float]) -> float | None:
    return sorted(values)[math.ceil(0.95 * len(values)) - 1] if values else None


def sweep(run_folder: Path, raw_dir: Path) -> dict[str, Any]:
    audits = read_audit(run_folder)
    run = json.loads((run_folder / "run.json").read_text(encoding="utf-8"))
    config = EvaluationConfig.model_validate_json(json.dumps(audits[0]["configuration"]))
    if config.categorization is not None:
        # calls() does not hold the categorizer calls, so the costs would be too low without a notice.
        raise ValueError(f"{run_folder} used the categorizer, and the sweep does not count its cost yet")
    receipts = list(harness.saved_outputs(run_folder))
    labels = harness.gold_labels(raw_dir, run["split"])
    totals = harness.gold_totals(raw_dir, run["split"])

    limits: list[dict[str, Any]] = []
    before: dict[str, str] = {}
    first: dict[str, str] = {}
    for limit in range(config.repair_limit + 1):
        replayed = {r: replay(audit, config, limit) for r, audit in zip(receipts, audits, strict=True)}
        if limit == config.repair_limit:
            for receipt, audit in zip(receipts, audits, strict=True):
                _require_same(receipt, audit, replayed[receipt])
        outcomes = {r: harness.outcome(result.output, totals[r]) for r, result in replayed.items()}
        first = first or outcomes
        before = before or outcomes

        made = [calls(a)[: len(a["first_tries"]) + replayed[r].repair_calls] for r, a in zip(receipts, audits, strict=True)]
        left_out = [usage(calls(a)[len(kept):])["latency_seconds"] for a, kept in zip(audits, made, strict=True)]
        latencies = [
            a["final_output"]["provenance"]["latency_seconds"] - later for a, later in zip(audits, left_out, strict=True)
        ]
        used = usage([call for group in made for call in group])
        known = used["calls_with_unknown_cost"] == 0
        limits.append({
            "repair_limit": limit,
            "total_exact_match": harness.summary(list(outcomes.values())),
            "became_correct": [r for r in receipts if outcomes[r] == "correct" != before[r]],
            "stopped_being_correct": [r for r in receipts if before[r] == "correct" != outcomes[r]],
            "rescued_against_no_repair": sum(outcomes[r] == "correct" != first[r] for r in receipts),
            "broken_against_no_repair": sum(first[r] == "correct" != outcomes[r] for r in receipts),
            "repaired": sum(result.classification is not None for result in replayed.values()),
            "rules_pass": sum(rules_pass(result.rules) for result in replayed.values()),
            "rules_pass_with_wrong_total": sum(rules_pass(x.rules) and outcomes[r] == "wrong" for r, x in replayed.items()),
            "field_level_f1": field_level_f1({r: x.output for r, x in replayed.items()}, labels),
            "repair_calls": sum(result.repair_calls for result in replayed.values()),
            "usage": used,
            "mean_cost_per_receipt_usd": used["cost_usd"] / len(receipts) if known else None,
            "latency_p95_seconds": _p95(latencies),
        })
        before = outcomes

    return {
        "run": run_folder.name,
        "split": run["split"],
        "configuration": audits[0]["configuration"],
        # The proposed rule of ADR 10: after this limit, no further call made a wrong total correct.
        "smallest_limit_without_a_later_rescue": max((x["repair_limit"] for x in limits if x["became_correct"]), default=0),
        "limits": limits,
    }


def main(arguments: Sequence[str]) -> None:
    if len(arguments) != 1:
        raise SystemExit("usage: repair_sweep.py <run folder>")
    print(json.dumps(sweep(Path(arguments[0]), harness.RAW_DIR), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
