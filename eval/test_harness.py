"""The scoring layer, on made-up receipts and a fake extractor. No CORD data is read."""

import hashlib
import json
import shutil
import sys
from collections.abc import Callable, Sequence
from pathlib import Path
from types import SimpleNamespace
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


INDICES = {name: spec["indices"] for name, spec in harness.MANIFEST["splits"].items()}  # of the real splits
JPEG, PNG = b"\xff\xd8\xff", b"\x89PNG\r\n\x1a\n"  # how the files start


def printed(image: bytes) -> str:
    """The text of a made-up image, which follows the signature of its format."""
    return image.removeprefix(JPEG).removeprefix(PNG).decode()


class Fake:
    """Reads the total from the image bytes; `timeout` and `` stand for a failure and a miss."""

    descriptor = ExtractorDescriptor(
        extractor_id="fake", version="1", declared_fields=frozenset({FieldName.TOTAL}), supports_repair_attempts=False
    )

    def __init__(self, **provenance: Any) -> None:
        known = {"extractor_id": "fake", "version": "1", "cost_usd": 0.25, "latency_seconds": 0.5}
        self.provenance = Provenance.model_validate(known | provenance)

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        text = printed(request.image)
        if text == "timeout":
            return ExtractorFailure(kind="timeout", detail="", provenance=self.provenance)
        total = {"state": "read", "text": text} if text else {"state": "unreadable"}
        return Extracted(raw=RawExtraction.model_validate({"total": total}), provenance=self.provenance)


def dataset(folder: Path, receipts: Sequence[tuple[str | bytes, str | None]], split: str = "dev_validation") -> Path:
    """Write (what the image says, the labelled total) as the first receipts of a split, in the layout of data/fetch_cord.py.

    These receipts become the whole split, in the copy of the manifest that conftest.py gives every test.
    A text becomes a JPEG. Bytes are written as they are, also into a file named .jpg.
    """
    spec = harness.MANIFEST["splits"][split]
    (folder / "images" / split).mkdir(parents=True)
    rows: list[str] = []
    spec["indices"] = INDICES[split][: len(receipts)]
    for n, (content, label) in zip(spec["indices"], receipts, strict=True):
        image = content if isinstance(content, bytes) else JPEG + content.encode()
        file = f"images/{split}/{n}.jpg"
        (folder / file).write_bytes(image)
        parse = {"total": {} if label is None else {"total_price": label}}
        row = {"hf_split": spec["hf_split"], "row_idx": n, "image": file, "image_sha256": hashlib.sha256(image).hexdigest()}
        rows.append(json.dumps(row | {"ground_truth": json.dumps({"gt_parse": parse})}))
    (folder / f"{split}.jsonl").write_text("\n".join(rows), encoding="utf-8")
    return folder


def run(tmp_path: Path, receipts: Sequence[tuple[str | bytes, str | None]], **provenance: Any) -> dict[str, Any]:
    harness.run(Fake(**provenance), "dev_validation", dataset(tmp_path / "raw", receipts), tmp_path / "out")
    return json.loads((tmp_path / "out/run.json").read_text(encoding="utf-8"))


def predictions(tmp_path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in (tmp_path / "out/predictions.jsonl").read_text(encoding="utf-8").splitlines()]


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


def held_out(raw: Path, seen: set[str] | None, split: str = "dev_validation") -> tuple[int | None, list[str] | None]:
    """How many receipts are held out, and which were seen."""
    out = raw.parent / f"out-{len(list(raw.parent.iterdir()))}"
    harness.run(Fake(), split, raw, out, None if seen is None else frozenset(seen))
    result = json.loads((out / "run.json").read_text(encoding="utf-8"))
    return result["held_out"] and result["held_out"]["receipts"], result["seen_during_development"]


