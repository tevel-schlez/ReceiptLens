# ReceiptLens

ReceiptLens turns receipt photos into an auditable expense ledger. It uses AI to extract receipt details, checks the totals, and sends every Receipt it cannot post automatically to human review.

> **Project status: Milestone 2, submitted incomplete.** The [M2 index](docs/m2-index.md) lists every deliverable and what is missing: no live model has been called, so there are no results for the AI component. The requirements, domain model, dataset split and frozen evaluation contract are written. ADRs 9 and 10 and the decomposition ADR are not decided. The deterministic core, the Extractor interface, the Tesseract + regex Baseline and the evaluation harness work. The VLM extractor, the Repair Loop and the categorizer are in [services/ai/](services/ai/), and they have only been tested with fake models so far. This repository does not have the API, the worker, the Ledger or the GUI yet, so `build/compose.yaml` has no services. The instructions below cover what you can run today and how the team works.

Terms in **bold** or in `Code` style follow the team glossary, [docs/glossary.md](docs/glossary.md).

---

## Contents

1. [What ReceiptLens does](#1-what-receiptlens-does)
2. [How a Receipt moves through the system](#2-how-a-receipt-moves-through-the-system)
3. [Where AI is and is not used](#3-where-ai-is-and-is-not-used)
4. [Summary of our decisions](#4-summary-of-our-decisions)
5. [Repository layout](#5-repository-layout)
6. [Instructions](#6-instructions)
7. [Team](#7-team)

---

## 1. What ReceiptLens does

A user uploads a photo of a **Receipt**. A vision-language model (VLM) performs the **Extraction**: it reads the receipt's **Fields** (**Line Items**, subtotal, discount, tax, service charge, total, and the date and **Merchant** when printed). An LLM assigns one **Expense Category** to the whole Receipt.

Model output is never trusted. Deterministic code validates it against a schema, normalises every **Amount** to an integer in the smallest currency unit, and runs **Arithmetic Validation** against the receipt's own **Arithmetic Contract**:

| Rule | What must hold |
| --- | --- |
| **Line Rule** | quantity × unit price − line discount, rounded half up to the currency's smallest unit, = line amount (when all three are printed) |
| **Subtotal Rule** | Σ line amounts = subtotal (or subtotal + tax, or subtotal + tax + service charge) |
| **Total Rule** | subtotal − discount + service charge + other charge + printed rounding + tax (unless already included) = total |

If a rule fails, a bounded **Repair Loop** asks the VLM again, up to the **Repair Limit**. The **Posting Policy** then decides one of two outcomes:

- **Auto-posted**: every Auto-posted condition (AP-1 to AP-8 in the glossary) holds, so a **Ledger Entry** is appended to the **Ledger** with no human involved.
- **Needs Review**: at least one condition fails. The Receipt waits in the **Review Queue** with every **Review Reason** that applies, until a **Reviewer** confirms it (with or without **Corrections**) or rejects it.

The Ledger is append-only. A change to a posted Receipt is a Correction that appends a reversal and a new posting. The Ledger is never edited in place.

**The question the project answers** (the brief's hook): what **Auto-post Precision** do automatically posted Receipts reach, and how much does the Repair Loop add? We measure it on the CORD v2 dataset against a Tesseract + regex **Baseline** that implements the same Extractor interface as the VLM.

The project brief is the [P1 ReceiptLens topic](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) in the course repository.

## 2. How a Receipt moves through the system

```
API          upload → validate → SHA-256 → store image
             one database transaction: Duplicate? ── yes → needs_review (duplicate), never processed
                                                  └─ no  → Receipt received + ProcessingJob → 202 Accepted
Worker       claims the ProcessingJob:
             Extraction [AI] → schema validation → normalisation → Arithmetic Validation
                 ↺ Repair Loop [AI calls, bounded by the Repair Limit]
             → categorization [AI]
Application  Posting Policy (pure function) decides:
             Auto-posted  → one atomic write: posting Ledger Entry + status auto_posted
             Needs Review → status needs_review, Review Queue
Reviewer     confirms (→ posted) or rejects (→ rejected); later changes are Corrections
```

Receipt Status lifecycle: `received` → `auto_posted` | `needs_review` → `posted` | `rejected`. A Receipt is `auto_posted` or `posted` if and only if it has exactly one active posting, and both are written in one database transaction (INV-9). The full pipeline and its alternatives are in [design.md](openspec/changes/receiptlens-core-flow/design.md). The entities and invariants are in [docs/domain-model.md](docs/domain-model.md).

## 3. Where AI is and is not used

| Step | AI? | Why |
| --- | --- | --- |
| Extraction (Fields from the image) | **Yes** (VLM) | Receipt layouts vary too much for fixed rules |
| Expense Category | **Yes** (LLM), with deterministic validation and fallback | Needs world knowledge of what a Merchant sells |
| Repair Loop | **Only the model calls.** Triggers, limits and outcome are deterministic | |
| Arithmetic Validation | **No** | LLMs are unreliable at arithmetic, and the model must not validate its own output |
| Currency normalisation (`"45,500"` → `45500`) | **No** | A deterministic function that can be fully tested |
| Duplicate detection | **No** | SHA-256 of the image bytes is exact and free |
| Posting Policy | **No** | A rule over measurable conditions, so it can be audited |
| Ledger postings and Corrections | **No** | The Ledger must be reproducible |

There are two bounded contexts. **Extraction** produces untrusted proposals. **Ledger** is deterministic. Between them sits an anti-corruption layer: schema validation, then Arithmetic Validation. The domain core imports no LLM SDK. Instructions printed on a receipt are treated as data, never as commands.

## 4. Summary of our decisions

The full records are in [docs/adr/](docs/adr/README.md), one file per ADR. The shared context of the M1 decision register is kept in [m1-shared-context.md](docs/adr/m1-shared-context.md).

### Decided

| ADR | Decision | Why |
| --- | --- | --- |
| **ADR 2**: Arithmetic rules and posting outcomes (accepted 2026-12-26, rules decided 2026-12-05) | **Group decisions:** three rules (Line, Subtotal, Total), four **Tax Treatments**, four **Rule Results**, exact comparison (**Tolerance** = 0). Only two outcomes, Auto-posted and Needs Review, with no "provisionally posted" third outcome. **Added by Shay on 2026-12-25 and approved by the group on 2026-12-26:** a calculated line amount is rounded half up before the exact comparison. A receipt that prints no Line Items Needs Review, with or without a printed subtotal. An Unreadable or Not Extracted line amount on a **Voided Line Item** does not block Auto-posting. | The brief's original rules pass only 53 of 100 correctly labelled CORD receipts, and the adopted rules pass 90. A tolerance of 1 would pass only 2 more but would also let more wrong Extractions through. Two outcomes keep Auto-post Precision a measure of Receipts no human looked at. |
| **ADR 3**: Repairing a failed Receipt (accepted 2026-12-26) | A **Repair Attempt** names the violated rule but withholds the target value. **Blind Extractions**, an additional step that can be switched off, share the same Repair Limit. Repairs are classified by their evidence, not by the step that produced them. **Approved by the whole team on 2026-12-30:** the order of the triggers, when a Repair Attempt is accepted, and the comparison of values instead of text. Four evaluation arms: repair off, Repair Attempts only, Blind Extractions only, both. | A model that is told the target number can fit its answer to the rule. Blind Extractions can share the same mistake, so agreement alone never approves a repair. |
| **ADR 4**: Missing or invalid dates (accepted 2026-12-26) | A missing date never changes the outcome. The posting is **Undated** and is listed for a Reviewer instead of falling back to the posting time. **Group decision of 2026-12-25:** the century of a two-digit year is not inferred, so the date is Unreadable. **Shay's individual settings, not group decisions:** an ambiguous date such as `03/04/2027` is read day first, and a date more than 365 days old is not valid. Tevel agreed with both on 2026-12-29. | Needs Review would fill the Review Queue, and the posting time could silently put an expense in the wrong month. |
| **ADR 5**: Who can confirm a Receipt (accepted 2026-12-26) | Each Reviewer has their own user account. Confirming, rejecting and applying a Correction are possible only in the GUI. An **Agent** can only make a Proposed Correction, and can never reverse a posting. | An Agent on the same machine could obtain a secret that is typed in the CLI. With individual accounts, the history shows which Reviewer acted. |
| **ADR 6**: Currency and amount normalisation (accepted 2026-12-25) | **Group decisions:** one currency and consistent separators per Receipt (AP-6), and a total inside the **Plausible Range** (AP-7). IDR has 0 decimal places, rounded half up. A recognised currency that we do not support Needs Review and never gets the default currency. **Shay's individual settings, approved by the group later (exact date not recorded):** the default currency for a receipt without a currency marker is IDR. An ambiguous marker such as `$`, `Dollar` or `Peso` has no configured meaning, so it is Unreadable and its Receipt Needs Review. The initial Plausible Ranges are Rp 1,000 to 5,000,000, chosen with the open labels, and ₪1 to ₪10,000, a provisional judgement without ILS data. | Only 5 of the 600 `dev` receipts have a meaningful fractional amount, and 2 decimal places improved no validation result. |
| **ADR 7**: Dataset split and thresholds ([file](docs/adr/0007-dataset-split-and-thresholds.md), accepted 2026-12-26) | A fixed CORD v2 split with sealed test sets and quality, cost and latency targets in [eval/contract.yaml](eval/contract.yaml) (see below), frozen as version 1.0.0. | The 100 official test receipts alone cannot support a strong precision claim: with 60 Auto-posted and none wrong, the lower bound is only about 95%. |
| **ADR 8**: Expense Categories (2026-12-05 / 06) | One Expense Category per Receipt from a closed list of 9: `meals`, `groceries`, `household`, `health_personal`, `office`, `electronics`, `clothing`, `transport`, `other`. A mixed Receipt gets the category with the highest sum of line amounts. | Splitting a total between categories means sharing out tax, service charge and discounts, which adds code and rounding errors. The team labels one category per Receipt. |
| **ADR 1**: Category Allocations per Line Item | **Not adopted** (2026-12-05) | Replaced by ADR 8. |
| **ADR 11**: Asynchronous receipt processing ([file](docs/adr/0011-asynchronous-receipt-processing.md), accepted 2026-12-04) | A PostgreSQL-backed `ProcessingJob` queue. Upload returns `202 Accepted` once the Receipt and its job commit together. The worker is a separate deployable unit that never writes a Receipt Status or a Ledger Entry itself. One shared Repair Limit per Receipt survives job redelivery. | Keeps model latency out of the upload request and untrusted output behind the application layer. |
| **ADR 12**: Event-sourced Ledger ([file](docs/adr/0012-event-sourced-ledger.md), accepted 2026-12-26) | Reversal plus replacement posting for a Correction that changes what a posting records, written in one transaction, with row locking so a Receipt never has two active postings. Amendment events are kept as the alternative. | A report needs only the postings that are active at a position, and the choice matches the existing invariants. |
| **ADR 13**: Re-processing when the model changes ([file](docs/adr/0013-reprocessing.md), accepted 2026-12-29) | Old Receipts are never re-processed automatically when the model or the prompt changes. Every Extraction stores its model and prompt version. A past Receipt changes only through a Correction. | Automatic re-processing costs API calls, adds many reversals to the Ledger, and could override what a Reviewer confirmed. |
| **ADR 16**: Stack ([file](docs/adr/0016-technology-stack.md), accepted 2026-12-26, extended 2026-12-29) | One uv workspace for the Python code: `services/core/` (deterministic, no LLM library) and `services/ai/` (DSPy). The CLI will be in Python in `services/cli/`, and the web front end in Next.js in `apps/web/`. The event store and the object store are still open. | It separates the AI part from the deterministic part. |
| **ADR 17**: Shared Extractor interface ([file](docs/adr/0017-shared-extractor-interface.md), accepted 2026-12-26) | One `Extractor` protocol for the VLM and the Baseline. Each declares the Fields it extracts, and every other Field is **Not Extracted**. Repair Attempts are an optional `RepairCapableExtractor` operation. | The Baseline must not look like a VLM that found nothing, and a Field that was never inspected must never count as 0. |
| **ADR 14**: Image retention and third-party API privacy ([file](docs/adr/0014-image-retention-and-privacy.md), accepted 2026-12-26) | A model request carries only the image without its metadata, the versioned prompt, and the rule and Field names or the categorizer input. Printed content is not redacted. Only a provider whose recorded terms exclude training on inputs may be used. The image is deleted 90 days after the Receipt is decided; a Receipt in the Review Queue keeps it. | A receipt photo can show personal data, and the Ledger does not need the photo once the Receipt is decided. Redaction could hide a Field and is hard to verify. |
| **ADR 15**: Same receipt photographed twice ([file](docs/adr/0015-duplicate-receipts.md), accepted 2026-12-26) | Duplicate detection uses the SHA-256 of the image bytes only. A Duplicate goes straight to `needs_review` and is never processed. Two photos of one paper receipt are two Receipts; a Reviewer rejects one. | Exact and free. A similar-image or same-Fields match would hide real repeated purchases. |
| **Amounts** | Integers in the smallest currency unit. Currencies are never converted. | Exact comparison needs no floating-point rounding. |
| **Repair posting rule** (AP-8, part of ADR 3) | Only a repair classified `non_posted_field` or `two_rules` can be Auto-posted. | A repaired value is trusted only if independent evidence confirms it. |

### Proposed (awaiting a team decision)

| ADR | Proposal |
| --- | --- |
| **ADRs 9, 10** | Pending: provider and model, and the Repair Limit value (proposed default 4). |

### Evaluation targets (frozen, contract version 1.0.0)

| Metric | Must | Plan |
| --- | --- | --- |
| Auto-post Precision (sealed test) | one-sided Wilson 95% lower bound ≥ 0.95 | 0.98 |
| Auto-post Coverage | 0.52 | 0.60 |
| Total exact match | 0.90, and beats the Baseline | 0.93 |
| Field-level F1 | bootstrap 95% lower bound ≥ 0.80 | 0.85 |
| Mean cost per Receipt / p95 latency | ≤ $0.02 / ≤ 30 s | |
| Red-team Ledger violations | 0 | |

With perfect Extraction, the upper bound on Auto-post Coverage is 90% on the 100 `dev_validation` receipts and 83% on all 600 open CORD receipts ([domain-model.md §10](docs/domain-model.md#10-evidence-from-cord-v2-dev-labels)). The contract is frozen at version `1.0.0` before the sealed test sets are opened in Milestone 2.

## 5. Repository layout

| Path | Contents |
| --- | --- |
| [AGENTS.md](AGENTS.md) / [CLAUDE.md](CLAUDE.md) | Rules for coding agents (and for humans) |
| [docs/glossary.md](docs/glossary.md) | The ubiquitous language: one preferred term per concept, plus words to avoid |
| [docs/domain-model.md](docs/domain-model.md) | Entities, lifecycle, invariants INV-1 to INV-9, bounded contexts, CORD evidence |
| [docs/adr/](docs/adr/README.md) | Architecture Decision Records, one file per ADR, and the shared context of the M1 decision register |
| [docs/verifiability.md](docs/verifiability.md) | Verification plan: every requirement ID mapped to a claim and how it will be tested |
| [docs/journal.md](docs/journal.md) | Team activity journal, newest entry on top |
| [docs/improvement-log.md](docs/improvement-log.md) | Every AI-agent failure during the project, classified |
| [docs/m2-index.md](docs/m2-index.md) | Entry point of the M2 submission: every deliverable, its status and what is missing |
| [docs/m2-eval-report.md](docs/m2-eval-report.md) | M2 evaluation report. Only the Baseline is measured |
| [docs/m2-first-versions.md](docs/m2-first-versions.md) | How the first version of each M2 part was written, and by whom |
| [docs/analysis/](docs/analysis/) | Scripts behind the evidence in the docs |
| [openspec/changes/receiptlens-core-flow/](openspec/changes/receiptlens-core-flow/proposal.md) | The requirements: proposal, design, 8 capability specs (ING, EXT, VAL, REP, CAT, POL, REV, LED), tasks |
| [services/core/](services/core/) | The deterministic core. It may not import an LLM library |
| [services/ai/](services/ai/) | The AI component (DSPy). It depends on `core` |
| [data/](data/README.md) | Dataset datasheet, split manifest and the checksummed fetch script |
| [eval/contract.yaml](eval/contract.yaml) | Frozen evaluation contract (metrics, thresholds, budgets) |
| [eval/datasheet.md](eval/datasheet.md) | Datasheet of the evaluation data: sources, splits, known leakage and the reported slices |
| [eval/baseline/](eval/baseline/README.md) | The Tesseract + regex Baseline: settings, rules and known limits |
| [eval/harness.py](eval/harness.py) | Runs an extractor on an open split and calculates Total Exact Match. The [guide](eval/README.md) explains how to add an extractor |
| [eval/metrics.py](eval/metrics.py) | Runs the harness, then calculates overall coverage, field-level F1 and the Auto-post figures |
| [eval/field_f1.py](eval/field_f1.py) | Calculates field-level F1 |
| [eval/compare.py](eval/compare.py) | Compares two saved runs receipt by receipt |
| [eval/runs/](eval/runs/) | The saved evaluation runs |
| [build/](build/) | `compose.yaml` and `justfile`, without services so far |
| [history/](history/) | Exported agent session transcripts |

## 6. Instructions

### Prerequisites

- **[uv](https://docs.astral.sh/uv/) and Python 3.13** for `services/`. `data/fetch_cord.py` and `docs/analysis/cord_contract_check.py` use only the standard library. The other two scripts in `docs/analysis/` import the core package, so run them with `uv run`.
- **Tesseract 5** with the `eng` and `ind` language data, for the Baseline. `tesseract --list-langs` must list both.
  - Windows (used for our setup, version 5.4.0.20240606): run `winget install --id UB-Mannheim.TesseractOCR -e --version 5.4.0.20240606 --interactive`, tick Indonesian under "Additional language data (download)", then add the install folder to `PATH`. The installer does not do that itself.
  - Debian or Ubuntu: `sudo apt install tesseract-ocr tesseract-ocr-ind`. macOS: `brew install tesseract tesseract-lang`. These two were not tested as part of this setup.
- **Node.js** and the [OpenSpec](https://github.com/Fission-AI/OpenSpec) CLI (`npm install -g @fission-ai/openspec`) for working on requirements.
- Internet access to `datasets-server.huggingface.co` for fetching dataset rows.

### Set up and check the code

```bash
uv sync          # install the workspace
uv run pytest    # tests, including the check that core imports no LLM library
uv run pyright   # strict type checking
```

### Verify and fetch the dataset

Raw data is downloaded to `data/raw/` (gitignored) and is never committed. The splits and the sealing rules are in [data/README.md](data/README.md), and the full datasheet is [eval/datasheet.md](eval/datasheet.md).

```bash
# Check the manifest offline: schema, counts, disjoint splits, sealing, splits_sha256
python data/fetch_cord.py --verify-manifest

# Print the manifest's SHA-256 (pinned in eval/contract.yaml)
python data/fetch_cord.py --print-manifest-sha256

# Fetch the open splits into data/raw/cord-v2/
python data/fetch_cord.py --split dev --record-checksums       # 600 receipts
python data/fetch_cord.py --split ci_slice --record-checksums  # 30 receipts
```

**Sealed splits.** `test_official` and `test_extended` are refused with exit code 2. `test_extended` stays sealed in Milestone 2 ([ADR 7](docs/adr/0007-dataset-split-and-thresholds.md)). Unseal `test_official` only once, after `eval/contract.yaml` is frozen:

```bash
python data/fetch_cord.py --split test_official --i-confirm-unseal-test-for-m2
```

### Run an extractor on an open split

The harness runs one extractor and saves every output, the settings and the metrics in a new run folder. It refuses a sealed split and a folder that already exists. Fetch the images first, and write a prediction in the [journal](docs/journal.md) before each run.

```bash
uv run python eval/metrics.py --split dev_validation --extractor baseline.extractor --out eval/runs/<name>
```

For an extractor that reads Line Items, the Auto-post figures need the repair and the Expense Category of every Receipt. Both are read from the audit file of the run ([guide](eval/README.md#run-it)). Without them, the command does not report these figures.

The Baseline is the only extractor so far. Its results are already in [eval/runs/](eval/runs/), and the [Baseline README](eval/baseline/README.md) explains them.

### Reproduce the Arithmetic Contract evidence

This downloads the 100 CORD v2 validation labels (text only) into `.cache/cord-dev/` and prints pass, fail and not-checkable counts for each version of the rules:

```bash
python docs/analysis/cord_contract_check.py
```

The expected result for the adopted ADR 2 rules with exact comparison is 90 pass, 8 fail and 2 not checkable.

### Validate the requirements

```bash
openspec validate receiptlens-core-flow --strict
```

A behaviour change starts as an OpenSpec change proposal. Implementation comes after the proposal.

### Run the system

Not available yet. Implementation follows [tasks.md](openspec/changes/receiptlens-core-flow/tasks.md): the API, worker, PostgreSQL and object store will be added to `build/compose.yaml` and started with `docker compose up`.

### Contributing

1. Read [docs/glossary.md](docs/glossary.md), [docs/domain-model.md](docs/domain-model.md) and the OpenSpec change before you write a spec, ADR, code or test. Use the preferred term for every concept. If a concept is missing, propose a glossary entry in the same PR.
2. Use one branch per GitHub issue. Never commit to `main` directly. Never commit secrets (`.env`, API keys).
3. Respect the hard rules in [AGENTS.md](AGENTS.md): no LLM or VLM calls in arithmetic, normalisation, Duplicate detection or posting; model output reaches the Ledger only after schema validation and Arithmetic Validation; the Ledger is append-only.
4. Open a pull request. [CODEOWNERS](.github/CODEOWNERS) assigns the reviewer for each area.
5. At the end of every work session, add an entry to [docs/journal.md](docs/journal.md) (newest on top) and save the agent session export into `history/`. Record agent mistakes in [docs/improvement-log.md](docs/improvement-log.md).

## 7. Team

| Member | Area in M1 | Area in M2 |
| --- | --- | --- |
| Roni Ostrovsky | OpenSpec requirements and scope ([#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)) | OpenSpec change, glossary and judge ([#20](https://github.com/tevel-schlez/ReceiptLens/issues/20)) |
| Tevel Schlezinger | Architecture Decision Records ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)) | AI extraction component and the open ADRs ([#18](https://github.com/tevel-schlez/ReceiptLens/issues/18)) |
| Shay Hahiashvili | Domain model and glossary ([#3](https://github.com/tevel-schlez/ReceiptLens/issues/3)) | Deterministic core, Baseline and evaluation harness ([#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)) |
| Aviel Pertsovsky | Verifiability, dataset split and evaluation contract ([#4](https://github.com/tevel-schlez/ReceiptLens/issues/4)) | Evaluation contract, evaluation runs and report ([#19](https://github.com/tevel-schlez/ReceiptLens/issues/19)) |
