"""The optimizer script against a fake server, with made-up receipts. No model is called and no CORD data is read."""

import hashlib
import json
import threading
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from PIL import Image
from receiptlens_ai import recorded_providers
from receiptlens_ai.compiled_program import read_instructions
from receiptlens_ai.recorded_providers import ProviderNotRecorded, RecordedProvider
from receiptlens_core.extraction import FieldName

import harness
import optimize

LABEL = "Rp 24.000"


class _Handler(BaseHTTPRequestHandler):
    """Reads the total correctly only with the instructions that it proposes itself."""

    requests: list[str] = []

    def do_POST(self) -> None:
        request = self.rfile.read(int(self.headers["Content-Length"])).decode()
        self.requests.append(request)
        if "new_instruction" in request:
            answer: dict[str, Any] = {"new_instruction": "BETTER instructions"}
        else:
            fields: dict[str, Any] = {field.value: {"state": "not_printed"} for field in FieldName}
            fields["total"] = {"state": "read", "text": LABEL if "BETTER" in request else "1"}
            answer = {"raw_extraction": fields}
        content: list[dict[str, Any]] = [{"type": "output_text", "text": json.dumps(answer), "annotations": []}]
        message: dict[str, Any] = {"type": "message", "id": "m", "role": "assistant", "status": "completed", "content": content}
        usage = {"input_tokens": 10, "output_tokens": 5, "total_tokens": 15}
        body = json.dumps(
            {"id": "r", "object": "response", "model": "test", "status": "completed", "output": [message], "usage": usage}
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        pass


@pytest.fixture
def requests(monkeypatch: pytest.MonkeyPatch) -> Iterator[list[str]]:
    server = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    monkeypatch.setattr(_Handler, "requests", [])
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    entry = RecordedProvider("test", "openai/test", f"http://127.0.0.1:{server.server_port}/v1", False, "0 days", "test")
    monkeypatch.setattr(recorded_providers, "RECORDED_PROVIDERS", (entry,))
    yield _Handler.requests
    server.shutdown()
    server.server_close()
    thread.join()


@pytest.fixture
def raw_dir(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Six receipts in a slice, and one that is not in it."""
    spec = harness.MANIFEST["splits"]["dev_train"]
    spec["indices"] = spec["indices"][:7]
    lines: list[str] = []
    for shade, index in enumerate(spec["indices"]):
        file = BytesIO()
        Image.new("L", (4, 4), shade).save(file, "PNG")
        (tmp_path / f"{index}.png").write_bytes(file.getvalue())
        row = {"hf_split": spec["hf_split"], "row_idx": index, "image": f"{index}.png"}
        row["image_sha256"] = hashlib.sha256(file.getvalue()).hexdigest()
        total = LABEL if shade < 6 else "Rp 777.777"
        lines.append(json.dumps(row | {"ground_truth": json.dumps({"gt_parse": {"total": {"total_price": total}}})}))
    (tmp_path / "dev_train.jsonl").write_text("\n".join(lines), encoding="utf-8")
    (tmp_path / "slice.json").write_text(json.dumps({"indices": spec["indices"][:6]}), encoding="utf-8")
    monkeypatch.setattr(optimize, "SLICE", tmp_path / "slice.json")
    monkeypatch.setattr(optimize, "VALIDATION_COUNT", 3)
    return tmp_path


def price(monkeypatch: pytest.MonkeyPatch, cost: float | None) -> None:
    def estimate(*_: object, **__: object) -> tuple[float | None, dict[str, str]]:
        return cost, {"kind": "stub"}

    monkeypatch.setattr("dspy.clients.costs.estimate_cost", estimate)


def test_better_instructions_are_found_and_saved(requests: list[str], raw_dir: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    price(monkeypatch, 0.01)
    out = raw_dir / "artifact"

    record = optimize.optimize("openai/test", out, raw_dir, max_calls=20, max_cost=5, threads=1)

    assert read_instructions(out / "program.json") == "BETTER instructions"
    assert record["changed"] and record["validation_scores"] == [0, 1]
    assert record["answered_calls"] == len(requests)
    assert record["cost_usd"] == pytest.approx(0.01 * len(requests))  # pyright: ignore[reportUnknownMemberType]
    # Neither the receipt outside the slice nor a label in a request for an Extraction.
    assert not any("777.777" in request for request in requests)
    assert not any(LABEL in request for request in requests if "new_instruction" not in request)
    assert all(json.loads(request)["store"] is False for request in requests)


@pytest.mark.parametrize("cost", [1.0, None], ids=["limit reached", "cost unknown"])
def test_the_cost_limit_ends_the_search(
    requests: list[str], raw_dir: Path, monkeypatch: pytest.MonkeyPatch, cost: float | None
) -> None:
    price(monkeypatch, cost)

    record = optimize.optimize("openai/test", raw_dir / "artifact", raw_dir, max_calls=500, max_cost=2, threads=1)

    assert len(requests) == 3  # the first scores of the three validation receipts
    assert record["cost_usd"] == (None if cost is None else 3)


def test_a_model_that_is_not_recorded_is_refused(requests: list[str], raw_dir: Path) -> None:
    with pytest.raises(ProviderNotRecorded):
        optimize.optimize("openai/other", raw_dir / "artifact", raw_dir, max_calls=5, max_cost=1, threads=1)
    assert requests == []


def test_an_answer_outside_the_schema_scores_zero() -> None:
    scored: Any = optimize.total_metric(SimpleNamespace(total=LABEL), SimpleNamespace(raw_extraction={}))

    assert scored.score == 0 and "schema" in scored.feedback


def test_copied_totals() -> None:
    assert optimize.copied_totals("The total can look like 24.000 or 5.000.", [LABEL, "5.000", "99.000"]) == [LABEL]