def test_held_out_is_unknown_without_a_seen_list(tmp_path: Path):
    raw = dataset(tmp_path / "raw", [("1.000", "1.000"), ("2.000", "2.000")])
    assert held_out(raw, None) == (None, None)
    assert held_out(raw, set()) == (2, [])  # an empty list says that nothing was seen


def test_the_held_out_result_leaves_out_the_seen_receipts(tmp_path: Path):
    raw = dataset(tmp_path / "raw", [("1.000", "1.000"), ("2.000", "9.000"), ("3.000", None)])
    harness.run(Fake(), "dev_validation", raw, tmp_path / "out", frozenset({"dev_validation/0"}))
    result = json.loads((tmp_path / "out/run.json").read_text(encoding="utf-8"))
    assert (result["all"]["receipts"], result["all"]["correct"], result["all"]["with_label"]) == (3, 1, 2)
    assert (result["held_out"]["receipts"], result["held_out"]["correct"], result["held_out"]["with_label"]) == (2, 0, 1)


def test_the_same_photo_under_another_id_is_seen(tmp_path: Path):
    raw = dataset(tmp_path / "raw", [("1.000", None), ("2.000", None), ("1.000", None)])
    assert held_out(raw, {"dev_validation/0"}) == (1, ["dev_validation/0", "dev_validation/2"])  # twice in one split
    dataset(raw, [("7.000", None), ("2.000", None)], "dev_train")
    assert held_out(raw, {"dev_train/1"}) == (2, ["dev_validation/1"])  # in another split


@pytest.mark.parametrize("image_in_slice", ["7.000", "the same photo, saved again"])
def test_a_receipt_of_a_slice_is_seen_under_its_id_in_the_whole_split(image_in_slice: str, tmp_path: Path):
    """`ci_slice` is part of `dev_validation`. The row in CORD also identifies a photo whose bytes changed."""
    first, second = harness.MANIFEST["splits"]["ci_slice"]["indices"][:2]
    raw = dataset(tmp_path / "raw", [(f"{n + 1}.000", None) for n in range(first + 1)])
    dataset(raw, [(image_in_slice, None), ("99.000", None)], "ci_slice")
    assert held_out(raw, {f"dev_validation/{first}"}, "ci_slice") == (1, [f"ci_slice/{first}"])
    assert held_out(raw, {f"ci_slice/{first}"}) == (first, [f"dev_validation/{first}"])
    assert held_out(raw, {f"ci_slice/{second}"}, "ci_slice") == (1, [f"ci_slice/{second}"])


@pytest.mark.parametrize(
    ("wrong", "message"),
    [
        ("dev_validation/99", "not in the dataset"),
        ("dev_validation", "not in the dataset"),
        ("validation/0", "not a split"),
        ("", "not a split"),
        ("dev_train/0", "dev_train.jsonl"),  # this split was not fetched
    ],
)
def test_a_seen_receipt_that_cannot_be_found_stops_the_run_before_it_starts(wrong: str, message: str, tmp_path: Path):
    raw = dataset(tmp_path / "raw", [("1.000", "1.000")])
    with pytest.raises((ValueError, FileNotFoundError), match=message):
        harness.run(Fake(), "dev_validation", raw, tmp_path / "out", frozenset({"dev_validation/0", wrong}))
    assert not (tmp_path / "out").exists()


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


def test_the_input_is_saved_beside_the_output_also_when_the_extraction_fails(tmp_path: Path):
    run(tmp_path, [("45.500", "45.500"), ("timeout", "45.500")])
    read, failed = predictions(tmp_path)
    for logged, image in ((read, JPEG + b"45.500"), (failed, JPEG + b"timeout")):
        assert logged["input"] == {"image_sha256": hashlib.sha256(image).hexdigest(), "media_type": "image/jpeg"}
    assert read["output"]["raw"]["total"]["text"] == "45.500"
    assert failed["output"]["kind"] == "timeout"


