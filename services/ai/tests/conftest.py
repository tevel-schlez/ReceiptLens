"""The invented models of these tests, recorded as if ADR 14 listed them.

The real list is empty, so without this no test could build an extractor (EXT-09). The address leads nowhere, so that no
test can reach a real provider. Tests with a fake server record its address instead.
"""

import pytest
from receiptlens_ai import recorded_providers
from receiptlens_ai.recorded_providers import RecordedProvider

TEST_MODELS = (
    "openai/test-model",
    "openai/test-primary",
    "openai/test-fallback",
    "anthropic/test-model",
    "anthropic/test-fallback",
    "openai/",  # malformed: DSPy rejects it
)


@pytest.fixture(autouse=True)
def recorded_test_models(monkeypatch: pytest.MonkeyPatch) -> None:
    entries = tuple(
        RecordedProvider("test", model, "http://127.0.0.1:9/v1", False, "0 days", "test") for model in TEST_MODELS
    )
    monkeypatch.setattr(recorded_providers, "RECORDED_PROVIDERS", entries)
