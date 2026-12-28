"""The Baseline behind the shared Extractor interface: OCR passes, output format and failures."""

import ast
import json
import shutil
import subprocess
from collections.abc import Sequence
from pathlib import Path

import pytest
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    Extractor,
    ExtractorFailure,
    FieldName,
    FieldState,
    RawState,
    complete,
)

import harness
from baseline import extractor as baseline_module
from baseline.extractor import PASSES, SEEN, TesseractRegexExtractor, create
from test_harness import dataset, printed

HERE = Path(__file__).parent
REQUEST = ExtractionRequest(image=b"image", media_type="image/jpeg")


def extractor(*texts: str) -> tuple[TesseractRegexExtractor, list[Sequence[str]]]:
    """A Baseline whose OCR passes return the given texts, and the settings each pass was called with."""
    calls: list[Sequence[str]] = []

    def ocr(image: bytes, settings: Sequence[str]) -> str:
        assert image == REQUEST.image
        calls.append(settings)
        return texts[len(calls) - 1]

    return TesseractRegexExtractor(ocr, "5.4.0"), calls


def test_output_has_exactly_the_declared_fields():
    baseline, _ = extractor("Tanggal 25/12/2025\nTOTAL Rp 45.500")
    interface: Extractor = baseline  # checked by pyright
    output = interface.extract(REQUEST)
    assert isinstance(output, Extracted)
    assert output.raw.model_dump(mode="json", exclude_none=True) == {
        "total": {"state": "read", "text": "Rp 45.500"},
        "receipt_date": {"state": "read", "text": "25/12/2025"},
    }
    result = complete(output.raw, baseline.descriptor)
    for name in set(FieldName) - {FieldName.TOTAL, FieldName.RECEIPT_DATE}:
        assert getattr(result, name).state is FieldState.NOT_EXTRACTED


def test_missed_fields_are_unreadable_never_not_printed():
    output = extractor("", "")[0].extract(REQUEST)
    assert isinstance(output, Extracted) and output.raw.total and output.raw.receipt_date
    assert (output.raw.total.state, output.raw.receipt_date.state) == (RawState.UNREADABLE, RawState.UNREADABLE)


def test_second_pass_runs_only_when_no_total_was_found():
    baseline, calls = extractor("TOTAL 45.500", "TOTAL 99.999")
    baseline.extract(REQUEST)
    assert calls == [PASSES[0]]

    baseline, calls = extractor("Tanggal 25/12/2025\nTOTAL ee,", "TOTAL 45.500")
    output = baseline.extract(REQUEST)
    assert calls == list(PASSES)
    assert isinstance(output, Extracted) and output.raw.total and output.raw.receipt_date
    assert (output.raw.total.text, output.raw.receipt_date.text) == ("45.500", "25/12/2025")


@pytest.mark.parametrize(("printed", "ambiguous"), [("03/04/2025", True), ("25/12/2025", False)])
def test_ambiguous_date_keeps_its_text_and_is_marked(printed: str, ambiguous: bool):
    output = extractor(f"{printed}\nTOTAL 45.500")[0].extract(REQUEST)
    assert isinstance(output, Extracted) and output.raw.receipt_date
    assert output.raw.receipt_date.text == printed
    assert json.loads(output.provenance.raw_output or "")["date_is_ambiguous"] is ambiguous


def test_provenance():
    baseline, _ = extractor("TOTAL 45.500")
    provenance = baseline.extract(REQUEST).provenance
    assert (provenance.extractor_id, provenance.version) == ("baseline:tesseract-regex", "tesseract-5.4.0/regex-2")
    assert (provenance.input_tokens, provenance.output_tokens, provenance.cost_usd) == (0, 0, 0.0)
    assert provenance.latency_seconds is not None
    raw = json.loads(provenance.raw_output or "")
    assert (raw["ocr_text"], raw["total_label"]) == (["TOTAL 45.500"], "TOTAL")


@pytest.mark.parametrize(
    ("error", "kind"),
    [
        (subprocess.TimeoutExpired("tesseract", 60), "timeout"),
        (subprocess.CalledProcessError(1, "tesseract", stderr=b"cannot read image"), "error"),
        (FileNotFoundError("tesseract"), "error"),
    ],
)
def test_ocr_failure_is_reported_not_raised(error: Exception, kind: str):
    def ocr(image: bytes, settings: Sequence[str]) -> str:
        raise error

    output = TesseractRegexExtractor(ocr, "5.4.0").extract(REQUEST)
    assert isinstance(output, ExtractorFailure) and output.kind == kind
    assert output.provenance.latency_seconds is not None


def test_baseline_uses_no_core_rules_and_no_amount_parser():
    for path in (HERE / "extractor.py", HERE / "fields.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            names = [a.name for a in node.names] if isinstance(node, ast.Import) else []
            names += [node.module or ""] if isinstance(node, ast.ImportFrom) else []
            assert all(n == "receiptlens_core.extraction" for n in names if n.startswith("receiptlens")), path


def test_seen_lists_every_receipt_of_the_development_file():
    listed = json.loads((HERE / "development_images.json").read_text(encoding="utf-8"))
    assert SEEN == {*listed["tuning"], *listed["check"], *listed["seen_only"]}
    assert (len(SEEN), len({receipt for receipt in SEEN if receipt.startswith("dev_train/")})) == (162, 62)


def test_the_harness_runs_the_baseline_by_name_and_finds_its_seen_receipts_in_a_slice(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """All of `dev_validation` was seen, so nothing of `ci_slice` is held out, although its receipts have other IDs."""
    raw = tmp_path / "raw"
    for split in ("dev_validation", "dev_train", "ci_slice"):
        dataset(raw, [(f"{split} TOTAL {n}.500", "1.500") for n in harness.MANIFEST["splits"][split]["indices"]], split)
    monkeypatch.setattr(harness, "RAW_DIR", raw)
    monkeypatch.setattr(baseline_module, "create", lambda: TesseractRegexExtractor(lambda image, _: printed(image), "5.4.0"))
    harness.main(["--split", "ci_slice", "--extractor", "baseline.extractor", "--out", str(tmp_path / "out")])
    result = json.loads((tmp_path / "out/run.json").read_text(encoding="utf-8"))
    assert result["extractor"]["extractor_id"] == "baseline:tesseract-regex"
    assert (result["all"]["receipts"], result["held_out"]["receipts"], len(result["seen_during_development"])) == (30, 0, 30)


def test_missing_tesseract_is_a_clear_error(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(shutil, "which", lambda name: None)  # pyright: ignore[reportUnknownLambdaType, reportUnknownArgumentType]
    with pytest.raises(RuntimeError, match="README"):
        create()


needs_tesseract = pytest.mark.skipif(shutil.which("tesseract") is None, reason="Tesseract is not on PATH")


@needs_tesseract
def test_real_ocr_on_a_made_up_receipt():
    image = (HERE / "testdata" / "receipt.png").read_bytes()
    output = create().extract(ExtractionRequest(image=image, media_type="image/png"))
    assert isinstance(output, Extracted) and output.raw.total and output.raw.receipt_date
    assert (output.raw.total.text, output.raw.receipt_date.text) == ("50.050", "25/12/2025")


@needs_tesseract
def test_real_ocr_on_a_broken_image():
    output = create().extract(ExtractionRequest(image=b"not an image", media_type="image/png"))
    assert isinstance(output, ExtractorFailure) and output.kind == "error"
