"""Checksummed fetch and offline manifest verifier for the CORD v2 dataset (ADR 7).

Enforces the ReceiptLens split discipline defined in docs/adr/0007-dataset-split-and-thresholds.md:
- `dev` (600 receipts: 100 official validation + 500 seeded train) and `ci_slice` (30 from dev)
  are open for development and CI tuning.
- `test_official` (100 official test) and `test_extended` (300 remaining train) are SEALED
  until Milestone 2 one-shot evaluation and cannot be downloaded without an explicit unseal flag.

Each split becomes `<split>.jsonl` plus its image files in `images/<split>/`. A row holds the image's
relative path and SHA-256, so the split's `payload_sha256` covers the labels and the images.

Uses Python standard library only.

Usage:
    python data/fetch_cord.py --verify-manifest
    python data/fetch_cord.py --print-manifest-sha256
    python data/fetch_cord.py --split ci_slice
    python data/fetch_cord.py --split dev --record-checksums
    python data/fetch_cord.py --split test_official --i-confirm-unseal-test-for-m2
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = REPO_ROOT / "data" / "manifests" / "cord_v2_splits.json"
DEFAULT_OUT_DIR = REPO_ROOT / "data" / "raw" / "cord-v2"

# `/filter` with a condition that every row meets: `/rows` refuses CORD `train` (HTTP 422), because
# its blocks are larger than that endpoint's 300 MB read limit.
HF_ROWS_URL = (
    "https://datasets-server.huggingface.co/filter"
    "?dataset={dataset}&config=default&split={hf_split}&offset={offset}&length={length}"
    "&where=%22ground_truth%22%3C%3E%27%27"
)
HF_BATCH_SIZE = 50


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text_file_lf(path: pathlib.Path) -> str:
    """Compute SHA-256 over LF-normalised text bytes so hashes match across OSes."""
    return sha256_bytes(path.read_bytes().replace(b"\r\n", b"\n"))


def canonical_splits_digest(manifest: dict[str, Any]) -> str:
    """Compute a deterministic SHA-256 over the immutable split index assignments."""
    payload = {
        "dataset_repo": manifest["dataset_repo"],
        "seed": manifest["seed"],
        "splits": {
            name: {
                "hf_split": spec["hf_split"],
                "sealed": spec["sealed"],
                "indices": spec["indices"],
            }
            for name, spec in sorted(manifest["splits"].items())
        },
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return sha256_bytes(raw)


def load_manifest(path: pathlib.Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def verify_manifest(manifest_path: pathlib.Path) -> list[str]:
    """Verify split counts, pairwise disjointness, sealing rules, and canonical digest offline."""
    errors: list[str] = []
    if not manifest_path.exists():
        return [f"Manifest not found: {manifest_path}"]

    m = load_manifest(manifest_path)
    required_top = {"manifest_version", "dataset_repo", "licence", "seed", "splits", "splits_sha256"}
    missing_top = required_top - set(m.keys())
    if missing_top:
        errors.append(f"Missing top-level manifest keys: {sorted(missing_top)}")
        return errors

    splits = m["splits"]
    expected_counts = {
        "dev_validation": 100,
        "dev_train": 500,
        "ci_slice": 30,
        "test_official": 100,
        "test_extended": 300,
    }
    for name, expected in expected_counts.items():
        if name not in splits:
            errors.append(f"Missing split '{name}' in manifest.")
            continue
        idxs = splits[name]["indices"]
        if len(idxs) != expected:
            errors.append(f"Split '{name}' expected {expected} indices, found {len(idxs)}.")
        if idxs != sorted(set(idxs)):
            errors.append(f"Split '{name}' indices must be strictly sorted and unique.")

    if errors:
        return errors

    # Exact range and disjointness checks
    if splits["dev_validation"]["indices"] != list(range(100)):
        errors.append("dev_validation must cover exact validation indices 0..99.")
    if splits["test_official"]["indices"] != list(range(100)):
        errors.append("test_official must cover exact test indices 0..99.")

    dev_train_set = set(splits["dev_train"]["indices"])
    test_ext_set = set(splits["test_extended"]["indices"])
    if dev_train_set & test_ext_set:
        errors.append(f"Data leakage: dev_train and test_extended overlap on {len(dev_train_set & test_ext_set)} indices.")
    if (dev_train_set | test_ext_set) != set(range(800)):
        errors.append("dev_train union test_extended must partition train indices 0..799 exactly.")

    ci_set = set(splits["ci_slice"]["indices"])
    if not ci_set.issubset(set(splits["dev_validation"]["indices"])):
        errors.append("ci_slice must be a subset of dev_validation (within dev).")

    # Sealing flags
    for sealed_name in ("test_official", "test_extended"):
        if splits[sealed_name].get("sealed") is not True:
            errors.append(f"Split '{sealed_name}' MUST have sealed=true.")
    for open_name in ("dev_validation", "dev_train", "ci_slice"):
        if splits[open_name].get("sealed") is not False:
            errors.append(f"Split '{open_name}' MUST have sealed=false.")

    # Canonical digest verification
    actual_digest = canonical_splits_digest(m)
    if m["splits_sha256"] != actual_digest:
        errors.append(
            f"splits_sha256 mismatch: manifest has {m['splits_sha256']}, computed {actual_digest}."
        )

    return errors


def read_url(url: str) -> bytes:
    """GET a URL. The server answers 503 while it loads a split's index, so wait for it (up to 5 minutes)."""
    for _ in range(20):
        try:
            with urllib.request.urlopen(url, timeout=60) as resp:
                return resp.read()
        except urllib.error.HTTPError as err:
            if err.code != 503:
                raise
            time.sleep(15)
    raise RuntimeError(f"Dataset server still unavailable (HTTP 503): {url.split('?')[0]}")