def test_the_media_type_comes_from_the_image_bytes_and_not_from_the_file_name(tmp_path: Path):
    received: list[str] = []

    class Recorder(Fake):
        def extract(self, request: ExtractionRequest) -> ExtractorOutput:
            received.append(request.media_type)
            return super().extract(request)

    raw = dataset(tmp_path / "raw", [(JPEG + b"1.000", None), (PNG + b"2.000", None)])  # both files are named .jpg
    harness.run(Recorder(), "dev_validation", raw, tmp_path / "out")
    assert received == ["image/jpeg", "image/png"]
    assert [prediction["input"]["media_type"] for prediction in predictions(tmp_path)] == received


@pytest.mark.parametrize("image", [b"GIF89a", b"RIFF\x00\x00\x00\x00WEBP", b"%PDF-1.7", PNG[:4], b"1.000", b""])
def test_an_image_of_another_format_stops_the_run_and_is_named(image: bytes, tmp_path: Path):
    raw = dataset(tmp_path / "raw", [("1.000", None), (image, None), ("3.000", None)])
    with pytest.raises(ValueError, match="dev_validation/1 is neither JPEG nor PNG"):
        harness.run(Fake(), "dev_validation", raw, tmp_path / "out")
    assert [prediction["receipt"] for prediction in predictions(tmp_path)] == ["dev_validation/0"]
    assert not (tmp_path / "out/run.json").exists()


def test_latency_and_cost_of_a_run(tmp_path: Path):
    seconds = iter([3.0, 1.0, 2.0])

    class Timed(Fake):
        def extract(self, request: ExtractionRequest) -> ExtractorOutput:
            self.provenance = self.provenance.model_copy(update={"latency_seconds": next(seconds)})
            return super().extract(request)

    raw = dataset(tmp_path / "raw", [("45.500", "45.500"), ("timeout", "45.500"), ("", "45.500")])
    harness.run(Timed(), "dev_validation", raw, tmp_path / "out")
    result = json.loads((tmp_path / "out/run.json").read_text(encoding="utf-8"))
    assert (result["latency_seconds"], result["cost_usd"]) == ({"p50": 2.0, "p95": 3.0}, 0.75)
    assert (result["mean_cost_per_receipt_usd"], result["receipts_with_unknown_cost"]) == (0.25, 0)


def test_an_unknown_latency_or_cost_is_not_counted_as_0(tmp_path: Path):
    result = run(tmp_path, [("45.500", "45.500")], latency_seconds=None, cost_usd=None)
    assert (result["latency_seconds"], result["cost_usd"]) == (None, None)
    assert (result["mean_cost_per_receipt_usd"], result["receipts_with_unknown_cost"]) == (None, 1)
    assert (harness.all_known([0.5, None]), harness.all_known([0.5, 0.0])) == (None, [0.5, 0.0])


def test_an_unknown_cost_is_counted_and_left_out_of_the_mean(tmp_path: Path):
    """EXT-10. A known cost of 0 is part of the mean, and so is the cost of a failure."""
    costs = iter([0.25, None, 0.0, 0.5])

    class Priced(Fake):
        def extract(self, request: ExtractionRequest) -> ExtractorOutput:
            self.provenance = self.provenance.model_copy(update={"cost_usd": next(costs)})
            return super().extract(request)

    raw = dataset(tmp_path / "raw", [("1.000", "1.000"), ("2.000", "2.000"), ("3.000", "3.000"), ("timeout", "4.000")])
    harness.run(Priced(), "dev_validation", raw, tmp_path / "out")
    result = json.loads((tmp_path / "out/run.json").read_text(encoding="utf-8"))
    assert (result["mean_cost_per_receipt_usd"], result["receipts_with_unknown_cost"]) == (0.25, 1)
    assert result["cost_usd"] is None


