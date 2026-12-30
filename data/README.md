# ReceiptLens Dataset Datasheet & Split Manifest (`CORD v2`)

This directory defines the reproducible dataset splits, checksummed fetch script, and sealing rules for ReceiptLens ([ADR 7](../docs/adr/0007-dataset-split-and-thresholds.md)). Raw downloaded receipt images and JSONL files live under `data/raw/` (gitignored) and are never committed to the repository.

Terms follow [docs/glossary.md](../docs/glossary.md).

---

## 1. Dataset Datasheet

| Field | Details |
| --- | --- |
| **Source** | [CORD v2 (Consolidated Receipt Dataset for Post-OCR Parsing)](https://github.com/clovaai/cord), hosted on Hugging Face as [`naver-clova-ix/cord-v2`](https://huggingface.co/datasets/naver-clova-ix/cord-v2). |
| **Licence** | **CC BY 4.0** (confirmed from the upstream CLOVA AI repository and course brief). |
| **Population & Composition** | 1,000 Indonesian retail and restaurant receipt photos with hierarchical JSON ground-truth labels (`menu`, `sub_total`, `total`, payment fields), originally split 800 `train` / 100 `validation` / 100 `test`. |
| **Sampling Procedure & Exclusions** | Deterministic offline partition (`seed = 202701`) recorded in [manifests/cord_v2_splits.json](manifests/cord_v2_splits.json). No receipts are deleted from the split indices; receipts lacking a ground-truth `total_price` (2 of 100 in `dev_validation`) stay in the dataset and are counted explicitly in evaluation reporting rather than silently dropped. Payment fields (`cashprice`, `changeprice`, `creditcardprice`) are out of scope ([domain-model.md §8](../docs/domain-model.md#8-deliberately-left-out-of-the-model-m1)). |
| **Known Dataset Limitations** | (1) `store_info` was removed from the published CORD v2 labels, so **no `Merchant` name or receipt date labels exist** on CORD v2 (`POL-03`, `ADR 4`). (2) Amounts are Indonesian Rupiah (`IDR`) with varied thousands/decimal separators (`45,500`, `23.000`, `154 000`, `Rp 42000.00`). (3) Hosted VLMs may have seen CORD v2 during pretraining, so secondary out-of-distribution slices ([SROIE](https://www.kaggle.com/datasets/urbikn/sroie-datasetv2) and team-captured receipts) are always reported separately. |
| **Label Provenance** | Numeric `Line Item` and receipt `Amount` labels come from the published CORD v2 annotations. `Expense Category` (`CAT-01`, `CAT-06`) and human review decisions ("`Auto-posted` vs. `Needs Review`") are **team-labelled dimensions** annotated independently by two team members on ≥ 100 receipts in Milestone 2 with Cohen's κ reported ([verifiability.md §6.4](../docs/verifiability.md#64-team-labelled-dimensions-rubrics--inter-annotator-agreement-adr-8)). |
| **Version & Checksums** | Manifest version `1.0.0`, `splits_sha256 = 1ab7996de6565ef1bf213a3bce55e03c2e4510640321c7646d7309a82e5bef7f`, `manifest_sha256 = 11fb8a5f886d9fe94eb64d2401fa227787f313102ff5f8340c142628df5a0869`. Upstream per-split `payload_sha256` checksums are pinned on the first online `dev` fetch; `test` splits remain sealed until Milestone 2. |

---

## 2. Fixed Splits & Sealing Policy

| Split | Upstream HF Split | Count | Sealed? | Permitted Use |
| --- | --- | :---: | :---: | --- |
| `dev_validation` | `validation` (`0..99`) | 100 | No | Part of `dev`; used for the deterministic `Arithmetic Contract` upper-bound check ([domain-model.md §10](../docs/domain-model.md#10-evidence-from-cord-v2-dev-labels): 90/100 exact pass) |
| `dev_train` | `train` (500 seeded indices, `seed = 202701`) | 500 | No | Part of `dev`; combined with `dev_validation` for a **600-receipt `dev` pool** for prompt engineering, model choice (`ADR 9`), `Repair Limit` sweep (`ADR 10`), and `Plausible Range` calibration (`ADR 6`) |
| `ci_slice` | `validation` (30 seeded indices ⊂ `dev_validation`) | 30 | No | Fast L3 CI regression gate and nightly drift watch |
| `test_official` | `test` (`0..99`) | 100 | **Yes (Sealed)** | Official one-shot Milestone 2 evaluation; **never inspected during development** |
| `test_extended` | `train` (remaining 300 indices disjoint from `dev_train`) | 300 | **Yes (Sealed)** | Combined 400-receipt sealed pool with `test_official` for the `Auto-post Precision` safety gate (pending course-staff approval; see [ADR 7](../docs/adr/0007-dataset-split-and-thresholds.md)) |

---

## 3. Usage (`data/fetch_cord.py`)

`data/fetch_cord.py` uses only the Python standard library and enforces the sealing rule mechanically:

```powershell
# 1. Verify manifest schema, exact counts, disjointness, sealed settings, and splits_sha256 offline
python data/fetch_cord.py --verify-manifest

# 2. Print the manifest file's SHA-256 (referenced in eval/contract.yaml)
python data/fetch_cord.py --print-manifest-sha256

# 3. Fetch open development splits into gitignored data/raw/cord-v2/ (Milestone 2 online setup)
python data/fetch_cord.py --split dev --record-checksums
python data/fetch_cord.py --split ci_slice --record-checksums

# 4. Sealed splits are REFUSED by default (exit code 2):
python data/fetch_cord.py --split test_official

# 5. Unseal ONLY once in Milestone 2 after eval/contract.yaml is frozen:
python data/fetch_cord.py --split test_official --i-confirm-unseal-test-for-m2
```

---

## 4. Label-Error Policy

- **In `dev`:** Confirmed ground-truth label errors may be corrected only by recording them in an explicit, versioned errata file (`data/errata_dev.json`), never by silently editing cached rows.
- **In `test_official` and `test_extended`:** Ground-truth labels are **never edited**. Any suspected upstream label defect discovered during Milestone 2 analysis is reported alongside the unmodified raw official score.
