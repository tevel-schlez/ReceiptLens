# Session Export — 2026-12-06 — Aviel (Issue #4: Verifiability & Hook Evaluation)

| Field | Value |
| --- | --- |
| Date | 2026-12-06 |
| Time | 19:24 – 23:55 (local) |
| Member | Aviel (Tzohar) |
| Issue | [#4 — M1: Map requirements to verification methods and define hook evaluation](https://github.com/tevel-schlez/ReceiptLens/issues/4) |
| Branch | `4-m1-map-requirements-to-verification-methods-and-define-hook-evaluation` |
| Agent | Antigravity |

---

## 1. Initial Onboarding, GitHub Issue & Repository Audit

**User request:** Read GitHub Issue #4, inspect the repository and teammates' workflow (from WhatsApp logs, git history, PRs, and repo docs), identify what needs to be read, and explain how to proceed step by step.

**Findings:**
- Inspected git branches, commit history, and GitHub Issues/PRs via the GitHub API:
  - Issue #4 (`M1: Map requirements to verification methods and define hook evaluation`, assigned to `Tzohar`) had 4 deliverables targeting `docs/verifiability.md`.
  - Issues #1, #2, #3 were closed; PRs #9 (`roni/specs`) and #10 (`3-m1-category-list-followup`) were open and contained the 2026-12-05/06 group decisions (no `Provisionally Posted`, one `Expense Category` per `Receipt`, exact comparison, `AP-1`–`AP-8`, 16 `Needs Review` reasons, 82 OpenSpec requirements).
  - Noted that local `main` and branch #4 were initially at `c6e4cbe` (PR #7, pre-Dec 5 decisions) and that `llm-se-2027/` was untracked inside the workspace (must never be staged/committed).
- Summarized the team's GitHub workflow (one branch linked per issue, `Todo` → `In Progress` → `In Review`, never commit to `main`, never self-approve PRs, peer review + merge commit, `docs/glossary.md` Avoid words, `docs/journal.md`, `history/` exports, `docs/improvement-log.md`).

---

## 2. Sync With PR #10 & Detailed 6-Step Plan

**User action:** Updated branch `4-m1-map-requirements-to-verification-methods-and-define-hook-evaluation` to commit `08ed599` (PR #10 tip).

**Agent actions:**
- Verified updated local checkout at `08ed599` with all 82 OpenSpec requirements across 8 capabilities:
  - `receipt-ingestion` (9), `receipt-extraction` (7), `receipt-validation` (13), `extraction-repair` (12), `expense-categorization` (7), `posting-policy` (9), `human-review` (10), `expense-ledger` (15).
- Read all 8 updated OpenSpec spec files, `proposal.md`, `design.md`, `tasks.md`, `AGENTS.md`, `docs/glossary.md` (including all Avoid entries and `AP-1`–`AP-8`), `docs/domain-model.md`, all 4 ADR files in `docs/adr/`, `docs/analysis/cord_contract_check.py`, and course docs (`Project Topics.md`, `01 Evaluation I.md`, `08 LLM Verification.md`, `syllabus-software-engineering-with-ai.md`, `Monorepo Workflow.md`).
- Produced an elaborate 6-step master plan (`issue4_master_plan.md`) covering workspace hygiene, prioritized reading, drafting `docs/verifiability.md` in two parts, automated self-checks, optional ADR 7 scope, and journal/history/PR submission.

---

## 3. Execution of the Plan (`docs/verifiability.md`)

**User request:** Execute the entire plan thoroughly.

**Deliverable written:** `docs/verifiability.md`
- **Section 1:** Verification Framework, deterministic contracts vs. stochastic evaluation, 5-part validated claims, Verification Ladder & Layered CI (`L0` Static/Types/No-LLM-SDK lint, `L1` Unit & Hypothesis Property tests, `L2` PostgreSQL Integration/Concurrency & Replay Cassettes, `RT` Runtime Contracts, `L3` Live CORD Statistical Eval, `L4` Targeted & Red-Team Suite, `L5` Human-in-the-Loop & Drift Watch), plus Mermaid CI workflow diagram.
- **Section 2:** Complete traceability matrix mapping all **82 OpenSpec requirements** (`ING-01`–`ING-09`, `EXT-01`–`EXT-07`, `VAL-01`–`VAL-13`, `REP-01`–`REP-12`, `CAT-01`–`CAT-07`, `POL-01`–`POL-09`, `REV-01`–`REV-10`, `LED-01`–`LED-12`, `LED-14`–`LED-16`) with Type, Testable Claim, Verification Method, Execution Layer, Success Criterion, and Open ADR tags.
- **Section 3:** Cross-check tables for `AP-1`–`AP-8` (with all 16 `Needs Review` reasons) and domain invariants `INV-1`–`INV-9`.
- **Section 4:** Detailed verification of the **Arithmetic Contract** (`VAL-07`–`VAL-13`, citing the verified 90/100 CORD `dev` label upper bound from `docs/analysis/cord_contract_check.py`) and the **bounded Repair Loop** (`REP-01`–`REP-12`: trigger, no-target-leakage payload capture, shared `Repair Limit` across restarts & failed calls, deterministic diff & `Repair Classification`, `Needs Review` fallback when limit reached, `Baseline` compatibility).
- **Section 5:** **CORD v2 Evaluation Protocol & Baseline Comparison** — split discipline & contamination controls (SROIE / team photos reported separately), exact metric definitions with non-exclusion failure handling (Field-level F1 with `Not Extracted` = miss, Total Exact Match, TED accuracy, `Auto-post Precision`, `Auto-post Coverage`), `Baseline` (Tesseract + regex) comparison behind `Extractor`, team-labelled dimensions (`Expense Category` & human review rubric, ≥ 100 receipts, Cohen's κ), and L4 red-team prompt-injection suite.
- **Section 6:** **Architectural Hook Experiment** — paired 4-arm comparison (`Arm 0: Repair Off`, `Arm 1: Repair Attempts Only`, `Arm 2: Blind Extractions Only`, `Arm 3: Combined` under one shared `Repair Limit`), paired bootstrap/McNemar CIs, precision stratification by `Repair Source`, `Repair Classification`, and `Tax Treatment`, OpenTelemetry token/cost/latency & cost per rescued receipt, `dev` `Repair Limit` sweep (`ADR 10`), and draft **Planguage Threshold Contracts** aligned with `ADR 7`.
- **Section 7:** M2 test/eval repository layout blueprint and open verification decisions table.

---

## 4. Automated Self-Checks & Fixes

Ran an automated Python validation script against `docs/verifiability.md` and `openspec/changes/receiptlens-core-flow/specs/*/spec.md`:
- **First pass caught 3 issues:**
  1. One relative link to local `../../llm-se-2027/evaluation/01%20Evaluation%20I.md` (which is untracked and would break on GitHub) → replaced with the upstream GitHub URL.
  2. Minor glossary Avoid/rejected wording (`uncategorized`, `auto-post rate`, and `retry`/`retries` in a few table cells) → reworded cleanly to ubiquitous terms (`without an Expense Category`, `false Auto-posted share`, `further tries` / `runs`).
- **Second pass results (100% clean):**
  - OpenSpec requirements mapped: **82/82** (0 missing)
  - `Auto-posted` conditions mapped: **8/8** (`AP-1`–`AP-8`)
  - Domain invariants mapped: **9/9** (`INV-1`–`INV-9`)
  - `Needs Review` reasons covered: **16/16**
  - Relative Markdown links checked: **15/15** valid (0 broken)
  - Glossary Avoid & rejected terms: **0 hits**

---

## 5. Journal Update & Local Commit

- Added the 2026-12-06 session entry to `docs/journal.md`.
- Saved this export to `history/2026-12-06-aviel-issue4.md`.
- Staged only `docs/verifiability.md`, `docs/journal.md`, and `history/2026-12-06-aviel-issue4.md` (excluding untracked `llm-se-2027/`) and committed cleanly on branch `4-m1-map-requirements-to-verification-methods-and-define-hook-evaluation`.