@pytest.mark.parametrize("name", ["baseline-dev-2026-12-25", "baseline-v2-dev-2026-12-25"])
def test_a_run_saved_before_the_mean_cost_still_loads(name: str):
    folder = harness.ROOT / "eval/runs" / name
    record = json.loads((folder / "run.json").read_text(encoding="utf-8"))
    assert record["cost_usd"] == 0.0 and "mean_cost_per_receipt_usd" not in record
    assert len(harness.saved_outputs(folder)) == 100


def test_no_label_value_is_used_until_every_prediction_is_saved(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Reading the images parses whole rows. These rows have no label field, so using it there would fail."""
    raw = dataset(tmp_path / "raw", [("1.000", None), ("2.000", None)])
    rows = raw / "dev_validation.jsonl"
    rows.write_text(rows.read_text(encoding="utf-8").replace("ground_truth", "removed"), encoding="utf-8")
    saved: list[str] = []

    def gold_totals(raw_dir: Path, split: str) -> dict[str, str | None]:
        saved.extend(prediction["output"]["raw"]["total"]["text"] for prediction in predictions(tmp_path))
        return {"dev_validation/0": "1.000", "dev_validation/1": "2.000"}

    monkeypatch.setattr(harness, "gold_totals", gold_totals)
    harness.run(Fake(), "dev_validation", raw, tmp_path / "out", frozenset({"dev_validation/0"}))
    assert saved == ["1.000", "2.000"]  # both were in the file when gold_totals was called, and it was called once
    assert json.loads((tmp_path / "out/run.json").read_text(encoding="utf-8"))["all"]["correct"] == 2


def test_a_finished_run_is_never_overwritten(tmp_path: Path):
    run(tmp_path, [("1.000", "1.000")])
    with pytest.raises(FileExistsError):
        harness.run(Fake(), "dev_validation", tmp_path / "raw", tmp_path / "out")


def write_rows(raw: Path, chosen: list[int]) -> None:
    """Replace the rows of the split with the chosen ones."""
    path = raw / "dev_validation.jsonl"
    lines = path.read_text(encoding="utf-8").splitlines()
    path.write_text("\n".join(lines[n] for n in chosen), encoding="utf-8")


INCOMPLETE: list[tuple[list[int], str]] = [  # the rows in the file, for a split of the rows 0, 1 and 2
    ([0, 1], r"missing rows \[2\], repeated rows \[\]"),
    ([0, 1, 2, 1], r"missing rows \[\], repeated rows \[1\]"),
    ([0, 0, 2], r"missing rows \[1\], repeated rows \[0\]"),
    ([], r"missing rows \[0, 1, 2\], repeated rows \[\]"),
]


class NeverCalled(Fake):
    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        raise AssertionError("the extractor was called")


@pytest.mark.parametrize("seen", [None, frozenset[str](), frozenset({"dev_validation/0"})])
@pytest.mark.parametrize(("in_the_file", "message"), INCOMPLETE)
def test_a_split_with_missing_or_repeated_receipts_stops_the_run_before_it_starts(
    in_the_file: list[int], message: str, seen: frozenset[str] | None, tmp_path: Path
):
    raw = dataset(tmp_path / "raw", [("1.000", "1.000"), ("2.000", "2.000"), ("3.000", "3.000")])
    write_rows(raw, in_the_file)
    with pytest.raises(ValueError, match=f"dev_validation is not complete: {message}"):
        harness.run(NeverCalled(), "dev_validation", raw, tmp_path / "out", seen)
    assert not (tmp_path / "out").exists()


def test_one_receipt_twice_is_not_the_whole_dev_validation(tmp_path: Path):
    """The case of the review of PR 1, against the 100 receipts of the real split."""
    raw = dataset(tmp_path / "raw", [("1.000", "1.000")])
    harness.MANIFEST["splits"]["dev_validation"]["indices"] = INDICES["dev_validation"]
    write_rows(raw, [0, 0])
    with pytest.raises(ValueError, match=r"missing rows \[1, 2, .*, 99\], repeated rows \[0\]"):
        harness.run(NeverCalled(), "dev_validation", raw, tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_a_changed_image_stops_the_run(tmp_path: Path):
    raw = dataset(tmp_path / "raw", [("1.000", "1.000")])
    (raw / "images/dev_validation/0.jpg").write_bytes(b"9.999")
    with pytest.raises(ValueError, match="dev_validation/0"):
        harness.run(Fake(), "dev_validation", raw, tmp_path / "out")


def command_line(extractor: str, out: Path) -> dict[str, Any]:
    harness.main(["--split", "dev_validation", "--extractor", extractor, "--out", str(out)])
    return json.loads((out / "run.json").read_text(encoding="utf-8"))


def test_the_extractor_of_the_guide_runs_without_a_change_in_the_harness(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """The module in eval/README.md, saved as a new file and named on the command line."""
    guide = (harness.ROOT / "eval/README.md").read_text(encoding="utf-8")
    (tmp_path / "extractor_of_the_guide.py").write_text(guide.split("```python\n")[1].split("```")[0], encoding="utf-8")
    monkeypatch.setattr(sys, "path", [str(tmp_path), *sys.path])
    monkeypatch.setattr(harness, "RAW_DIR", dataset(tmp_path / "raw", [("1.000", "1.000"), ("2.000", "2.000")]))
    result = command_line("extractor_of_the_guide", tmp_path / "out")
    assert (result["all"]["receipts"], result["all"]["failed"], result["held_out"]["receipts"]) == (2, 0, 1)


def test_every_extractor_has_its_own_seen_list(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setitem(sys.modules, "one", SimpleNamespace(create=Fake, SEEN={"dev_validation/0", "dev_validation/1"}))
    monkeypatch.setitem(sys.modules, "two", SimpleNamespace(create=Fake, SEEN={"dev_validation/2"}))
    monkeypatch.setitem(sys.modules, "unknown", SimpleNamespace(create=Fake))
    monkeypatch.setattr(harness, "RAW_DIR", dataset(tmp_path / "raw", [("1.000", None), ("2.000", None), ("3.000", None)]))
    seen = {name: command_line(name, tmp_path / name)["seen_during_development"] for name in ("one", "two", "unknown")}
    assert seen == {"one": ["dev_validation/0", "dev_validation/1"], "two": ["dev_validation/2"], "unknown": None}


READ = {"state": "read", "text": "1.000"}


@pytest.mark.parametrize("fields", [{}, {"subtotal": READ}, {"total": READ, "subtotal": READ}])
def test_an_output_that_breaks_the_declared_fields_stops_the_run(fields: dict[str, Any], tmp_path: Path):
    class Wrong(Fake):  # declares only the total
        def extract(self, request: ExtractionRequest) -> ExtractorOutput:
            return Extracted(raw=RawExtraction.model_validate(fields), provenance=self.provenance)

    raw = dataset(tmp_path / "raw", [("1.000", "1.000"), ("2.000", "2.000")])
    with pytest.raises(RuntimeError, match="could not be completed"):
        harness.run(Wrong(), "dev_validation", raw, tmp_path / "out")
    assert len(predictions(tmp_path)) == 1  # the wrong output is kept, and no other receipt is sent
    assert not (tmp_path / "out/run.json").exists()


SEALED = ["test_official", "test_extended"]
READERS: list[Callable[[Path, str], object]] = [
    lambda raw, split: list(harness.rows(raw, split)),
    lambda raw, split: list(harness.images(raw, split)),
    harness.gold_labels,
    harness.gold_totals,
    lambda raw, split: harness.seen_receipts(raw, split, frozenset()),
    lambda raw, split: harness.seen_receipts(raw, "dev_validation", frozenset({f"{split}/0"})),
]


@pytest.mark.parametrize(("in_the_file", "message"), INCOMPLETE)
@pytest.mark.parametrize("read", READERS[:5])
def test_no_function_that_reads_the_dataset_accepts_an_incomplete_split(
    read: Callable[[Path, str], object], in_the_file: list[int], message: str, tmp_path: Path
):
    raw = dataset(tmp_path / "raw", [("1.000", "1.000"), ("2.000", "2.000"), ("3.000", "3.000")])
    write_rows(raw, in_the_file)
    with pytest.raises(ValueError, match=message):
        read(raw, "dev_validation")


@pytest.mark.parametrize("split", SEALED)
def test_a_run_on_a_sealed_split_is_refused(split: str, tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    with pytest.raises(SystemExit):
        harness.main(["--split", split, "--extractor", "never_imported", "--out", str(tmp_path / "out")])
    assert f"invalid choice: '{split}'" in capsys.readouterr().err
    raw = dataset(tmp_path / "raw", [("1.000", "1.000")], split)
    with pytest.raises(ValueError, match="sealed"):
        harness.run(Fake(), split, raw, tmp_path / "out")
    assert not (tmp_path / "out").exists()


@pytest.mark.parametrize("split", SEALED)
@pytest.mark.parametrize("read", READERS)
def test_no_function_that_reads_the_dataset_opens_a_sealed_split(read: Callable[[Path, str], object], split: str, tmp_path: Path):
    raw = dataset(dataset(tmp_path / "raw", [("1.000", "1.000")]), [("9.000", "9.000")], split)
    with pytest.raises(ValueError, match=f"{split} is sealed"):
        read(raw, split)


@pytest.mark.parametrize("name", ["TEST_OFFICIAL", "./test_official", "images/../test_official", "test_official ", "test_official."])
@pytest.mark.parametrize("read", READERS[:5])
def test_another_spelling_does_not_open_a_sealed_split(read: Callable[[Path, str], object], name: str, tmp_path: Path):
    """Windows would open the same file for some of these names."""
    raw = dataset(dataset(tmp_path / "raw", [("1.000", "1.000")]), [("9.000", "9.000")], "test_official")
    with pytest.raises(ValueError, match="not a split"):
        read(raw, name)


@pytest.mark.parametrize(("sealed", "opened"), [("test_official", "dev_validation"), ("test_extended", "dev_train")])
@pytest.mark.parametrize("read", READERS[:5])
def test_sealed_rows_under_the_name_of_an_open_split_are_refused(
    read: Callable[[Path, str], object], sealed: str, opened: str, tmp_path: Path
):
    raw = dataset(tmp_path / "raw", [("9.000", "9.000")], sealed)
    shutil.copy(raw / f"{sealed}.jsonl", raw / f"{opened}.jsonl")
    with pytest.raises(ValueError, match=f"not a receipt of {opened}"):
        read(raw, opened)


def test_a_saved_run_is_loaded_without_the_extractor_and_without_labels(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    run(tmp_path, [("45.500", "45.500"), ("", None), ("timeout", "1.000")])
    expected = [Fake().extract(ExtractionRequest(image=text, media_type="image/jpeg")) for text in (b"45.500", b"", b"timeout")]

    def forbidden(*_: object) -> None:
        raise AssertionError("loading a saved run used the extractor or the dataset")

    monkeypatch.setattr(Fake, "extract", forbidden)
    monkeypatch.setattr(harness, "rows", forbidden)
    shutil.rmtree(tmp_path / "raw")
    (tmp_path / "out/scores.jsonl").unlink()  # it holds the labels
    outputs = harness.saved_outputs(tmp_path / "out")
    assert outputs == dict(zip(["dev_validation/0", "dev_validation/1", "dev_validation/2"], expected, strict=True))


@pytest.mark.parametrize(("correct", "n", "low", "high"), [(90, 100, 0.826, 0.945), (0, 10, 0.0, 0.278), (10, 10, 0.722, 1.0)])
def test_wilson_interval(correct: int, n: int, low: float, high: float):
    assert harness.wilson95(correct, n) == pytest.approx((low, high), abs=0.001)
