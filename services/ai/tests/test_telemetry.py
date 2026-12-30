from types import SimpleNamespace

import pytest

from receiptlens_ai.telemetry import ModelUsage, read_model_usage, read_raw_output, read_response_model


@pytest.mark.parametrize(
    "entry, expected",
    [
        (
            {
                "usage": {
                    "input_tokens": 100,
                    "output_tokens": 20,
                },
                "cost": 0.002,
            },
            ModelUsage(100, 20, 0.002),
        ),
        (
            {
                "usage": {
                    "prompt_tokens": 100,
                    "completion_tokens": 20,
                },
            },
            ModelUsage(100, 20, None),
        ),
        ({}, ModelUsage()),
        ({"usage": None, "cost": None}, ModelUsage()),
        (
            {
                "usage": {
                    "input_tokens": -1,
                    "output_tokens": True,
                },
                "cost": -0.01,
            },
            ModelUsage(),
        ),
        ({"cost": float("inf")}, ModelUsage()),
        ({"cost": float("nan")}, ModelUsage()),
    ],
)
def test_read_model_usage(
    entry: dict[str, object],
    expected: ModelUsage,
):
    assert read_model_usage(entry) == expected


@pytest.mark.parametrize(
    ("reported", "provider_data", "expected"),
    [
        ("test-model-2026-01-01", None, "test-model-2026-01-01"),
        ("test-model", {"model": "test-model"}, "test-model"),
        ("test-model", {"modelVersion": "test-model"}, "test-model"),
        # DSPy filled in the requested name, so the answering model is unknown.
        ("test-model", {}, None),
        ("test-model", None, None),
        ("openai/test-model", {}, None),
        (None, {}, None),
        ("", {}, None),
    ],
)
def test_read_response_model(reported: object, provider_data: object, expected: str | None) -> None:
    entry = {"response_model": reported, "response": SimpleNamespace(provider_data=provider_data)}
    assert read_response_model(entry, "openai/test-model") == expected


def test_raw_output_is_unknown_without_a_response() -> None:
    assert read_raw_output({}) is None
    assert read_raw_output({"response": SimpleNamespace(text=None)}) is None
    assert read_raw_output({"response": SimpleNamespace(text="{cut")}) == "{cut"
