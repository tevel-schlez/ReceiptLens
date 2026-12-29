# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false
"""Run the real DSPy call path against a local fake model server. No live model is called."""

import json
import threading
from collections.abc import Callable, Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from time import perf_counter, sleep

import dspy
import pytest
from dspy.utils.exceptions import LMConfigurationError, LMNotConfiguredError

from receiptlens_ai import vlm_extractor
from receiptlens_ai.retry_fallback import (
    CallNotStarted,
    FailedCall,
    FirstExtractionResult,
    RetryFallbackConfig,
    WorkerLimit,
)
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


class _Handler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        server = self.server
        assert isinstance(server, FakeServer)
        server.requests += 1
        server.last_request = self.rfile.read(int(self.headers["Content-Length"])).decode()
        model = json.loads(server.last_request)["model"]
        server.models.append(model)
        if server.hang:
            server.release.wait(10)
            return
        if model in server.hang_models:
            server.release.wait(10)
        body = server.body
        if server.status != 200:
            body = json.dumps({"error": {"message": "failed", "code": server.error_code}}).encode()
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
