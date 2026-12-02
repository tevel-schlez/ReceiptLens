# Tasks

Draft. Groups 2 and later depend on the team decisions in group 1.

## 1. Team decisions

- [ ] 1.1 Decide ADRs 1-6, 8 and 12, conflicts 1-9, and the smallest unit for rupiah; verify each ADR in `docs/adr/m1-decisions.md` is `Accepted` or `Rejected` with a date
- [ ] 1.2 Update `docs/glossary.md`, `docs/domain-model.md` and `AGENTS.md` to match the decisions; verify no entry is still marked as conflicting
- [ ] 1.3 Update these specs to match the decisions; verify `openspec validate receiptlens-core-flow --strict` passes
- [ ] 1.4 Ask course staff the questions listed in `m1-decisions.md`; verify each answer is recorded there
- [ ] 1.5 Decide the stack and storage (ADRs 11 and 16); verify both are recorded as `Accepted`

## 2. Rules and normalisation

- [ ] 2.1 Extend `docs/analysis/cord_contract_check.py` with the Subtotal Rule, Total Rule and Tax Treatments; verify it reports pass, fail and uncheckable counts for the CORD validation labels, and record them in `domain-model.md`
- [ ] 2.2 Set up the backend package and test runner; verify an empty test run passes and the domain core imports no LLM SDK
- [ ] 2.3 Implement Field states and Amount, currency and date normalisation; verify tests cover every normalisation scenario in `receipt-validation`
- [ ] 2.4 Implement the three arithmetic rules, Rule Results and Tax Treatment; verify tests cover every rule scenario in `receipt-validation`
- [ ] 2.5 Implement the Plausible Range and separator reasons; verify a Receipt scaled by 1,000 reports `total_out_of_range`
- [ ] 2.6 Add each rule as a claim in `docs/verifiability.md`; verify every claim links to a test

## 3. Posting Policy

- [ ] 3.1 Implement the Posting Policy and decision record; verify tests cover every row of the ADR 2 table and every scenario in `posting-policy`
- [ ] 3.2 Compute Auto-post Precision and Auto-post Coverage; verify with a fixed example of 100 labelled Receipts that gives 95% and 60%

## 4. Ledger

- [ ] 4.1 Implement the append-only Ledger with postings and reversals; verify tests show entries cannot be updated or deleted and at most one posting is active
- [ ] 4.2 Implement Category Allocations; verify tests with random line amounts always add up exactly to the total
- [ ] 4.3 Apply Corrections to posted Receipts; verify changed posted values append a reversal and posting, and other changes append none
- [ ] 4.4 Implement monthly queries and CSV export; verify Undated, provisional, per-currency, reproducible-export and formula scenarios

## 5. Ingestion

- [ ] 5.1 Implement upload, image storage and receipt status; verify valid, invalid-format and too-large scenarios
- [ ] 5.2 Implement Duplicate detection; verify both Duplicate scenarios
- [ ] 5.3 Implement the job queue; verify a job delivered twice gives at most one active posting
- [ ] 5.4 Add the object store, queue, worker and persistence to `build/compose.yaml`; verify `docker compose up` starts all services

## 6. Extraction and categorization

- [ ] 6.1 Implement the Extractor interface and schema validation with a fake extractor; verify invalid-output and unavailable scenarios
- [ ] 6.2 Implement the Baseline; verify it runs on a CORD `dev` image through the same interface
- [ ] 6.3 Implement the VLM extractor with stored provenance; verify switching extractors needs only configuration
- [ ] 6.4 Implement the categorizer, its checks and fallback, and the drinks rule; verify every scenario in `expense-categorization`
- [ ] 6.5 Add images with printed instructions and smudged subtotals to the tests; verify printed instructions change no outcome and record how often a smudged subtotal is read as Not Printed

## 7. Repair

- [ ] 7.1 Implement the fix search and repair classification with fake Extractions; verify tests cover every row of the ADR 3 table
- [ ] 7.2 Implement Blind Extractions and Repair Attempts with limits; verify tests inspect requests for leaked Rule Results and target values
- [ ] 7.3 Store every attempt; verify a `dev` run reports total exact match, precision, tokens and cost with repair off, Blind Extractions only, and both steps

## 8. Human review

- [ ] 8.1 Implement the Review Queue, Corrections and re-validation; verify queue order and Correction scenarios
- [ ] 8.2 Implement confirmation and rejection; verify every confirmation and rejection scenario
- [ ] 8.3 Implement authenticated roles per ADR 5; verify an Agent cannot confirm, reject or correct through any available interface
- [ ] 8.4 Implement Proposed Corrections and dry-run; verify a proposal that passes every rule does not post the Receipt

## 9. Integration

- [ ] 9.1 Run one Receipt for each posting outcome from upload to Ledger; verify status, review reasons, Ledger Entries and history
- [ ] 9.2 Reject a Provisionally Posted Receipt end to end; verify it has no active posting and its full history remains

## Workflow follow-up

- Write the remaining capabilities as separate changes: `model-gateway`, `application-api`, `cli`, `web-gui`, `agent-tools` and `extraction-evaluation`.
- Deliver the dataset split and draft thresholds (ADR 7) for M1.
- Archive this change after the team accepts it and implementation is complete.
