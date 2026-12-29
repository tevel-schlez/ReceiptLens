# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false
"""Run the real DSPy call path against a local fake model server. No live model is called."""

import json
import threading
from collections.abc import Callable, Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from receiptlens_ai.vlm_extractor import VLMExtractor
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    RawExtraction,
    RepairRequest,
    UnreadableField,
)

TIMEOUT_SECONDS = 0.5

_FIELDS: dict[str, dict[str, str]] = {field.value: {"state": "not_printed"} for field in FieldName}
_FIELDS["total"] = {"state": "read", "text": "Rp 24.000"}
ANSWER = json.dumps({"raw_extraction": _FIELDS})
CUT_ANSWER = ANSWER[: ANSWER.index("24.000") + len("24.0")]


def response_body(text: str, incomplete_reason: str | None = None) -> bytes:
    """An answer in the format of the OpenAI Responses API, which DSPy uses for `openai/` models."""
    return json.dumps(
        {
            "id": "response-1",
            "object": "response",
            "model": "test-model",
            "status": "incomplete" if incomplete_reason else "completed",
            "incomplete_details": {"reason": incomplete_reason} if incomplete_reason else None,
            "output": [
                {
                    "type": "message",
                    "id": "message-1",
                    "role": "assistant",
                    "status": "completed",
                    "content": [{"type": "output_text", "text": text, "annotations": []}],
                }
            ],
            "usage": {"input_tokens": 10, "output_tokens": 5, "total_tokens": 15},
        }
    ).encode()


class FakeServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), _Handler)
        self.body = response_body(ANSWER)
        self.hang = False
        self.release = threading.Event()
        self.requests = 0
        self.last_request = ""


class _Handler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        server = self.server
        assert isinstance(server, FakeServer)
        server.requests += 1
        server.last_request = self.rfile.read(int(self.headers["Content-Length"])).decode()
        if server.hang:
            server.release.wait(10)
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(server.body)))
        self.end_headers()
        self.wfile.write(server.body)

    def log_message(self, format: str, *args: object) -> None:
        pass


@pytest.fixture
def server(monkeypatch: pytest.MonkeyPatch) -> Iterator[FakeServer]:
    fake = FakeServer()
    thread = threading.Thread(target=fake.serve_forever, daemon=True)
    thread.start()
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("OPENAI_BASE_URL", f"http://127.0.0.1:{fake.server_port}/v1")
    yield fake
    fake.release.set()
    fake.shutdown()
    fake.server_close()
    thread.join()


@pytest.fixture
def extractor(server: FakeServer) -> VLMExtractor:
    return VLMExtractor(model="openai/test-model", version="test", timeout_seconds=TIMEOUT_SECONDS)


def _extract(extractor: VLMExtractor) -> ExtractorOutput:
    return extractor.extract(ExtractionRequest(image=b"image", media_type="image/png"))


def _repair(extractor: VLMExtractor) -> ExtractorOutput:
    return extractor.repair(
        RepairRequest(image=b"image", media_type="image/png", trigger=UnreadableField(field="total"))
    )


Call = Callable[[VLMExtractor], ExtractorOutput]
both_calls = pytest.mark.parametrize("call", [_extract, _repair], ids=["extract", "repair"])


@both_calls
def test_complete_answer(server: FakeServer, extractor: VLMExtractor, call: Call) -> None:
    result = call(extractor)

    assert isinstance(result, Extracted)
    assert result.raw == RawExtraction.model_validate(_FIELDS)
    assert result.provenance.model == "openai/test-model"
    assert result.provenance.latency_seconds is not None
    assert server.requests == 1


def test_only_repair_sends_the_trigger(server: FakeServer, extractor: VLMExtractor) -> None:
    trigger = json.dumps({"kind": "unreadable_field", "field": "total"})
    in_request = json.dumps(trigger)[1:-1]  # the prompt is a string inside the JSON request

    _extract(extractor)
    assert in_request not in server.last_request

    _repair(extractor)
    assert in_request in server.last_request


@both_calls
def test_missing_fields_are_schema_invalid(server: FakeServer, extractor: VLMExtractor, call: Call) -> None:
    server.body = response_body(json.dumps({"raw_extraction": {}}))

    result = call(extractor)

    assert isinstance(result, ExtractorFailure)
    assert result.kind == "schema_invalid"
    assert "declared Fields missing" in result.detail
    assert server.requests == 1


@both_calls
def test_own_time_limit_is_a_timeout(server: FakeServer, extractor: VLMExtractor, call: Call) -> None:
    server.hang = True

    result = call(extractor)

    assert isinstance(result, ExtractorFailure)
    assert result.kind == "timeout"
    assert server.requests == 1


@both_calls
@pytest.mark.parametrize("reason", ["max_output_tokens", "content_filter"])
def test_cut_off_answer_is_schema_invalid(
    server: FakeServer, extractor: VLMExtractor, call: Call, reason: str
) -> None:
    server.body = response_body(CUT_ANSWER, incomplete_reason=reason)

    result = call(extractor)

    assert isinstance(result, ExtractorFailure)
    assert result.kind == "schema_invalid"
    assert "incomplete model answer" in result.detail
    assert server.requests == 1


@both_calls
def test_malformed_response_is_an_error(server: FakeServer, extractor: VLMExtractor, call: Call) -> None:
    server.body = b"[1]"

    result = call(extractor)

    assert isinstance(result, ExtractorFailure)
    assert result.kind == "error"
    assert server.requests == 1


@both_calls
def test_refused_connection_is_an_error(server: FakeServer, extractor: VLMExtractor, call: Call) -> None:
    server.shutdown()
    server.server_close()

    result = call(extractor)

    assert isinstance(result, ExtractorFailure)
    assert result.kind == "error"
    assert server.requests == 0
