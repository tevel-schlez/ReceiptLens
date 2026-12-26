"""Offline test: a pinned split still verifies when the dataset server changes its image links."""

import importlib.util
import io
import json
import urllib.error
from email.message import Message
from pathlib import Path
from typing import Any

import pytest

SPEC = importlib.util.spec_from_file_location("fetch_cord", Path(__file__).with_name("fetch_cord.py"))
assert SPEC and SPEC.loader
fetch_cord = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fetch_cord)


def test_refetch_matches_the_pinned_checksum(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: Any):
    calls = 0
    image = b"\xff\xd8 image "

    def fake_urlopen(url: str, timeout: int) -> io.BytesIO:
        nonlocal calls
        calls += 1
        if calls == 1:  # the server is still loading its index
            raise urllib.error.HTTPError(url, 503, "Service Unavailable", Message(), None)
        if "/filter?" not in url:
            return io.BytesIO(image + url.split("?")[0].encode())
        offset = int(url.split("offset=")[1].split("&")[0])
        rows = [
            {"row_idx": i, "row": {"ground_truth": f"label {i}", "image": {"src": f"https://x/{i}/image.jpg?Signature={calls}"}}}
            for i in range(offset, offset + 50)
        ]
        return io.BytesIO(json.dumps({"rows": rows}).encode())

    def no_wait(seconds: float) -> None: ...

    monkeypatch.setattr(fetch_cord.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(fetch_cord.time, "sleep", no_wait)
    manifest = tmp_path / "manifest.json"
    manifest.write_bytes(fetch_cord.DEFAULT_MANIFEST.read_bytes())

    def fetch(record: bool) -> int:
        return fetch_cord.run_fetch(manifest, tmp_path, "ci_slice", unseal_test=False, record_checksums=record)

    assert fetch(record=True) == 0
    assert fetch(record=False) == 0
    assert "[VERIFIED] ci_slice" in capsys.readouterr().out

    rows = [json.loads(line) for line in (tmp_path / "ci_slice.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 30
    for row in rows:
        assert fetch_cord.sha256_file(tmp_path / row["image"]) == row["image_sha256"]

    image = b"\xff\xd8 changed "
    assert fetch(record=False) == 3
