# ReceiptLens Team Activity Journal

## Team task

Add one entry at the end of each work session, including meetings, pairing sessions, reviews, and demo preparation. Copy the entry template, replace the placeholders, and place the new entry above older entries.

## Writing guidelines

- Record the date, start and end times, attendees, absences, and session type.
- Under **Planned**, list what you intended to accomplish during the session.
- Under **Achieved**, record what actually happened. Mark unfinished items and explain why they remain open.
- Link to the relevant GitHub issues, pull requests, commits, and OpenSpec changes. Link architectural decisions to their ADRs when available.
- Under **Blockers / Decisions**, summarize anything that blocked progress and any decisions the team made.
- Give each **Next** task an owner and a target date. Start the next session by reviewing these tasks.

## Entry template

### YYYY-MM-DD — <Short session title>

| Field | Value |
| --- | --- |
| Date | YYYY-MM-DD |
| Start | HH:MM |
| End | HH:MM |
| Members | <Attendees> (absent: <names, if applicable>) |
| Type | <meeting / pairing / review / demo prep> |

#### Planned

- <What you intended to accomplish>

#### Achieved

- [x] <Completed task> (<link to PR, issue, commit, or spec change>)
- [ ] <Unfinished task> — not done: <reason>

#### Blockers / Decisions

- Decision: <What the team decided> (<link to ADR, if available>)
- Blocker: <What blocked progress>

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| <Specific next action> | <Name> | YYYY-MM-DD |

## Example entry — ReceiptLens scope review

### 2026-12-03 — Receipt processing scope review

| Field | Value |
| --- | --- |
| Date | 2026-12-03 |
| Start | 16:00 |
| End | 16:45 |
| Members | Dana, Noa, Amir (absent: Yossi) |
| Type | review |

#### Planned

- Review where ReceiptLens uses AI in its receipt processing flow.
- Agree on the maximum number of repair attempts before sending a receipt to human review.

#### Achieved

- [x] Agreed that the VLM extracts receipt fields and deterministic code checks the arithmetic. Updated the scope draft (<link to OpenSpec PR>).
- [ ] Finalize the repair limit — not done: the team still needs to agree on the token budget.

#### Blockers / Decisions

- Decision: A receipt is routed to human review if arithmetic validation still fails after the allowed repair attempts (<link to ADR>).
- Blocker: The maximum number of repair attempts is pending a token budget decision.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Propose a token budget and a maximum number of repair attempts | Amir | 2026-12-05 |
| Add the human review scenario to the OpenSpec draft | Dana | 2026-12-05 |


## Official Jorunal 

### 2026-12-02 — Preliminary OpenSpec specs and proposed M1 ADRs (#1)

| Field | Value |
| --- | --- |
| Date | 2026-12-02 |
| Start | 15:30 |
| End | 23:00 |
| Members | Roni Ostrovsky (absent: Shay Hahiashvili, Tevel Schlezinger, Tzohar — individual session) |
| Type | individual work session with Claude Code |

#### Planned

- Split ReceiptLens into OpenSpec capabilities, with what is in and out of scope for each.
- Mark which parts use AI and which must stay deterministic.
- List the open questions and assumptions that need an ADR.
- Write preliminary M1 specs that use the team glossary (issue [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)).

#### Achieved

