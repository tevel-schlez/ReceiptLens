# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false, reportUnknownVariableType=false
"""Compile the Extraction program with GEPA. This makes paid model calls.

    uv run python eval/optimize.py --model <recorded model> --out artifacts/<name> --confirm-paid-calls

GEPA rewrites the instructions and adds no examples. Examples would put another Receipt into every model request, which
EXT-08 forbids, so BootstrapFewShot and MIPROv2 with examples do not fit.

Only the fixed slice of eval/optimizer_slice.json is read (ADR 7): 70 receipts to learn from and 30 to choose between
candidates. The metric is Total Exact Match with the comparison of the harness. The feedback names the labelled total,
which only the optimizer sees. It never reaches a request of the pipeline.

The output folder gets `program.json`, saved by DSPy, and `optimization.json`, with the cost and both instructions.
"""

import argparse
import base64
import json
import random
import re
from collections.abc import Sequence
from datetime import UTC, datetime
from pathlib import Path
from time import perf_counter
from typing import Any, cast

import dspy
import harness
from dspy.teleprompt.gepa import InstructionProposer
from experiment import call_problems, version_problems
from receiptlens_ai.image_privacy import without_metadata
from receiptlens_ai.modules import ExtractionModule
from receiptlens_ai.recorded_providers import require_recorded
from receiptlens_ai.signatures import signature_version
from receiptlens_ai.telemetry import read_model_usage
from receiptlens_core.extraction import Extracted, ExtractorDescriptor, FieldName, Provenance, validate_raw

SLICE = harness.ROOT / "eval/optimizer_slice.json"
SPLIT = "dev_train"
SEED = 202701
VALIDATION_COUNT = 30

RULES_TO_KEEP = """\
Keep every existing rule about copying, states, Line Items and Fields. You may make them clearer or add to them.
Never tell the model to calculate, correct, convert or guess a value, or to make the amounts agree.
Never mention a value, shop name or detail of a specific receipt from the examples."""

_DESCRIPTOR = ExtractorDescriptor(
    extractor_id="vlm:optimizer", version="1", declared_fields=frozenset(FieldName), supports_repair_attempts=False
)


def total_metric(
    gold: Any, pred: Any, trace: Any = None, pred_name: str | None = None, pred_trace: Any = None
) -> dspy.Prediction:
    """Total Exact Match as 1 or 0, with a sentence that tells the optimizer what went wrong."""
    label = cast(str, gold.total)
    try:
        raw = validate_raw(cast(object, pred.raw_extraction), _DESCRIPTOR)
    except (ValueError, AttributeError):
        return dspy.Prediction(score=0.0, feedback="The answer does not fit the output schema.")

    output = Extracted(raw=raw, provenance=Provenance(extractor_id="vlm:optimizer", version="1", latency_seconds=0))
    result = harness.outcome(output, label)
    if result == "correct":
        return dspy.Prediction(score=1.0, feedback="The total is correct.")
    return dspy.Prediction(score=0.0, feedback=f"The total is not correct ({result}). The receipt prints {label!r}.")


def examples(raw_dir: Path) -> tuple[list[dspy.Example], list[dspy.Example], list[str]]:
    """(training, validation, labelled totals). Receipts of the slice without a labelled total are left out."""
    indices = json.loads(SLICE.read_text(encoding="utf-8"))["indices"]
    chosen = {f"{SPLIT}/{index}" for index in indices}
    totals = {receipt: total for receipt, total in harness.gold_totals(raw_dir, SPLIT).items() if receipt in chosen}
    if missing := chosen - totals.keys():
        raise ValueError(f"The slice has receipts that are not in the dataset: {sorted(missing)}")

    found: list[dspy.Example] = []
    for receipt, image in harness.images(raw_dir, SPLIT):
        if receipt not in chosen or (total := totals[receipt]) is None:
            continue
        kind = harness.media_type(receipt, image)
        encoded = base64.b64encode(without_metadata(image, kind)).decode("ascii")  # as the extractor sends it
        picture = dspy.Image(url=f"data:{kind};base64,{encoded}")
        found.append(dspy.Example(image=picture, total=total).with_inputs("image"))
    random.Random(SEED).shuffle(found)
    return found[VALIDATION_COUNT:], found[:VALIDATION_COUNT], [total for total in totals.values() if total]


