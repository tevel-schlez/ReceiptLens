# Proposal

## Why

ReceiptLens must turn receipt photos into an auditable Ledger in which every posted number either satisfies the receipt's own arithmetic or was confirmed by a human. M1 needs this stated as testable requirements, including a measurable definition of Auto-posted, before implementation starts. The project brief is the [P1 ReceiptLens topic](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) in the course repository.

**Status: preliminary.** The requirements follow the ADRs in the [ADR index](../../../docs/adr/README.md). The group decided on 2026-12-05: ADR 2 is decided (two posting outcomes, exact comparison), ADR 1 is not adopted, and ADR 8 gives each Receipt one Expense Category from a closed list. ADR 6 was accepted on 2026-12-25, and ADR 3, ADR 4, ADR 5, ADR 12 and the four additions to ADR 2 on 2026-12-26. ADR 14 and ADR 15 were accepted by the group on 2026-12-26 and recorded on 2026-12-28.

## What Changes

- Add the core flow from receipt upload to a posted, reviewable Ledger.
- Define the arithmetic rules, their four Rule Results, and how Amounts are normalised (ADR 2, decided).
- Define two posting outcomes: Auto-posted and Needs Review, with one review reason for each failed Auto-posted condition (ADR 2, decided).
- Define the brief's bounded Repair Loop, a Repair Attempt that names the violated rule, with Blind Extractions as an additional step that is measured separately.
- Classify every repair by its evidence, not by the step that produced it, so repaired Receipts can be Auto-posted and the hook can be measured.
- Define one Expense Category per Receipt from a closed list (ADR 8, decided).
- Define who can confirm a Receipt and how posted Receipts are changed.
- Write every Receipt Status change and its Ledger Entry in one atomic write (INV-9).

Numeric targets for quality, cost and latency are kept out of the behavioral specs and defined as draft contracts in [ADR 7](../../../docs/adr/0007-dataset-split-and-thresholds.md) and [eval/contract.yaml](../../../eval/contract.yaml).

## Capabilities

### New Capabilities

- `receipt-ingestion` (ING): upload, image storage, receipt status and Duplicate detection
- `receipt-extraction` (EXT): reading Fields from an image into typed, untrusted output
- `receipt-validation` (VAL): amount, currency and date normalisation, and Arithmetic Validation
- `extraction-repair` (REP): bounded repair of a Receipt that does not pass Arithmetic Validation
- `expense-categorization` (CAT): one Expense Category per Receipt from a closed list
- `posting-policy` (POL): deciding the posting outcome, its review reasons, and how it is measured
- `human-review` (REV): the Review Queue, Corrections, confirmation and rejection
- `expense-ledger` (LED): postings, history, queries and exports

### Modified Capabilities

None. No specs exist yet.

### Requirement IDs and types

