"""The scoring layer, on made-up receipts and a fake extractor. No CORD data is read."""

import hashlib
import json
from pathlib import Path
from typing import Any

import pytest
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorDescriptor,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    Provenance,
    RawExtraction,
)

import harness


class Fake:
    """Reads the total from the image bytes; `timeout` and `` stand for a failure and a miss."""

    descriptor = ExtractorDescriptor(
        extractor_id="fake", version="1", declared_fields=frozenset({FieldName.TOTAL}), supports_repair_attempts=False
    )

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        provenance = Provenance(extractor_id="fake", version="1", cost_usd=0.0, latency_seconds=0.5)
        text = request.image.decode()
        if text == "timeout":
            return ExtractorFailure(kind="timeout", detail="", provenance=provenance)
        total = {"state": "read", "text": text} if text else {"state": "unreadable"}
        return Extracted(raw=RawExtraction.model_validate({"total": total}), provenance=provenance)


def dataset(folder: Path, receipts: list[tuple[str, str | None]], split: str = "dev_validation") -> Path:
    """Write (what the image says, the labelled total) in the layout of data/fetch_cord.py."""
    (folder / "images").mkdir(parents=True)
    rows: list[str] = []
    for n, (image, label) in enumerate(receipts):
        (folder / f"images/{n}.jpg").write_bytes(image.encode())
        parse = {"total": {} if label is None else {"total_price": label}}
        row = {"row_idx": n, "image": f"images/{n}.jpg", "image_sha256": hashlib.sha256(image.encode()).hexdigest()}
        rows.append(json.dumps(row | {"ground_truth": json.dumps({"gt_parse": parse})}))
    (folder / f"{split}.jsonl").write_text("\n".join(rows), encoding="utf-8")
    return folder


def run(tmp_path: Path, receipts: list[tuple[str, str | None]]) -> dict[str, Any]:
    harness.run(Fake(), "dev_validation", dataset(tmp_path / "raw", receipts), tmp_path / "out", seen=frozenset({"dev_validation/0"}))
    return json.loads((tmp_path / "out/run.json").read_text(encoding="utf-8"))


def test_outcomes_and_denominators(tmp_path: Path):
    result = run(
        tmp_path,
        [
            ("45.500", "45,500"),  # correct: the same amount in another format
            ("45.501", "45.500"),  # wrong
            ("", "45.500"),  # not found
            ("timeout", "45.500"),  # failed
            ("45.500", None),  # no label: not in the denominator
        ],
    )
    assert result["all"] | {"wilson95": None} == {
        "receipts": 5, "correct": 1, "wrong": 1, "not_found": 1, "failed": 1, "no_label": 1,
        "with_label": 4, "total_exact_match": 0.25, "wilson95": None,
    }  # fmt: skip
    held_out = result["held_out"]  # without the photo seen during development
    assert (held_out["receipts"], held_out["correct"], held_out["with_label"]) == (4, 0, 3)
    assert result["seen_during_development"] == ["dev_validation/0"]


def test_an_unparseable_label_is_never_correct_and_is_listed(tmp_path: Path):
    result = run(tmp_path, [("1071.000", "1071.000")])
    assert (result["all"]["correct"], result["all"]["wrong"]) == (0, 1)
    assert result["unparseable_labels"] == ["dev_validation/0"]


def test_run_is_reproducible_from_its_record(tmp_path: Path):
    result = run(tmp_path, [("45.500", "45.500")])
    data = (tmp_path / "raw/dev_validation.jsonl").read_bytes()
    assert result["dataset_sha256"] == hashlib.sha256(data).hexdigest()
    assert (result["split"], result["extractor"]["extractor_id"]) == ("dev_validation", "fake")
    assert len(result["git_sha"]) == 40 and result["splits_sha256"] and result["python"]
    assert result["latency_seconds"] == {"p50": 0.5, "p95": 0.5}
    [prediction] = (tmp_path / "out/predictions.jsonl").read_text(encoding="utf-8").splitlines()
    assert json.loads(prediction)["output"]["raw"]["total"]["text"] == "45.500"


def test_labels_are_opened_only_after_every_prediction_is_saved(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    def gold_totals(raw_dir: Path, split: str) -> dict[str, str | None]:
        assert len((tmp_path / "out/predictions.jsonl").read_text(encoding="utf-8").splitlines()) == 2
        return {"dev_validation/0": "1.000", "dev_validation/1": "2.000"}

    monkeypatch.setattr(harness, "gold_totals", gold_totals)
    assert run(tmp_path, [("1.000", None), ("2.000", None)])["all"]["correct"] == 2


def test_a_finished_run_is_never_overwritten(tmp_path: Path):
    run(tmp_path, [("1.000", "1.000")])
    with pytest.raises(FileExistsError):
        harness.run(Fake(), "dev_validation", tmp_path / "raw", tmp_path / "out", seen=frozenset())


def test_a_changed_image_stops_the_run(tmp_path: Path):
    raw = dataset(tmp_path / "raw", [("1.000", "1.000")])
    (raw / "images/0.jpg").write_bytes(b"9.999")
    with pytest.raises(ValueError, match="dev_validation/0"):
        harness.run(Fake(), "dev_validation", raw, tmp_path / "out", seen=frozenset())


@pytest.mark.parametrize("split", ["test_official", "test_extended"])
def test_sealed_splits_are_refused(split: str, tmp_path: Path):
    with pytest.raises(SystemExit):
        harness.main(["--split", split, "--extractor", "baseline", "--out", str(tmp_path / "out")])
    raw = dataset(tmp_path / "raw", [("1.000", "1.000")], split)
    with pytest.raises(ValueError, match="sealed"):
        harness.run(Fake(), split, raw, tmp_path / "out", seen=frozenset())


@pytest.mark.parametrize(("correct", "n", "low", "high"), [(90, 100, 0.826, 0.945), (0, 10, 0.0, 0.278), (10, 10, 0.722, 1.0)])
def test_wilson_interval(correct: int, n: int, low: float, high: float):
    assert harness.wilson95(correct, n) == pytest.approx((low, high), abs=0.001)
