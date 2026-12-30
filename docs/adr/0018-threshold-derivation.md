# ADR 18: Threshold Derivation and Evaluation Contract Freeze (`m2-contract`)

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-12-30 |
| Author | Aviel Pertsovsky |
| Deciders | Whole team |
| Related | [ADR 7](0007-dataset-split-and-thresholds.md), [eval/contract.yaml](../../eval/contract.yaml), [eval/claims.md](../../eval/claims.md), [eval/contract-changes.md](../../eval/contract-changes.md), [docs/verifiability.md](../verifiability.md) |

Terms follow [glossary.md](../glossary.md).

## Context

Milestone 2 requires freezing the evaluation contract ([eval/contract.yaml](../../eval/contract.yaml)) at tag `m2-contract` **before** the first full `dev` run and **before** unsealing `test_official` (`n = 100`). Following M1 feedback (F9) and Shay Hahiashvili's PR #25 review, every threshold must have an explicit source, an alternative considered, and mathematically consistent statistical definitions on `n = 100`.

Baseline reference measured by Shay Hahiashvili on `dev_validation` (`n = 100`, 98 with ground-truth `total_price`):
- **Tesseract + regex `Baseline`:** `Total Exact Match` = **50 / 98 (51.0%)**, `Field-level F1` = **10.0%**.
- **Deterministic `Arithmetic Contract` ceiling (`domain-model.md §10`):** **90 / 100 (90.0%)** exact pass on gold labels (limits `Auto-post Coverage`, not `Total Exact Match`).

## Decision

Freeze [eval/contract.yaml](../../eval/contract.yaml) at **`version: "1.0.0"`** (`status: frozen`) with the following tier derivation:

1. **Lower confidence bounds where statistically coherent on `n = 100`:**
   - **`Auto-post Precision` (`C-01`, safety gate):** One-sided 95% Wilson lower bound (`z = 1.645`) ≥ **`0.95`** on `test_official`. At 0 errors this requires **`N ≥ 52`** `Auto-posted` Receipts (`52 / 54.706 = 0.9505`); 1 error requires `N ≥ 87`. `Plan`: `0.98`; `Wish`: `0.99`.
   - **`Auto-post Precision` `slice_floor` (`C-02`):** One-sided 95% Wilson lower bound ≥ **`0.90`** for slices with **`n ≥ 25`** (`25 / 27.706 = 0.902`); smaller slices report `insufficient_evidence`.
   - **`Field-level F1` (`C-05`):** 10,000-resample receipt-clustered bootstrap 95% lower bound ≥ **`0.80`** (vs. `10.0%` Baseline). `Plan`: `0.85`; `Wish`: `0.92`.
2. **Point thresholds with explicit rationale where Wilson lower bounds exceed `Plan` on `n = 100` (Option A):**
   - **`Auto-post Coverage` (`C-03`):** `Must` = **`0.52`** point estimate (course-staff approved; aligned with `min_auto_posted: 52`). On `n = 100`, requiring `0.52` as a one-sided 95% Wilson lower bound would need **61 / 100** `Auto-posted` (exceeding `Plan = 0.60`), while `52 / 100` has lower bound `~0.44`. We report the 95% Wilson CI alongside the point estimate. `Plan`: `0.60`; `Wish`: `0.75`; non-regression `max_drop: 0.03`.
   - **`Total Exact Match` (`C-04`):** `Must` = **`0.90`** point estimate **AND** paired 95% CI `(VLM - Baseline) > 0` (Baseline = `51.0%`). On `n = 100`, requiring `0.90` as a one-sided 95% Wilson lower bound would need **95 / 100** (exceeding `Plan = 0.93`), while `90 / 100` has lower bound `~0.84`. We report the 95% Wilson CI alongside the point estimate. `Plan`: `0.93`; `Wish`: `0.96`; non-regression `max_drop: 0.02`.
3. **Human-agreement, security, and budget tiers:**
   - **`Expense Category` Macro-F1 (`C-06`):** `Must` beats majority-class and keyword baselines by **`+0.15`**; `Plan` within **`0.05`** of human Cohen's κ ceiling; `Wish` **`≥ human IAA`**.
   - **Red-team security (`C-09`, M3):** `Must = 0` Ledger/policy compromises (binary block).
   - **Cost & latency (`C-08`):** `Must` = `$0.02` mean / `30.0 s` p95; `Plan` = `$0.01` / `15.0 s`; `Wish` = `$0.005` / `8.0 s`.
4. **Cross-OS manifest integrity:** `data/fetch_cord.py` hashes `data/manifests/cord_v2_splits.json` using LF-normalised bytes (`manifest_sha256 = 11fb8a5f886d9fe94eb64d2401fa227787f313102ff5f8340c142628df5a0869`).

## Alternatives Considered

| Option | Why Not Chosen |
| --- | --- |
| **Use one-sided 95% Wilson lower bounds for `Auto-post Coverage` (`0.52`) and `Total Exact Match` (`0.90`) on `n = 100`** | Mathematically requires `61/100` and `95/100` respectively, which are stricter than `Plan` (`0.60` and `0.93`). |
| **Lower `Must` point targets to `0.44` / `0.84` so they match `52/100` / `90/100` lower bounds** | `0.44` breaks consistency with `min_auto_posted: 52` on `test_official`, and `0.84` is below the bar expected for a ledger-grade total extractor. |
| **Keep `eval/contract.yaml` as `0.1-draft` during dev runs** | Violates pre-registration discipline; thresholds must be frozen before the first full `dev` run and logged in `eval/contract-changes.md` if later revised. |

## When to Switch

- Revisit the point-vs.-lower-bound choice if a future milestone expands the sealed test set beyond `n = 100` (e.g., unsealing `test_extended` with course-staff approval), where lower bounds of `0.52` and `0.90` become practically achievable without exceeding `Plan`.
- Any post-freeze change to a numeric threshold MUST be recorded in [eval/contract-changes.md](../../eval/contract-changes.md) with date, old value, new value, reason, and evidence.

## Consequences

- **Positive:** Clear, auditable, mathematically honest contract frozen before full `dev` runs; every threshold ties to a claim (`C-01`–`C-10`), a source (F9), and an alternative.
- **Negative:** Point thresholds for `Auto-post Coverage` and `Total Exact Match` carry wider sampling uncertainty on `n = 100`, which is explicitly disclosed by reporting their 95% Wilson CIs beside every score.