Every requirement has a stable ID in its header, such as `VAL-02`, made of the capability prefix above and a number. IDs are not reused. `docs/verifiability.md` (#4) maps claims to these IDs.

Every requirement also has a type:

| Type | Meaning | Example |
| --- | --- | --- |
| functional | What the system does | VAL-02 Amount normalisation |
| quality attribute | How well it does it, with the attribute named | LED-15 Safe CSV export (security) |
| constraint | A rule imposed from outside, by the course brief or AGENTS.md | VAL-01 Deterministic validation |

### Decisions still open

Requirements marked **Open decision** may change. They follow individual decisions that the group has not confirmed, or an open question of an accepted ADR. ADR 2 (conflicts 1, 4 and 5), ADR 1 (conflict 3, not adopted) and ADR 8 were decided by the group on 2026-12-05, so the requirements that follow them carry no marker. The same holds for ADR 3, ADR 4, ADR 5, ADR 12 and the four additions to ADR 2, approved on 2026-12-26. ADR 6 was accepted on 2026-12-25, but the VAL-03, POL-05 and REV-02 points below are not confirmed by the group.

**Pending Roni Ostrovsky's review:** the changes of 2026-12-25 for [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17) to VAL-03, VAL-06, VAL-12, POL-03, POL-04, POL-05, POL-07, REV-02, REV-07, [design.md](design.md) and this file, and the status changes of 2026-12-26 for the accepted ADRs.

| Decision | Requirements |
| --- | --- |
| Unreadable and Not Extracted currency markers (ADR 6, Shay's decision of 2026-12-25, not confirmed by the group) | VAL-03 |
| The user is told that the printed currency is not supported (ADR 6, Shay's decision of 2026-12-25, not confirmed by the group) | POL-05, REV-02 |
| Review reasons for Line Items that are Unreadable or Not Extracted as a whole, after a failed Extraction and after an unsuccessful repair (Shay's decisions of 2026-12-25, not confirmed by the group) | POL-04, POL-07 |
| `post_to_ledger` only reports the outcome and never posts ([ADR 12](../../../docs/adr/0012-event-sourced-ledger.md#open-questions), question 9: Roni's opinion of 2026-12-29, not a team decision; to be approved or declined in the review of PR #23) | LED-02 |
| Outcome of a failed repair call, the order of violated rules, no earlier values in a Repair Attempt, and no Blind Extraction with the Baseline ([Shared Extractor Interface ADR](../../../docs/adr/0017-shared-extractor-interface.md), questions 2, 4 and 5, and in question 3 only the order of the rules: Tevel's positions of 2026-12-28, approved by Shay and Tevel on 2026-12-29 in the review of PR #23, and by Roni on 2026-12-30; open until Aviel approves them too) | REP-03, REP-06, REP-12, and EXT-04 where it refers to REP-12 |
| Early end of the first Extraction, and its last actual failure as the review reason ([Retry and Fallback Policy](../../../docs/retry-fallback-policy.md), proposed by Tevel, pending team approval. Roni's opinion of 2026-12-29, not a team decision: keep EXT-04 as written, so the Receipt Needs Review and does not stay `received`. Roni's intention is that the Repair Loop also stops early, after an error that permits no Retry (REP-13); to be discussed in the review of PR #23) | EXT-04, REP-13 |
| Repair trigger cases that the order of 2026-12-28 does not cover: when a repair counts as accepted, repeated failures of the same trigger, the priority among Unreadable Fields and violated rules, and no valid trigger ([Shared Extractor Interface ADR](../../../docs/adr/0017-shared-extractor-interface.md), open question 3) | REP-06 |

The glossary and domain model were aligned with the 2026-12-05 decisions in [PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8), merged through [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9) (task 1.3).

### AI boundary and scope

| Capability | AI? | Out of scope |
| --- | --- | --- |
| `receipt-ingestion` | No | Email or bank import, PDF, several receipts in one photo, matching two photos of one receipt, upload idempotency keys |
| `receipt-extraction` | **Yes** (VLM) | Inferring missing values, fine-tuning, handwriting, matching Merchants (see below) |
| `receipt-validation` | No | Currency conversion, tax-law checks, fraud detection, currencies with three decimal places |
| `extraction-repair` | **Only** the model calls; triggers, limits, choice of change and outcome are deterministic | Applying a calculated value, unbounded attempts, sources outside the image |
| `expense-categorization` | **Yes** (LLM); validation and fallback are deterministic | User-made categories, learning per user, any effect on Amounts |
| `posting-policy` | No | LLM judge or model confidence in the decision |
| `human-review` | No | Multi-step approval, assignment, AI-suggested Corrections, bulk confirm |
| `expense-ledger` | No | Double-entry accounting, reimbursement, tax filing, accounting-tool sync, several ledgers, expenses grouped by Merchant (see below) |

**Merchant matching and grouping are out of scope** (Shay, 2026-12-25, not confirmed by the group). The Merchant name stays a Field that is extracted (EXT-01) and can appear in the CSV export (LED-15). It can still help to choose the Expense Category (CAT-03). The system does not decide whether two names are the same Merchant, stores no Merchant ID, and reports no expenses per Merchant. Reasons: it is not one of our requirements, Merchants are not evaluated or handled as a separate concept, and CORD v2 has no Merchant labels, so matching could not be measured on it.

### Left for later changes

`model-gateway`, `application-api`, `agent-tools` and `extraction-evaluation`. The CLI and the GUI have their own changes, [cli](../cli/proposal.md) and [web-gui](../web-gui/proposal.md) (M1 feedback F3).

## User stories

Stories say who needs a behaviour and why; the requirements say what the system does. Each acceptance criterion cites the requirement that states it, so the scenarios in the specs stay the only place where behaviour is defined. A story's priority is the highest priority (MoSCoW) among the requirements its criteria cite. Story IDs, like requirement IDs, are never reused: `US-R` for the Reviewer, `US-A` for the Agent and `US-M` for misuse cases.

The Agent stories and US-M1 depend on [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) (accepted 2026-12-26), which decides how an Agent is told apart from a Reviewer, as REV-07 and REV-09 do.

### Reviewer

#### US-R1 Work the Review Queue (Must)

As a Reviewer, I want to see every Receipt that Needs Review, oldest first, with all its review reasons, so that the Receipts that waited longest are handled first and I know why each one needs me.

- The queue lists every Receipt that Needs Review, oldest first (REV-01).
- Each Receipt shows all its review reasons (REV-01, POL-07).
- A Receipt queued for another reason also shows `missing_date`, so that I can add the date (POL-07).
- A Receipt leaves the queue when I confirm or reject it (REV-01).

#### US-R2 Check a Receipt against its evidence (Must)

As a Reviewer, I want to see a Receipt's image next to its Fields, Rule Results and repair changes, so that I can decide on it without another tool.

- I see the image, Fields, Rule Results, review reasons, repair changes with their repair source, and Proposed Corrections (REV-02).
- For a repaired value, I see the first extracted value, the repaired value, and whether it came from a Blind Extraction or a Repair Attempt (REV-02).
- I can find the Extraction behind any Field, with its extractor, model and prompt version (EXT-07).
- I can see each Auto-posted condition and its result for the decision (POL-08).
- After the image retention period, I see that the image was deleted and when, and the Fields are still shown (REV-02, ING-10).

#### US-R3 Correct a Field and see the new Rule Results (Must)

As a Reviewer, I want to correct a misread value and see the arithmetic again at once, so that I know whether my Correction makes the Receipt consistent.

- Each change is stored as a Correction with the Field, old value, new value, me, the time and an optional reason (REV-03).
- Undoing a Correction stores a new Correction, and the first one remains (REV-03).
- After a Correction, normalisation and Arithmetic Validation run again, with no model call and no repair (REV-04).
- A Correction that makes every rule pass does not post the Receipt; it still waits for my decision (REV-04).

#### US-R4 Confirm or reject a Receipt (Must)

As a Reviewer, I want to confirm or reject a Receipt that Needs Review, so that the Ledger holds only totals that the arithmetic or a person stands behind.

- Confirming posts the Receipt with me recorded, sets `posted` in the same atomic write, and removes it from the queue (REV-05, LED-03).
- A Receipt without a total or an Expense Category cannot be confirmed (REV-05, LED-07).
- Confirming a Receipt whose rules still fail stores the failed rules with the confirmation (REV-05).
- Rejecting needs a Rejection Reason, sets `rejected`, appends no Ledger Entry, and removes the Receipt from the queue (REV-06).
- I confirm one Receipt at a time (REV-08).
- A confirmation or rejection that is sent twice is applied once (LED-16).

#### US-R5 Correct a posted Receipt without losing its history (Must)

As a Reviewer, I want to correct a Receipt after it was posted, so that a mistake found later is fixed while the Ledger still shows what was posted before.

- A Correction to the total, currency, receipt date or Expense Category appends a reversal and a new posting, written together with the Correction (LED-09).
- A Correction that changes none of these appends no Ledger Entry (LED-09).
- No Ledger Entry is ever updated or deleted, and every change can be undone (LED-08).
- The reversal cancels exactly one posting, with the same total, currency and Expense Category (LED-10).
- An action made from an outdated view of the Receipt is refused and writes nothing, and the Receipt never has two active postings (LED-16).

#### US-R6 Report a month and export it (Must, from LED-15)

As a Reviewer, I want monthly totals and an export I can reproduce, so that the Ledger can be checked and shared.

- Monthly totals include active postings by receipt date, leave out Undated postings, and state their number and total (LED-11).
- I get a list of Undated postings so that I can add their dates (LED-11).
- Totals are shown separately for each currency (LED-12).
- Each export records the Ledger position it was made from and can be made again from it (LED-14).
- A CSV export never contains receipt text that a spreadsheet program would run as a formula (LED-15).

#### US-R7 Apply an Agent's Proposed Correction (Should)

As a Reviewer, I want to apply a Proposed Correction that an Agent made, so that I can accept its work without typing the values again.

- A Proposed Correction changes nothing on the Receipt until I apply it (REV-09).
- Applying it stores a Correction that names me and the proposal it came from (REV-09).

#### US-R8 Find repeated extraction errors (Should)

As a Reviewer, I want my Corrections, confirmations and rejections kept with what caused them, so that the team can find repeated extraction errors and fix the prompt or the extractor.

- Each Correction, confirmation and rejection is available with its Extraction, review reasons, repair classification and repair source (REV-10).
- Each exported Correction links to the model, prompt version and review reasons of its Receipt (REV-10).

### Agent

#### US-A1 Read the Review Queue and a Receipt (priority set by `agent-tools`)

As an Agent, I want to read the Review Queue and the review information of a Receipt, so that I can find values worth a Proposed Correction.

- I can list the Review Queue with each Receipt's review reasons (CLI-10 in the [cli](../cli/proposal.md) change; the MCP tool in `agent-tools`).
- I can read a Receipt's image, Fields, Rule Results, review reasons, repair changes and Proposed Corrections (requirement in `agent-tools`).
- I never receive the identity of a Reviewer, including the Reviewer of a Correction (requirement in `agent-tools`).

**Gap:** no requirement in this change gives an Agent read access, because REV-01 and REV-02 name only a Reviewer. The requirement belongs to the `agent-tools` change (Tevel, not yet written), which defines the Agent's MCP tools and its Agent commands in the CLI. The shared CLI shell and `receipts review list` are in the [cli](../cli/proposal.md) change, so CLI-10 covers the CLI half of the first criterion. The agreed scope for it is everything a Reviewer sees except people. What an Agent reads goes to the Agent's own model provider, which EXT-08 and EXT-09 do not cover; [ADR 14](../../../docs/adr/0014-image-retention-and-privacy.md#open-points) records this as a risk.

#### US-A2 Propose a Correction and preview it (Should)

As an Agent, I want to propose a Correction and preview its Rule Results, so that a Reviewer gets a checked suggestion and nothing changes until a person accepts it.

- I can make a Proposed Correction for a Receipt (REV-09).
- A preview returns the resulting Rule Results and stores nothing (REV-09).
- My proposal does not change the Receipt or its outcome: even a proposal that makes every rule pass leaves the Receipt in the Review Queue, not posted (REV-09).

### Misuse cases

#### US-M1 An Agent tries to decide a Receipt (Must)

An Agent, or a request that only claims to come from a person, tries to confirm, reject, correct or reverse. It may do so by mistake, or because text printed on a receipt told the Agent to.

- An Agent's confirmation, rejection or Correction is refused with a permission error, and the Receipt is unchanged (REV-07).
- A request that states it comes from a person but has no Reviewer authentication is refused (REV-07).
- An Agent cannot reverse a posting (LED-10).
- A request to confirm several Receipts at once is refused, and none of them changes (REV-08).

### Traceability

| Story | Priority | Requirements |
| --- | --- | --- |
| US-R1 | Must | REV-01, POL-07 |
| US-R2 | Must | REV-02, EXT-07, POL-08, ING-10 |
| US-R3 | Must | REV-03, REV-04 |
| US-R4 | Must | REV-05, REV-06, REV-08, LED-03, LED-07, LED-16 |
| US-R5 | Must | LED-08, LED-09, LED-10, LED-16 |
| US-R6 | Must (from LED-15) | LED-11, LED-12, LED-14, LED-15 |
| US-R7 | Should | REV-09 |
| US-R8 | Should | REV-10 |
| US-A1 | Set by `agent-tools` | CLI-10 (`cli` change); the rest is a gap, see US-A1 |
| US-A2 | Should | REV-09 |
| US-M1 | Must | REV-07, REV-08, LED-10 |

**Not covered by any story:** every `human-review` requirement is covered. In `expense-ledger`, LED-01, LED-02, LED-04, LED-05 and LED-06 have no Reviewer or Agent acting: they constrain automatic posting and are checked through their claims in `docs/verifiability.md`. The other capabilities (ING, EXT, VAL, REP, CAT, POL) run without a person or Agent acting, apart from the requirements cited above.

## Notes for verification (#4)

- **Dates do not affect the outcome.** CORD v2 has no date labels, so the Extraction of dates cannot be scored on it. A missing date therefore does not change the posting decision (POL-03): the posting is Undated and is listed for a Reviewer (LED-11). Auto-post Coverage and Auto-post Precision do not depend on dates and are computed with the production configuration (POL-09). Date accuracy needs another dataset, such as SROIE, or stays unmeasured.
- **Four evaluation arms for repair** (REP-02, REP-10): repair off, Repair Attempts only (the brief's Repair Loop), Blind Extractions only, and both. All four use one shared Repair Limit per Receipt, so their token cost is bounded the same way. Auto-post Precision is reported per repair source and per repair classification.
- **The Baseline** marks every Field it does not extract as Not Extracted (EXT-03). Field-level F1 counts a Not Extracted Field as a miss.
- **Pass rate of the ADR 2 rules.** On the labels of the 100 CORD v2 dev receipts, 90 pass exactly, 8 fail and 2 have no total; a tolerance of 1 would pass 92 (`domain-model.md` §10, task 1.1). 90% is therefore the upper bound on Auto-post Coverage with perfect Extraction.

## Impact

- **Team documents:** these requirements conflict with parts of `docs/glossary.md` and `docs/domain-model.md`. The conflicts and the position used here are listed in [m1-shared-context.md](../../../docs/adr/m1-shared-context.md#conflicts-with-the-team-documents). Conflicts 1 (outcomes), 3 (categories), 4 (rules) and 5 (tolerance) were decided by the group on 2026-12-05, and the glossary and domain model follow them.
- **Glossary:** this change first proposed 23 entries, including Not Extracted. [PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8) merged them into the glossary with a status each (Decided, Proposed or Not adopted).
- **Code:** the deterministic core, the Extractor interface and the evaluation harness exist ([PR #21](https://github.com/tevel-schlez/ReceiptLens/pull/21)). Still to write: application layer, extraction worker, object store, queue and Ledger persistence.
- **External:** a VLM and an LLM provider, not chosen yet (ADR 9).
- **Dataset split & draft thresholds (ADR 7):** delivered in [docs/adr/0007-dataset-split-and-thresholds.md](../../../docs/adr/0007-dataset-split-and-thresholds.md), [data/manifests/cord_v2_splits.json](../../../data/manifests/cord_v2_splits.json), [data/fetch_cord.py](../../../data/fetch_cord.py), and [eval/contract.yaml](../../../eval/contract.yaml).