def fetch_hf_split_rows(
    dataset_repo: str, hf_split: str, needed_indices: set[int], images_dir: pathlib.Path
) -> list[dict[str, Any]]:
    """Fetch only the required row indices from Hugging Face datasets-server API, saving each image."""
    if not needed_indices:
        return []
    images_dir.mkdir(parents=True, exist_ok=True)
    max_idx = max(needed_indices)
    encoded_ds = urllib.parse.quote(dataset_repo, safe="")
    collected: list[dict[str, Any]] = []
    for offset in range(0, max_idx + 1, HF_BATCH_SIZE):
        batch_range = set(range(offset, offset + HF_BATCH_SIZE))
        if not (batch_range & needed_indices):
            continue
        url = HF_ROWS_URL.format(
            dataset=encoded_ds,
            hf_split=hf_split,
            offset=offset,
            length=HF_BATCH_SIZE,
        )
        payload = json.loads(read_url(url))
        for row_wrapper in payload.get("rows", []):
            row_idx = int(row_wrapper["row_idx"])
            if row_idx in needed_indices:
                # The link is signed and expires, so store the image itself and never the link.
                src: str = row_wrapper["row"]["image"]["src"]
                image = read_url(src)
                suffix = pathlib.PurePosixPath(urllib.parse.urlsplit(src).path).suffix
                image_file = images_dir / f"{row_idx}{suffix}"
                image_file.write_bytes(image)
                collected.append(
                    {
                        "hf_split": hf_split,
                        "row_idx": row_idx,
                        "ground_truth": row_wrapper["row"].get("ground_truth"),
                        "image": f"images/{images_dir.name}/{image_file.name}",
                        "image_sha256": sha256_bytes(image),
                    }
                )
    collected.sort(key=lambda r: r["row_idx"])
    if len(collected) != len(needed_indices):
        raise RuntimeError(
            f"Expected {len(needed_indices)} rows from {hf_split}, received {len(collected)}."
        )
    return collected


def resolve_requested_splits(split_arg: str) -> list[str]:
    if split_arg == "dev":
        return ["dev_validation", "dev_train"]
    if split_arg in ("dev_validation", "dev_train", "ci_slice", "test_official", "test_extended"):
        return [split_arg]
    raise ValueError(f"Unknown split: {split_arg}")