- [x] Split the system into 14 capabilities: 8 for the core flow, 6 left for later changes. Scope and AI boundary are in the [proposal](../openspec/changes/receiptlens-core-flow/proposal.md).
- [x] Wrote proposed ADRs 1–6 and 8 with alternatives, consequences and open points. ADR 7 and ADRs 9–16 are recorded as pending ([adr/m1-decisions.md](adr/m1-decisions.md)).
- [x] Merged the domain model and glossary branch (#3) into `roni/specs` (commit 8c11f2c) and compared them with the ADRs. Listed 9 conflicts, with the position the preliminary specs use for each.
- [x] Corrected the ADRs using the CORD evidence in [domain-model.md](domain-model.md) §10: the Subtotal Rule now accepts line prices that include tax, and currency normalisation covers spaces and repeated separators.
- [x] Added 22 proposed glossary entries. Existing entries were not changed.
- [x] Added the glossary to `openspec/config.yaml`.
- [x] Created the OpenSpec change [receiptlens-core-flow](../openspec/changes/receiptlens-core-flow/): proposal, 8 specs (73 requirements, 144 scenarios), design and draft tasks. `openspec validate --strict` passes.
- [ ] Measure the proposed arithmetic rules on CORD labels — not done: an attempt to read the CORD train labels did not succeed, and the measurements in domain-model.md §10 are for a different set of rules. Added as task 2.1.
- [ ] Commit and open a PR — not done: the files still need review.
- [ ] Export the session history to `history/` — not done: the session was still open when this entry was written.

#### Blockers / Decisions

All decisions below are Roni's proposals and need a team decision. Links to alternatives are in [adr/m1-decisions.md](adr/m1-decisions.md).

- Decision (proposed, ADR 1): one Ledger and at most one active posting per Receipt, with Line Items as evidence. A posting can be divided between several Expense Categories through Category Allocations.
- Decision (proposed, ADR 2; answers Q1, Q2, Q7): Line Rule, Subtotal Rule and Total Rule, four Rule Results, zero tolerance, and four Tax Treatments. When the subtotal is not printed, use the sum of line amounts.
- Decision (proposed, ADR 2): add a third outcome, Provisionally Posted, for Receipts that are posted and still wait in the Review Queue.
- Decision (proposed, ADR 3): Blind Extractions come before any Repair Attempt. The outcome of a repaired Receipt depends on what changed and how many rules support it.
- Decision (proposed, ADR 4; differs from Q5): a Receipt with no valid date is Provisionally Posted and Undated.
- Decision (proposed, ADR 5, likely to change): an Agent can only make Proposed Corrections. Confirming needs a human secret typed at that moment.
- Decision (proposed, ADR 6): no currency conversion. Totals are shown per currency.
- Decision (proposed, ADR 8; answers Q6): a closed category list per Line Item. Whether `drinks` stays is unsure.
- Decision: ADR 7 (dataset split and thresholds) is pending and left out of the specs. The brief lists both as M1 deliverables, so they need an owner.
- Decision: the preliminary specs follow the team documents for Corrections on posted Receipts (reversal and new posting). ADR 12 stays pending, with an alternative recorded.
- Blocker: conflicts 1 (outcomes), 3 (categories) and 4 (rules) change the core of the domain model and need to be decided with Shay. The smallest unit for rupiah must be decided together with the tolerance.
- Blocker: several ADRs overlap with the ADR issue ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)) and need to be aligned with Tevel.
- Blocker: four questions for course staff are open (end of `adr/m1-decisions.md`).

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Decide conflicts 1, 3 and 4, and the rupiah unit with the tolerance | Whole team | 2026-12-05 |
| Assign an owner for the dataset split and draft thresholds (ADR 7) | Whole team | 2026-12-05 |
| Ask course staff the four open questions | TBD | TBD |
| Measure the proposed arithmetic rules on the CORD dev labels | TBD | TBD |

### 2026-12-02 — Domain model, glossary and AGENTS.md (#3)

| Field | Value |
| --- | --- |
| Date | 2026-12-02 |
| Start | 19:49 |
| End | 21:27 |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Tzohar — individual session) |
| Type | individual work session with Claude Code |

#### Planned

