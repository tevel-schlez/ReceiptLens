# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false
"""Run the real DSPy call path against a local fake model server. No live model is called."""

import base64
import hashlib
import json
import threading
from collections.abc import Callable, Iterator, Mapping
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from pathlib import Path
from time import perf_counter, sleep
from types import SimpleNamespace
from typing import Any

import dspy
import harness
import metrics
import pytest
from dspy.utils.exceptions import LMConfigurationError, LMNotConfiguredError
from opentelemetry import context as otel_context
from opentelemetry.sdk.trace import ReadableSpan, TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import (
    InMemorySpanExporter,
)
from opentelemetry.trace import SpanKind, StatusCode, Tracer

from PIL import Image
from receiptlens_ai import categorizer, compiled_pipeline, recorded_providers, telemetry, vlm_extractor
from receiptlens_ai.image_privacy import without_metadata
from receiptlens_ai.modules import ExtractionModule
from receiptlens_ai.pipeline import create
from receiptlens_ai.recorded_providers import ProviderNotRecorded, RecordedProvider
from receiptlens_ai.repair import RepairLimit, run_repair_loop, validate_extraction
from receiptlens_ai.retry_fallback import (
    CallNotStarted,
    FailedCall,
    FirstExtractionResult,
    RetryFallbackConfig,
    StartGate,
    WorkerLimit,
)
from receiptlens_ai.signatures import ExtractionSignature, RepairSignature, signature_version
from receiptlens_ai.vlm_extractor import (
    VLMExtractor,
    configure_worker_limit,
    extract_with_deadline,
    run_vlm_first_extraction,
    wait_for_worker,
)
from receiptlens_core.expense_category import ExpenseCategory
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
from receiptlens_core.posting_policy import PostingOutcome
from receiptlens_core.receipt_checks import INITIAL_SETTINGS, ReviewReason

TIMEOUT_SECONDS = 0.5


def png(shade: int = 255) -> bytes:
    file = BytesIO()
    Image.new("L", (4, 4), shade).save(file, "PNG")
    return file.getvalue()


IMAGE = png()


def record_server(patch: pytest.MonkeyPatch, port: int) -> None:
    """Record the test models at the address of the fake server."""
    patch.setattr(
        recorded_providers,
        "RECORDED_PROVIDERS",
        tuple(
            RecordedProvider("test", model, f"http://127.0.0.1:{port}/v1", False, "0 days", "test")
            for model in (
                "openai/test-model", "openai/test-fallback", "openai/", "anthropic/test", "no-such-provider/test"
            )
        ),
    )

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


def numbered_body(number: int) -> bytes:
    """An answer whose text and usage both name the request, so that a mix-up is visible."""
    fields = _FIELDS | {"total": {"state": "read", "text": str(number)}}
    answer = json.loads(response_body(json.dumps({"raw_extraction": fields})))
    answer["usage"] = {"input_tokens": number, "output_tokens": number * 1000, "total_tokens": number * 1001}
    return json.dumps(answer).encode()


class FakeServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), _Handler)
        self.body = response_body(ANSWER)
        self.hang = False
        self.release = threading.Event()
        self.requests = 0
        self.last_request = ""
        self.models: list[str] = []
        self.status = 200
        self.error_code = ""
        self.retry_after: str | None = None
        self.drip = False
        self.hang_models: set[str] = set()
        self.error_message = "failed"
        self.numbered = False
        self.lock = threading.Lock()


class _Handler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        server = self.server
        assert isinstance(server, FakeServer)
        with server.lock:
            server.requests += 1
            number = server.requests
        server.last_request = self.rfile.read(int(self.headers["Content-Length"])).decode()
        model = json.loads(server.last_request)["model"]
        server.models.append(model)
        if server.hang:
            server.release.wait(10)
            return
        if model in server.hang_models:
            server.release.wait(10)
        body = numbered_body(number) if server.numbered else server.body
        if server.status != 200:
            body = json.dumps({"error": {"message": server.error_message, "code": server.error_code}}).encode()
        self.send_response(server.status)
        self.send_header("Content-Type", "application/json")
        if server.retry_after is not None:
            self.send_header("Retry-After", server.retry_after)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if server.drip:
            # One byte at a time, so the wait for the next byte never times out.
            while not server.release.wait(0.05):
                self.wfile.write(b" ")
                self.wfile.flush()
            return
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        pass


@pytest.fixture
def server(monkeypatch: pytest.MonkeyPatch) -> Iterator[FakeServer]:
    fake = FakeServer()
    thread = threading.Thread(target=fake.serve_forever, daemon=True)
    thread.start()
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    record_server(monkeypatch, fake.server_port)
    yield fake
    fake.release.set()
    fake.shutdown()
    fake.server_close()
    thread.join()


@pytest.fixture(scope="module", autouse=True)
def warm_dspy() -> None:
    """The first call in a process loads DSPy slowly, which would use up the short deadlines."""
    fake = FakeServer()
    thread = threading.Thread(target=fake.serve_forever, daemon=True)
    thread.start()
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("OPENAI_API_KEY", "test-key")
        record_server(patch, fake.server_port)
        _extract(VLMExtractor(model="openai/test-model", version="test", timeout_seconds=60))
    fake.shutdown()
    fake.server_close()
    thread.join()


@pytest.fixture(autouse=True)
def workers(monkeypatch: pytest.MonkeyPatch) -> WorkerLimit:
    """A separate limit for each test. The value is for tests only."""
    limit = WorkerLimit()
    monkeypatch.setattr(vlm_extractor, "_WORKERS", limit)
    configure_worker_limit(4)
    return limit


@pytest.fixture
def extractor(server: FakeServer) -> VLMExtractor:
    return VLMExtractor(model="openai/test-model", version="test", timeout_seconds=TIMEOUT_SECONDS)


def _extract(extractor: VLMExtractor) -> ExtractorOutput:
    return extractor.extract(ExtractionRequest(image=IMAGE, media_type="image/png"))