def run_fetch(
    manifest_path: pathlib.Path,
    out_dir: pathlib.Path,
    split_arg: str,
    unseal_test: bool,
    record_checksums: bool,
) -> int:
    errors = verify_manifest(manifest_path)
    if errors:
        print("Manifest verification failed before fetch:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    manifest = load_manifest(manifest_path)
    targets = resolve_requested_splits(split_arg)

    # Enforce sealing rule mechanically before any network request
    for name in targets:
        if manifest["splits"][name]["sealed"] and not unseal_test:
            print(
                f"REFUSED: split '{name}' is SEALED until Milestone 2 one-shot evaluation.\n"
                "Re-run with --i-confirm-unseal-test-for-m2 only after eval/contract.yaml is frozen.",
                file=sys.stderr,
            )
            return 2

    out_dir.mkdir(parents=True, exist_ok=True)
    manifest_changed = False

    for name in targets:
        spec = manifest["splits"][name]
        if spec["sealed"]:
            print(
                f"WARNING: unsealing '{name}' for one-shot evaluation. "
                "Do not tune prompts, thresholds, or rules after viewing this split.",
                file=sys.stderr,
            )

        rows = fetch_hf_split_rows(
            dataset_repo=manifest["dataset_repo"],
            hf_split=spec["hf_split"],
            needed_indices=set(spec["indices"]),
            images_dir=out_dir / "images" / name,
        )
        out_file = out_dir / f"{name}.jsonl"
        with out_file.open("w", encoding="utf-8", newline="\n") as fh:
            for row in rows:
                fh.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n")

        actual_sha = sha256_file(out_file)
        expected_sha = spec.get("payload_sha256")

        if expected_sha is None:
            if record_checksums:
                spec["payload_sha256"] = actual_sha
                spec["checksum_status"] = "pinned"
                manifest_changed = True
                print(f"[PINNED] {name}: {len(rows)} rows -> {out_file} (sha256={actual_sha})")
            else:
                print(
                    f"[FETCHED - UNPINNED] {name}: {len(rows)} rows -> {out_file} (sha256={actual_sha}).\n"
                    "Re-run with --record-checksums on the first trusted online fetch to pin payload_sha256."
                )
        elif actual_sha != expected_sha:
            out_file.unlink(missing_ok=True)
            print(
                f"CHECKSUM MISMATCH for '{name}': expected {expected_sha}, got {actual_sha}. "
                "Removed corrupt/drifted output file.",
                file=sys.stderr,
            )
            return 3
        else:
            print(f"[VERIFIED] {name}: {len(rows)} rows -> {out_file} (sha256={actual_sha})")

    if manifest_changed:
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"Updated manifest checksums in {manifest_path}")

    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CORD v2 checksummed fetch & split manifest verifier (ADR 7)")
    parser.add_argument("--manifest", type=pathlib.Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--out-dir", type=pathlib.Path, default=DEFAULT_OUT_DIR)
    parser.add_argument("--verify-manifest", action="store_true", help="Verify manifest integrity offline")
    parser.add_argument("--print-manifest-sha256", action="store_true", help="Print SHA-256 of the manifest file")
    parser.add_argument(
        "--split",
        choices=["dev", "dev_validation", "dev_train", "ci_slice", "test_official", "test_extended"],
        help="Split to fetch into the gitignored raw data directory",
    )
    parser.add_argument(
        "--record-checksums",
        action="store_true",
        help="Pin payload_sha256 in the manifest on the first trusted online fetch",
    )
    parser.add_argument(
        "--i-confirm-unseal-test-for-m2",
        action="store_true",
        help="Required guard flag to fetch a sealed test split for M2 one-shot evaluation",
    )

    args = parser.parse_args(argv)

    if args.print_manifest_sha256:
        print(sha256_text_file_lf(args.manifest))
        return 0

    if args.verify_manifest:
        errors = verify_manifest(args.manifest)
        if errors:
            for err in errors:
                print(f"ERROR: {err}", file=sys.stderr)
            return 1
        m = load_manifest(args.manifest)
        print(
            f"OK: manifest valid ({args.manifest.name})\n"
            f"  splits_sha256  = {m['splits_sha256']}\n"
            f"  manifest_sha256 = {sha256_text_file_lf(args.manifest)}\n"
            f"  counts         = dev_validation:{len(m['splits']['dev_validation']['indices'])}, "
            f"dev_train:{len(m['splits']['dev_train']['indices'])} (dev=600), "
            f"ci_slice:{len(m['splits']['ci_slice']['indices'])}, "
            f"test_official:{len(m['splits']['test_official']['indices'])} [SEALED], "
            f"test_extended:{len(m['splits']['test_extended']['indices'])} [SEALED]"
        )
        return 0

    if args.split:
        return run_fetch(
            manifest_path=args.manifest,
            out_dir=args.out_dir,
            split_arg=args.split,
            unseal_test=args.i_confirm_unseal_test_for_m2,
            record_checksums=args.record_checksums,
        )

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
