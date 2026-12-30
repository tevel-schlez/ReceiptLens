"""The complete experiment workflow against a fake model server on this computer. No live model and no CORD data."""

import base64
import json
import random
import re
import subprocess
import threading
from collections import Counter
from collections.abc import Callable, Iterator, Sequence
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from pathlib import Path
from typing import Any

import pytest
from PIL import Image
from receiptlens_ai import compiled_pipeline, recorded_providers
from receiptlens_ai.modules import ExtractionModule
from receiptlens_ai.recorded_providers import RecordedProvider
from receiptlens_core.extraction import ExtractionRequest, ExtractorDescriptor, ExtractorFailure, FieldName, Provenance

import compare
import experiment
import harness
import metrics
import optimize
import repair_sweep
import run_report
from test_harness import dataset

GPT, HAIKU = "openai/gpt-5.4-mini-2026-03-17", "anthropic/claude-haiku-4-5-20251001"
CONFIGS = harness.ROOT / "eval/experiments"
ARMS = {
    "none": CONFIGS / "repair-loop/arm-0-no-repair.json",
    "attempts": CONFIGS / "repair-loop/arm-1-repair-attempts.json",
    "blind": CONFIGS / "repair-loop/arm-2-blind-extractions.json",
    "both": CONFIGS / "repair-loop/arm-3-both.json",
}
PREDICTION = "Prediction: the test model reads every total"


def read(text: str) -> dict[str, str]:
    return {"state": "read", "text": text}


def answer(total: str, line_amount: str = "35.000") -> str:
    """One line of 1 x 35.000. Only a total and a line amount of 35.000 pass the rules."""
    fields: dict[str, Any] = {name.value: {"state": "not_printed"} for name in FieldName}
    line = {
        "description": read("Coffee"), "quantity": read("1"), "unit_price": read("35.000"),
        "line_discount": {"state": "not_printed"}, "line_amount": read(line_amount), "is_sub_item": False, "is_voided": False,
    }  # fmt: skip
    fields |= {"line_items": {"state": "read", "items": [line]}, "subtotal": read("35.000"), "total": read(total)}
    return json.dumps({"raw_extraction": fields})


GOOD, BAD, INVALID = answer("35.000"), answer("36.000"), json.dumps({"raw_extraction": {}})
Answers = Sequence[str | int]  # per call for one Receipt: an answer or an HTTP status. The last one repeats


class Server(ThreadingHTTPServer):
    daemon_threads = True
    answers: dict[int, Answers]

    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), _Handler)
        self.answers = {}
        self.made: Counter[int] = Counter()
        self.requests: list[dict[str, Any]] = []


class _Handler(BaseHTTPRequestHandler):
    """Speaks the formats of OpenAI and Anthropic. The shade of the image says which Receipt it is."""

    def do_POST(self) -> None:
        server = self.server
        assert isinstance(server, Server)
        text = self.rfile.read(int(self.headers["Content-Length"])).decode()
        request = json.loads(text)
        server.requests.append(request)
        found = re.search(r"iVBOR[A-Za-z0-9+/=]+", text)
        assert found is not None
        shade = Image.open(BytesIO(base64.b64decode(found[0]))).convert("L").getpixel((0, 0))
        assert isinstance(shade, int)
        answers = server.answers.get(shade, [GOOD])
        content = answers[min(server.made[shade], len(answers) - 1)]
        server.made[shade] += 1
        status = content if isinstance(content, int) else 200
        usage = {"input_tokens": 1000, "output_tokens": 100, "total_tokens": 1100}
        body: dict[str, Any]
        if status != 200:
            body = {"error": {"message": "failed", "code": "", "type": "api_error"}}
        elif "messages" in self.path:
            body = {
                "id": "m", "type": "message", "role": "assistant", "model": request["model"], "stop_reason": "end_turn",
                "content": [{"type": "text", "text": content}],
                # DSPy leaves out the input tokens without these two, which the real API sends.
                "usage": usage | {"cache_creation_input_tokens": 0, "cache_read_input_tokens": 0},
            }  # fmt: skip
        else:
            parts: list[dict[str, Any]] = [{"type": "output_text", "text": content, "annotations": []}]
            message: dict[str, Any] = {"type": "message", "id": "m", "role": "assistant", "status": "completed", "content": parts}
            body = {
                "id": "r", "object": "response", "model": request["model"], "status": "completed", "output": [message],
                "usage": usage,
            }  # fmt: skip
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format: str, *args: object) -> None:
        pass


