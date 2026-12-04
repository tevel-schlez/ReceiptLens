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

### 2026-12-02 - Create initial template for Milestone1, and create issues
| Field | Value |
| --- | --- |
| Date | 2026-12-02 |
| Start | 13:26 |
| End | 13:50 |
| Members | Tevel Schlezinger (absent: Shay Hahiashvili, Roni Ostrovsky, Aviel - individual session) |
| Type | Manage repo |

#### Planned

- Prepare the initial Milestone 1 setup in the ReceiptLens repository.
- Break down the M1 deliverables into GitHub issues that the team can use to track its work.
- Define the scope and expected deliverables for each issue.

#### Achieved

- [x] Prepared the initial Milestone 1 description and organized the work into four issues, one per area of responsibility.
- [x] Created [Issue #1](https://github.com/tevel-schlez/ReceiptLens/issues/1) for scope decisions, AI boundaries, and OpenSpec requirements.
- [x] Created [Issue #2](https://github.com/tevel-schlez/ReceiptLens/issues/2) for architecture decisions, ADRs, and submission branch preparation.
- [x] Created [Issue #3](https://github.com/tevel-schlez/ReceiptLens/issues/3) for the domain model and glossary.
- [x] Created [Issue #4](https://github.com/tevel-schlez/ReceiptLens/issues/4) for requirement verifiability and evaluation of the arithmetic repair loop.

#### Blockers / Decisions

- Decision: Use one issue per area of responsibility so each team member can organize their own work within a clear scope.
- Decision: Each team member records their work sessions in `docs/journal.md` and saves relevant AI session exports in `history/`.
- Dependency: The verifiability work needs an OpenSpec draft so the verification methods can be mapped to individual requirements.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Draft the scope and OpenSpec requirements | Roni Ostrovsky | 2026-12-08 |
| Draft the architecture decisions and coordinate the submission branch | Tevel Schlezinger | 2026-12-08 |
| Draft the domain model and glossary | Shay Hahiashvili | 2026-12-08 |
| Draft `docs/verifiability.md` and define how to evaluate the project hook | Aviel | 2026-12-08 |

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

### 2026-12-03 - Review PR, and merge when needed (organizing repo)

| Field | Value |
| --- | --- |
| Date | 2026-12-03 |
| Start | 11:27 |
| End | 15:13 |
| Members | Tevel Schlezinger (absent: Shay Hahiashvili, Roni Ostrovsky, Aviel - individual session) |
| Type | review |

#### Planned 
- Read and understand the project's topic, it's requirements, and it's workflow.
- Specify what is needed to be done in issue [M1: Define the domain model and glosssary](https://github.com/tevel-schlez/ReceiptLens/issues/3#issue-6743985500).
- Specify what is needed to be done in issue [M1: Define scope and write OpenSpec requirements](https://github.com/tevel-schlez/ReceiptLens/issues/1).
- Review the PR for [M1: Define the domain model and glosssary](https://github.com/tevel-schlez/ReceiptLens/pull/5)
- Merge the PR M1: Define the domain model and glosssary
- Review the PR [M1: Preliminary OpenSpec specs and proposed ADRs](https://github.com/tevel-schlez/ReceiptLens/pull/6)
- Merge the PR M1: Preliminary OpenSpec specs and proposed ADRs

#### Achieved

- [x] Reviewed the ReceiptLens project brief, M1 deliverables, and recommended repository workflow.
- [x] Clarified the expected deliverables for [Issue #3](https://github.com/tevel-schlez/ReceiptLens/issues/3) (domain model and glossary) and [Issue #1](https://github.com/tevel-schlez/ReceiptLens/issues/1) (scope, AI boundaries, and testable OpenSpec requirements).
- [x] Reviewed the domain model and glossary in [PR #5](https://github.com/tevel-schlez/ReceiptLens/pull/5). Checked the receipt lifecycle, the conditions for automatic posting, and the distinction between automated repair attempts and human corrections.
- [x] Merged [PR #5](https://github.com/tevel-schlez/ReceiptLens/pull/5).
- [x] Reviewed the preliminary OpenSpec requirements and proposed ADRs in [PR #6](https://github.com/tevel-schlez/ReceiptLens/pull/6). Identified differences between the specs, domain model, and glossary, including provisional posting and per-item categorization. Also identified overlap with the architecture decisions assigned to Issue #2.
- [ ] Merge [PR #6](https://github.com/tevel-schlez/ReceiptLens/pull/6) — not done. The PR remained open for follow-up on the proposed decisions and specification gaps identified during review.

#### Blockers / Decisions

- Decision: Merged [PR #5](https://github.com/tevel-schlez/ReceiptLens/pull/5) after reviewing the domain model and glossary.
- Blocker: [PR #6](https://github.com/tevel-schlez/ReceiptLens/pull/6) remained open. The team still needed to decide whether to allow provisional postings and whether to assign expense categories per receipt or per line item.
- Open review items: Clarify the receipt status after a failed ledger write or a reversal, and specify how the shared extractor schema represents fields the baseline does not inspect.
- Coordination: Some proposed decisions in PR #6 overlap with [Issue #2](https://github.com/tevel-schlez/ReceiptLens/issues/2). Review that overlap before drafting the standalone ADRs.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Decide whether to support provisional posting and whether categorization applies to receipts or individual line items | Whole team | 2026-12-05 |
| Address the OpenSpec review findings and align the requirements with the agreed decisions | Roni Ostrovsky | 2026-12-06 |
| Update the domain model and glossary to reflect the agreed terminology and lifecycle | Shay Hahiashvili | 2026-12-06 |
| Draft the asynchronous processing ADR and review its overlap with the proposed ADRs in PR #6 | Tevel Schlezinger | 2026-12-06 |
| Re-review PR #6 and merge once the outstanding comments are resolved | Tevel Schlezinger | 2026-12-07 |