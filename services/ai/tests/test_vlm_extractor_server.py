# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false
"""Run the real DSPy call path against a local fake model server. No live model is called."""

import base64
import json
import threading
from collections.abc import Callable, Iterator, Mapping
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from time import perf_counter, sleep
from types import SimpleNamespace

import dspy
import pytest
from dspy.utils.exceptions import LMConfigurationError, LMNotConfiguredError
from opentelemetry import context as otel_context
from opentelemetry.sdk.trace import ReadableSpan, TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import (
    InMemorySpanExporter,
)
from opentelemetry.trace import SpanKind, StatusCode, Tracer

from receiptlens_ai import telemetry, vlm_extractor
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
)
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
    monkeypatch.setenv("OPENAI_BASE_URL", f"http://127.0.0.1:{fake.server_port}/v1")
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
        patch.setenv("OPENAI_BASE_URL", f"http://127.0.0.1:{fake.server_port}/v1")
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
            image=b"image",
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
            image=b"image",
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
            image=b"image",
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


REQUEST = ExtractionRequest(image=b"image", media_type="image/png")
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
                image=b"image",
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

    def patient(model: str, version: str, timeout_seconds: float) -> VLMExtractor:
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
        for image in (b"one receipt", b"another receipt")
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
    image = b"SECRET-IMAGE"

    result = run_vlm_first_extraction(
        ExtractionRequest(image=image, media_type="image/png"), config=retry_config(), version="test"
    )

    # The secrets did reach the call, so their absence below means something.
    encoded = base64.b64encode(image).decode()
    assert encoded in server.last_request
    assert "SECRET-TEXT" in result.output.model_dump_json()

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
        first=validate_extraction(RawExtraction.model_validate(BROKEN_RECEIPT), extractor.descriptor, "IDR"),
        currency="IDR",
        repair_limit=limit,
        blind_enabled=True,
        repair_enabled=True,
        min_occurrences=2,
        max_candidates_per_field=5,
        rotate_triggers=False,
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
