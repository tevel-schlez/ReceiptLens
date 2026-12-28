import copy

import pytest

import harness


@pytest.fixture(autouse=True)
def own_manifest(monkeypatch: pytest.MonkeyPatch) -> None:
    """Every test gets its own copy of the manifest. `dataset` in test_harness.py cuts its splits to the made-up receipts."""
    monkeypatch.setattr(harness, "MANIFEST", copy.deepcopy(harness.MANIFEST))
