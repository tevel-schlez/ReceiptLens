"""Comparing two saved runs, on made-up receipts. No CORD data is read."""

import hashlib
from pathlib import Path

import pytest
from receiptlens_core.extraction import ExtractionRequest, ExtractorOutput

import compare
import field_f1
import harness
from test_harness import Fake, dataset, printed


class Changed(Fake):
    """Reads some totals differently from `Fake`."""

    changes = {"?1.000": "1.000", "2.000": "2.001", "": "9.999"}

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        text = printed(request.image)
        return super().extract(request.model_copy(update={"image": self.changes.get(text, text).encode()}))


RECEIPTS: list[tuple[str, str | None]] = [
    ("?1.000", "1.000"),  # 0: wrong, then correct
    ("2.000", "2.000"),  # 1: correct, then wrong
    ("3.000", "3.000"),  # 2: correct in both
    ("", "4.000"),  # 3: not found, then wrong
    ("5.000", None),  # 4: no label
]


def two_runs(folder: Path, receipts: list[tuple[str, str | None]] = RECEIPTS) -> tuple[Path, Path, Path]:
    raw = dataset(folder / "raw", receipts)
    harness.run(Fake(), "dev_validation", raw, folder / "old", frozenset())
    harness.run(Changed(), "dev_validation", raw, folder / "new", frozenset())
    return folder / "old", folder / "new", raw


def contents(run: Path) -> dict[str, str]:
    return {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in run.iterdir()}


def test_paired_counts_and_the_receipts_that_changed(tmp_path: Path):
    old, new, raw = two_runs(tmp_path)
    before = contents(old), contents(new)
    result = compare.compare(old, new, raw)
    paired = result["total_exact_match"]
    assert (paired["receipts"], paired["both_correct"], paired["both_not_correct"]) == (4, 1, 1)
    overall = result["overall_coverage"]  # the receipt without a label counts as not correct
    assert (overall["receipts"], overall["both_correct"], overall["both_not_correct"]) == (5, 1, 2)
    assert (paired["became_correct"], paired["stopped_being_correct"]) == (["dev_validation/0"], ["dev_validation/1"])
    assert (paired["difference"], paired["mcnemar_exact_p"]) == (0.0, 1.0)
    assert [change["receipt"] for change in result["changed_receipts"]] == ["dev_validation/0", "dev_validation/1", "dev_validation/3"]
    assert result["changed_receipts"][2] == {
        "receipt": "dev_validation/3", "label": "4.000", "old": "not_found", "old_total": None, "new": "wrong", "new_total": "9.999",
    }  # fmt: skip
    assert (contents(old), contents(new)) == before  # the runs are only read


def test_each_run_keeps_its_own_summary(tmp_path: Path):
    old, new, raw = two_runs(tmp_path)
    result = compare.compare(old, new, raw)
    assert (result["old"]["all"]["correct"], result["new"]["all"]["correct"]) == (2, 2)
    assert result["old"]["auto_post"]["coverage"] == 0.0
    assert set(result["old"]) >= {"extractor", "git_sha", "latency_seconds", "cost_usd"}


def test_field_level_f1_is_calculated_for_both_saved_runs(tmp_path: Path):
    result = compare.compare(*two_runs(tmp_path))
    counts = [[result[run]["field_level_f1"][key] for key in ("matched", "extracted", "labelled")] for run in ("old", "new")]
    assert counts == [[2, 4, 4], [2, 5, 4]]


def test_runs_on_different_data_are_refused(tmp_path: Path):
    old, _, _ = two_runs(tmp_path)
    harness.run(Fake(), "dev_validation", dataset(tmp_path / "other", RECEIPTS[:4]), tmp_path / "short", frozenset())
    with pytest.raises(ValueError, match="same receipts"):
        compare.compare(old, tmp_path / "short", tmp_path / "raw")


@pytest.mark.parametrize(("b", "c", "p"), [(18, 8, 0.076), (30, 12, 0.008), (2, 0, 0.5), (0, 0, 1.0), (3, 3, 1.0)])
def test_exact_mcnemar(b: int, c: int, p: float):  # the first two are the examples of Evaluation I, section 5.5
    assert compare.mcnemar_exact(b, c) == pytest.approx(p, abs=0.0006)


def test_paired_bootstrap_interval():
    low, high = field_f1.bootstrap95([1] * 60 + [-1] * 20 + [0] * 120, compare.mean)
    assert (low, high) == pytest.approx((0.115, 0.285), abs=0.015)  # normal approximation: 0.2 plus or minus 0.084
    assert field_f1.bootstrap95([0] * 50, compare.mean) == (0.0, 0.0)


def test_a_gain_gives_a_positive_difference_and_interval(tmp_path: Path):
    receipts: list[tuple[str, str | None]] = [*[("?1.000", "1.000")] * 9, ("3.000", "3.000")]
    paired = compare.compare(*two_runs(tmp_path, receipts))["total_exact_match"]
    assert paired["difference"] == 0.9 and paired["bootstrap95"][0] > 0
    assert paired["mcnemar_exact_p"] == pytest.approx(2 / 2**9)


def test_the_two_differences_have_their_own_denominators(tmp_path: Path):
    result = compare.compare(*two_runs(tmp_path, [("?1.000", "1.000"), ("3.000", "3.000"), ("5.000", None), ("", None)]))
    assert (result["overall_coverage"]["difference"], result["total_exact_match"]["difference"]) == (0.25, 0.5)


def test_a_comparison_is_never_overwritten(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    old, new, raw = two_runs(tmp_path)
    monkeypatch.setattr(compare, "RAW_DIR", raw)
    arguments = ["--old", str(old), "--new", str(new), "--out", str(tmp_path / "comparison.json")]
    compare.main(arguments)
    with pytest.raises(FileExistsError):
        compare.main(arguments)
