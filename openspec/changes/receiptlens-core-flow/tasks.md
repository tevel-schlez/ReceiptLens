# Tasks

Draft. Groups 2 and later depend on the team decisions in group 1. Requirement IDs refer to the specs of this change.

## 1. Team decisions

- [x] 1.1 Extend `docs/analysis/cord_contract_check.py` with the Line Rule, Subtotal Rule, Total Rule and Tax Treatments of ADR 2; verify it reports pass, fail and uncheckable counts for the CORD validation labels with zero tolerance and with a tolerance of 1, and record them in `domain-model.md` §10 before task 1.2 (done: §10, 90 of 100 pass exactly and 92 with a tolerance of 1)
- [ ] 1.2 Decide ADRs 3-6 and 12, conflicts 2 and 6-8, and the decimal places for IDR (ADR 2, ADR 1 and ADR 8, with conflicts 1, 3, 4 and 5, were decided on 2026-12-05); verify each ADR in `docs/adr/` is `Accepted` or `Rejected` with a date
- [x] 1.3 In the follow-up PR on the glossary and domain model, align with the decisions: the Receipt Status, Needs Review and Review Queue entries, the lifecycle in §3, INV-9, the class diagram, and the proposed entries; verify no entry is still marked as conflicting (done: [PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8), merged through [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9))
- [ ] 1.4 Update these specs to match the decisions and remove the resolved **Open decision** lines; verify `openspec validate receiptlens-core-flow --strict` passes
- [ ] 1.5 Ask course staff the questions listed in `docs/adr/m1-shared-context.md`; verify each answer is recorded there
- [ ] 1.6 Decide the stack and storage (ADRs 11 and 16); verify both are recorded as `Accepted`
- [ ] 1.7 Move each decided ADR from `m1-decisions.md` into Tevel's ADR files for #2 (ownership agreed 2026-12-04); verify every link to an ADR in the specs, glossary and journal still resolves

## 2. Rules and normalisation

- [ ] 2.1 Set up the backend package and test runner; verify an empty test run passes and the domain core imports no LLM SDK
- [ ] 2.2 Implement Field states, including Not Extracted, and Amount, currency and date normalisation; verify tests cover every scenario in VAL-02 to VAL-06
- [ ] 2.3 Implement the three arithmetic rules, Rule Results and Tax Treatment; verify tests cover every scenario in VAL-07 to VAL-13
- [ ] 2.4 Implement the Plausible Range and separator reasons; verify a Receipt scaled by 1,000 reports `total_out_of_range`
- [ ] 2.5 Add each requirement as a claim in `docs/verifiability.md` under its ID (all 82 claims mapped in PR #11); verify every claim links to an executable test in M2

## 3. Posting Policy

- [ ] 3.1 Implement the Posting Policy and decision record; verify tests cover every row of the ADR 2 table and every scenario in `posting-policy`, including a Receipt without a date that is eligible for Auto-posted
- [ ] 3.2 Compute Auto-post Precision and Auto-post Coverage; verify with a fixed example of 100 labelled Receipts that gives 95% and 60%

## 4. Ledger

- [ ] 4.1 Implement the append-only Ledger with postings and reversals; verify tests show entries cannot be updated or deleted and at most one posting is active
- [ ] 4.2 Write the Receipt Status and the posting in one atomic write; verify a forced write failure leaves the Receipt `received` with no Ledger Entry, that posting runs again without a second active posting, and that failures on every Delivery Attempt end in `needs_review` with `processing_failed` and the error recorded (LED-03, LED-04, ING-06)
- [ ] 4.4 Apply Corrections to posted Receipts; verify changed posted values append a reversal and posting, other changes append none, a forced write failure stores neither the Correction nor any Ledger Entry, a repeated or outdated Reviewer action writes nothing new, concurrent writers never leave two active postings, and an Agent cannot reverse a posting (LED-09, LED-10, LED-16)
- [ ] 4.5 Implement monthly queries, the Undated list and CSV export; verify Undated, per-currency, reproducible-export (including a receipt date corrected after the export) and formula scenarios

## 5. Ingestion

- [ ] 5.1 Implement upload, image storage and receipt status; verify valid, invalid-format and too-large scenarios
- [ ] 5.2 Implement Duplicate detection; verify a Duplicate is created `needs_review` with `duplicate`, refers to the original, has no ProcessingJob and no Extraction, and that two simultaneous identical uploads give exactly one original (ING-05)
- [ ] 5.3 Implement the PostgreSQL-backed ProcessingJob queue and the upload hand-off per the async ADR; verify `202 Accepted` only after the Receipt and its ProcessingJob commit together, a failed database transaction leaves neither, a stale worker's result is discarded, and a job delivered twice gives at most one active posting (ING-03, ING-04, ING-06)
- [ ] 5.4 Add the object store, queue, worker and persistence to `build/compose.yaml`; verify `docker compose up` starts all services

## 6. Extraction and categorization

- [ ] 6.1 Implement the Extractor interface and schema validation with a fake extractor; verify invalid-output and unavailable scenarios
- [ ] 6.2 Implement the Baseline with its declared Fields; verify it runs on a CORD `dev` image through the same interface and every other Field is Not Extracted
- [ ] 6.3 Implement the VLM extractor with stored provenance; verify switching extractors needs only configuration
- [ ] 6.4 Implement the categorizer, its validation and fallback, and the mixed-Receipt rule; verify every scenario in `expense-categorization`
- [ ] 6.5 Add images with printed instructions and smudged subtotals to the tests; verify printed instructions change no outcome and record how often a smudged subtotal is read as Not Printed

## 7. Repair

- [ ] 7.1 Implement the change search, repair classification and repair source with fake Extractions; verify tests cover every row of the ADR 3 table and that the source never changes the classification
- [ ] 7.2 Implement Blind Extractions and Repair Attempts under one shared Repair Limit that is persisted per Receipt; verify tests inspect requests for leaked Rule Results, earlier values and target values, that a restarted worker never exceeds the Repair Limit, that failed repair calls count against it and leave the current result unchanged, that violated rules are named in the order of REP-06, and that no Blind Extraction is made with the Baseline (REP-02, REP-03, REP-06, REP-11, REP-12)
- [ ] 7.3 Store every attempt; verify a `dev` run reports total exact match, Auto-post Precision, Auto-post Coverage, tokens and cost for four arms: repair off, Repair Attempts only, Blind Extractions only, and both, with precision broken down by repair source

## 8. Human review

- [ ] 8.1 Implement the Review Queue, Corrections and re-validation; verify queue order and Correction scenarios
- [ ] 8.2 Implement confirmation and rejection; verify every confirmation and rejection scenario, including that both leave the queue
- [ ] 8.3 Implement authenticated roles per ADR 5; verify an Agent cannot confirm, reject, correct or reverse through any available interface
- [ ] 8.4 Implement Proposed Corrections and dry-run; verify a proposal that passes every rule does not post the Receipt

## 9. Integration

- [ ] 9.1 Run one Receipt for each posting outcome from upload to Ledger; verify status, review reasons, Ledger Entries and history

## Workflow follow-up

- Write the remaining capabilities as separate changes: `model-gateway`, `application-api`, `agent-tools` and `extraction-evaluation`. The `cli` and `web-gui` changes are written (M1 feedback F3).
- Dataset split and draft thresholds (ADR 7) delivered for M1 in `docs/adr/0007-dataset-split-and-thresholds.md`, `data/`, and `eval/contract.yaml` (PR #13); freeze to `1.0.0` in M2 before unsealing `test`.
- Archive this change after the team accepts it and implementation is complete.