@pytest.fixture
def server(monkeypatch: pytest.MonkeyPatch) -> Iterator[Server]:
    fake = Server()
    thread = threading.Thread(target=fake.serve_forever, daemon=True)
    thread.start()
    entries = tuple(
        RecordedProvider("test", model, f"http://127.0.0.1:{fake.server_port}/v1", False, "0 days", "test")
        for model in (GPT, HAIKU)
    )
    monkeypatch.setattr(recorded_providers, "RECORDED_PROVIDERS", entries)

    def price(*_: object, **__: object) -> tuple[float, dict[str, str]]:
        return 0.01, {"kind": "stub"}

    monkeypatch.setattr("dspy.clients.costs.estimate_cost", price)
    yield fake
    fake.shutdown()
    fake.server_close()
    thread.join()


def git(repository: Path, *arguments: str) -> None:
    identity = ["-c", "user.name=test", "-c", "user.email=test@example.com", "-c", "commit.gpgsign=false"]
    subprocess.run(["git", *identity, *arguments], cwd=repository, check=True, capture_output=True)


@pytest.fixture
def ready(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A committed repository with the contract tag, the prediction and the receipts, and an environment with both keys."""
    repository = tmp_path / "repository"
    (repository / "eval/runs").mkdir(parents=True)
    contract, journal = repository / "contract.yaml", repository / "journal.md"
    contract.write_text("conditions:\n  temperature: 0.0\n", encoding="utf-8")
    journal.write_text(f"## Entry\n\n{PREDICTION}\n", encoding="utf-8")
    git(repository, "init", "-q")
    git(repository, "add", "-A")
    git(repository, "commit", "-q", "-m", "test")
    git(repository, "tag", experiment.CONTRACT_TAG)
    monkeypatch.setattr(harness, "ROOT", repository)
    monkeypatch.setattr(experiment, "CONTRACT", contract)
    monkeypatch.setattr(experiment, "JOURNAL", journal)
    for name in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY"):
        monkeypatch.setenv(name, "test-key")
    monkeypatch.setenv(experiment.LOCAL_PRICES, "true")
    for name in ("RECEIPTLENS_PIPELINE_CONFIG", "RECEIPTLENS_PIPELINE_AUDIT"):
        monkeypatch.setenv(name, "")  # so that the values of a run are undone after the test
    return repository


@pytest.fixture
def receipts(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Callable[[Server, Sequence[Answers]], None]:
    """One Receipt for each list of answers. The labelled total is always 35.000."""

    def write(server: Server, answers: Sequence[Answers]) -> None:
        server.answers = dict(enumerate(answers))
        images: list[tuple[str | bytes, str | None]] = []
        for shade in server.answers:
            file = BytesIO()
            Image.new("L", (4, 4), shade).save(file, "PNG")
            images.append((file.getvalue(), "35.000"))
        monkeypatch.setattr(harness, "RAW_DIR", dataset(tmp_path / "raw", images))

    return write


Receipts = Callable[[Server, Sequence[Answers]], None]


def run(server: Server, repository: Path, name: str, config: Path, *options: str) -> Path:
    server.made.clear()
    out = repository / "eval/runs" / name
    arguments = ["run", "--config", str(config), "--out", str(out), "--prediction", PREDICTION, "--confirm-paid-calls"]
    assert experiment.main([*arguments, *options]) == 0
    return out


def load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


# Every way in which repair can go: not needed, call 1, call 3, a failed First Extraction, a failed repair call that permits
# another one, one that does not, an invalid answer, and a total that is never repaired.
MIXED: list[Answers] = [[GOOD], [BAD, GOOD], [BAD, BAD, BAD, GOOD], [500], [BAD, 500, GOOD], [BAD, 401], [INVALID], [BAD]]


def many_faults() -> list[Answers]:
    """Receipts with several triggers at once, and random answers. The seed is fixed, so every run gets the same ones."""
    both, line = answer("36.000", "34.000"), answer("35.000", "34.000")
    pool: list[str | int] = [GOOD, BAD, both, line, answer("37.000"), INVALID, 500]
    chosen = random.Random(202701)
    return [[both], [both, line, BAD, GOOD], *([both, *chosen.choices(pool, k=4)] for _ in range(22))]


# The refusals


def test_a_run_that_is_not_ready_lists_everything_and_does_nothing(
    server: Server, ready: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(recorded_providers, "RECORDED_PROVIDERS", ())
    monkeypatch.delenv("OPENAI_API_KEY")
    monkeypatch.delenv(experiment.LOCAL_PRICES)
    monkeypatch.setattr(harness, "RAW_DIR", tmp_path / "missing")
    git(ready, "tag", "-d", experiment.CONTRACT_TAG)
    (ready / "code.py").write_text("changed", encoding="utf-8")
    (ready / "contract.yaml").write_text("conditions:\n  temperature: 0.5\n", encoding="utf-8")
    out = ready / "eval/runs/new"

    assert experiment.main(["run", "--config", str(ARMS["none"]), "--model", GPT, "--out", str(out)]) == 1

    printed = capsys.readouterr().out
    for problem in ("EXT-09", "OPENAI_API_KEY", experiment.LOCAL_PRICES, "--confirm-paid-calls", experiment.CONTRACT_TAG,
                    "temperature", "2 uncommitted files", "--prediction", "dev_validation is missing"):  # fmt: skip
        assert problem in printed
    assert not out.exists()
    assert server.requests == []


@pytest.mark.parametrize("action", ["check", "smoke", "run"])
def test_a_configuration_without_a_model_is_refused(
    server: Server, ready: Path, capsys: pytest.CaptureFixture[str], action: str
) -> None:
    arguments = [action, "--config", str(ARMS["both"]), "--out", str(ready / "eval/runs/new"), "--confirm-paid-calls"]
    assert experiment.main(arguments) == 1
    assert "--model" in capsys.readouterr().out
    assert server.requests == []


@pytest.mark.parametrize(
    "options", [["--model", HAIKU], ["--compiled-program", "missing.json"], ["--config", "missing.json"]],
    ids=["another model", "no program", "no file"],
)
def test_a_wrong_configuration_is_refused(ready: Path, capsys: pytest.CaptureFixture[str], options: list[str]) -> None:
    arguments = ["check", "--config", str(CONFIGS / "adr-0009/gpt-5.4-mini.json"), "--out", "new", *options]
    assert experiment.main(arguments) == 1
    assert "configuration:" in capsys.readouterr().out


def test_check_and_smoke(server: Server, ready: Path, receipts: Receipts, capsys: pytest.CaptureFixture[str]) -> None:
    receipts(server, [[GOOD]])
    config = str(CONFIGS / "adr-0009/gpt-5.4-mini.json")
    assert experiment.main(["check", "--config", config, "--out", str(ready / "new"), "--prediction", PREDICTION]) == 0
    assert capsys.readouterr().out == "READY\n"
    assert server.requests == []

    assert experiment.main(["smoke", "--config", config]) == 1  # not confirmed
    assert server.requests == []

    drawn = json.loads(GOOD)
    drawn["raw_extraction"]["total"] = read("Rp 53.000")
    drawn["raw_extraction"]["line_items"]["items"] *= 2
    for content, code in ((json.dumps(drawn), 0), (GOOD, 1), (400, 1)):
        server.answers = {255: [content]}  # the drawn receipt has a white corner
        assert experiment.main(["smoke", "--config", config, "--confirm-paid-calls"]) == code
    assert len(server.requests) == 6
    assert "model reported by the provider: gpt-5.4-mini-2026-03-17" in capsys.readouterr().out


def test_the_optimizer_has_the_same_guards(
    server: Server, ready: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    git(ready, "tag", "-d", experiment.CONTRACT_TAG)
    with pytest.raises(SystemExit, match=r"(?s)--confirm-paid-calls.*m2-contract"):
        optimize.main(["--model", GPT, "--out", str(tmp_path / "artifact")])
    assert server.requests == []
    assert not (tmp_path / "artifact").exists()


# Comparable runs


def test_the_configurations_of_all_candidates_differ_only_in_the_model() -> None:
    found = [load(file) for file in sorted((CONFIGS / "adr-0009").glob("*.json"))]
    models = {config["retry"].pop("primary_model") for config in found}
    assert models == {GPT, HAIKU, "gemini/gemini-3.1-flash-lite"}
    assert all(config == found[0] for config in found)


def test_the_candidates_run_under_equal_conditions_and_against_the_baseline(
    server: Server, ready: Path, receipts: Receipts
) -> None:
    receipts(server, MIXED)
    names = ("gpt-5.4-mini", "claude-haiku-4.5")
    folders = [run(server, ready, name, CONFIGS / f"adr-0009/{name}.json") for name in names]

    reports = [run_report.report(folder) for folder in folders]
    assert run_report.differences(reports) == {"configuration.retry.primary_model": [GPT, HAIKU]}
    for found, model in zip(reports, (GPT, HAIKU), strict=True):
        reported = [m["reported_by_provider"] for m in found["models"] if m["requested"] == model]
        assert len(found["models"]) == len(reported) == 2
        assert set(reported) == {model.partition("/")[2], None}  # None: the failed call
        assert [s["temperature"] for s in found["sampling"]] == [0.0]
        assert found["total_exact_match"]["correct"] == 1
        assert found["usage"]["calls"] == len(MIXED)
    assert {request["temperature"] for request in server.requests} == {0.0}

    saved = load(folders[0] / "experiment.json")
    assert saved["configuration"] == reports[0]["configuration"]
    assert saved["prediction"] == PREDICTION
    assert load(folders[0] / "run.json")["git_sha"] == saved["contract_commit"]

    class Baseline:
        descriptor = ExtractorDescriptor(
            extractor_id="baseline:test", version="1", declared_fields=frozenset({FieldName.TOTAL}), supports_repair_attempts=False
        )

        def extract(self, request: ExtractionRequest) -> ExtractorFailure:
            provenance = Provenance(extractor_id="baseline:test", version="1", latency_seconds=0, cost_usd=0)
            return ExtractorFailure(kind="error", detail="", provenance=provenance)

    old = ready / "eval/runs/baseline"
    harness.run(Baseline(), "dev_validation", harness.RAW_DIR, old)
    result = compare.compare(old, folders[0], harness.RAW_DIR)
    assert len(result["total_exact_match"]["became_correct"]) == 1


def test_the_four_repair_configurations_differ_only_in_the_repair_loop(
    server: Server, ready: Path, receipts: Receipts
) -> None:
    receipts(server, MIXED)
    reports = {arm: run_report.report(run(server, ready, arm, file, "--model", GPT)) for arm, file in ARMS.items()}

    assert set(run_report.differences(list(reports.values()))) == {
        f"configuration.{name}" for name in ("repair_limit", "blind_enabled", "repair_enabled", "blind_tries_before_repair")
    }
    made = {arm: {step: used["calls"] for step, used in r["usage_by_step"].items() if used["calls"]} for arm, r in reports.items()}
    assert made["none"] == {"first_try": 8}
    assert set(made["attempts"]) == {"first_try", "repair_attempt"}
    assert set(made["blind"]) == {"first_try", "blind_extraction"}
    assert set(made["both"]) == {"first_try", "blind_extraction", "repair_attempt"}
    assert {arm: r["total_exact_match"]["correct"] for arm, r in reports.items()} == {"none": 1, "attempts": 4, "blind": 4, "both": 4}


def test_a_compiled_program_uses_its_own_entry_point(
    server: Server, ready: Path, receipts: Receipts, monkeypatch: pytest.MonkeyPatch
) -> None:
    receipts(server, [[GOOD]])
    monkeypatch.setattr(compiled_pipeline, "SEEN", frozenset[str]())
    program = ready / "program.json"
    ExtractionModule("COMPILED TEXT").save(str(program))  # pyright: ignore[reportUnknownMemberType]
    git(ready, "add", "-A")
    git(ready, "commit", "-q", "-m", "program")

    out = run(server, ready, "compiled", CONFIGS / "adr-0009/gpt-5.4-mini.json", "--compiled-program", str(program))

    assert load(out / "experiment.json")["extractor"] == "receiptlens_ai.compiled_pipeline"
    assert "COMPILED TEXT" in json.dumps(server.requests)


# Accounting


def test_failed_calls_retries_and_the_fallback_are_counted(
    server: Server, ready: Path, receipts: Receipts, tmp_path: Path
) -> None:
    settings = load(CONFIGS / "adr-0009/gpt-5.4-mini.json")
    settings["retry"] |= {"max_extraction_tries": 3, "max_primary_tries": 2, "fallback_model": HAIKU}
    config = tmp_path / "config.json"
    config.write_text(json.dumps(settings), encoding="utf-8")
    receipts(server, [[GOOD], [500, GOOD], [500, 500, GOOD], [500]])

    found = run_report.report(run(server, ready, "retries", config))

    steps = found["usage_by_step"]
    assert {step: used["calls"] for step, used in steps.items()} == {
        "first_try": 4, "retry": 3, "fallback": 2, "blind_extraction": 0, "repair_attempt": 0
    }  # fmt: skip
    assert found["usage"]["calls"] == len(server.requests) == 9
    assert found["usage"]["failed"] == {"error": 6}
    # A failed request reports no usage. It is unknown, and not free.
    assert found["usage"]["calls_with_unknown_cost"] == found["usage"]["calls_with_unknown_tokens"] == 6
    assert found["usage"]["cost_usd"] == pytest.approx(0.03)  # pyright: ignore[reportUnknownMemberType]
    assert (found["usage"]["input_tokens"], found["usage"]["output_tokens"]) == (3000, 300)
    assert found["receipts_with_unknown_cost"] == 3
    assert found["receipts"] == {
        "all": 4, "with_retry": 3, "with_fallback": 2, "saved_by_retry_or_fallback": 2, "with_a_try_that_could_not_start": 0,
        "with_repair_calls": 0, "repaired": 0, "failed": 1, "rules_pass": 3,
    }  # fmt: skip


def test_the_report_refuses_calls_that_do_not_add_up(server: Server, ready: Path, receipts: Receipts) -> None:
    receipts(server, [[GOOD]])
    out = run(server, ready, "run", CONFIGS / "adr-0009/gpt-5.4-mini.json")
    record = load(out / "run.json")
    (out / "run.json").write_text(json.dumps(record | {"cost_usd": 5.0}), encoding="utf-8")
    with pytest.raises(ValueError, match="cost"):
        run_report.report(out)
    (out / "run.json").unlink()
    with pytest.raises(ValueError, match="not a finished run"):
        run_report.report(out)


def test_a_wrong_total_that_passes_the_rules_is_named(server: Server, ready: Path, receipts: Receipts) -> None:
    receipts(server, [[GOOD.replace("35.000", "40.000")]])
    found = run_report.report(run(server, ready, "run", CONFIGS / "adr-0009/gpt-5.4-mini.json"))
    assert len(found["rules_pass_with_wrong_total"]) == found["receipts"]["rules_pass"] == 1


# The Repair Limit sweep


@pytest.mark.parametrize("answers", [MIXED, many_faults()], ids=["mixed", "many faults"])
@pytest.mark.parametrize(("arm", "limits"), [("attempts", [0, 1, 2, 3]), ("blind", [0, 2, 3]), ("both", [3])])
def test_the_sweep_equals_a_separate_run_that_gets_the_same_answers(
    server: Server, ready: Path, receipts: Receipts, arm: str, limits: list[int], answers: list[Answers]
) -> None:
    """The server repeats its answers, which a live model may not do. So this tests the logic, not a live repetition.

    A limit that the configuration does not allow, such as 1 with only Blind Extractions, has no separate run.
    """
    receipts(server, answers)
    folder = run(server, ready, "full", ARMS[arm], "--model", GPT)
    if arm == "attempts" and answers is not MIXED:
        # The first Receipt is never repaired, so the triggers rotate: each one once, then a new round (REP-06).
        named = [json.dumps(call["trigger"]) for call in run_report.read_audit(folder)[0]["repair_calls"]]
        assert len(named) == 4
        assert 1 < len(set(named)) < 4
        assert named[: len(set(named))] == list(dict.fromkeys(named))
    full = repair_sweep.sweep(folder, harness.RAW_DIR)
    result = json.loads(json.dumps(full))  # as it is saved

    assert [found["repair_limit"] for found in result["limits"]] == [0, 1, 2, 3, 4]
    for limit in limits:
        out = run(server, ready, f"limit-{limit}", ARMS[arm], "--model", GPT, "--repair-limit", str(limit))
        real, found = run_report.report(out), result["limits"][limit]
        assert found["total_exact_match"] == real["total_exact_match"]
        saved = harness.saved_outputs(out)
        for receipt, audit in zip(saved, run_report.read_audit(folder), strict=True):  # every value, not only the sums
            replayed = repair_sweep.replay(audit, experiment.read_config(ARMS[arm], GPT), limit).output
            assert replayed.model_dump(exclude={"provenance"}) == saved[receipt].model_dump(exclude={"provenance"})
        assert found["field_level_f1"] == load(out / "metrics.json")["field_level_f1"]
        for name in ("repaired", "rules_pass"):
            assert found[name] == real["receipts"][name]
        for name in ("calls", "failed", "input_tokens", "output_tokens", "calls_with_unknown_cost"):
            assert found["usage"][name] == real["usage"][name]


def test_the_sweep_shows_where_the_last_rescue_was(server: Server, ready: Path, receipts: Receipts) -> None:
    receipts(server, MIXED)
    out = run(server, ready, "full", ARMS["attempts"], "--model", GPT)
    before = len(server.requests)

    result = repair_sweep.sweep(out, harness.RAW_DIR)

    assert len(server.requests) == before  # no model call
    assert [found["total_exact_match"]["correct"] for found in result["limits"]] == [1, 2, 3, 4, 4]
    assert result["smallest_limit_without_a_later_rescue"] == 3
    last = result["limits"][-1]
    assert (last["rescued_against_no_repair"], last["broken_against_no_repair"]) == (3, 0)
    latencies = [found["latency_p95_seconds"] for found in result["limits"]]
    assert latencies == sorted(latencies)


def test_the_sweep_refuses_answers_that_do_not_give_the_saved_result(
    server: Server, ready: Path, receipts: Receipts
) -> None:
    receipts(server, [[BAD, GOOD]])
    out = run(server, ready, "full", ARMS["attempts"], "--model", GPT)
    audit = out / "audit.jsonl"
    record = json.loads(audit.read_text(encoding="utf-8"))
    record["final_output"]["raw"]["total"]["text"] = "99.000"
    audit.write_text(json.dumps(record) + "\n", encoding="utf-8")
    prediction = json.loads((out / "predictions.jsonl").read_text(encoding="utf-8")) | {"output": record["final_output"]}
    (out / "predictions.jsonl").write_text(json.dumps(prediction) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="do not give the saved result"):
        repair_sweep.sweep(out, harness.RAW_DIR)


def test_the_audit_file_of_another_run_on_the_same_receipts_is_refused(
    server: Server, ready: Path, receipts: Receipts
) -> None:
    receipts(server, [[GOOD]])
    first = run(server, ready, "first", ARMS["none"], "--model", GPT)
    server.answers = {0: [BAD]}  # the same Receipt gets another answer
    second = run(server, ready, "second", ARMS["none"], "--model", GPT)
    (first / "audit.jsonl").write_bytes((second / "audit.jsonl").read_bytes())

    for read in (run_report.read_audit, metrics.saved_audit):
        with pytest.raises(ValueError, match="another run"):
            read(first)


def with_categorizer(tmp_path: Path, model: str) -> Path:
    settings = load(CONFIGS / "adr-0009/gpt-5.4-mini.json")
    settings["categorization"] = {
        "model": model, "max_tries": 1, "timeout_seconds": 5, "initial_backoff_seconds": 0, "max_backoff_seconds": 0,
    }  # fmt: skip
    path = tmp_path / "with-categorizer.json"
    path.write_text(json.dumps(settings), encoding="utf-8")
    return path


def test_the_check_covers_the_model_of_the_categorizer(
    server: Server, ready: Path, receipts: Receipts, tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:  # fmt: skip
    receipts(server, [[GOOD]])
    arguments = ["--out", str(ready / "new"), "--prediction", PREDICTION]
    monkeypatch.setenv("ANTHROPIC_API_KEY", "")
    assert experiment.main(["check", "--config", str(with_categorizer(tmp_path, HAIKU)), *arguments]) == 1
    assert "ANTHROPIC_API_KEY is not set" in capsys.readouterr().out
    assert experiment.main(["check", "--config", str(with_categorizer(tmp_path, "openai/unlisted")), *arguments]) == 1
    assert "openai/unlisted" in capsys.readouterr().out


def test_the_sweep_refuses_a_run_with_the_categorizer(
    server: Server, ready: Path, receipts: Receipts, tmp_path: Path
) -> None:
    receipts(server, [[GOOD]])
    out = run(server, ready, "categorized", with_categorizer(tmp_path, GPT))
    with pytest.raises(ValueError, match="does not count its cost"):
        repair_sweep.sweep(out, harness.RAW_DIR)
