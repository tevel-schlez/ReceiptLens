"""Check, smoke-test and run one VLM experiment on an open CORD split.

    uv run python eval/experiment.py check --config <file> --out eval/runs/<name> --prediction "<text in the journal>"
    uv run python eval/experiment.py smoke --config <file> --confirm-paid-calls
    uv run python eval/experiment.py run   --config <file> --out ... --prediction ... --confirm-paid-calls

`check` calls no model and lists everything that is missing. `smoke` makes two calls on a drawn receipt. `run` checks again,
then runs metrics.py with the pipeline and saves experiment.json in the run folder. Nothing is written and no model is
called while a check fails.

`--model` fills in a configuration whose primary_model is SET-AFTER-ADR-9. `--compiled-program` uses a compiled program.
`--repair-limit` replaces the Repair Limit. The configuration file itself is never changed.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from collections.abc import Sequence
from importlib.metadata import version
from io import BytesIO
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw
from receiptlens_ai import compiled_pipeline, pipeline
from receiptlens_ai.compiled_program import read_instructions
from receiptlens_ai.pipeline import EvaluationConfig
from receiptlens_ai.recorded_providers import ProviderNotRecorded, require_recorded
from receiptlens_core.extraction import Extracted, ExtractionRequest

import harness
import metrics

PLACEHOLDER = "SET-AFTER-ADR-9"
CONTRACT_TAG = "m2-contract"
CONTRACT = harness.ROOT / "eval/contract.yaml"
JOURNAL = harness.ROOT / "docs/journal.md"
RUNS = "eval/runs/"
LOCAL_PRICES = "LITELLM_LOCAL_MODEL_COST_MAP"
KEYS = {
    "openai": ("OPENAI_API_KEY",),
    "anthropic": ("ANTHROPIC_API_KEY",),
    "gemini": ("GEMINI_API_KEY", "GOOGLE_API_KEY"),
}


def read_config(
    path: Path, model: str | None = None, compiled_program: str | None = None, repair_limit: int | None = None
) -> EvaluationConfig:
    """The configuration of this run. Raises ValueError if it is not complete and valid."""
    settings: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    if model is not None:
        named = settings["retry"]["primary_model"]
        if named not in (PLACEHOLDER, model):
            raise ValueError(f"{path} already names the model {named}")
        settings["retry"]["primary_model"] = model
    if compiled_program is not None:
        settings["compiled_program"] = compiled_program
    if repair_limit is not None:
        settings["repair_limit"] = repair_limit
    config = EvaluationConfig.model_validate_json(json.dumps(settings))
    if config.retry.primary_model == PLACEHOLDER:
        raise ValueError(f"{path} names no model yet: give it with --model")
    if config.compiled_program is not None:
        read_instructions(Path(config.compiled_program))
    return config


def call_problems(models: Sequence[str], confirmed: bool) -> list[str]:
    """What prevents any live call to these models. optimize.py uses it too."""
    problems: list[str] = []
    for model in models:
        try:
            require_recorded(model)
        except ProviderNotRecorded as error:
            problems.append(f"approval: {error}")
        names = KEYS.get(model.partition("/")[0])
        if names is None:
            problems.append(f"credentials: the API key variable of {model!r} is not known, add it to KEYS")
        elif not any(os.environ.get(name, "").strip() for name in names):
            problems.append(f"credentials: {' or '.join(names)} is not set")
    if os.environ.get(LOCAL_PRICES, "").lower() != "true":
        problems.append(f"prices: set {LOCAL_PRICES}=true, or a price list from the internet decides the cost")
    if not confirmed:
        problems.append("approval: --confirm-paid-calls is missing")
    return problems


def _git_succeeds(*arguments: str) -> bool:
    return subprocess.run(["git", *arguments], cwd=harness.ROOT, capture_output=True, check=False).returncode == 0


def version_problems() -> list[str]:
    """The contract has to be frozen before the first full run (M2), and the Git SHA has to identify the code."""
    problems: list[str] = []
    if not _git_succeeds("merge-base", "--is-ancestor", CONTRACT_TAG, "HEAD"):
        problems.append(f"contract: the tag {CONTRACT_TAG} does not exist or is not part of this branch")
    # The folders of earlier runs may still be uncommitted. They are not code or configuration.
    changed = [line for line in harness.git("status", "--porcelain", "-uall").splitlines() if RUNS not in line]
    if changed:
        problems.append(f"code: {len(changed)} uncommitted files, so the Git SHA would not identify this run")
    return problems


def run_problems(config: EvaluationConfig, split: str, out: Path, prediction: str | None) -> list[str]:
    """What else prevents a run: the contract, the code version, the prediction, the receipts and the run folder."""
    problems = version_problems()
    stated = re.search(r"^  temperature: ([0-9.]+)", CONTRACT.read_text(encoding="utf-8"), re.MULTILINE)
    if stated is None or config.temperature != float(stated[1]):
        problems.append(f"contract: the temperature {config.temperature} is not the one in {CONTRACT.name}")
    if not prediction or prediction not in JOURNAL.read_text(encoding="utf-8"):
        problems.append("prediction: --prediction must quote the heading or sentence of the prediction in docs/journal.md")
    try:
        harness.rows(harness.RAW_DIR, split)
    except FileNotFoundError:
        problems.append(f"receipts: {split} is missing, run: python3 data/fetch_cord.py --split dev")
    except ValueError as error:
        problems.append(f"receipts: {error}")
    if out.exists():
        problems.append(f"output: {out} exists, and a run is never overwritten")
    return problems


def _create(config: EvaluationConfig, folder: Path, audit: Path) -> Path:
    """Point the pipeline to this configuration, and return the file that holds it."""
    file = folder / "config.json"
    file.write_text(json.dumps(config.model_dump(mode="json"), indent=2) + "\n", encoding="utf-8")
    os.environ["RECEIPTLENS_PIPELINE_CONFIG"] = str(file)
    os.environ["RECEIPTLENS_PIPELINE_AUDIT"] = str(audit)
    return file


LINES = ("WARUNG CONTOH", "2 NASI GORENG   48.000", "1 ES TEH         5.000", "SUBTOTAL        53.000", "TOTAL        Rp 53.000")


def drawn_receipt() -> bytes:
    image = Image.new("RGB", (864, 1296), "white")
    draw = ImageDraw.Draw(image)
    for number, line in enumerate(LINES):
        draw.text((60, 100 + 90 * number), line, fill="black", font_size=44)
    file = BytesIO()
    image.save(file, "PNG")
    return file.getvalue()


def smoke(config: EvaluationConfig) -> bool:
    """Two calls on a drawn receipt. The first can include the time in which the provider compiles the output schema."""
    passed = True
    with tempfile.TemporaryDirectory() as name:
        audit = Path(name) / "audit.jsonl"
        _create(config, Path(name), audit)
        extractor = (pipeline if config.compiled_program is None else compiled_pipeline).create()
        request = ExtractionRequest(image=drawn_receipt(), media_type="image/png")
        for number in (1, 2):
            output = extractor.extract(request)
            used = output.provenance
            print(f"call {number}: {used.latency_seconds} s, {used.input_tokens} in, {used.output_tokens} out, {used.cost_usd} USD")
            if isinstance(output, Extracted):
                total = output.raw.total.text if output.raw.total else None
                items = len(output.raw.line_items.items) if output.raw.line_items else 0
                print(f"  total {total!r}, {items} Line Items")
                passed &= total is not None and "53.000" in total and items == 2 and used.cost_usd is not None
            else:
                print(f"  failed: {output.kind}, {output.detail}")
                passed = False
        for line in audit.read_text(encoding="utf-8").splitlines():
            print("  model reported by the provider:", json.loads(line)["first_tries"][-1]["response_model"])
    print("PASS" if passed else "FAIL: do not start the run")
    return passed


def run(config: EvaluationConfig, options: argparse.Namespace) -> None:
    out: Path = options.out
    module = "receiptlens_ai.pipeline" if config.compiled_program is None else "receiptlens_ai.compiled_pipeline"
    record = {
        "configuration_file": str(options.config),
        "configuration": config.model_dump(mode="json"),
        "extractor": module,
        "split": options.split,
        "prediction": options.prediction,
        "contract_commit": harness.git("rev-parse", f"{CONTRACT_TAG}^{{commit}}"),
        "dspy": version("dspy"),
    }
    with tempfile.TemporaryDirectory() as name:
        _create(config, Path(name), out / "audit.jsonl")
        try:
            metrics.main(["--split", options.split, "--extractor", module, "--out", str(out)])
        finally:  # a run that stopped keeps its settings too
            if out.exists():
                text = json.dumps(record, indent=2, ensure_ascii=False) + "\n"
                (out / "experiment.json").write_text(text, encoding="utf-8", newline="\n")


def main(arguments: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check, smoke-test and run one VLM experiment.")
    parser.add_argument("action", choices=["check", "smoke", "run"])
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--model", help=f"the exact recorded model, for a configuration with {PLACEHOLDER}")
    parser.add_argument("--compiled-program", help="the program.json of optimize.py")
    parser.add_argument("--repair-limit", type=int)
    parser.add_argument("--split", default="dev_validation", choices=[n for n, s in harness.MANIFEST["splits"].items() if not s["sealed"]])
    parser.add_argument("--out", type=Path, help="a new folder, such as eval/runs/<name>-dev-<date>")
    parser.add_argument("--prediction", help="text that identifies the prediction in docs/journal.md")
    parser.add_argument("--confirm-paid-calls", action="store_true", help="the team approved these paid model calls")
    options = parser.parse_args(arguments)
    if options.action != "smoke" and options.out is None:
        parser.error("--out is required")

    try:
        config = read_config(options.config, options.model, options.compiled_program, options.repair_limit)
    except (OSError, ValueError, KeyError) as error:
        print(f"NOT READY\n- configuration: {error}")
        return 1

    # `check` only reports. The confirmation belongs to the command that spends money.
    categorizer = config.categorization.model if config.categorization is not None else None
    named = (config.retry.primary_model, config.retry.fallback_model, categorizer)
    models = list(dict.fromkeys(model for model in named if model is not None))
    problems = call_problems(models, confirmed=options.confirm_paid_calls or options.action == "check")
    if options.action != "smoke":
        problems += run_problems(config, options.split, options.out, options.prediction)
    if problems:
        print("\n".join(["NOT READY", *(f"- {problem}" for problem in problems)]))
        return 1
    if options.action == "check":
        print("READY")
        return 0
    if options.action == "smoke":
        return 0 if smoke(config) else 1
    run(config, options)
    return 0


if __name__ == "__main__":
    sys.exit(main())