def copied_totals(instructions: str, totals: Sequence[str]) -> list[str]:
    """Labelled totals of at least 5 digits that the instructions repeat: a sign of memorised receipts."""
    numbers = {re.sub(r"\D", "", number) for number in re.findall(r"\d[\d.,]*", instructions)}
    return sorted({total for total in totals if len(digits := re.sub(r"\D", "", total)) >= 5 and digits in numbers})


def spent(lms: Sequence[dspy.LM]) -> tuple[float, int, int]:
    """(known cost, calls with an answer, those of them with an unknown cost)."""
    costs = [read_model_usage(cast(dict[str, object], entry)).cost_usd for lm in lms for entry in cast(list[object], lm.history)]
    known = [cost for cost in costs if cost is not None]
    return sum(known), len(costs), len(costs) - len(known)


def optimize(model: str, out: Path, raw_dir: Path, max_calls: int, max_cost: float, threads: int) -> dict[str, Any]:
    recorded = require_recorded(model)
    out.mkdir(parents=True)  # fails if the folder exists, before anything is paid
    train, validation, totals = examples(raw_dir)

    def model_with(temperature: float) -> dspy.LM:
        return dspy.LM(
            model=model, api_base=recorded.endpoint, temperature=temperature, cache=False, num_retries=2, timeout=60, store=False
        )

    task, reflection = model_with(0.0), model_with(1.0)

    def over_budget(_state: object) -> bool:
        cost, _, unknown = spent([task, reflection])
        return cost >= max_cost or unknown > 0  # an unknown cost cannot be limited

    student = ExtractionModule()
    start = perf_counter()
    with dspy.context(lm=task, adapter=dspy.JSONAdapter(), disable_history=False, max_history_size=100_000):
        optimizer = dspy.GEPA(
            metric=cast(Any, total_metric),
            max_metric_calls=max_calls,
            reflection_lm=reflection,
            instruction_proposer=InstructionProposer(additional_instructions=RULES_TO_KEEP),
            add_format_failure_as_feedback=True,
            num_threads=threads,
            track_stats=True,
            seed=SEED,
            gepa_kwargs={"stop_callbacks": over_budget},
        )
        compiled = cast(Any, optimizer.compile(student, trainset=train, valset=validation))

    before = student.signature.instructions
    after = cast(str, compiled.predict.signature.instructions)
    compiled.save(str(out / "program.json"))
    cost, calls, unknown = spent([task, reflection])
    record: dict[str, Any] = {
        "created": datetime.now(UTC).isoformat(timespec="seconds"),
        "optimizer": "GEPA",
        "dspy": dspy.__version__,
        "model": model,
        "reflection_model": model,
        "temperature": {"task": 0.0, "reflection": 1.0},
        "seed": SEED,
        "git_sha": harness.git("rev-parse", "HEAD"),
        "uncommitted_changes": bool(harness.git("status", "--porcelain")),
        "slice": {"file": "eval/optimizer_slice.json", "training": len(train), "validation": len(validation)},
        "max_metric_calls": max_calls,
        "max_cost_usd": max_cost,
        "answered_calls": calls,
        "cost_usd": None if unknown else cost,
        "calls_with_unknown_cost": unknown,
        "seconds": perf_counter() - start,
        "validation_scores": list(compiled.detailed_results.val_aggregate_scores),
        "changed": after != before,
        "prompt_version": {"before": signature_version(student.signature), "after": signature_version(compiled.predict.signature)},
        "labelled_totals_in_instructions": copied_totals(after, totals),
        "instructions": {"before": before, "after": after},
    }
    (out / "optimization.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return record


def main(arguments: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Compile the Extraction program with GEPA. This makes paid model calls.")
    parser.add_argument("--model", required=True, help="a model that ADR 14 records, such as openai/<dated model>")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--max-calls", type=int, default=250, help="stop after about this many scored Extractions")
    parser.add_argument("--max-cost", type=float, default=5.0, help="stop when about this many USD are spent")
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--confirm-paid-calls", action="store_true", help="the team approved these paid model calls")
    options = parser.parse_args(arguments)
    if problems := call_problems([options.model], options.confirm_paid_calls) + version_problems():
        raise SystemExit("\n".join(["NOT READY", *(f"- {problem}" for problem in problems)]))
    record = optimize(options.model, options.out, harness.RAW_DIR, options.max_calls, options.max_cost, options.threads)
    print(json.dumps({name: value for name, value in record.items() if name != "instructions"}, indent=2))
    if record["labelled_totals_in_instructions"]:
        raise SystemExit("The instructions repeat labelled totals. Do not use this program.")


if __name__ == "__main__":
    main()
