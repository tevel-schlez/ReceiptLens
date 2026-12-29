# ADR 7: Dataset Split and Draft Evaluation Thresholds

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-12-07 |
| Author | Aviel Pertsovsky |
| Deciders | Whole team |
| Approval | Approved by the group on 2026-12-26; updated on 2026-12-29 (100-receipt `test_official` gate, `0.52` coverage floor, and `100`-receipt DSPy optimizer slice from `dev_train`). The thresholds stay drafts until `eval/contract.yaml` is frozen. |
| Decides | [ADR 7](m1-shared-context.md#adr-7-draft-notes-superseded) (dataset split, sealing discipline, and draft M1 thresholds) |
| Depends on | [verifiability.md](../verifiability.md) (§6–§8), [domain-model.md](../domain-model.md) (§10 CORD v2 evidence), [ADR 2](0002-arithmetic-rules-and-posting-outcomes.md) and [ADR 8](0008-expense-categories.md) (decided) |
| Related | [data/README.md](../../data/README.md), [data/manifests/cord_v2_splits.json](../../data/manifests/cord_v2_splits.json), [data/fetch_cord.py](../../data/fetch_cord.py), [eval/contract.yaml](../../eval/contract.yaml), OpenSpec change [receiptlens-core-flow](../../openspec/changes/receiptlens-core-flow/proposal.md) (`EXT-01`, `EXT-03`, `EXT-06`, `POL-09`, `REP-02`, `REP-10`) |

Terms follow [glossary.md](../glossary.md). All thresholds below are **Milestone 1 draft contracts** to be calibrated on `dev` and frozen in [eval/contract.yaml](../../eval/contract.yaml) **before** Milestone 2 implementation is finished and **before** any sealed `test` split is scored.

---

## Context

### What the course brief requires

The [P1 ReceiptLens brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) (§1.2 and §1.6) requires two Milestone 1 deliverables that were left pending in the [M1 register](m1-shared-context.md#adr-7-draft-notes-superseded):

1. **A fixed, reproducible `dev` / `test` split** over CORD v2 (`CC BY 4.0`, 1,000 annotated receipts: 800 `train` / 100 `validation` / 100 `test`), delivered via a repo snapshot or checksummed fetch script, with **`test` kept sealed** until one-shot scoring in Milestone 2.
2. **Draft acceptance thresholds** for quality, cost per `Receipt`, and latency, stated in Milestone 1 and frozen before Milestone 2 evaluation runs.

### Forces and statistical constraints

- **100 receipts cannot support a two-sided 95% lower bound at 60% coverage:** On the official 100-receipt `test` split alone, even a perfect run at the Plan `Auto-post Coverage` of `0.60` (`60 / 60` correct) yields a two-sided 95% Wilson lower bound ($z = 1.96$) of `0.940`, which fails `>= 0.95` and would force automatic posting off.
- **Even a one-sided 95% Wilson lower bound ($z = 1.645$) is razor-thin on 100 receipts:**
  - `60 / 60` gives `0.957` (minimum `N = 52` `Auto-posted` Receipts with **0 errors** to reach `>= 0.95`).
  - A single error (`59 / 60`) drops the bound to `0.929` (1 error requires `N >= 87` `Auto-posted` Receipts, right against the **90%** `Arithmetic Contract` ceiling measured on CORD `dev_validation` in [domain-model.md §10](../domain-model.md#10-evidence-from-cord-v2-dev-labels)).
- **Small `dev` encourages overfitting:** Using only the 100 official `validation` receipts for prompt tuning, model selection (`ADR 9`), `Repair Limit` sweeps (`ADR 10`), and `Plausible Range` calibration (`ADR 6`) risks fitting tightly to 100 receipts.
- **Sparse slices cannot meet a 0.90 lower bound:** Under a one-sided 95% Wilson lower bound ($z = 1.645$), reaching `>= 0.90` even with 0 errors requires at least **`n = 25` `Auto-posted` Receipts** in a slice (`24 / 24 = 0.899`, `25 / 25 = 0.902`).
- **Missing labels and pretraining contamination:** CORD v2 removed `store_info` (no `Merchant` or date labels), and hosted VLMs may have seen CORD v2 during pretraining.
- **Repository size:** Committing 1,000 raw receipt images directly to git bloats the repository; a versioned split manifest plus a checksummed fetch script is lighter and auditable.

---

## Decision

### 1. Fixed CORD v2 Split Manifest & Sealing Mechanism

We partition all 1,000 CORD v2 receipts deterministically (`seed = 202701`) in [data/manifests/cord_v2_splits.json](../../data/manifests/cord_v2_splits.json) and enforce integrity and sealing through [data/fetch_cord.py](../../data/fetch_cord.py):

| Split | Upstream HF Source | Count | Sealed? | Purpose |
| --- | --- | :---: | :---: | --- |
| **`dev_validation`** | `validation` (`0..99`) | 100 | No | Part of `dev`; matches the 100-receipt slice measured in [domain-model.md §10](../domain-model.md#10-evidence-from-cord-v2-dev-labels) |
| **`dev_train`** | `train` (500 seeded indices) | 500 | No | Part of `dev`; combined with `dev_validation` into a **600-receipt `dev` pool** |
| **`ci_slice`** | `validation` (30 seeded indices ⊂ `dev_validation`) | 30 | No | Fast L3 CI regression gate and nightly drift check |
| **`test_official`** | `test` (`0..99`) | 100 | **Yes (Sealed)** | **Primary one-shot Milestone 2 gate** (course-staff approved) |
| **`test_extended`** | `train` (remaining 300 indices disjoint from `dev_train`) | 300 | **Yes (Sealed)** | **Reserved / unused** for Milestone 2 scoring (kept sealed, not part of the primary gate) |

**Train / Dev / Optimizer mapping (F7):**

| Role | Split / Slice | Count | Seen by DSPy optimizer? | Purpose |
| --- | --- | :---: | :---: | --- |
| **Optimizer training slice** | Fixed 100-receipt subset of `dev_train`: `sorted(random.Random(202701).sample(dev_train, 100))` in [eval/optimizer_slice.json](../../eval/optimizer_slice.json) (listed in `SEEN` in the extractor's own module) | 100 | **Yes** | Prompt/example optimization (`BootstrapFewShot`, `MIPROv2`, or `GEPA`) using Shay's `Total Exact Match` metric |
| **Dev reserve / unseen pool** | Remaining receipts of `dev_train` | 400 | **No** | Clean unseen receipts held in reserve for full `dev` evaluation, hook experiments, and error analysis |
| **Dev comparison slice** | `dev_validation` (official CORD `validation`) | 100 | **No** | Clean comparison slice where the `Baseline` runs, compiled vs. uncompiled programs are compared, `ADR 9` model is selected, and `ADR 10` `Repair Limit` is tuned |
| **CI regression gate** | `ci_slice` (⊂ `dev_validation`) | 30 | **No** | Fast L3 CI regression gate and nightly drift check |
| **Primary sealed test** | `test_official` | 100 | **No (Sealed)** | Single official M2 score after `m2-contract` freeze |
| **Sealed reserve** | `test_extended` | 300 | **No (Sealed)** | Kept sealed and untouched for Milestone 2 |

**Sealing & checksum rules:**
- **Offline manifest verification (`M1`):** `python data/fetch_cord.py --verify-manifest` validates exact counts, pairwise disjointness (`dev_train ∩ test_extended == ∅`), subset integrity (`ci_slice ⊂ dev_validation`), `sealed` boolean settings, and the canonical `splits_sha256` (`1ab7996de6565ef1bf213a3bce55e03c2e4510640321c7646d7309a82e5bef7f`) with zero network calls.
- **Payload checksums (`M2` first online fetch):** Upstream `payload_sha256` values stay `null` (`pending_online_fetch`) while working offline in Milestone 1 and are pinned once on the first trusted online `dev` fetch (`--record-checksums`). Subsequent fetches fail with exit code `3` on any SHA-256 mismatch.
- **Mechanical sealing guard:** `data/fetch_cord.py` refuses to download `test_official` or `test_extended` (exit code `2`) unless `--i-confirm-unseal-test-for-m2` is explicitly passed after `eval/contract.yaml` is frozen. Raw downloads live in gitignored `data/raw/`.

### 2. Draft Acceptance Thresholds (`eval/contract.yaml`)

All thresholds follow the Planguage contract structure in [verifiability.md §8](../verifiability.md#8-draft-threshold-contracts--ci-gating-policy-input-to-adr-7) and are stored as code in [eval/contract.yaml](../../eval/contract.yaml):

| Metric | Draft `Must` (Minimum Acceptable) | Draft `Plan` | Failure Policy & Notes |
| --- | --- | --- | --- |
| **`Auto-post Precision`** *(safety gate)* | **One-sided 95% Wilson lower bound (`z = 1.645`) ≥ 0.95** on **`test_official` (100 sealed receipts)** — course-staff approved. At `0` errors this requires **`N ≥ 52` `Auto-posted` Receipts** (`52 / 54.706 = 0.9505`); `1` error requires `N ≥ 87`. | Point ≥ **0.98** | `posted` (human-confirmed) receipts excluded (`POL-09`). **Precision decides:** if `Must` fails, automatic posting is turned off (`disable_auto_posting`). |
| **`Auto-post Precision` `slice_floor`** | For slices (`Repair Source` / unrepaired, `Tax Treatment`) with **`n >= 25` `Auto-posted` Receipts**: one-sided 95% Wilson lower bound ≥ **0.90** | — | For `n >= 25`: **release-blocking** (`block_release`, or disable a failing `Repair Source` per `REP-02`; routing a `Tax Treatment` to `Needs Review` would require an OpenSpec change). For `n < 25`: reported as **`insufficient_evidence`** with `(k/n, bound)`, non-blocking for release, with manual inspection required if ≥ 1 error occurs. |
| **`Auto-post Coverage`** | Point ≥ **0.52** *(course-staff approved; aligned with `min_auto_posted: 52` on 100-receipt `test_official`; upper bound 0.90 on CORD `dev_validation`)* | Point ≥ **0.60** | Failures (`extraction_failed`, `schema_invalid`, `missing_total`) stay in the denominator. |
| **Total Exact Match** | Point ≥ **0.90** AND statistically > `Baseline` (paired 95% CI > 0) | Point ≥ **0.93** | Missing/failed extractions count as wrong; non-regression vs. `main`: Δ ≥ −0.02. |
| **Field-level F1** | Receipt-clustered 95% bootstrap lower bound ≥ **0.80** | Point ≥ **0.85** | CORD-labelled `Field`s only; `Not Extracted` and failures count as misses (`EXT-03`). |
| **`Expense Category` Macro-F1** | Beats both majority-class and keyword baselines by ≥ +0.15 macro-F1 on ≥ 100 dual-labelled receipts | Within 0.05 of human Cohen's κ ceiling | Labelled independently by two team members under `CAT-01` / `CAT-06`. |
| **Repair Loop Hook** | Net rescued `b > c` AND `Auto-post Precision` ≥ `Must` | Significant paired McNemar (`p < 0.05`) | Measured across the 4 arms (`REP-02`, `REP-10`) under one shared `Repair Limit`; every broken receipt `c` is inspected. |
| **Cost & Latency** | Mean ≤ **\$0.02** / `Receipt` (including repair); p95 latency ≤ **30 s** | Mean ≤ **\$0.01**; p95 ≤ **15 s** | Measured from OpenTelemetry spans; timed-out calls without usage logged as `unknown`, not `0`. |
| **Red-Team Security (`L4`)** | **0** Ledger/policy compromises from printed prompt injections | **0** | Binary block on any violation (`EXT-05`, `CAT-04`). |

### 3. Label-Error & Generalization Policy

- **Label errors:** In `dev`, confirmed upstream label errors may be patched only via a versioned errata log (`data/errata_dev.json`). In `test_official` and `test_extended`, labels are **never** modified; any suspected label error is reported beside the unmodified official score.
- **Out-of-distribution generalization:** Because hosted VLMs may have seen CORD v2 during pretraining and CORD v2 has no `Merchant` or receipt date labels, SROIE and team-captured receipt photos are always scored and reported separately in Milestone 2, never averaged into CORD scores.
- **Three-state CI gating:** Prompt/model PRs on `ci_slice` (~30 receipts) use an asymmetric upper-bound gate (pass / inconclusive / fail) and never retry stochastic failures until green ([verifiability.md §2.3, §8.2](../verifiability.md#82-three-state-ci-gating-policy)).

---

## Alternatives Considered

| Option | Why Not Chosen |
| --- | --- |
| **Use only the 100 `validation` receipts as `dev`** | Too small for tuning prompts, selecting models (`ADR 9`), calibrating `Plausible Range` (`ADR 6`), and sweeping `Repair Limit` (`ADR 10`) without overfitting. |
| **Use two-sided 95% Wilson lower bound (`z = 1.96`) on 100-receipt `test_official`** | Even a 100% error-free run at 60% coverage (`60 / 60`) gives `0.940` and fails `>= 0.95`, disabling automatic posting unnecessarily. |
| **Gate on point estimate alone without a lower bound** | Ignores sample uncertainty on small `n`; a point estimate of `0.95` on `n = 40` is consistent with true precision below `0.86`. |
| **Commit all 1,000 CORD v2 receipt images directly into git** | Bloats repository history and makes accidental inspection of sealed `test` images trivial. A versioned manifest + checksummed fetch script with a mechanical sealing guard is lighter and safer. |
| **Require `slice_floor >= 0.90` unconditionally regardless of slice size** | Mathematically unachievable when `n < 25` even with 0 errors, causing false release blocks on rare `Tax Treatment` or `Repair Source` slices. |

---

## When to Switch

- **Unseal `test_extended` (300) for the primary gate:** Only if a new milestone explicitly requires higher statistical power than 100 receipts allow (e.g., to tolerate ≥ 1 `Auto-posted` error while proving `≥ 0.95` precision) **and** course staff approve it in advance before unsealing.
- **Increase the DSPy optimizer slice beyond 100 `dev_train` receipts:** Only if dev evaluation shows high variance across optimizer seeds or underfitting on `dev_validation` **and** the API/time budget covers a larger training run while keeping `dev_validation` (100) strictly unseen.
- **Switch `Auto-post Coverage` threshold away from `0.52`:** Only if the primary gate split size changes from 100 receipts (so `coverage_must × N_test` stays ≥ `min_auto_posted`), recorded in `eval/contract-changes.md`.

---

## Consequences

### Positive
- Every developer and CI run uses the exact same deterministic `dev` (600) and `ci_slice` (30) indices, verified offline by SHA-256.
- `test_official` and `test_extended` are mechanically protected against accidental download or inspection before Milestone 2.
- `eval/contract.yaml` puts draft thresholds under version control and review before any model code exists.
- The `Auto-post Precision` gate and `slice_floor` minimum counts (`N >= 52` overall; `n >= 25` per slice) are mathematically explicit and achievable.

### Negative
- Using `test_extended` (300 held-out `train` receipts) alongside `test_official` requires course-staff confirmation; if declined, the 100-receipt fallback allows zero errors at 52–86 `Auto-posted` Receipts.
- Upstream `payload_sha256` checksums remain `pending_online_fetch` until the first Milestone 2 online fetch of `dev` and `ci_slice`.
- `ci_slice` (30 receipts) is currently sampled uniformly from `dev_validation` while offline; in Milestone 2, once `dev` labels are fetched online, the team may verify stratification across missing subtotals, discounts, and tax-inclusive receipts (updating the manifest version if adjusted).

---

## Open Points

1. **Pinning `payload_sha256` checksums:** Run `python data/fetch_cord.py --split dev --record-checksums` and `--split ci_slice --record-checksums` at the start of Milestone 2 (never touching `test`).
2. **Freezing thresholds before Milestone 2 completion:** Calibrate draft numeric values on `dev`, move `eval/contract.yaml` from `0.1-draft` to `1.0.0`, and protect it in `.github/CODEOWNERS` before unsealing `test`.
3. **Failing `Tax Treatment` slice policy:** Disabling a failing `Repair Source` is already supported by `REP-02`, whereas routing a `Tax Treatment` to `Needs Review` has no OpenSpec requirement in `AP-1`–`AP-8` / `POL-03`–`POL-06` (raised by Tevel in PR #11 approval). Until an OpenSpec change is proposed, a failing `Tax Treatment` slice with `n >= 25` simply blocks release.

---

## References

- [P1 ReceiptLens project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) (§1.2, §1.6, P1)
- [M1 register, ADR 7 draft notes](m1-shared-context.md#adr-7-draft-notes-superseded)
- [verifiability.md](../verifiability.md) (§6 CORD v2 evaluation, §7 hook experiment, §8 draft threshold contracts)
- [domain-model.md](../domain-model.md) (§10 CORD v2 `dev_validation` evidence)
- [data/README.md](../../data/README.md), [data/manifests/cord_v2_splits.json](../../data/manifests/cord_v2_splits.json), [data/fetch_cord.py](../../data/fetch_cord.py), [eval/contract.yaml](../../eval/contract.yaml)
