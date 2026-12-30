"""The Baseline: receipt image -> Tesseract -> regular expressions -> total and receipt date.

It shares only the output contract with the VLM extractor. No arithmetic rule and no amount parser is used.
The settings below were chosen on `dev_train` photos; the evidence is in README.md.
"""

import json
import shutil
import subprocess
import time
from collections.abc import Callable, Sequence
from functools import partial
from pathlib import Path
from typing import Literal

from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorDescriptor,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    Provenance,
    validate_raw,
)

from baseline.fields import DateMatch, TotalMatch, find_date, find_total

Ocr = Callable[[bytes, Sequence[str]], str]

_LISTED = json.loads(Path(__file__).with_name("development_images.json").read_text(encoding="utf-8"))
SEEN: frozenset[str] = frozenset([*_LISTED["tuning"], *_LISTED["check"], *_LISTED["seen_only"]])  # used by the harness

REGEX_VERSION = 2  # raise it with every change to fields.py or PASSES
TIMEOUT_SECONDS = 60


def _settings(kfactor: float) -> tuple[str, ...]:
    """One block of text, with a local (Sauvola) threshold: photos have shadows and dark backgrounds."""
    options = {"thresholding_method": 2, "thresholding_window_size": 0.6, "thresholding_kfactor": kfactor}
    return ("-l", "eng+ind", "--psm", "6", *(part for k, v in options.items() for part in ("-c", f"{k}={v}")))


PASSES = (_settings(0.2), _settings(0.3))  # the second runs only when the first finds no total


def run_tesseract(executable: str, image: bytes, settings: Sequence[str]) -> str:
    command = [executable, "stdin", "stdout", *settings]
    done = subprocess.run(command, input=image, capture_output=True, timeout=TIMEOUT_SECONDS, check=True)
    return done.stdout.decode("utf-8", errors="replace")


class TesseractRegexExtractor:
    def __init__(self, ocr: Ocr, tesseract_version: str, passes: Sequence[Sequence[str]] = PASSES) -> None:
        self._ocr, self._passes = ocr, passes
        self.descriptor = ExtractorDescriptor(
            extractor_id="baseline:tesseract-regex",
            version=f"tesseract-{tesseract_version}/regex-{REGEX_VERSION}",
            declared_fields=frozenset({FieldName.TOTAL, FieldName.RECEIPT_DATE}),
            supports_repair_attempts=False,
        )

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        start = time.perf_counter()
        texts: list[str] = []
        total: TotalMatch | None = None
        date: DateMatch | None = None

        def provenance() -> Provenance:
            raw_output = {
                "ocr_text": texts,
                "total_label": total and total.label,
                "date_is_ambiguous": date and date.ambiguous,
            }
            return Provenance(
                extractor_id=self.descriptor.extractor_id,
                version=self.descriptor.version,
                raw_output=json.dumps(raw_output, ensure_ascii=False),
                input_tokens=0,
                output_tokens=0,
                cost_usd=0.0,
                latency_seconds=time.perf_counter() - start,
            )

        def failure(kind: Literal["error", "timeout", "schema_invalid"], detail: str) -> ExtractorFailure:
            return ExtractorFailure(kind=kind, detail=detail, provenance=provenance())

        try:
            for settings in self._passes:
                texts.append(self._ocr(request.image, settings))
                total = find_total(texts[-1])
                date = date or find_date(texts[-1])
                if total:
                    break
        except subprocess.TimeoutExpired as error:
            return failure("timeout", str(error))
        except subprocess.CalledProcessError as error:
            return failure("error", (error.stderr or b"").decode("utf-8", errors="replace").strip() or str(error))
        except OSError as error:
            return failure("error", str(error))

        # A regular expression cannot tell "not printed" from "not read", so a miss is Unreadable (EXT-03).
        raw = {
            name: {"state": "read", "text": match.text} if match else {"state": "unreadable"}
            for name, match in ((FieldName.TOTAL, total), (FieldName.RECEIPT_DATE, date))
        }
        try:
            return Extracted(raw=validate_raw(raw, self.descriptor), provenance=provenance())
        except ValueError as error:
            return failure("schema_invalid", str(error))


def create(passes: Sequence[Sequence[str]] = PASSES) -> TesseractRegexExtractor:
    executable = shutil.which("tesseract")
    if executable is None:
        raise RuntimeError("Tesseract is not on PATH. The README lists it under the prerequisites.")
    version = subprocess.run([executable, "--version"], capture_output=True, text=True, check=True).stdout.split()[1]
    return TesseractRegexExtractor(partial(run_tesseract, executable), version.removeprefix("v"), passes)