- Read the lecturer's M1 requirements (`project/` in melhadad/llm-se-2027) and the course material on requirements, DDD and verification (W2, W4, the LLM Verification notes).
- Review the repo and teammates' branches (`roni/specs`, `2-m1-document-architecture-decisions-and-the-repair-loop`) to avoid duplicated work and conflicting terms.
- Issue [#3](https://github.com/tevel-schlez/ReceiptLens/issues/3): define the domain model, write the glossary, define Auto-posted and Needs Review measurably, add `AGENTS.md`.
- Self-review of the draft, then check the open questions against real CORD v2 labels instead of guessing.

#### Achieved

- [x] Domain model with class and lifecycle diagrams, DDD building blocks, invariants INV-1..INV-8, bounded contexts, the AI / not-AI split, scope exclusions and open questions Q1–Q6 (commit 192c4c9, `docs/domain-model.md`).
- [x] Glossary: 23 entries in the course format plus a compact amounts table. Auto-posted is defined as five deterministic conditions AP-1..AP-5, and Needs Review stores one review reason per failed condition (commit ab6a7c5).
- [x] `AGENTS.md` (and `CLAUDE.md` importing it) pointing coding agents to the glossary and domain model, as the glossary guide requires (commit 7ac71cd).
- [x] Checked that every `[[link]]` in the glossary resolves to an entry, and every bold domain term in `domain-model.md` is defined.
- [x] Wrote a list of M1 gaps not covered by any issue, to share in the team chat.
- [ ] Consistency check against the OpenSpec specs (#1) and `verifiability.md` (#4) — not done: neither draft exists yet. Teammates' branches contain no domain terms, so terms were aligned with the wording in issues #1, #2 and #4.
- [x] Self-review found that the Arithmetic Contract assumed every receipt prints a subtotal. Measured on the 100 CORD dev labels with a new script: the brief's rules pass only 53/100 correctly labelled receipts, and the proposed refinements (Q1, Q2, Q7) pass 90/100. Recorded in domain-model.md §10, with AP-3 and the Amount, Subtotal and Discount entries updated (commit ab69b8b, `docs/analysis/cord_contract_check.py`).
- [x] Found that amount text uses comma, dot and space as thousands separators, plus `.00` decimals. The currency normalisation rule is now in the Amount entry.
- [x] Started [docs/improvement-log.md](improvement-log.md) with the course W3 taxonomy and three entries from this session (E1: contract not checked against data; E2: wrong slide deck; E3: silent `git mv`).
- [x] Pushed the branch and opened PR [#5](https://github.com/tevel-schlez/ReceiptLens/pull/5) (`Closes #3`), tagging the owners of #1, #2 and #4 on the open questions.
- [x] Session history exported to [history/2026-12-02-shay-issue3.md](../history/2026-12-02-shay-issue3.md).
- [ ] Mermaid diagrams render check — not done locally. Check on GitHub after push.

#### Blockers / Decisions

- Decision: Merchant and receipt date are optional and are not Auto-posted conditions, because CORD v2 removed `store_info` from its published labels ([CORD README](https://github.com/clovaai/cord)). A condition we cannot measure on our dataset would not be verifiable.
- Decision: Amounts are integers in the smallest currency unit, so the Arithmetic Contract can use exact equality without float rounding.
- Decision: keep `auto_posted` and `posted` (confirmed by a Reviewer) as separate statuses so auto-post precision can be measured. A Correction on an auto-posted receipt counts as an auto-post error.
- Decision: "Repair Limit" is the preferred term. "Retry limit" (used in #4) is listed under Avoid. Its value is left to the repair-loop ADR (#2).
- Decision: a Correction never edits the Ledger. On a posted receipt it appends a reversal and a new posting (event-sourced ledger, per the P1 brief).
- Decision (proposed to #1): when the subtotal is missing, use the sum of line amounts; subtract discounts; accept tax-inclusive line prices; tolerance of 1 rupiah. Backed by the measurement in domain-model.md §10.
- Decision: the baseline (Tesseract + regex) is not part of #3. Raised with the team as unowned work, because the lecturer lists it under M2 while our milestone text lists it under M1.
- Blocker: the final contract rules (Q1, Q2, Q7) need Roni's decision in the OpenSpec requirements (#1). Until then, AP-3 refers to the proposal.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Share the M1 gaps list, the CORD contract finding and open questions Q1–Q7 in the team chat | Shay Hahiashvili | 2026-12-03 |
| Get PR [#5](https://github.com/tevel-schlez/ReceiptLens/pull/5) reviewed by a teammate and check that the Mermaid diagrams render | Shay Hahiashvili | 2026-12-04 |
| Decide the Arithmetic Contract refinements (Q1, Q2, Q7) | Roni Ostrovsky | 2026-12-05 |
| Set the Repair Limit value and the duplicate-hash choice in the ADRs (Q3, Q4) | Tevel Schlezinger | 2026-12-05 |
| Check terms in the OpenSpec specs and verifiability.md drafts against the glossary | Shay Hahiashvili | 2026-12-06 |