def _repair(extractor: VLMExtractor) -> ExtractorOutput:
    return extractor.repair(
        RepairRequest(image=IMAGE, media_type="image/png", trigger=UnreadableField(field="total"))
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


def retry_config() -> RetryFallbackConfig:
    return RetryFallbackConfig(
        max_extraction_tries=3,
        max_primary_tries=2,
        timeout_seconds=5.0,
        max_elapsed_seconds=20.0,
        initial_backoff_seconds=0.0,
        max_backoff_seconds=1.0,
        primary_model="openai/test-model",
        fallback_model="openai/test-fallback",
    )


def test_first_extraction_success(server: FakeServer):
    result = run_vlm_first_extraction(
        ExtractionRequest(
            image=IMAGE,
            media_type="image/png",
        ),
        config=retry_config(),
        version="test",
    )

    assert isinstance(result.output, Extracted)
    assert len(result.tries) == 1
    assert server.requests == 1


def test_first_extraction_shared_try_limit(server: FakeServer):
    server.body = response_body(
        json.dumps({"raw_extraction": {}})
    )

    result = run_vlm_first_extraction(
        ExtractionRequest(
            image=IMAGE,
            media_type="image/png",
        ),
        config=retry_config(),
        version="test",
    )

    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == "schema_invalid"

    assert len(result.tries) == 3
    assert server.requests == 3

    assert [record.model for record in result.tries] == [
        "openai/test-model",
        "openai/test-model",
        "openai/test-fallback",
    ]


def test_hard_execution_deadline(server: FakeServer):
    server.hang = True

    extractor = VLMExtractor(
        model="openai/test-model",
        version="test",
        timeout_seconds=5.0,
    )

    start = perf_counter()

    result = extract_with_deadline(
        extractor=extractor,
        request=ExtractionRequest(
            image=IMAGE,
            media_type="image/png",
        ),
        timeout_seconds=1.0,
    )

    elapsed = perf_counter() - start
    server.release.set()

    assert isinstance(result, FailedCall)
    assert result.failure.kind == "timeout"
    assert elapsed < 4.0
    assert server.requests == 1


REQUEST = ExtractionRequest(image=IMAGE, media_type="image/png")
PRIMARY = "openai/test-model"
FALLBACK = "openai/test-fallback"


def run(**changes: object) -> FirstExtractionResult:
    config = RetryFallbackConfig.model_validate(retry_config().model_dump() | changes)
    return run_vlm_first_extraction(REQUEST, config=config, version="test")


def wait_for_no_workers(workers: WorkerLimit) -> None:
    deadline = perf_counter() + 10
    while workers.outstanding and perf_counter() < deadline:
        sleep(0.01)
    assert workers.outstanding == 0


def slow_preparation(monkeypatch: pytest.MonkeyPatch, release: threading.Event) -> None:
    """Hold the worker in its preparation, before the model call."""
    image = dspy.Image

    def held(*args: object, **kwargs: object) -> object:
        release.wait(10)
        return image(*args, **kwargs)  # pyright: ignore[reportArgumentType]

    monkeypatch.setattr(dspy, "Image", held)


def test_no_call_starts_after_the_deadline(
    server: FakeServer,
    workers: WorkerLimit,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    release = threading.Event()
    slow_preparation(monkeypatch, release)

    with pytest.raises(CallNotStarted):
        run(timeout_seconds=0.2)

    release.set()
    wait_for_no_workers(workers)  # the abandoned worker has finished
    assert server.requests == 0


def test_unstarted_call_keeps_the_last_failure(
    server: FakeServer,
    workers: WorkerLimit,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    server.body = response_body(json.dumps({"raw_extraction": {}}))
    release = threading.Event()
    extract_once = VLMExtractor.extract_once

    def second_model_is_slow(self: VLMExtractor, *args: object) -> object:
        if self.model == FALLBACK:
            slow_preparation(monkeypatch, release)
        return extract_once(self, *args)  # pyright: ignore[reportArgumentType]

    monkeypatch.setattr(VLMExtractor, "extract_once", second_model_is_slow)

    result = run(max_primary_tries=1, timeout_seconds=2.0)
    release.set()
    wait_for_no_workers(workers)

    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == "schema_invalid"
    assert len(result.tries) == 1
    assert result.not_started is not None
    assert server.models == ["test-model"]


# A missing key, a provider whose backend is not installed, and a provider without a model id.
@pytest.mark.parametrize(
    ("model", "cause"),
    [("anthropic/test", LMNotConfiguredError), ("no-such-provider/test", ImportError), ("openai/", ValueError)],
)
def test_fallback_setup_failure_keeps_the_last_failure(
    server: FakeServer,
    monkeypatch: pytest.MonkeyPatch,
    model: str,
    cause: type[Exception],
) -> None:
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    server.body = response_body(json.dumps({"raw_extraction": {}}))

    result = run(fallback_model=model)

    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == "schema_invalid"
    assert len(result.tries) == server.requests == 2
    assert result.not_started is not None
    assert isinstance(result.not_started.__cause__, cause)


def test_primary_setup_failure_is_a_technical_failure(
    server: FakeServer,
    workers: WorkerLimit,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("OPENAI_API_KEY")

    with pytest.raises(CallNotStarted) as raised:
        run()

    assert isinstance(raised.value.__cause__, LMConfigurationError)
    assert server.requests == 0
    wait_for_no_workers(workers)


def test_programming_error_in_a_worker_is_not_hidden(
    server: FakeServer,
    workers: WorkerLimit,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def defect(*args: object) -> object:
        raise TypeError("defect")

    monkeypatch.setattr(VLMExtractor, "extract_once", defect)

    with pytest.raises(TypeError, match="defect"):
        run()
    wait_for_no_workers(workers)


@pytest.mark.parametrize(
    ("status", "code", "models"),
    [
        (401, "invalid_api_key", ["test-model"]),
        (404, "model_not_found", ["test-model", "test-fallback"]),
        (500, "server_error", ["test-model", "test-model", "test-fallback"]),
        (400, "context_length_exceeded", ["test-model", "test-fallback"]),
        (400, "invalid_value", ["test-model"]),
        # An unknown restriction does not permit the fallback.
        (429, "rate_limit_exceeded", ["test-model", "test-model"]),
    ],
)
def test_http_failure(server: FakeServer, status: int, code: str, models: list[str]) -> None:
    server.status = status
    server.error_code = code

    result = run()

    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == "error"
    assert server.models == models
    assert [record.model for record in result.tries] == [f"openai/{model}" for model in models]


def test_retry_after_is_respected(server: FakeServer) -> None:
    server.status = 429
    server.retry_after = "1"

    result = run(max_backoff_seconds=2.0)

    assert server.models == ["test-model", "test-model"]
    assert result.elapsed_seconds >= 1.0


def test_retry_after_beyond_the_limit_ends_without_fallback(server: FakeServer) -> None:
    server.status = 429
    server.retry_after = "60"

    result = run()

    assert server.models == ["test-model"]
    assert len(result.tries) == 1


def test_slow_drip_response_ends_at_the_deadline(server: FakeServer, workers: WorkerLimit) -> None:
    server.drip = True

    result = run(max_extraction_tries=1, max_primary_tries=1, fallback_model=None, timeout_seconds=2.0)

    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == "timeout"
    assert result.output.detail == "Model call exceeded its execution deadline"
    assert result.output.provenance.model == PRIMARY
    assert result.elapsed_seconds < 4.0
    assert workers.outstanding == 1  # still occupied after the local timeout

    server.release.set()
    wait_for_no_workers(workers)


def test_late_response_does_not_affect_later_tries(server: FakeServer, workers: WorkerLimit) -> None:
    """The primary answers successfully while the fallback call is running."""
    server.hang_models = {"test-model", "test-fallback"}
    finished: list[FirstExtractionResult] = []
    thread = threading.Thread(
        target=lambda: finished.append(run(max_extraction_tries=2, max_primary_tries=1, timeout_seconds=2.0))
    )
    thread.start()

    deadline = perf_counter() + 10
    while len(server.models) < 2 and perf_counter() < deadline:
        sleep(0.01)
    assert server.models == ["test-model", "test-fallback"]
    server.release.set()
    thread.join()

    [result] = finished
    first, second = result.tries
    assert isinstance(first.output, FailedCall)
    assert first.output.failure.kind == "timeout"
    assert isinstance(second.output, Extracted)
    assert result.output is second.output
    assert second.output.provenance.model == FALLBACK
    wait_for_no_workers(workers)


def test_worker_limit_is_shared_by_executions(server: FakeServer, workers: WorkerLimit) -> None:
    configure_worker_limit(1)
    server.drip = True
    one_try = {"max_extraction_tries": 1, "max_primary_tries": 1, "fallback_model": None}

    first = run(**one_try, timeout_seconds=2.0)
    assert len(first.tries) == 1
    assert server.requests == 1

    # Another First Extraction finds the only worker still occupied.
    start = perf_counter()
    with pytest.raises(CallNotStarted, match="No worker"):
        run(**one_try, timeout_seconds=0.3)
    assert perf_counter() - start >= 0.25
    assert server.requests == 1

    server.release.set()
    wait_for_no_workers(workers)
    server.drip = False
    assert isinstance(run(**one_try).output, Extracted)


def test_worker_wait_keeps_the_last_failure(server: FakeServer, workers: WorkerLimit) -> None:
    configure_worker_limit(1)
    server.drip = True

    result = run(max_primary_tries=1, timeout_seconds=1.5)

    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == "timeout"
    assert len(result.tries) == server.requests == 1
    assert result.not_started is not None
    assert result.elapsed_seconds >= 2.9  # the wait for a worker is part of the elapsed time


def test_worker_limit_is_required(server: FakeServer, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(vlm_extractor, "_WORKERS", WorkerLimit())

    with pytest.raises(RuntimeError, match="not configured"):
        run()
    assert server.requests == 0


def test_malformed_primary_model_is_a_technical_failure(server: FakeServer, workers: WorkerLimit) -> None:
    with pytest.raises(CallNotStarted) as raised:
        run(primary_model="openai/")

    assert isinstance(raised.value.__cause__, ValueError)
    assert server.requests == 0
    assert workers.outstanding == 0


def test_other_value_error_in_setup_is_not_hidden(server: FakeServer, monkeypatch: pytest.MonkeyPatch) -> None:
    def defect(*args: object, **kwargs: object) -> object:
        raise ValueError("defect")

    monkeypatch.setattr(vlm_extractor, "VLMExtractor", defect)

    with pytest.raises(ValueError, match="defect"):
        run()


class NoThread(threading.Thread):
    def start(self) -> None:
        raise RuntimeError("can't start new thread")


def test_first_thread_start_failure_releases_the_worker(
    server: FakeServer,
    workers: WorkerLimit,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    configure_worker_limit(1)

    with monkeypatch.context() as patch:
        patch.setattr(vlm_extractor, "Thread", NoThread)
        with pytest.raises(CallNotStarted) as raised:
            run()

    assert isinstance(raised.value.__cause__, RuntimeError)
    assert server.requests == 0
    assert workers.outstanding == 0
    assert isinstance(run().output, Extracted)  # the only worker is free again


def test_later_thread_start_failure_keeps_the_last_failure(
    server: FakeServer,
    workers: WorkerLimit,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    server.body = response_body(json.dumps({"raw_extraction": {}}))
    started = 0

    class OneThread(threading.Thread):
        def start(self) -> None:
            nonlocal started
            started += 1
            if started > 1:
                raise RuntimeError("can't start new thread")
            super().start()

    monkeypatch.setattr(vlm_extractor, "Thread", OneThread)

    result = run()

    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == "schema_invalid"
    assert len(result.tries) == server.requests == 1
    assert result.not_started is not None
    assert isinstance(result.not_started.__cause__, RuntimeError)
    wait_for_no_workers(workers)


def test_worker_limit_cannot_change_while_an_abandoned_worker_runs(
    server: FakeServer,
    workers: WorkerLimit,
) -> None:
    configure_worker_limit(1)
    server.drip = True
    run(max_extraction_tries=1, max_primary_tries=1, fallback_model=None, timeout_seconds=2.0)
    assert workers.outstanding == 1

    with pytest.raises(RuntimeError, match="cannot change"):
        configure_worker_limit(2)

    server.release.set()
    wait_for_no_workers(workers)
    configure_worker_limit(2)

@both_calls
def test_successful_call_records_usage(
    server: FakeServer,
    extractor: VLMExtractor,
    call: Call,
):
    result = call(extractor)

    assert isinstance(result, Extracted)
    assert result.provenance.input_tokens == 10
    assert result.provenance.output_tokens == 5
    assert result.provenance.cost_usd is None
    assert result.provenance.model == extractor.model
    assert result.provenance.latency_seconds is not None
    assert server.requests == 1


@both_calls
def test_invalid_output_preserves_usage(
    server: FakeServer,
    extractor: VLMExtractor,
    call: Call,
):
    server.body = response_body(
        json.dumps({"raw_extraction": {}})
    )

    result = call(extractor)

    assert isinstance(result, ExtractorFailure)
    assert result.kind == "schema_invalid"
    assert result.provenance.input_tokens == 10
    assert result.provenance.output_tokens == 5
    assert result.provenance.cost_usd is None
    assert server.requests == 1

@pytest.fixture
def tracing(
    monkeypatch: pytest.MonkeyPatch,
) -> Iterator[tuple[Tracer, InMemorySpanExporter]]:
    provider = TracerProvider()
    exporter = InMemorySpanExporter()

    provider.add_span_processor(
        SimpleSpanProcessor(exporter)
    )

    tracer = provider.get_tracer("receiptlens-tests")

    monkeypatch.setattr(
        vlm_extractor,
        "_TRACER",
        tracer,
    )

    yield tracer, exporter

    provider.shutdown()

@both_calls
def test_model_span_records_usage(
    server: FakeServer,
    extractor: VLMExtractor,
    call: Call,
    tracing: tuple[Tracer, InMemorySpanExporter],
):
    _, exporter = tracing

    result = call(extractor)

    assert isinstance(result, Extracted)

    spans = exporter.get_finished_spans()
    assert len(spans) == server.requests == 1

    attributes = spans[0].attributes
    assert attributes is not None

    assert attributes["gen_ai.request.model"] == extractor.model
    assert attributes["gen_ai.usage.input_tokens"] == 10
    assert attributes["gen_ai.usage.output_tokens"] == 5
    assert "receiptlens.model.latency_seconds" in attributes
    assert "receiptlens.model.cost_usd" not in attributes

def test_failed_model_span(
    server: FakeServer,
    extractor: VLMExtractor,
    tracing: tuple[Tracer, InMemorySpanExporter],
):
    _, exporter = tracing
    server.body = b"[1]"

    result = _extract(extractor)

    assert isinstance(result, ExtractorFailure)

    spans = exporter.get_finished_spans()
    assert len(spans) == 1
    assert spans[0].status.status_code == StatusCode.ERROR

    attributes = spans[0].attributes
    assert attributes is not None
    assert "error.type" in attributes

def test_worker_preserves_trace_context(
    server: FakeServer,
    workers: WorkerLimit,
    tracing: tuple[Tracer, InMemorySpanExporter],
):
    tracer, exporter = tracing

    with tracer.start_as_current_span("first_extraction") as parent:
        result = run()

    assert isinstance(result.output, Extracted)

    model_spans = [
        span
        for span in exporter.get_finished_spans()
        if span.name == "receiptlens.model.call"
    ]

    assert len(model_spans) == server.requests == 1

    child = model_spans[0]

    assert child.context is not None
    assert child.parent is not None
    assert child.context.trace_id == parent.get_span_context().trace_id
    assert child.parent.span_id == parent.get_span_context().span_id

def test_retry_and_fallback_spans(
    server: FakeServer,
    workers: WorkerLimit,
    tracing: tuple[Tracer, InMemorySpanExporter],
):
    _, exporter = tracing

    server.body = response_body(
        json.dumps({"raw_extraction": {}})
    )

    result = run(
        primary_model="openai/test-model",
        fallback_model="openai/test-fallback",
        max_primary_tries=2,
        max_extraction_tries=3,
    )

    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == "schema_invalid"

    spans = exporter.get_finished_spans()

    assert len(spans) == len(result.tries) == server.requests == 3

    expected_models = [
        "openai/test-model",
        "openai/test-model",
        "openai/test-fallback",
    ]

    for span, expected_model in zip(
        spans, expected_models, strict=True
    ):
        attributes = span.attributes
        assert attributes is not None

        assert attributes["gen_ai.request.model"] == expected_model
        assert attributes["gen_ai.usage.input_tokens"] == 10
        assert attributes["gen_ai.usage.output_tokens"] == 5

def test_expired_gate_does_not_create_model_span(
    server: FakeServer,
    extractor: VLMExtractor,
    tracing: tuple[Tracer, InMemorySpanExporter],
):
    _, exporter = tracing

    gate = StartGate(
        deadline=perf_counter() - 1.0
    )

    with pytest.raises(CallNotStarted):
        extractor.extract_once(
            ExtractionRequest(
                image=IMAGE,
                media_type="image/png",
            ),
            gate=gate,
        )

    assert server.requests == 0
    assert len(exporter.get_finished_spans()) == 0


@pytest.fixture
def spans(
    tracing: tuple[Tracer, InMemorySpanExporter],
    monkeypatch: pytest.MonkeyPatch,
) -> Callable[[str], list[ReadableSpan]]:
    """The finished spans with this name, in the order they started. Includes the extraction spans."""
    tracer, exporter = tracing
    monkeypatch.setattr(telemetry, "_TRACER", tracer)

    def named(name: str) -> list[ReadableSpan]:
        found = [span for span in exporter.get_finished_spans() if span.name == name]
        return sorted(found, key=lambda span: span.start_time or 0)

    return named


Spans = Callable[[str], list[ReadableSpan]]
EXTRACTION = "receiptlens.extraction"
MODEL_CALL = "receiptlens.model.call"
SETUP_FAILED = "receiptlens.model.setup_failed"


def attributes_of(span: ReadableSpan) -> Mapping[str, object]:
    assert span.attributes is not None
    return span.attributes


def values(found: list[ReadableSpan], name: str) -> list[object]:
    return [attributes_of(span).get(f"receiptlens.{name}") for span in found]


def is_child(child: ReadableSpan, parent: ReadableSpan) -> bool:
    return child.parent is not None and parent.context is not None and child.parent.span_id == parent.context.span_id


def test_primary_setup_failure_is_not_a_model_call_span(
    server: FakeServer, spans: Spans, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("OPENAI_API_KEY")

    with pytest.raises(CallNotStarted):
        run()

    assert server.requests == 0
    assert spans(MODEL_CALL) == []

    [setup] = spans(SETUP_FAILED)
    assert setup.kind is SpanKind.INTERNAL
    assert setup.status.status_code is StatusCode.ERROR
    assert attributes_of(setup) == {
        "gen_ai.request.model": PRIMARY,
        "error.type": "LMNotConfiguredError",
        "receiptlens.call.started": False,
        "receiptlens.model.outcome": "setup_failed",
        "receiptlens.attempt_type": "first_extraction",
        "receiptlens.model_role": "primary",
    }

    [extraction] = spans(EXTRACTION)
    assert is_child(setup, extraction)
    assert attributes_of(extraction) == {
        "error.type": "LMNotConfiguredError",
        "receiptlens.outcome": "not_started",
        "receiptlens.attempt_type": "first_extraction",
        "receiptlens.model_role": "primary",
    }


# DSPy finds the missing backend, and the extractor the missing model id, before the operation begins.
@pytest.mark.parametrize(
    ("model", "setup_spans", "error_type"),
    [
        ("anthropic/test", 1, "LMNotConfiguredError"),
        ("no-such-provider/test", 0, "ImportError"),
        ("openai/", 0, "ValueError"),
    ],
)
def test_fallback_setup_failure_is_not_a_try_in_the_trace(
    server: FakeServer, spans: Spans, monkeypatch: pytest.MonkeyPatch, model: str, setup_spans: int, error_type: str
) -> None:
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    server.body = response_body(json.dumps({"raw_extraction": {}}))

    result = run(fallback_model=model)

    assert len(spans(MODEL_CALL)) == len(result.tries) == server.requests == 2
    assert len(spans(SETUP_FAILED)) == setup_spans
    extractions = spans(EXTRACTION)
    assert values(extractions, "outcome") == ["schema_invalid", "schema_invalid", "not_started"]
    assert values(extractions, "attempt_index") == [1, 2, None]
    assert values(extractions, "model_role") == ["primary", "primary", "fallback"]
    assert attributes_of(extractions[2])["error.type"] == error_type


def test_retry_and_fallback_metadata(server: FakeServer, spans: Spans) -> None:
    """The model calls succeed, but their answers are schema-invalid."""
    server.body = response_body(json.dumps({"raw_extraction": {}}))

    run()

    extractions, calls = spans(EXTRACTION), spans(MODEL_CALL)
    for found in (extractions, calls):
        assert values(found, "attempt_type") == ["first_extraction"] * 3
        assert values(found, "attempt_index") == [1, 2, 3]
        assert values(found, "model_role") == ["primary", "primary", "fallback"]
    assert values(extractions, "outcome") == ["schema_invalid"] * 3
    assert values(calls, "model.outcome") == ["ok"] * 3
    assert values(calls, "call.started") == [True] * 3
    assert all(span.kind is SpanKind.INTERNAL for span in (*extractions, *calls))
    assert all(span.status.status_code is StatusCode.ERROR for span in extractions)
    assert all(span.status.status_code is StatusCode.UNSET for span in calls)
    assert all(is_child(call, extraction) for call, extraction in zip(calls, extractions, strict=True))


def test_provider_error_is_a_model_call(server: FakeServer, spans: Spans) -> None:
    server.status = 401

    run()

    [call], [extraction] = spans(MODEL_CALL), spans(EXTRACTION)
    assert attributes_of(call)["receiptlens.call.started"] is True
    assert attributes_of(call)["receiptlens.model.outcome"] == "error"
    assert attributes_of(extraction)["receiptlens.outcome"] == "error"
    assert not [name for name in attributes_of(call) if "usage" in name or "cost" in name]


def test_own_time_limit_is_a_timeout_in_the_span(server: FakeServer, extractor: VLMExtractor, spans: Spans) -> None:
    server.hang = True

    result = _extract(extractor)

    assert isinstance(result, ExtractorFailure)
    assert result.provenance.raw_output is None
    [call] = spans(MODEL_CALL)
    assert attributes_of(call)["receiptlens.model.outcome"] == "timeout"
    assert values([call], "attempt_type") == [None]  # a direct call does not say what it is for


def test_late_answer_changes_neither_the_result_nor_the_outcome(
    server: FakeServer, workers: WorkerLimit, spans: Spans, monkeypatch: pytest.MonkeyPatch
) -> None:
    server.hang_models = {"test-model"}
    make = VLMExtractor

    def patient(model: str, version: str, timeout_seconds: float, temperature: float | None, instructions: str | None) -> VLMExtractor:
        return make(model=model, version=version, timeout_seconds=30)  # so that only the deadline ends the wait

    monkeypatch.setattr(vlm_extractor, "VLMExtractor", patient)

    result = run(max_extraction_tries=2, max_primary_tries=1, timeout_seconds=1.0)

    first = result.tries[0].output
    assert isinstance(first, FailedCall)
    provenance = first.failure.provenance
    before = provenance.model_dump()
    assert first.failure.kind == "timeout"
    assert provenance.input_tokens is provenance.output_tokens is provenance.cost_usd is None
    assert provenance.raw_output is None
    assert provenance.prompt_version == signature_version(ExtractionSignature)
    assert len(spans(MODEL_CALL)) == 1  # the abandoned call is still open

    server.release.set()
    wait_for_no_workers(workers)

    assert provenance.model_dump() == before
    extractions, calls = spans(EXTRACTION), spans(MODEL_CALL)
    assert values(extractions, "outcome") == ["timeout", "ok"]
    assert values(calls, "model.outcome") == ["ok", "ok"]
    assert values(calls, "attempt_index") == [1, 2]
    assert is_child(calls[0], extractions[0]) and is_child(calls[1], extractions[1])
    assert attributes_of(calls[0])["gen_ai.usage.input_tokens"] == 10


@both_calls
def test_known_cost(
    server: FakeServer, extractor: VLMExtractor, call: Call, spans: Spans, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The price is a stub. No real price is asserted."""

    def price(*args: object, **kwargs: object) -> tuple[float, dict[str, str]]:
        return 0.125, {"kind": "estimate"}

    monkeypatch.setattr("dspy.clients.costs.estimate_cost", price)

    assert call(extractor).provenance.cost_usd == 0.125
    [span] = spans(MODEL_CALL)
    assert attributes_of(span)["receiptlens.model.cost_usd"] == 0.125


@pytest.mark.parametrize(("usage", "tokens"), [(None, None), ({"input_tokens": 7}, 7)])
def test_missing_usage_is_unknown(
    server: FakeServer, extractor: VLMExtractor, spans: Spans, usage: dict[str, int] | None, tokens: int | None
) -> None:
    server.body = json.dumps(json.loads(server.body) | {"usage": usage}).encode()

    provenance = _extract(extractor).provenance

    assert (provenance.input_tokens, provenance.output_tokens, provenance.cost_usd) == (tokens, None, None)
    [span] = spans(MODEL_CALL)
    assert attributes_of(span).get("gen_ai.usage.input_tokens") == tokens
    assert "gen_ai.usage.output_tokens" not in attributes_of(span)
    assert "receiptlens.model.cost_usd" not in attributes_of(span)


@pytest.mark.parametrize("answered", ["test-model-2026-01-01", "test-model", None])
def test_answering_model(server: FakeServer, extractor: VLMExtractor, spans: Spans, answered: str | None) -> None:
    server.body = json.dumps(json.loads(server.body) | {"model": answered}).encode()

    assert _extract(extractor).provenance.model == "openai/test-model"

    [span] = spans(MODEL_CALL)
    assert attributes_of(span)["gen_ai.request.model"] == "openai/test-model"
    assert attributes_of(span).get("gen_ai.response.model") == answered


def test_concurrent_calls_do_not_mix(server: FakeServer, extractor: VLMExtractor, spans: Spans) -> None:
    server.numbered = True
    patient = VLMExtractor(model=extractor.model, version="test", timeout_seconds=30)

    def one_call(index: int) -> ExtractorOutput:
        return _repair(patient) if index % 2 else _extract(patient)

    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(one_call, range(32)))

    numbers: set[int] = set()
    for result in results:
        assert isinstance(result, Extracted)
        number = result.provenance.input_tokens
        assert number is not None
        assert result.provenance.output_tokens == number * 1000
        assert json.loads(result.provenance.raw_output or "")["raw_extraction"]["total"]["text"] == str(number)
        assert result.raw.model_dump()["total"]["text"] == str(number)
        numbers.add(number)
    assert numbers == set(range(1, 33))
    assert {attributes_of(span)["gen_ai.usage.input_tokens"] for span in spans(MODEL_CALL)} == numbers


@both_calls
@pytest.mark.parametrize(
    ("text", "incomplete_reason", "kind"),
    [
        (ANSWER, None, None),
        (json.dumps({"raw_extraction": {}}), None, "schema_invalid"),
        ("not JSON", None, "schema_invalid"),
        (CUT_ANSWER, "max_output_tokens", "schema_invalid"),
    ],
)
def test_raw_output_and_prompt_version(
    server: FakeServer, extractor: VLMExtractor, call: Call, text: str, incomplete_reason: str | None, kind: str | None
) -> None:
    server.body = response_body(text, incomplete_reason)

    result = call(extractor)

    assert (result.kind if isinstance(result, ExtractorFailure) else None) == kind
    assert result.provenance.raw_output == text
    signature = ExtractionSignature if call is _extract else RepairSignature
    assert result.provenance.prompt_version == signature_version(signature)


def test_no_raw_output_without_a_response(server: FakeServer, extractor: VLMExtractor) -> None:
    server.status = 500
    assert _extract(extractor).provenance.raw_output is None


def test_prompt_version_does_not_depend_on_the_receipt(server: FakeServer, extractor: VLMExtractor) -> None:
    versions = {
        extractor.extract(ExtractionRequest(image=image, media_type="image/png")).provenance.prompt_version
        for image in (png(0), png(255))
    }
    assert len(versions) == 1


@pytest.mark.parametrize(
    ("status", "text"),
    [
        (200, json.dumps({"raw_extraction": _FIELDS | {"merchant_name": {"state": "read", "text": "SECRET-TEXT"}}})),
        (200, "SECRET-TEXT is not JSON"),
        (400, ""),
    ],
)
def test_spans_hold_no_sensitive_data(
    server: FakeServer,
    tracing: tuple[Tracer, InMemorySpanExporter],
    spans: Spans,
    monkeypatch: pytest.MonkeyPatch,
    status: int,
    text: str,
) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "SECRET-KEY")
    server.status = status
    server.error_message = "SECRET-TEXT in an error"
    server.body = response_body(text)
    image = png(7)

    result = run_vlm_first_extraction(
        ExtractionRequest(image=image, media_type="image/png"), config=retry_config(), version="test"
    )

    # The secrets did reach the call, so their absence below means something.
    encoded = base64.b64encode(without_metadata(image, "image/png")).decode()
    assert encoded in server.last_request
    if status == 200:
        assert "SECRET-TEXT" in result.output.model_dump_json()
    else:
        # The text of a provider error is not saved at all.
        assert isinstance(result.output, ExtractorFailure)
        assert result.output.detail == "LMInvalidRequestError (status 400)"

    finished = tracing[1].get_finished_spans()
    assert len(finished) >= 2
    for span in finished:
        exported = span.to_json()
        assert "SECRET" not in exported
        assert encoded not in exported
        assert "Extract the Fields" not in exported
        assert not span.events


def _read(text: str) -> dict[str, str]:
    return {"state": "read", "text": text}


# The line amount and the total are 200, so the subtotal breaks a rule and the Repair Loop runs.
BROKEN_RECEIPT: dict[str, object] = {
    **_FIELDS,
    "subtotal": _read("190"),
    "total": _read("200"),
    "line_items": {
        "state": "read",
        "items": [
            {
                "description": _read("Coffee"),
                "quantity": _read("2"),
                "unit_price": _read("100"),
                "line_discount": {"state": "not_printed"},
                "line_amount": _read("200"),
                "is_sub_item": False,
                "is_voided": False,
            }
        ],
    },
}


def repair_loop(extractor: VLMExtractor, limit: RepairLimit):
    return run_repair_loop(
        extractor=extractor,
        request=REQUEST,
        first=validate_extraction(RawExtraction.model_validate(BROKEN_RECEIPT), extractor.descriptor, INITIAL_SETTINGS),
        settings=INITIAL_SETTINGS,
        repair_limit=limit,
        blind_enabled=True,
        repair_enabled=True,
        min_occurrences=2,
        max_candidates_per_field=5,
        switch_policy=lambda calls, remaining: len(calls) >= 1,
    )


@pytest.mark.parametrize(
    ("fields", "outcome"), [(BROKEN_RECEIPT, "ok"), ({}, "schema_invalid")], ids=["ok", "schema_invalid"]
)
def test_repair_loop_spans(
    server: FakeServer, extractor: VLMExtractor, spans: Spans, fields: dict[str, object], outcome: str
) -> None:
    text = json.dumps({"raw_extraction": fields})
    server.body = response_body(text)

    result = repair_loop(extractor, RepairLimit(limit=3))

    assert server.requests == len(result.calls) == 3
    extractions, calls = spans(EXTRACTION), spans(MODEL_CALL)
    for found in (extractions, calls):
        assert values(found, "attempt_type") == ["blind_extraction", "repair_attempt", "repair_attempt"]
        assert values(found, "attempt_index") == [record.attempt_number for record in result.calls] == [1, 2, 3]
        assert values(found, "model_role") == [None] * 3  # the Repair Loop does not know a role
    assert values(extractions, "outcome") == [outcome] * 3
    assert values(calls, "model.outcome") == ["ok"] * 3
    assert all(is_child(call, extraction) for call, extraction in zip(calls, extractions, strict=True))
    for record in result.calls:
        assert record.output.provenance.raw_output == text
        assert record.output.provenance.input_tokens == 10


def test_repair_loop_setup_failure_is_not_a_model_call_span(
    server: FakeServer, extractor: VLMExtractor, spans: Spans, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("OPENAI_API_KEY")
    limit = RepairLimit(limit=3)

    with pytest.raises(LMNotConfiguredError):  # as before: the error reaches the caller
        repair_loop(extractor, limit)

    assert limit.used == 1
    assert server.requests == 0
    assert spans(MODEL_CALL) == []
    assert len(spans(SETUP_FAILED)) == 1
    [extraction] = spans(EXTRACTION)
    assert values([extraction], "outcome") == ["not_started"]
    assert values([extraction], "attempt_index") == [None]


def test_metadata_does_not_leak_to_a_later_call(server: FakeServer, extractor: VLMExtractor, spans: Spans) -> None:
    run()
    _extract(extractor)

    assert values(spans(MODEL_CALL), "attempt_type") == ["first_extraction", None]


def test_failed_context_attachment_releases_the_worker(
    server: FakeServer, workers: WorkerLimit, extractor: VLMExtractor, monkeypatch: pytest.MonkeyPatch
) -> None:
    def attach(context: object) -> object:
        raise RuntimeError("no context")

    broken = SimpleNamespace(get_current=otel_context.get_current, attach=attach, detach=otel_context.detach)
    monkeypatch.setattr(vlm_extractor, "otel_context", broken)

    with pytest.raises(RuntimeError, match="no context"):
        extract_with_deadline(extractor, REQUEST, 5.0)

    wait_for_no_workers(workers)
    assert server.requests == 0

def pipeline_settings() -> dict[str, object]:
    return {
        "retry": {
            "max_extraction_tries": 3,
            "max_primary_tries": 2,
            "timeout_seconds": 5.0,
            "max_elapsed_seconds": 20.0,
            "initial_backoff_seconds": 0.0,
            "max_backoff_seconds": 1.0,
            "primary_model": "openai/test-model",
            "fallback_model": "openai/test-fallback",
        },
        "version": "test",
        "currency": "IDR",
        "worker_limit": 2,
        "worker_wait_seconds": 1.0,
        "repair_limit": 2,
        "blind_enabled": False,
        "repair_enabled": False,
        "min_occurrences": 2,
        "max_candidates_per_field": 3,
        "temperature": 0.0,
        "categorization": None,
    }


def configure_test_pipeline(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    path = tmp_path / "pipeline.json"

    path.write_text(
        json.dumps(pipeline_settings()),
        encoding="utf-8",
    )

    monkeypatch.setenv(
        "RECEIPTLENS_PIPELINE_CONFIG",
        str(path),
    )
    monkeypatch.setenv(
        "RECEIPTLENS_PIPELINE_AUDIT",
        str(tmp_path / "calls.jsonl"),
    )

def test_pipeline_success(
    server: FakeServer,
    workers: WorkerLimit,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    configure_test_pipeline(tmp_path, monkeypatch)

    pipeline = create()

    result = pipeline.extract_detailed(
        ExtractionRequest(
            image=IMAGE,
            media_type="image/png",
        )
    )

    assert isinstance(result.output, Extracted)
    assert len(result.first.tries) == 1
    assert server.requests == 1
    assert result.output.provenance.input_tokens == 10
    assert result.output.provenance.output_tokens == 5
    assert result.output.provenance.cost_usd is None

def test_pipeline_aggregates_failed_tries(
    server: FakeServer,
    workers: WorkerLimit,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    configure_test_pipeline(tmp_path, monkeypatch)

    server.body = response_body(
        json.dumps({"raw_extraction": {}})
    )

    pipeline = create()

    result = pipeline.extract_detailed(
        ExtractionRequest(
            image=IMAGE,
            media_type="image/png",
        )
    )

    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == "schema_invalid"
    assert len(result.first.tries) == server.requests == 3
    assert result.repair is None

    assert result.output.provenance.input_tokens == 30
    assert result.output.provenance.output_tokens == 15
    assert result.output.provenance.cost_usd is None

def test_harness_runs_vlm_pipeline(
    server: FakeServer,
    workers: WorkerLimit,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    configure_test_pipeline(tmp_path, monkeypatch)

    monkeypatch.setattr(
        harness,
        "MANIFEST",
        {
            "splits_sha256": "test-hash",
            "splits": {
                "dev_validation": {
                    "sealed": False,
                    "hf_split": "validation",
                    "indices": [0],
                }
            },
        },
    )

    image = IMAGE

    (tmp_path / "image.png").write_bytes(image)

    row = {
        "hf_split": "validation",
        "row_idx": 0,
        "image": "image.png",
        "image_sha256": hashlib.sha256(image).hexdigest(),
        "ground_truth": json.dumps(
            {
                "gt_parse": {
                    "total": {
                        "total_price": "Rp 987.654"
                    }
                }
            }
        ),
    }

    (tmp_path / "dev_validation.jsonl").write_text(
        json.dumps(row) + "\n",
        encoding="utf-8",
    )

    extractor, seen = harness.load_extractor(
        "receiptlens_ai.pipeline"
    )

    out = tmp_path / "run"

    harness.run(
        extractor,
        "dev_validation",
        tmp_path,
        out,
        seen,
    )

    assert server.requests == 1

    # The gold label must never appear in the model request.
    assert "987.654" not in server.last_request

    outputs = harness.saved_outputs(out)
    output = outputs["dev_validation/0"]

    assert isinstance(output, Extracted)
    assert output.provenance.input_tokens == 10
    assert output.provenance.output_tokens == 5

    run_record = json.loads(
        (out / "run.json").read_text(encoding="utf-8")
    )

    assert run_record["all"]["receipts"] == 1
    assert run_record["all"]["wrong"] == 1
    assert run_record["cost_usd"] is None


def test_pipeline_runs_repair_loop(
    server: FakeServer,
    workers: WorkerLimit,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    settings = pipeline_settings() | {
        "repair_enabled": True,
        "repair_limit": 2,
    }

    config_path = tmp_path / "pipeline.json"

    config_path.write_text(
        json.dumps(settings),
        encoding="utf-8",
    )

    monkeypatch.setenv(
        "RECEIPTLENS_PIPELINE_CONFIG",
        str(config_path),
    )
    monkeypatch.setenv(
        "RECEIPTLENS_PIPELINE_AUDIT",
        str(tmp_path / "calls.jsonl"),
    )

    fields: dict[str, object] = dict(_FIELDS)

    fields["line_items"] = {
        "state": "read",
        "items": [
            {
                "description": {
                    "state": "read",
                    "text": "Coffee",
                },
                "quantity": {
                    "state": "read",
                    "text": "1",
                },
                "unit_price": {
                    "state": "read",
                    "text": "100",
                },
                "line_discount": {
                    "state": "not_printed",
                },
                "line_amount": {
                    "state": "read",
                    "text": "90",
                },
                "is_sub_item": False,
                "is_voided": False,
            }
        ],
    }

    fields["subtotal"] = {
        "state": "read",
        "text": "90",
    }

    fields["total"] = {
        "state": "read",
        "text": "90",
    }

    server.body = response_body(
        json.dumps({"raw_extraction": fields})
    )

    pipeline = create()

    result = pipeline.extract_detailed(
        ExtractionRequest(
            image=IMAGE,
            media_type="image/png",
        )
    )

    assert isinstance(result.output, Extracted)
    assert result.repair is not None

    assert len(result.first.tries) == 1
    assert len(result.repair.calls) == 2
    assert result.repair.repair_limit_used == 2

    assert server.requests == 3

    assert result.output.provenance.input_tokens == 30
    assert result.output.provenance.output_tokens == 15
    assert result.output.provenance.cost_usd is None

    assert result.repair.changes == ()


AuditRecord = dict[str, Any]
PIPELINE_REQUEST = ExtractionRequest(image=IMAGE, media_type="image/png")


def use_settings(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, **changes: object) -> Path:
    """Configure the pipeline and return the path of its audit file."""
    configure_test_pipeline(tmp_path, monkeypatch)
    (tmp_path / "pipeline.json").write_text(json.dumps(pipeline_settings() | changes), encoding="utf-8")
    return tmp_path / "calls.jsonl"


def audit_records(path: Path) -> list[AuditRecord]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def test_the_audit_saves_the_model_that_the_provider_reports_for_every_call(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    answer_in_order(server, monkeypatch, FAILING)
    audit = use_settings(tmp_path, monkeypatch, repair_enabled=True, repair_limit=1)

    output = create().extract(PIPELINE_REQUEST)

    [record] = audit_records(audit)
    [first], [repair] = record["first_tries"], record["repair_calls"]
    assert (first["model"], first["response_model"], repair["response_model"]) == ("openai/test-model", "test-model", "test-model")
    # The shared interface does not have this value, so no saved output gets it.
    assert "response_model" not in first["output"]["provenance"]
    assert "response_model" not in output.model_dump()["provenance"]


def one_line_receipt(line_amount: str) -> str:
    """One line of 1 x 100, with a subtotal and a total of 100. Only a line amount of 100 passes the rules."""

    def read(text: str) -> dict[str, str]:
        return {"state": "read", "text": text}

    line = {
        "description": read("Coffee"),
        "quantity": read("1"),
        "unit_price": read("100"),
        "line_discount": {"state": "not_printed"},
        "line_amount": read(line_amount),
        "is_sub_item": False,
        "is_voided": False,
    }
    fields = _FIELDS | {
        "line_items": {"state": "read", "items": [line]},
        "subtotal": read("100"),
        "total": read("100"),
    }
    return json.dumps({"raw_extraction": fields})


FAILING = one_line_receipt("90")
PASSING = one_line_receipt("100")
INVALID = json.dumps({"raw_extraction": {}})


def answer_in_order(server: FakeServer, monkeypatch: pytest.MonkeyPatch, *answers: str) -> None:
    """Give one answer per request. The last one repeats."""

    def body(number: int) -> bytes:
        return response_body(answers[min(number, len(answers)) - 1])

    monkeypatch.setitem(globals(), "numbered_body", body)
    server.numbered = True


LINE_AMOUNT_CHANGE = {
    "path": "line_items[0].line_amount",
    "before": {"state": "read", "text": "90"},
    "after": {"state": "read", "text": "100"},
}


@pytest.mark.parametrize("source", ["repair_attempt", "blind_extraction"])
def test_pipeline_applies_a_repair_and_audits_every_call(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, source: str
) -> None:
    blind = source == "blind_extraction"
    # A failed first try, the First Extraction, a failed repair call, then the repairing answers.
    answer_in_order(server, monkeypatch, INVALID, FAILING, INVALID, PASSING)
    audit = use_settings(
        tmp_path, monkeypatch, repair_limit=3, blind_enabled=blind, repair_enabled=not blind
    )

    output = create().extract(PIPELINE_REQUEST)

    repair_calls = 3 if blind else 2  # a Candidate Value needs two Blind Extractions
    assert isinstance(output, Extracted)
    assert output.raw == RawExtraction.model_validate(json.loads(PASSING)["raw_extraction"])
    assert server.requests == 2 + repair_calls
    assert output.provenance.input_tokens == 10 * server.requests
    assert output.provenance.output_tokens == 5 * server.requests
    # The result no longer comes from one answer.
    assert output.provenance.raw_output is None
    assert output.provenance.prompt_version is None

    (record,) = audit_records(audit)
    assert record["image_sha256"] == hashlib.sha256(IMAGE).hexdigest()
    assert record["configuration"]["repair_limit"] == 3
    assert record["final_output"] == output.model_dump(mode="json")

    failed_try, first = record["first_tries"]
    assert failed_try["output"]["kind"] == "schema_invalid"
    assert first["output"]["provenance"]["raw_output"] == FAILING
    assert record["first_not_started"] is None
    assert record["first_rule_results"] == {
        "line_rule": "fail",
        "line_results": ["fail"],
        "subtotal_rule": "fail",
        "total_rule": "pass",
        "tax_treatment": None,
        "tax_unverified": False,
    }

    calls = record["repair_calls"]
    assert [call["number"] for call in calls] == list(range(1, repair_calls + 1))
    assert {call["source"] for call in calls} == {source}
    assert [call["trigger"] is None for call in calls] == [blind] * repair_calls

    assert calls[0]["output"]["kind"] == "schema_invalid"
    assert calls[0]["rule_results"] is None
    assert all(call["applied_changes"] == [] for call in calls[:-1])

    assert calls[-1]["output"]["provenance"]["raw_output"] == PASSING
    assert calls[-1]["rule_results"]["line_results"] == ["pass"]
    assert calls[-1]["applied_fields"] == ["line_items[0].line_amount"]
    assert calls[-1]["applied_changes"] == [LINE_AMOUNT_CHANGE]

    assert record["repair_limit_used"] == repair_calls
    assert record["repair_source"] == source
    assert record["repair_classification"] == "two_rules"
    assert record["final_rule_results"]["line_rule"] == "pass"
    assert record["final_rule_results"]["subtotal_rule"] == "pass"


def test_pipeline_keeps_the_first_extraction_when_every_repair_call_fails(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    answer_in_order(server, monkeypatch, FAILING, INVALID)
    audit = use_settings(tmp_path, monkeypatch, repair_enabled=True)

    output = create().extract(PIPELINE_REQUEST)

    assert isinstance(output, Extracted)
    assert output.raw == RawExtraction.model_validate(json.loads(FAILING)["raw_extraction"])
    assert output.provenance.raw_output == FAILING
    assert output.provenance.input_tokens == 30

    (record,) = audit_records(audit)
    assert [call["output"]["kind"] for call in record["repair_calls"]] == ["schema_invalid"] * 2
    assert record["repair_limit_used"] == 2
    assert record["repair_source"] is None
    assert record["repair_classification"] is None
    assert record["final_rule_results"] == record["first_rule_results"]


@pytest.mark.parametrize("fails_at", [1, 2], ids=["first_extraction", "repair_call"])
def test_pipeline_saves_no_provider_error_text_and_stops_after_a_rejected_key(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, fails_at: int
) -> None:
    server.error_message = "Incorrect API key provided: SECRET-KEY"

    def body(number: int) -> bytes:
        if number >= fails_at:
            server.status = 401
        return response_body(FAILING)

    monkeypatch.setitem(globals(), "numbered_body", body)
    server.numbered = True
    audit = use_settings(tmp_path, monkeypatch, repair_limit=4, repair_enabled=True)

    output = create().extract(PIPELINE_REQUEST)

    assert server.requests == fails_at  # no further call (EXT-04, REP-13)
    assert "SECRET" not in output.model_dump_json()
    assert "SECRET" not in audit.read_text(encoding="utf-8")

    (record,) = audit_records(audit)
    calls = record["first_tries"] if fails_at == 1 else record["repair_calls"]
    assert calls[-1]["output"]["detail"] == "LMAuthError (status 401)"
    assert record["repair_limit_used"] == fails_at - 1
    if fails_at == 2:
        assert isinstance(output, Extracted)
        assert record["final_rule_results"] == record["first_rule_results"]


def test_pipeline_audits_a_failed_first_extraction(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    answer_in_order(server, monkeypatch, INVALID)
    audit = use_settings(tmp_path, monkeypatch, repair_enabled=True)

    create().extract(PIPELINE_REQUEST)

    (record,) = audit_records(audit)
    assert [(each["model"], each["role"]) for each in record["first_tries"]] == [
        ("openai/test-model", "primary"),
        ("openai/test-model", "primary"),
        ("openai/test-fallback", "fallback"),
    ]
    assert record["repair_calls"] == []
    assert record["first_rule_results"] is None
    assert record["final_rule_results"] is None
    assert record["final_output"]["kind"] == "schema_invalid"


@pytest.mark.parametrize("last_cost, total", [(0.4, 1.0), (None, None)])
def test_pipeline_cost_is_known_only_if_every_call_reports_it(
    server: FakeServer,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    last_cost: float | None,
    total: float | None,
) -> None:
    answer_in_order(server, monkeypatch, INVALID, FAILING, INVALID, PASSING)
    use_settings(tmp_path, monkeypatch, repair_enabled=True)
    costs = [0.1, 0.2, 0.3, last_cost]

    def usage(_entry: Mapping[str, object]) -> telemetry.ModelUsage:
        return telemetry.ModelUsage(input_tokens=10, output_tokens=5, cost_usd=costs[server.requests - 1])

    monkeypatch.setattr(vlm_extractor, "read_model_usage", usage)

    provenance = create().extract(PIPELINE_REQUEST).provenance

    assert server.requests == 4
    assert provenance.cost_usd == (None if total is None else pytest.approx(total))
    assert provenance.input_tokens == 40


def test_pipeline_repairs_with_the_fallback_that_succeeded(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    answer_in_order(server, monkeypatch, INVALID, INVALID, FAILING, PASSING)
    audit = use_settings(tmp_path, monkeypatch, repair_enabled=True)

    output = create().extract(PIPELINE_REQUEST)

    assert server.models == ["test-model", "test-model", "test-fallback", "test-fallback"]
    assert output.provenance.model == "openai/test-fallback"
    (record,) = audit_records(audit)
    assert record["repair_calls"][0]["output"]["provenance"]["model"] == "openai/test-fallback"


@pytest.mark.parametrize(
    "changes, sources",
    [
        ({}, []),
        ({"repair_enabled": True}, ["repair_attempt"] * 3),
        ({"blind_enabled": True}, ["blind_extraction"] * 3),
        (
            {"blind_enabled": True, "repair_enabled": True, "blind_tries_before_repair": 2},
            ["blind_extraction", "blind_extraction", "repair_attempt"],
        ),
        ({"blind_enabled": True, "repair_limit": 0}, []),
    ],
    ids=["off", "repair", "blind", "both", "limit-0"],
)
def test_pipeline_repair_configurations(
    server: FakeServer,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    changes: dict[str, object],
    sources: list[str],
) -> None:
    answer_in_order(server, monkeypatch, FAILING)
    settings: dict[str, object] = {"repair_limit": 3} | changes
    audit = use_settings(tmp_path, monkeypatch, **settings)

    create().extract(PIPELINE_REQUEST)

    (record,) = audit_records(audit)
    assert [call["source"] for call in record["repair_calls"]] == sources
    assert server.requests == 1 + len(sources)


BOTH = {"blind_enabled": True, "repair_enabled": True, "repair_limit": 3}


@pytest.mark.parametrize(
    "changes, message",
    [
        (BOTH, "threshold is required"),
        (BOTH | {"blind_tries_before_repair": 3}, "leave budget"),
        (BOTH | {"blind_tries_before_repair": 1}, "cannot satisfy min_occurrences"),
        ({"blind_enabled": True, "repair_limit": 1}, "cannot satisfy min_occurrences"),
        ({"blind_tries_before_repair": 1}, "requires both"),
        ({"blind_enabled": True, "blind_tries_before_repair": 2}, "requires both"),
        ({"repair_enabled": True, "blind_tries_before_repair": 1}, "requires both"),
        ({"api_key": "secret"}, "Extra inputs"),
        ({"worker_wait_seconds": -1.0}, "worker_wait_seconds"),
    ],
)
def test_pipeline_rejects_a_configuration(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, changes: dict[str, object], message: str
) -> None:
    use_settings(tmp_path, monkeypatch, **changes)

    with pytest.raises(ValueError, match=message):
        create()


def test_pipeline_requires_a_worker_wait(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    configure_test_pipeline(tmp_path, monkeypatch)
    settings = pipeline_settings()
    del settings["worker_wait_seconds"]
    (tmp_path / "pipeline.json").write_text(json.dumps(settings), encoding="utf-8")

    with pytest.raises(ValueError, match="worker_wait_seconds"):
        create()


def test_pipeline_version_identifies_the_configuration(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def version(**changes: object) -> str:
        use_settings(tmp_path, monkeypatch, **changes)
        return create().descriptor.version

    first = version()

    assert first.startswith("test+")
    assert version() == first
    assert version(worker_wait_seconds=1) == first  # the same value, written differently
    assert version(repair_enabled=True) != first

    monkeypatch.setenv("OPENAI_API_KEY", "another-key")
    assert version() == first

    audit = use_settings(tmp_path, monkeypatch)
    output = create().extract(PIPELINE_REQUEST)
    (record,) = audit_records(audit)
    assert output.provenance.version == first
    assert record["configuration"]["version"] == "test"
    assert record["first_tries"][0]["output"]["provenance"]["version"] == "test"
    assert "another-key" not in audit.read_text(encoding="utf-8")


def test_pipeline_audit_never_overwrites(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    audit = use_settings(tmp_path, monkeypatch)
    pipeline, late = create(), create()

    pipeline.extract(PIPELINE_REQUEST)
    pipeline.extract(PIPELINE_REQUEST)
    saved = audit.read_bytes()

    assert [record["receipt_index"] for record in audit_records(audit)] == [0, 1]
    with pytest.raises(FileExistsError):
        create()
    with pytest.raises(FileExistsError):
        late.extract(PIPELINE_REQUEST)
    assert server.requests == 2  # the refused pipeline made no model call
    assert audit.read_bytes() == saved


def test_pipeline_audit_folder_can_be_created_after_the_pipeline(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    use_settings(tmp_path, monkeypatch)
    folder = tmp_path / "runs" / "new"
    monkeypatch.setenv("RECEIPTLENS_PIPELINE_AUDIT", str(folder / "calls.jsonl"))
    pipeline = create()

    with pytest.raises(FileNotFoundError):
        pipeline.extract(PIPELINE_REQUEST)
    assert server.requests == 0

    folder.mkdir(parents=True)  # as the Evaluation Harness does
    pipeline.extract(PIPELINE_REQUEST)
    assert len(audit_records(folder / "calls.jsonl")) == 1


def test_pipeline_rejects_an_audit_path_below_a_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    use_settings(tmp_path, monkeypatch)
    monkeypatch.setenv("RECEIPTLENS_PIPELINE_AUDIT", str(tmp_path / "pipeline.json" / "calls.jsonl"))

    with pytest.raises(NotADirectoryError):
        create()


def test_pipeline_waits_for_a_worker_before_the_next_receipt(
    server: FakeServer, workers: WorkerLimit, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The wait is longer than the whole time budget of the First Extraction, and is not part of it.
    retry = retry_config().model_dump() | {"timeout_seconds": 0.5, "max_elapsed_seconds": 0.5}
    audit = use_settings(tmp_path, monkeypatch, retry=retry, worker_limit=1, worker_wait_seconds=10.0)
    pipeline = create()
    assert workers.acquire(0)  # an abandoned call still holds the only worker
    timer = threading.Timer(0.8, workers.release)
    timer.start()

    output = pipeline.extract(PIPELINE_REQUEST)
    timer.join()

    assert isinstance(output, Extracted)
    assert server.requests == 1
    assert output.provenance.latency_seconds is not None
    assert output.provenance.latency_seconds >= 0.7  # the wait is part of the total latency
    (record,) = audit_records(audit)
    assert [each["number"] for each in record["first_tries"]] == [1]
    assert record["first_elapsed_seconds"] < 0.6
    wait_for_no_workers(workers)


def test_pipeline_stops_waiting_for_a_worker(
    server: FakeServer, workers: WorkerLimit, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    use_settings(tmp_path, monkeypatch, worker_limit=1, worker_wait_seconds=0.1)
    pipeline = create()
    assert workers.acquire(0)

    with pytest.raises(CallNotStarted, match="No worker became available within 0.1 seconds"):
        pipeline.extract(PIPELINE_REQUEST)

    assert server.requests == 0
    assert workers.outstanding == 1  # only the one taken above
    workers.release()


def test_waiting_for_a_worker_keeps_the_limit(workers: WorkerLimit) -> None:
    workers.configure(1)

    for _ in range(3):
        wait_for_worker(0)  # takes no worker for itself
    assert workers.outstanding == 0

    assert workers.acquire(0)
    with pytest.raises(CallNotStarted):
        wait_for_worker(0)
    assert workers.outstanding == 1  # a failed wait releases nothing
    assert not workers.acquire(0)

    workers.release()
    wait_for_worker(0)
    assert workers.outstanding == 0


def test_pipeline_does_not_repeat_a_setup_failure(
    server: FakeServer, workers: WorkerLimit, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    retry = retry_config().model_dump() | {"primary_model": "openai/"}
    use_settings(tmp_path, monkeypatch, retry=retry)
    setups: list[str] = []
    real = vlm_extractor.VLMExtractor

    def build(model: str, version: str, timeout_seconds: float, temperature: float | None, instructions: str | None) -> VLMExtractor:
        setups.append(model)
        return real(model=model, version=version, timeout_seconds=timeout_seconds, temperature=temperature)

    monkeypatch.setattr(vlm_extractor, "VLMExtractor", build)

    with pytest.raises(CallNotStarted, match="setup failed"):
        create().extract(PIPELINE_REQUEST)

    assert setups == ["openai/"]
    assert server.requests == 0
    assert workers.outstanding == 0


def test_pipeline_audits_a_retry_that_found_no_worker(
    server: FakeServer, workers: WorkerLimit, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    server.drip = True  # the first call outlives its deadline and keeps the only worker
    retry = retry_config().model_dump() | {"timeout_seconds": TIMEOUT_SECONDS}
    audit = use_settings(tmp_path, monkeypatch, retry=retry, worker_limit=1)

    output = create().extract(PIPELINE_REQUEST)

    assert isinstance(output, ExtractorFailure)
    assert output.kind == "timeout"
    (record,) = audit_records(audit)
    assert len(record["first_tries"]) == server.requests == 1
    assert record["first_not_started"] == {
        "reason": "No worker became available before the deadline",
        "error_type": None,
    }
    server.release.set()
    wait_for_no_workers(workers)


def test_pipeline_audit_leaves_out_the_text_of_a_setup_error(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    answer_in_order(server, monkeypatch, INVALID)
    audit = use_settings(tmp_path, monkeypatch)
    real = vlm_extractor.VLMExtractor

    def build(model: str, version: str, timeout_seconds: float, temperature: float | None, instructions: str | None) -> VLMExtractor:
        if model == "openai/test-fallback":
            raise LMConfigurationError("bad key secret-key")
        return real(model=model, version=version, timeout_seconds=timeout_seconds, temperature=temperature)

    monkeypatch.setattr(vlm_extractor, "VLMExtractor", build)

    create().extract(PIPELINE_REQUEST)

    (record,) = audit_records(audit)
    assert record["first_not_started"] == {
        "reason": "Model call setup failed",
        "error_type": "LMConfigurationError",
    }
    assert "secret-key" not in audit.read_text(encoding="utf-8")


# EXT-08 and EXT-09: what is sent, and to whom


@pytest.mark.parametrize("changes", [{"primary_model": "openai/unlisted"}, {"fallback_model": "openai/unlisted"}], ids=str)
def test_ext_09_an_unlisted_provider_is_refused_at_start_up(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, changes: dict[str, str]
) -> None:
    audit = use_settings(tmp_path, monkeypatch, retry=retry_config().model_dump() | changes)

    with pytest.raises(ProviderNotRecorded, match="openai/unlisted"):
        create()

    # Without the pipeline too, and before the primary model gets the image.
    with pytest.raises(ProviderNotRecorded, match="openai/unlisted"):
        run(**changes)
    assert server.requests == 0
    assert not audit.exists()


def test_ext_09_the_environment_cannot_redirect_a_recorded_model(
    server: FakeServer, extractor: VLMExtractor, monkeypatch: pytest.MonkeyPatch
) -> None:
    for name in ("OPENAI_BASE_URL", "OPENAI_API_BASE"):
        monkeypatch.setenv(name, "http://127.0.0.1:9/v1")  # nothing listens there

    assert isinstance(_extract(extractor), Extracted)
    assert server.requests == 1


def test_ext_08_no_call_sends_metadata_or_identifiers(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The First Extraction and its Retry, a Blind Extraction and a Repair Attempt."""
    exif = Image.Exif()
    exif[0x0110] = "SECRET-CAMERA"
    file = BytesIO()
    Image.new("RGB", (8, 8), "white").save(file, "JPEG", exif=exif, comment=b"SECRET-COMMENT")
    photo = file.getvalue()
    assert b"SECRET-CAMERA" in photo
    sent: list[str] = []

    def body(number: int) -> bytes:
        sent.append(server.last_request)
        return response_body(INVALID if number == 1 else FAILING)

    monkeypatch.setitem(globals(), "numbered_body", body)
    server.numbered = True
    use_settings(tmp_path, monkeypatch, **(BOTH | {"blind_tries_before_repair": 2}))

    create().extract(ExtractionRequest(image=photo, media_type="image/jpeg"))

    assert len(sent) == 5
    for request in sent:
        (url,) = [part["image_url"] for part in json.loads(request)["input"][0]["content"] if part["type"] == "input_image"]
        image = base64.b64decode(url.removeprefix("data:image/jpeg;base64,"))
        assert b"SECRET" not in image
        with Image.open(BytesIO(image)) as opened:
            assert not opened.getexif()
            assert "comment" not in opened.info
        assert hashlib.sha256(photo).hexdigest() not in request
        assert "SECRET" not in request


# EXT-07: the context and the sampling parameters


@both_calls
@pytest.mark.parametrize("status", [200, 500])
def test_the_context_of_every_call_is_kept_without_the_image(server: FakeServer, call: Call, status: int) -> None:
    server.status = status
    extractor = VLMExtractor(model="openai/test-model", version="test", timeout_seconds=5, temperature=0.0)

    context = call(extractor).provenance.context

    assert json.loads(server.last_request)["temperature"] == 0.0
    assert context is not None
    assert base64.b64encode(without_metadata(IMAGE, "image/png")).decode() not in context
    record = json.loads(context)
    assert record["sampling"]["temperature"] == 0.0
    assert "Extract the Fields of a receipt" in record["system"]
    assert "<image>" in record["messages"][0]["content"]
    assert ("unreadable_field" in json.dumps(record["messages"])) == (call is _repair)


def test_without_a_temperature_none_is_sent(server: FakeServer, extractor: VLMExtractor) -> None:
    context = _extract(extractor).provenance.context
    assert "temperature" not in json.loads(server.last_request)
    assert context is not None
    assert json.loads(context)["sampling"]["temperature"] is None


def test_pipeline_requires_a_stated_temperature(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    configure_test_pipeline(tmp_path, monkeypatch)
    settings = pipeline_settings()
    del settings["temperature"]
    (tmp_path / "pipeline.json").write_text(json.dumps(settings), encoding="utf-8")

    with pytest.raises(ValueError, match="temperature"):
        create()


# The Posting Policy and the metrics

DAY = date(2026, 12, 30)
MEALS = ExpenseCategory.MEALS


def receipt_answer(line_amount: str = "35.000", subtotal: str = "35.000", total: str = "35.000", **fields: object) -> str:
    """A receipt in the Plausible Range. Without changes every rule passes."""
    answer = json.loads(one_line_receipt(line_amount).replace('"100"', '"35.000"'))
    answer["raw_extraction"] |= {"subtotal": _read(subtotal), "total": _read(total)} | fields
    return json.dumps(answer)


GOOD = receipt_answer()
WRONG_LINE = receipt_answer("36.000")


@pytest.mark.parametrize(
    ("answers", "reasons", "classification"),
    [
        ([GOOD], [], None),
        ([WRONG_LINE, GOOD], [], "two_rules"),
        ([receipt_answer(total="36.000"), GOOD], [ReviewReason.RISKY_REPAIR], "risky"),
        (
            [receipt_answer("36.000", "37.000"), GOOD],
            [ReviewReason.REPAIRED_AMOUNT],
            "several_fields",
        ),
        ([WRONG_LINE, WRONG_LINE], [ReviewReason.LINE_RULE_FAILED, ReviewReason.ARITHMETIC_FAILED], None),
        ([WRONG_LINE, INVALID], [ReviewReason.LINE_RULE_FAILED, ReviewReason.ARITHMETIC_FAILED], None),
        ([INVALID], [ReviewReason.SCHEMA_INVALID], None),
        (
            [receipt_answer(currency_marker=_read("$"))],
            [ReviewReason.ARITHMETIC_UNCHECKABLE],
            None,
        ),
        ([receipt_answer(currency_marker=_read("USD"))], [ReviewReason.UNSUPPORTED_CURRENCY], None),
        ([receipt_answer(subtotal="35,000")], [ReviewReason.INCONSISTENT_SEPARATORS], None),
    ],
    ids=[
        "full", "repaired", "risky", "several fields", "not repaired", "repair call failed", "invalid output",
        "ambiguous currency", "unsupported currency", "separators",
    ],
)
def test_pipeline_result_reaches_the_posting_policy(
    server: FakeServer,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    answers: list[str],
    reasons: list[ReviewReason],
    classification: str | None,
) -> None:
    answer_in_order(server, monkeypatch, *answers)
    use_settings(tmp_path, monkeypatch, repair_enabled=True, repair_limit=1)
    pipeline = create()

    result = pipeline.extract_detailed(PIPELINE_REQUEST)
    record = pipeline.decide(result, DAY, MEALS)

    decision = record.decision
    if reasons:
        assert decision.outcome is PostingOutcome.NEEDS_REVIEW
        # The receipts print no date, which is listed only beside another reason (POL-03).
        found = [reason for reason in decision.review_reasons if reason is not ReviewReason.MISSING_DATE]
        assert set(reasons) <= set(found)
    else:
        assert decision.outcome is PostingOutcome.ELIGIBLE
    assert (record.repair.classification if record.repair else None) == classification
    assert (record.repair.source if record.repair else None) == ("repair_attempt" if classification else None)
    if result.repair is not None:
        assert record.arithmetic == result.repair.current.arithmetic

    # Without a category nothing can be Auto-posted (CAT-05).
    assert pipeline.decide(result, DAY, None).decision.outcome is PostingOutcome.NEEDS_REVIEW


@pytest.mark.parametrize("kind", ["error", "timeout"])
def test_a_failed_first_extraction_needs_review(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, kind: str
) -> None:
    retry = retry_config().model_dump() | {"timeout_seconds": TIMEOUT_SECONDS, "max_extraction_tries": 2, "max_primary_tries": 1}
    use_settings(tmp_path, monkeypatch, retry=retry)
    server.hang = kind == "timeout"
    server.status = 401
    pipeline = create()

    result = pipeline.extract_detailed(PIPELINE_REQUEST)

    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == kind
    decision = pipeline.decide(result, DAY, MEALS).decision
    assert decision.review_reasons == (ReviewReason.EXTRACTION_FAILED,)
    server.release.set()


@pytest.mark.parametrize(
    ("changes", "source"),
    [
        ({}, None),
        ({"repair_enabled": True}, "repair_attempt"),
        ({"blind_enabled": True}, "blind_extraction"),
        ({"blind_enabled": True, "repair_enabled": True, "blind_tries_before_repair": 2}, "blind_extraction"),
    ],
    ids=["off", "repair", "blind", "both"],
)
def test_the_metrics_of_each_experiment_configuration(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, changes: dict[str, object], source: str | None
) -> None:
    """The harness, the pipeline, its audit file, the Posting Policy and the metrics together."""
    dataset = tmp_path / "raw"
    dataset.mkdir()
    rows: list[str] = []
    for number, shade in enumerate((0, 255)):
        (dataset / f"{number}.png").write_bytes(png(shade))
        label = json.dumps({"gt_parse": {"total": {"total_price": "35.000"}, "gold": "GOLD-LABEL"}})
        rows.append(
            json.dumps({
                "hf_split": "validation", "row_idx": number, "image": f"{number}.png",
                "image_sha256": hashlib.sha256(png(shade)).hexdigest(), "ground_truth": label,
            })
        )
    (dataset / "dev_validation.jsonl").write_text("\n".join(rows) + "\n", encoding="utf-8")
    split = {"sealed": False, "hf_split": "validation", "indices": [0, 1]}
    monkeypatch.setattr(harness, "MANIFEST", {"splits_sha256": "test", "splits": {"dev_validation": split}})
    sent: list[str] = []

    def body(number: int) -> bytes:
        sent.append(server.last_request)
        return response_body(WRONG_LINE if number == 2 else GOOD)  # only the First Extraction of the second Receipt fails

    monkeypatch.setitem(globals(), "numbered_body", body)
    server.numbered = True
    use_settings(tmp_path, monkeypatch, repair_limit=3, **changes)
    out = tmp_path / "run"
    monkeypatch.setenv("RECEIPTLENS_PIPELINE_AUDIT", str(out / "audit.jsonl"))
    extractor, seen = harness.load_extractor("receiptlens_ai.pipeline")

    harness.run(extractor, "dev_validation", dataset, out, seen)

    assert not any("GOLD-LABEL" in request for request in sent)

    # This run has no categorizer, so without categories no Auto-post figure is made up.
    assert metrics.more_metrics(out, dataset)["auto_post"] is None

    figures = metrics.more_metrics(out, dataset, categories=[MEALS, MEALS])["auto_post"]
    assert figures["auto_posted"] == (1 if source is None else 2)
    assert figures["precision_total_only"] == 1
    if source is None:
        assert set(figures["by_repair_source"]) == {"no_repair"}
        assert figures["review_reasons"]["arithmetic_failed"] == 1
    else:
        assert figures["by_repair_source"][source]["auto_posted"] == 1
        assert figures["by_repair_classification"]["two_rules"]["auto_posted"] == 1

    # An audit file of other Receipts is refused.
    lines = (out / "audit.jsonl").read_text(encoding="utf-8").splitlines()
    (out / "audit.jsonl").write_text("\n".join(reversed(lines)) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="does not describe"):
        metrics.more_metrics(out, dataset)


def test_no_response_is_stored_at_the_provider(server: FakeServer, extractor: VLMExtractor) -> None:
    _extract(extractor)

    assert json.loads(server.last_request)["store"] is False


def compiled(tmp_path: Path, instructions: str) -> str:
    path = tmp_path / "program.json"
    ExtractionModule(instructions).save(str(path))
    return str(path)


@pytest.mark.parametrize(
    "step, uses_compiled",
    [({}, True), ({"blind_enabled": True}, True), ({"repair_enabled": True}, False)],
    ids=["first extraction", "blind extraction", "repair attempt"],
)
def test_a_compiled_program_replaces_the_extraction_instructions(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, step: dict[str, object], uses_compiled: bool
) -> None:
    answer_in_order(server, monkeypatch, FAILING)
    use_settings(tmp_path, monkeypatch, compiled_program=compiled(tmp_path, "COMPILED TEXT"), **step)

    output = compiled_pipeline.create().extract(PIPELINE_REQUEST)

    assert ("COMPILED TEXT" in server.last_request) is uses_compiled
    changed = signature_version(ExtractionSignature.with_instructions("COMPILED TEXT"))
    assert output.provenance.prompt_version == changed != signature_version(ExtractionSignature)


def test_the_version_follows_the_content_of_the_compiled_program(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def version(instructions: str) -> str:
        use_settings(tmp_path, monkeypatch, compiled_program=compiled(tmp_path, instructions))
        return compiled_pipeline.create().descriptor.version

    assert version("one") == version("one") != version("two")


def test_each_entry_point_refuses_the_other_kind_of_program(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    use_settings(tmp_path, monkeypatch)
    with pytest.raises(ValueError, match="compiled_pipeline"):
        compiled_pipeline.create()

    use_settings(tmp_path, monkeypatch, compiled_program=compiled(tmp_path, "text"))
    with pytest.raises(ValueError, match="compiled_pipeline"):
        create()


# The categorizer in a run: one Expense Category per Receipt, and its cost (EXT-10)

CATEGORIZATION = {
    "model": "openai/test-model",
    "max_tries": 2,
    "timeout_seconds": 5.0,
    "initial_backoff_seconds": 0.0,
    "max_backoff_seconds": 1.0,
}


def category_answer(category: str) -> str:
    return json.dumps({"categorization": {"expense_category": category}})


def is_categorization(request: str) -> bool:
    return "Choose the one Expense Category" in request


def report_costs(server: FakeServer, monkeypatch: pytest.MonkeyPatch, *costs: float | None) -> None:
    """The cost of each model call, in the order of the requests."""

    def usage(_entry: Mapping[str, object]) -> telemetry.ModelUsage:
        return telemetry.ModelUsage(input_tokens=10, output_tokens=5, cost_usd=costs[server.requests - 1])

    for module in (vlm_extractor, categorizer):
        monkeypatch.setattr(module, "read_model_usage", usage)


def test_a_run_saves_one_category_per_receipt_and_counts_its_cost(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The harness, the pipeline with the categorizer, the audit file, the Posting Policy and the metrics together."""
    dataset = tmp_path / "raw"
    dataset.mkdir()
    rows: list[str] = []
    for number in range(3):
        image = png(number)
        (dataset / f"{number}.png").write_bytes(image)
        label = json.dumps({"gt_parse": {"total": {"total_price": "35.000"}, "gold": "GOLD-LABEL"}})
        rows.append(
            json.dumps({
                "hf_split": "validation", "row_idx": number, "image": f"{number}.png",
                "image_sha256": hashlib.sha256(image).hexdigest(), "ground_truth": label,
            })
        )
    (dataset / "dev_validation.jsonl").write_text("\n".join(rows) + "\n", encoding="utf-8")
    split = {"sealed": False, "hf_split": "validation", "indices": [0, 1, 2]}
    monkeypatch.setattr(harness, "MANIFEST", {"splits_sha256": "test", "splits": {"dev_validation": split}})
    sent: list[str] = []
    answers = [
        GOOD, category_answer("meals"),
        GOOD, category_answer("drinks"), category_answer("drinks"),  # no valid category after both tries
        INVALID, INVALID, INVALID,  # the First Extraction fails, so there is nothing to categorise
    ]  # fmt: skip

    def body(number: int) -> bytes:
        sent.append(server.last_request)
        return response_body(answers[number - 1])

    monkeypatch.setitem(globals(), "numbered_body", body)
    server.numbered = True
    report_costs(server, monkeypatch, 0.1, 0.02, 0.1, 0.02, 0.02, 0.1, 0.1, 0.1)
    use_settings(tmp_path, monkeypatch, categorization=CATEGORIZATION)
    out = tmp_path / "run"
    monkeypatch.setenv("RECEIPTLENS_PIPELINE_AUDIT", str(out / "audit.jsonl"))
    extractor, seen = harness.load_extractor("receiptlens_ai.pipeline")

    harness.run(extractor, "dev_validation", dataset, out, seen)

    assert [is_categorization(request) for request in sent] == [False, True, False, True, True, False, False, False]
    assert not any("GOLD-LABEL" in request for request in sent)

    assert metrics.saved_categories(out) == [MEALS, None, None]
    found = [record["categorization"] for record in audit_records(out / "audit.jsonl")]
    assert found[0]["category_list_version"] == "v1"
    assert [call["raw_output"] for call in found[0]["calls"]] == [category_answer("meals")]
    assert [call["failure"] for call in found[1]["calls"]] == ["schema_invalid", "schema_invalid"]
    assert found[2] is None

    run_record = json.loads((out / "run.json").read_text(encoding="utf-8"))
    assert run_record["cost_usd"] == pytest.approx(0.12 + 0.14 + 0.3)
    assert run_record["mean_cost_per_receipt_usd"] == pytest.approx((0.12 + 0.14 + 0.3) / 3)
    assert run_record["receipts_with_unknown_cost"] == 0

    figures = metrics.more_metrics(out, dataset)["auto_post"]
    assert (figures["receipts"], figures["auto_posted"]) == (3, 1)
    assert figures["review_reasons"]["no_category"] == 1
    assert figures["review_reasons"]["schema_invalid"] == 1


def test_the_category_is_chosen_from_the_result_after_repair(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    answer_in_order(server, monkeypatch, WRONG_LINE, GOOD, category_answer("meals"))
    use_settings(tmp_path, monkeypatch, repair_enabled=True, categorization=CATEGORIZATION)
    pipeline = create()

    result = pipeline.extract_detailed(PIPELINE_REQUEST)

    assert server.requests == 3
    assert is_categorization(server.last_request)
    assert "35000" in server.last_request  # as repaired
    assert "36000" not in server.last_request
    assert result.categorization is not None
    assert result.categorization.expense_category is MEALS
    assert pipeline.decide(result, DAY, MEALS).decision.outcome is PostingOutcome.ELIGIBLE


def test_the_totals_of_a_receipt_include_every_categorization_call(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    answer_in_order(server, monkeypatch, GOOD, category_answer("drinks"), category_answer("meals"))
    use_settings(tmp_path, monkeypatch, categorization=CATEGORIZATION)
    report_costs(server, monkeypatch, 0.1, 0.02, 0.03)

    provenance = create().extract(PIPELINE_REQUEST).provenance

    assert provenance.cost_usd == pytest.approx(0.15)
    assert (provenance.input_tokens, provenance.output_tokens) == (30, 15)
    assert provenance.raw_output == GOOD  # still what the extraction returned


def test_an_unknown_categorization_cost_is_not_counted_as_0(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    answer_in_order(server, monkeypatch, GOOD, category_answer("meals"))
    use_settings(tmp_path, monkeypatch, categorization=CATEGORIZATION)
    report_costs(server, monkeypatch, 0.1, None)

    assert create().extract(PIPELINE_REQUEST).provenance.cost_usd is None


def test_a_receipt_without_evidence_costs_no_categorization_call(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    audit = use_settings(tmp_path, monkeypatch, categorization=CATEGORIZATION)  # ANSWER has only a total
    report_costs(server, monkeypatch, 0.1)

    output = create().extract(PIPELINE_REQUEST)

    assert server.requests == 1
    assert output.provenance.cost_usd == pytest.approx(0.1)
    (record,) = audit_records(audit)
    assert record["categorization"] == {"expense_category": None, "category_list_version": "v1", "calls": []}


def test_a_setup_failure_of_the_categorizer_stops_the_run(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A technical error is not a missing category (ADR 8, open point 7)."""
    answer_in_order(server, monkeypatch, GOOD)
    use_settings(tmp_path, monkeypatch, categorization=CATEGORIZATION)
    pipeline = create()

    def fail(*_: object) -> None:
        raise LMConfigurationError("no API key")

    monkeypatch.setattr(categorizer.LLMCategorizer, "categorize", fail)

    with pytest.raises(LMConfigurationError):
        pipeline.extract(PIPELINE_REQUEST)


def test_ext_09_an_unlisted_categorizer_model_is_refused_at_start_up(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    audit = use_settings(tmp_path, monkeypatch, categorization=CATEGORIZATION | {"model": "openai/unlisted"})

    with pytest.raises(ProviderNotRecorded, match="openai/unlisted"):
        create()
    assert server.requests == 0
    assert not audit.exists()


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"max_tries": 0}, "max_tries"),
        ({"timeout_seconds": 0}, "timeout_seconds"),
        ({"initial_backoff_seconds": 2.0}, "backoff"),
        ({"api_key": "secret"}, "Extra inputs"),
    ],
)
def test_pipeline_rejects_a_categorizer_configuration(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, changes: dict[str, object], message: str
) -> None:
    use_settings(tmp_path, monkeypatch, categorization=CATEGORIZATION | changes)

    with pytest.raises(ValueError, match=message):
        create()


def test_a_run_states_whether_it_has_a_categorizer(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    configure_test_pipeline(tmp_path, monkeypatch)
    settings = pipeline_settings()
    del settings["categorization"]
    (tmp_path / "pipeline.json").write_text(json.dumps(settings), encoding="utf-8")

    with pytest.raises(ValueError, match="categorization"):
        create()


@pytest.mark.parametrize("temperature", [0.0, 0.5, None])
def test_the_categorizer_uses_the_temperature_of_the_run(
    server: FakeServer, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, temperature: float | None
) -> None:
    answer_in_order(server, monkeypatch, GOOD, category_answer("meals"))
    use_settings(tmp_path, monkeypatch, temperature=temperature, categorization=CATEGORIZATION)

    create().extract(PIPELINE_REQUEST)

    assert is_categorization(server.last_request)
    assert json.loads(server.last_request).get("temperature") == temperature
