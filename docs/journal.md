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

<details>
<summary>Entry template (click to expand)</summary>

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

</details>

## Official Journal
### 2026-12-30 — The `agent-tools` OpenSpec change (M1 feedback F3, #18)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 11:12 (Asia/Jerusalem) |
| End | 12:26 (Asia/Jerusalem) |
| Members | Tevel Schlezinger |
| Type | individual work session with Claude Code |
| Related | Issue [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18); feedback F3; [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23); [ADR 5](adr/0005-reviewer-authorization.md), [ADR 12](adr/0012-event-sourced-ledger.md), [ADR 14](adr/0014-image-retention-and-privacy.md), [ADR 16](adr/0016-technology-stack.md) |

#### Planned

- Find out which Agent Tools are required, what the `cli` and `web-gui` changes already cover, and which decisions are missing, before any file is changed.
- Write the separate `agent-tools` OpenSpec change that F3 asks for, starting with the tools that LED-02 and REV-09 depend on.
- Specification and documents only. No production code, no dependency, and no change to accepted requirements or ADRs.

#### Achieved

- [x] Analysis of the course brief, PR #23, the core-flow, `cli` and `web-gui` changes and ADRs 5, 12, 14 and 16. The M2 brief does not ask for Agent Tools: the MCP interface is an M3 deliverable, and F3 asks for its specification.
- [x] New branch from `main` after PR #23 was merged (`3e4e4b4`), without conflicts.
- [x] [agent-tools](../openspec/changes/agent-tools/proposal.md) change: proposal, [design](../openspec/changes/agent-tools/design.md), [spec](../openspec/changes/agent-tools/specs/agent-tools/spec.md) (AGT-01 to AGT-25, 73 scenarios) and [tasks](../openspec/changes/agent-tools/tasks.md). It covers the six tools of the brief, and keeps accepted requirements, Tevel's decisions and open proposals apart.
- [x] Checked that a Proposed Correction with several changes leaves the accepted Correction rules as they are, and does not decide ADR 12 question 3.
- [x] Recorded three agent errors in the [improvement log](improvement-log.md) (E28, E29, E30).
- [ ] Glossary entry Agent Tool — not done: it waits for Roni's agreement. The text is in the proposal. It is required before the merge (task 2.1).
- [x] Submitted the change from the branch `18-m2-agent-tools-spec` as a Draft PR, for the review of Roni and the whole team.
- [ ] Session export — not done: the agent cannot run `/export`. Tevel saves it as `history/agent-tools-tevel.md` and links it here.

Verification results:

| Check | Result |
| --- | --- |
| `openspec validate --all --strict` | Valid: `agent-tools`, `cli`, `receiptlens-core-flow`, `web-gui` |
| Relative links and anchors in the new change | None broken |
| Requirement IDs cited in the new change | All exist |
| `git diff --check`, and the same check on the new files | No whitespace errors |
| `pytest`, `pyright` | Not run: no code changed |

#### Blockers / Decisions

Tevel approved the specification and the documents for submission as a draft. This is not a final decision of the team.

Tevel's decisions as owner of the change:

- Decision T1: MCP accepts only an Agent Token. The Personal CLI Token stays exclusive to the CLI.
- Decision T2: `query_ledger` returns only monthly totals per currency and the Undated statistics.
- Decision T3: prefix `AGT`; reading and security are Must; Proposed Corrections and `query_ledger` are Should, as in REV-09, LED-11 and LED-12.
- Decision T4: the agent skill and the agent task suite are left for M3.
- Decision S2: `ingest_receipt` skips an uploaded image by the SHA-256 lookup of CLI-09. ING-05 and ADR 15 stay as they are.

Tevel's positions, pending coordination with Roni:

- R1: Proposed Corrections only while a Receipt Needs Review.
- R2: one Proposed Correction can hold several Fields and the Expense Category. Each change is recorded separately, all are validated together, and only a Reviewer applies them.
- R3: a stored Proposed Correction cannot be withdrawn or deleted.
- R4: `post_to_ledger` returns a structured error for a `rejected` Receipt.
- R5: the glossary entry Agent Tool.
- S1: identical Proposed Corrections are stored once, outdated ones are refused, and a stored one is validated again before it is applied.
- The CLI names `receipts get`, `receipts review propose`, `ledger posting-status` and `ledger query`.

Tevel's positions, pending whole-team approval:

- W1: an Agent reads only what its supported tasks need, and no human identity or credential.
- W2: an image only on explicit request and without metadata.
- W3: a local Python MCP server in `services/mcp/` over stdio, which uses only the application API.
- W4: the application API and the choice of its owner are left for M3.

Pending without a date:

- S3, what makes a Proposed Correction incompatible with the current Receipt, waits for ADR 12 question 3 (Tevel's decision). AGT-25 only requires that a change is validated again before it is applied.

Where Tevel departed from the agent:

- The agent proposed one Field per Proposed Correction; Tevel chose several changes, each recorded separately and validated together.
- The agent proposed the CLI names `receipts show`, `receipts propose` and `ledger outcome`; Tevel chose the names above.

Limitations:

- The reasons, alternatives and conditions for switching in the design were drafted by the agent. Tevel has not approved them (task 1.6).
- `application-api` has no change and no owner, so no contract was tried against an API.
- An Agent's own model provider is outside the control of ReceiptLens (ADR 14). W1 and W2 reduce what it gets, and do not remove the risk.
- A wrong image that an Agent uploads can be Auto-posted, and a posted Receipt cannot be removed today (ADR 12, question 2).

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Answer R1 to R5, S1 and the CLI names (task 1.1) | Roni Ostrovsky, Tevel Schlezinger | 2026-12-30 (proposed by Tevel) |
| Answer W1 to W4 (task 1.2) | Whole team | 2026-12-30 (proposed by Tevel) |
| Review the drafted reasons and conditions for switching (task 1.6) | Tevel Schlezinger | 2026-12-30 |
| Add Agent Tool to the glossary before the merge, with the changes to *Proposed Correction* and *Correction* (task 2.1) | Tevel Schlezinger, Roni Ostrovsky | 2026-12-30 (proposed by Tevel) |
| Update LED-02, LED-08, REV-03, REV-09, ING-01, US-A1, GUI-09 and the parity table after the answers (tasks 2.2 to 2.4 and 2.6) | Roni Ostrovsky | Not set |
| Record the answer to question 9 in ADR 12 (task 2.7) | Tevel Schlezinger | Not set |
| Add claims for AGT-01 to AGT-25 (task 2.9) | Aviel Pertsovsky | Not set |
| Resolve ADR 12 question 3, then S3 (task 1.7) | Whole team; Tevel Schlezinger, Roni Ostrovsky for S3 | Not set |
| Export the session to `history/agent-tools-tevel.md` and link it here, before the merge | Tevel Schlezinger | Not set |

#### Personal reflection

### 2026-12-29 — Attempt to close PR #23: merge of `main` and the open questions (#20)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 to 2026-12-30 |
| Start | 21:00 |
| End | 00:34 (2026-12-30) |
| Members | Roni Ostrovsky (absent: Tevel Schlezinger, Shay Hahiashvili, Aviel Pertsovsky — all three answered in PR #23) |
| Type | individual work session with Claude Code |

#### Planned

- Bring PR #24 and PR #25 from `main` into [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23), and check what they change for the specs, the glossary and the domain model.
- Get the team's answers to the open questions, so that PR #23 can be merged.

#### Achieved

- [x] Merged `main` into `m1_feedback_fixes` and resolved the conflicts in the ADR index and in the `extraction-repair` and `receipt-extraction` specs ([`cce3ace`](https://github.com/tevel-schlez/ReceiptLens/commit/cce3ace)).
- [x] Shortened EXT-04 and REP-12, which were longer than 500 characters after the merge, with the same meaning ([`d2b1fa1`](https://github.com/tevel-schlez/ReceiptLens/commit/d2b1fa1)).
- [x] LED-02 says that `post_to_ledger` only reports the outcome of a Receipt and never posts. It was Roni's proposal and was marked as an open decision at first (`d2b1fa1`).
- [x] Asked the team [two questions in PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8199551300): stopping early after an error that permits no further call, and what `post_to_ledger` does.
- [x] Made the changes that Shay and Tevel asked for in their answers ([`907efdb`](https://github.com/tevel-schlez/ReceiptLens/commit/907efdb)): the new requirement REP-13 (the Repair Loop stops after an error that permits no Retry), and the `post_to_ledger` texts in [ADR 5](adr/0005-reviewer-authorization.md), the `cli` design and the [glossary](glossary.md).
- [x] [Answered in PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8202062048), with Roni's approval of [ADR 17](adr/0017-shared-extractor-interface.md#open-questions), questions 2, 4 and 5, and of the order of the rules in question 3.
- [x] `openspec validate --strict` passes for `receiptlens-core-flow`, `cli` and `web-gui`.
- [x] After [Aviel's approval](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8202392824), which came shortly after the session (00:47), closed the approved open decisions in the specs, the core-flow proposal and design, the glossary, ADR 5 and the `cli` design ([`4eb7794`](https://github.com/tevel-schlez/ReceiptLens/commit/4eb7794)).
- [ ] Close PR #23 — not done: Tevel's new review is missing.
- [x] Session export: [history/2026-12-30-roni-pr23-alignment.md](../history/2026-12-30-roni-pr23-alignment.md)

#### Blockers / Decisions

The whole team approved these points in PR #23 (Shay on 2026-12-29 and 2026-12-30; Tevel, Roni and Aviel on 2026-12-30):

- Decision: [ADR 17](adr/0017-shared-extractor-interface.md#open-questions), questions 2, 4 and 5, and in question 3 only the order of the rules. Tevel's four proposals of 2026-12-29 under question 3 stay open.
- Decision: `post_to_ledger` only reports the outcome of a Receipt and never posts (LED-02, [ADR 12](adr/0012-event-sourced-ledger.md#open-questions), question 9).
- Decision: EXT-04 stays as written, and the Repair Loop stops early after an error that permits no Retry, even if it permits Fallback (REP-13). [Shay approved this condition](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8202461928) at 00:50.

Still open:

- [ADR 6](adr/0006-currency-and-amount-normalisation.md): Shay reports that the group approved these decisions earlier, on a date that was not recorded. Shay closes them in PR #26, after PR #23 is merged, so they were not changed here.
- Blocker: PR #23 still shows the changes that Tevel requested on 2026-12-28. Tevel wrote in PR #23 that these three points are fixed.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review PR #23 again | Tevel Schlezinger | Not set |
| In PR #26, after PR #23 is merged: close the ADR 6 points in ADR 6, the specs, the core-flow proposal and design, and the glossary | Shay Hahiashvili | After the merge of PR #23 |
| Add REP-13 to [verifiability.md](verifiability.md), and update its row for ADR 17 | Aviel Pertsovsky | Not set |
| Record the decisions in ADR 12 (question 9), ADR 17, ADR 3 and their rows in the ADR index | Tevel Schlezinger | Not set |

### 2026-12-29 — Fixes after Shay's review of PR #24 (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 |
| Start | 20:30 (Asia/Jerusalem) |
| End | 20:51 (Asia/Jerusalem) |
| Members | Tevel Schlezinger |
| Type | individual work session with Claude Code |
| Related | Issue [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18); [PR #24](https://github.com/tevel-schlez/ReceiptLens/pull/24), reviewed by Shay Hahiashvili at commit `c421412`; [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23) |

#### Planned

- Read Shay's review of PR #24 and propose changes, without changing any file before Tevel's approval.
- Apply the approved changes, with offline tests.

#### Achieved

Review findings that Shay asks to fix before the merge. Claude Code reproduced the first three with a local fake model server before changing the code:

- [x] **Timeout:** when our own time limit passed, the extractor returned `error`. It now returns `timeout`. A refused connection still returns `error`.
- [x] **Cut-off answer:** DSPy completed the JSON of a cut-off answer, so `Rp 24.000` became a valid `Rp 24.0`. An answer is now accepted only if its finish reason is `stop`. Otherwise the result is `schema_invalid` (EXT-04). This includes an answer that a content filter cut, which the review did not mention.
- [x] **`LMUnexpectedError`:** a malformed response raised an exception. It now returns `error`.
- [x] **Link between PR #24 and issue #18:** Tevel removed it on GitHub, so the merge will not close the issue.

Other changes:

- [x] New offline tests that run the real DSPy call path against a local fake server, for `extract()` and `repair()`: [test_vlm_extractor_server.py](../services/ai/tests/test_vlm_extractor_server.py). Three existing tests moved there from [test_vlm_extractor.py](../services/ai/tests/test_vlm_extractor.py), because they replaced `forward` and so had no finish reason.
- [x] Small findings of the review: the duplicate import in [modules.py](../services/ai/src/receiptlens_ai/modules.py), the [glossary](glossary.md) (Retry is a separate term; the rule order of a Repair Attempt is pending team approval), and "try" instead of "attempt" in the [policy](retry-fallback-policy.md).
- [x] Recorded one agent error in the [improvement log](improvement-log.md) (E20).
- [ ] Findings that can wait — not done: see Next.
- [x] Session export: [review-pr24-tevel.md](../history/review-pr24-tevel.md).
- [x] Commit and push, after Tevel approved the diff ([`78d4e83`](https://github.com/tevel-schlez/ReceiptLens/commit/78d4e830aafee52aa56894dbad80adc36e64cc24)).

Verification results:

| Check | Result |
| --- | --- |
| `uv run pytest` | 357 passed |
| `uv run pyright` | 0 errors |
| `openspec validate receiptlens-core-flow --strict` | Valid |
| New server tests against the old extractor | The tests of the three problems failed, as they should |
| `lm.copy()` against the original LM | Same settings, request body and credentials |
| Model calls per `extract()` | 1, also for an error, a cut-off answer and a malformed response |

These checks use a fake server. They do not show how a real provider behaves.

#### Blockers / Decisions

No whole-team decision was made in this session. The decisions are Tevel's:

- Decision: apply the three extractor fixes, the tests and the small fixes, as Claude Code proposed.
- Decision: rename `max_extraction_attempts` and `max_primary_attempts` to `max_extraction_tries` and `max_primary_tries`, to match EXT-04. No code uses these names yet. Older journal entries keep the old names.
- Limitation: `timeout_seconds` limits the time without any new data, not the whole call. With a limit of 0.6 s, an answer that was sent slowly was accepted after 1.8 s. The policy calls this setting the maximum waiting time per call, so a limit for the whole call is still missing.
- Blocker: PR #24 conflicts with PR #23 in the `extraction-repair` and `receipt-extraction` specs. According to the review, REP-12 and EXT-04 are longer than 500 characters when both are merged.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review PR #24 again | Shay Hahiashvili | Not set |
| Limit the time of the whole call, together with the Retry and Fallback component | Tevel Schlezinger | Not set |
| Before the first real run: a module with `create()`, the raw output, prompt version, tokens and cost in `Provenance` (EXT-07), and the temperature | Tevel Schlezinger | Not set |
| After PR #23: remove the image metadata (EXT-08) and allow only recorded providers (EXT-09) | Tevel Schlezinger | Not set |
| Shorten REP-12 and EXT-04 | Whoever merges second, PR #23 or PR #24 | Not set |
| Bring these fixes into the branch `18-m2-vlm-evaluation`, which changes the same extractor and test file | Tevel Schlezinger | Not set |


### 2026-12-29 - Implementing AI Extraction Task With DSPy

| Field | Value |
| --- | --- |
| Date | 2026-12-29|
| Start | 11:56 |
| End | HH:MM |
| Members | Tevel Schlezinger - Individual work session |
| Type | Implementation |

#### Planned

- Self implementation of the DSPy signature, module and LM.
- Claude's review on my work 
- Fixes according to Claude's review
- Implementation of the retry-fallback policy contract Using claude = explaining to it the decisions and the workflow and letting it write md file.
- Implementing VLM extractor according to Shay's implementation.
- Creating tests files with agent's help


#### Achieved

- [x] Extraction Signature: first version by Tevel, with some AI assistance (`5f87223`), Claude Code's review, and the revised version (`c4f9aaa`).
- [x] Repair Signature: first version by Tevel, with some AI assistance (`5325255`), Claude Code's review, and the revised version with offline tests (`ef99634`).
- [x] One shared set of extraction rules, used by both Signatures.
- [x] DSPy modules, the single-call VLM extractor and its offline tests (`a47f024`): [modules.py](../services/ai/src/receiptlens_ai/modules.py), [vlm_extractor.py](../services/ai/src/receiptlens_ai/vlm_extractor.py), [test_vlm_extractor.py](../services/ai/tests/test_vlm_extractor.py). No test calls a live model.
- [x] [Retry and Fallback Policy](retry-fallback-policy.md): partial draft by Tevel (`66415be`), then the full text, written by Claude Code from Tevel's decisions (`18b7b97`). The policy is proposed, pending team approval.
- [x] Aligned the related documents with the policy, after Tevel approved each change (`18b7b97`): EXT-04 and the proposal, [ADR 17](adr/0017-shared-extractor-interface.md), the [glossary](glossary.md) (new term Retry) and [verifiability.md](verifiability.md) (planned tests).
- [x] Fixed two pyright errors in the VLM extractor and its test (`18b7b97`).
- [x] Documented the first versions, critiques and decisions in [m2-first-versions.md](m2-first-versions.md) (`38c1536`).
- [ ] Commit each first version before its review, as #18 asks — not done for the Signatures: both commits were created shortly after the review was delivered. The policy draft was committed first.
- [ ] Full agent review of the modules and the VLM extractor — not done: only the gaps listed under Blockers were found, while the policy was written.
- [ ] Retry and Fallback component — not started: the policy waits for approval and the blockers below.
- [ ] Repair Loop — not started: it waits for the team's decision on ADR 17, questions 2 to 5.
- [ ] Token, cost and OpenTelemetry recording — not done: the extractor records only the model and the latency of a call.
- [ ] Run with a real model — not done: no provider is chosen (ADR 9).
- [ ] Session export in `history/` — not done yet.
- [ ] Push — not done yet for `18b7b97` and `38c1536`.

Verification results:

| Check | Result |
| --- | --- |
| `openspec validate receiptlens-core-flow --strict` | Valid |
| `uv run pytest` | 345 passed |
| `uv run pyright` | 0 errors |

These checks do not show how a real model follows the instructions.

#### Blockers / Decisions

- Decision: Decided (by claudes reccommendation) to implement shared extraction contract for extraction and repair signature, since we want all of the extraction attempts to follow the same contract and avoid the same mistakes.
- Blocker: group decisions are blocking the full writing of the retry-fallback policy 

No whole-team decision was made in this session. The points below are Tevel's.

Decisions on the Signatures, after the reviews:

- All findings of both reviews were accepted.
- A repair means reading the receipt again. The prompt does not assume that the first reading was wrong, and it forbids calculating a value or fitting it to a rule.

Positions on Retry and Fallback (pending team approval; the alternatives are in the [policy, §9](retry-fallback-policy.md#9-alternatives-considered)):

- **Scope:** Retry and Fallback apply only to the First Extraction. The Repair Loop manages its own calls, and extraction attempts do not consume the Repair Limit.
- **Selective retries:** only failures that may pass are retried. A permanent or unclassified error is not, and a wrong API key triggers neither Retry nor Fallback.
- **Shared budget:** the primary model and the fallback share one limit on calls and one on time, so that a fallback does not raise the maximum cost and duration.
- **One-way fallback:** there is no return to the primary model in the same First Extraction.
- **Backoff:** growth factor of 2, without jitter, to keep the first implementation simple. Schema failures need no wait. If a wait is longer than allowed, an eligible fallback is considered.
- **Separate component:** the policy runs outside the Extractor. Each `extract()` or `repair()` call makes at most one model call, without hidden DSPy retries.
- **Final failure:** the last actual failure decides the review reason. A failure before the first call is a technical error.
- **Telemetry:** failed calls count in the cost, and unknown usage is never recorded as 0.
- **Names:** `max_extraction_attempts` and `max_primary_attempts`, because ADR 11 already uses `max_attempts` for Delivery Attempts.
- **ADR 17:** the accepted text of §7 stays, and the new behaviour is added as a proposal.
- **Deferred:** configuration values, the Baseline as fallback, fallback during repair, the attempt budget after a redelivery, and the integration with the evaluation harness.

Blockers for the Retry and Fallback component:

- The team has to approve the policy, and Roni has to review EXT-04.
- `ExtractorFailure` carries neither the error class nor the wait that the provider asks for, so the component cannot classify a failure. The public interface must not change.
- The extractor does not catch `LMUnexpectedError`, so it raises an exception instead of returning a failure.
- The timeout is fixed when the extractor is created, so it cannot follow the remaining time.
- There is no rule yet for when a rate limit is shared with the fallback, or when an invalid request is specific to one model.

Blockers for a run with a real model:

- The provider, the model and the fallback are not chosen (ADR 9, Pending), and the API key and the budget are not arranged.
- The Repair Limit value is not decided (ADR 10, Pending).


#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Push the two commits, and export this session to `history/` and link it here | Tevel Schlezinger | Not set |
| Approve or change the Retry and Fallback Policy | Whole team | Not set |
| Review EXT-04 and the proposal | Roni Ostrovsky | Not set |
| Review the glossary entries Retry and Fallback | Shay Hahiashvili | Not set |
| Review the EXT-04 row in `verifiability.md` | Aviel Pertsovsky | Not set |
| Close the gaps of the VLM extractor: error class, `LMUnexpectedError`, timeout, tokens and cost | Tevel Schlezinger | Not set |
| Implement the Retry and Fallback component with offline tests, after the approval | Tevel Schlezinger | Not set |
| Decide ADR 17, questions 2 to 5 | Whole team | Not set |
| Implement the Repair Loop, after that decision | Tevel Schlezinger | Not set |
| Write ADR 9 and arrange the API key and the budget, then measure on `dev` | Tevel Schlezinger, with the team | Not set |
| Agree on how the evaluation harness runs the policy and counts failed calls | Tevel Schlezinger, Shay Hahiashvili, Aviel Pertsovsky | Not set |
| Keep both members' sections of `m2-first-versions.md` when the #17 and #18 branches are merged | Tevel Schlezinger, Shay Hahiashvili | Not set |

### Personal Reflection
- I decided to implement a shared contract in order to prevent doubling the code and to get both the extraction and repair actions to follow the same contract and avoid the same mistakes such as following instructions written on the receipt (promp injection).

### 2026-12-29 — Remaining M1 feedback and ADR updates before the DSPy implementation (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 |
| Start | 00:06 (Asia/Jerusalem) |
| End | 00:33 (Asia/Jerusalem) |
| Members | Tevel Schlezinger |
| Type | individual work session with Claude Code |
| Related | Issue #18; feedback F2 and F3; [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23); [ADR 3](adr/0003-repairing-a-failed-receipt.md), [ADR 4](adr/0004-missing-or-invalid-dates.md), [ADR 11](adr/0011-asynchronous-receipt-processing.md), [ADR 12](adr/0012-event-sourced-ledger.md), [ADR 17](adr/0017-shared-extractor-interface.md) |

#### Planned

Goals, recorded before the work started:

- ADR 4: document Tevel's agreement with Shay's existing settings (day first; maximum receipt age 365 days; both configurable), and check the ADR and VAL-06 against the implementation.
- ADR 11 and ADR 12: review against the OpenSpec requirements, related ADRs and implementation, and list discrepancies and open decisions.
- ADR 17: sort the remaining open questions into those that block the first DSPy implementation, those that can wait for experiments, and those that depend on other team members.
- Feedback F2 and F3: identify Tevel's remaining deliverables, and propose a boundary between the CLI and the Agent Tools for approval.
- Deliver one consolidated report before any other file is changed.

Initial repository state: branch `18-m2-build-the-ai-extraction-component-and-decide-the-open-adrs`, commit `0c458b6`, clean working tree, 6 commits ahead of its remote branch.

Constraints given by Tevel in the task prompt:

- No architectural or product decision by the agent. No change to existing decisions or statuses, and no invented team approval.
- No change to Python code, dependencies or evaluation data. DSPy is not implemented in this session.
- ADRs 9 and 10 stay Pending.
- The ownership of other team members is respected.
- Files other than this entry change only after Tevel's approval. No commit, push or merge without approval.

#### Achieved

- [x] Consolidated report on ADRs 4, 11, 12 and 17 and on feedback F2 and F3, given to Tevel before any other file was changed.
- [x] [ADR 4](adr/0004-missing-or-invalid-dates.md), its index row and the README: Tevel's agreement with Shay's two settings. The values match VAL-06 and the code in Shay's unmerged branch, whose VAL-06 tests pass.
- [x] Corrected the attribution of the positions of 2026-12-28 in [ADR 3](adr/0003-repairing-a-failed-receipt.md), [ADR 17](adr/0017-shared-extractor-interface.md), the ADR index, the glossary, `verifiability.md`, `design.md` and the proposal. The first entry of 2026-12-28 calls them approved by the team; it stays as written, and this entry corrects it.
- [x] Marked REP-03, REP-06 and REP-12 as open decisions again, and EXT-04 for failed repair calls only. The accepted parts of EXT-04 (schema validation, and the tries of the first Extraction outside the Repair Limit) are not reopened; its last sentence was shortened with the same meaning. REP-12 was also shortened, with the same meaning, to stay within OpenSpec's length limit.
- [x] ADR 17, question 3: Tevel's four proposals, and eight points to settle together with them.
- [x] [ADR 11](adr/0011-asynchronous-receipt-processing.md): the image key as a proposal, the event store as not decided, and two gaps in §6 as open points.
- [x] [ADR 12](adr/0012-event-sourced-ledger.md): the version of the category list in a posting (LED-05), outdated CLI wording, the event store, and the alternatives for `post_to_ledger` (question 9).
- [x] ADRs 3, 4, 11, 12 and 17: sections "Alternatives Considered" (renamed) and "Switching Conditions" (new), after Tevel's independent review of the drafts. Alternatives that the agent proposed are marked as such.
- [x] Checked the references of these conditions to thresholds, budgets and the M4 workload against `eval/contract.yaml`, `verifiability.md` and ADR 11. No new number was added.
- [x] Recorded three agent errors in the [improvement log](improvement-log.md) (E17, E18, E19).
- [ ] Changes that rely on unmerged pull requests — not done: see Next.
- [ ] `agent-tools` OpenSpec change (F3) — not started: the boundary and `post_to_ledger` need coordination with Roni.
- [x] Commit 

Verification results:

| Check | Result |
| --- | --- |
| `openspec validate receiptlens-core-flow --strict` | Valid |
| `uv run pytest` | 322 passed |
| `uv run pyright` | 0 errors |
| Relative Markdown links and anchors outside `history/` | None broken |
| Full diff review | Documentation and OpenSpec files only. No Python, dependency, dataset or evaluation file changed. ADR statuses are unchanged, and ADRs 9 and 10 stay Pending |

#### Blockers / Decisions

Agreement between two members (not a group decision):

- Tevel and Shay, 2026-12-29: keep the day-first date order and the maximum receipt age of 365 days, both configurable (ADR 4).

Positions of Tevel with Roni's support, 2026-12-28 (whole-team approval is not documented):

- ADR 17, questions 2, 4 and 5 and the order of violated rules in question 3. The positions are unchanged; only their attribution was corrected.

Tevel's positions of 2026-12-29:

- **Image key** (proposal, pending team approval): `images/<receipt_id>`. Each Receipt has its own copy, the identifier is enough to find the image, and the hash is already recorded separately, so repeating it in the key is unnecessary.
- **Event store:** defer the choice until the persistence layer is implemented. PostgreSQL stays a candidate. Choosing it now would be a premature commitment, and it does not block the M2 AI component. PostgreSQL for the queue stays accepted (whole team, 2026-12-04).
- **`post_to_ledger`:** stays open until it is discussed with Roni and the team. No alternative was selected.
- **CLI and Agent Tools** (pending coordination with Roni): the CLI owns terminal commands, arguments, JSON presentation, exit codes and CLI-specific behaviour. Agent Tools owns the MCP infrastructure, the MCP tool definitions including `ingest_receipt`, the agent-facing contracts and the MCP-specific authorization checks. Both use the same application API. Neither duplicates business logic or bypasses the shared authorization and deterministic validation. GUI parity and the existing access restrictions stay.
- **Repair triggers** (proposals, pending team approval; full text in ADR 17, question 3):
  - accept a repair only if it resolves its target without making anything else worse, because rules that pass do not prove that the values are correct;
  - move to the next trigger after an unresolved one, so that one failure does not use up the Repair Limit;
  - use one bottom-up order for violated rules and Unreadable Fields;
  - make no Repair Attempt without a valid trigger.

Tevel's decisions on the switching conditions, after the independent review of 2026-12-29 (not group decisions):

- A switching condition is a reason to reconsider a decision. It never authorises the change by itself.
- **ADR 3:** revealing the target value is not reconsidered, because withholding it is an accepted requirement. More context may be reconsidered only if it reveals neither the target nor the arithmetic difference.
- **ADR 4 and ADR 12:** approved as drafted. In ADR 4 they do not change a configured value, and in ADR 12 the Ledger invariants and atomic writes stay.
- **ADR 11:** a key per Receipt is preferred because it follows the requirement of a separate copy and keeps the lifecycle of each image independent, not because shared storage must lead to accidental deletion.
- **ADR 17:** `extract` and `repair` are not merged only because every extractor supports repair. The schema or the recovery strategy may be reconsidered, but invalid model output never bypasses validation.
- The eight additional points on repair triggers in ADR 17, question 3, stay open.

Blockers:

- The repair loop waits for the team's decision on ADR 17, questions 2 to 5. Moving on to the next trigger also needs a change of REP-06, which always names the first violated rule.
- The first DSPy program waits for Tevel's own first version of the signatures and of the retry and fallback policy, as issue #18 asks.
- Live model calls wait for the API key, the budget and, after PR #23 is merged, a row in ADR 14 for each candidate model (EXT-09).

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Approve the final diff for a commit | Tevel Schlezinger | Not set |
| Decide ADR 17, questions 2 to 5, and the image key | Whole team | Not set |
| Discuss `post_to_ledger` and the CLI and Agent Tools boundary | Tevel Schlezinger, Roni Ostrovsky | Not set |
| Pass the original upload date when validation runs again (ADR 4) | Shay Hahiashvili | Not set |
| Finish the review of PR #23 | Tevel Schlezinger, Roni Ostrovsky | Not set |
| After PR #23: ADR 11 step 3 (one image copy per Receipt), ADR 12 (Rejection Reason), ADR 17 (image sent without metadata, EXT-08), and the conflicts in `extraction-repair` and this journal. With its Priority lines, EXT-04, REP-06 and REP-12 become too long | Tevel Schlezinger | Not set |
| After Shay's second pull request: ADR 17, question 8 says that the Posting Policy is not implemented | Tevel Schlezinger | Not set |
| Review the changes in `openspec/` (Roni), the glossary (Shay) and `verifiability.md` (Aviel) | Roni Ostrovsky, Shay Hahiashvili, Aviel Pertsovsky | Not set |
| Write the first version of the DSPy signatures and of the retry and fallback policy | Tevel Schlezinger | Not set |
| Export the session to `history/` and link it here | Tevel Schlezinger | Not set |

#### Personal reflection
- I formulated my own positions on the remaining architectural questions based on the project's requirements, alternatives, and trade-offs.
- I decided to defer decisions that do not affect the current implementation, particularly the choice of the Event Store.
- I recognized the importance of distinguishing individual positions from decisions approved by the entire team.
- I reviewed the agent's suggestions and rejected those that could compromise previously accepted requirements, particularly regarding target value exposure and schema validation.
- I learned that passing automated checks does not guarantee architectural or semantic correctness, reinforcing the importance of human supervision and independent review.

### 2026-12-28 — ADR 17 and ADR 3: documenting the approved repair decisions (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-28 |
| Start | 23:23 (Asia/Jerusalem) |
| End | 23:56 (Asia/Jerusalem) |
| Members | Tevel Schlezinger |
| Type | individual work session with Claude Code |
| Related | Issue #18; feedback F6; [ADR 3](adr/0003-repairing-a-failed-receipt.md), [ADR 17](adr/0017-shared-extractor-interface.md); follows PR #22 |

#### Planned

Goals, recorded before the work started:

- Document four team-approved decisions in ADR 17 (questions 2 to 5) and ADR 3.
- Align the related OpenSpec requirements and scenarios.
- Check ADR 3 against REP-07 and REP-08, and check whether ADR 2 fully resolves question 8 of ADR 17.

Initial repository state: branch `18-m2-build-the-ai-extraction-component-and-decide-the-open-adrs`, commit `e17c2cd`, clean working tree.

Constraints given by Tevel in the task prompt:

- Documentation and specification only. No change to Python code, dependencies or evaluation data.
- ADRs 9 and 10 stay Pending. Provider, model, fallback, the Repair Limit value, the switching rule, Candidate Value limits, thresholds and posting rules are not decided or changed.
- Conflicts and ambiguities are reported to Tevel, not resolved by the agent.
- The change plan needs Tevel's approval before any other file is changed. No commit, push, pull request or merge without explicit approval.

Planned verification:

- Review the full diff for unintended changes, and check the affected Markdown links and anchors.
- `openspec validate receiptlens-core-flow --strict`, `uv run pytest` and `uv run pyright`.


#### Blockers / Decisions

Decisions approved by the team on 2026-12-28, as communicated by Tevel. Who took part in the approval: Tevel, Roni

- Decision (Q2, outcome of a failed repair call): the current extraction result and Rule Results stay unchanged, and all Fields from the failed call are discarded. A schema-valid Extraction that was not applied does not replace the current result. The failed call counts against the shared Repair Limit. Further repair calls are allowed within the remaining budget and the applicable repair policy. A failed repair call alone gives no Review Reason and does not fail the Delivery Attempt. The failure outcomes in EXT-04 apply to the First Extraction, not to repair calls. `schema_invalid` stays a possible typed failure of a repair call, separate from the review reason.
- Decision (Q3, repair trigger, partially decided): bottom-up priority: Line Rule, then Subtotal Rule, then Total Rule. Several failing lines are processed in receipt order, from the lowest line index. After an accepted repair, the Receipt is validated again before another trigger is selected. Four cases stay open: see Remaining blockers.
- Decision (Q4, earlier values): Repair Requests contain no previously extracted values. The expected target value and the difference stay withheld.
- Decision (Q5, Baseline): no Blind Extraction with the deterministic Tesseract + regex Baseline, because repeating the same extraction does not justify using the Repair Limit.
- Decision (question 8 of ADR 17, a receipt that prints no Line Items): marked as decided. It was already settled by ADR 2, additions 2 and 3 (Shay, 2026-12-25; approved by the group on 2026-12-26), with VAL-11, VAL-12 and POL-04.

Remaining blockers (question 3 of ADR 17, open decision in REP-06):

- When a repair counts as accepted, including one that is only partially successful.
- Repeated failures of the same trigger.
- The priority among Unreadable Fields and violated rules.
- What happens when no valid trigger exists.

#### Achieved

- [x] Recorded the decisions in [ADR 3](adr/0003-repairing-a-failed-receipt.md) and [ADR 17](adr/0017-shared-extractor-interface.md): questions 2, 4, 5 and 8 decided, question 3 partially decided. Statuses are unchanged, and ADRs 9 and 10 stay Pending.
- [x] Updated REP-03, REP-06, REP-12 and EXT-04, and the related parts of the [proposal](../openspec/changes/receiptlens-core-flow/proposal.md), design and task 7.2. No task was marked as completed.
- [x] Removed the open decision marker of REP-12. REP-06 has a new one for the four open cases.
- [x] Checked ADR 3 against REP-07 and REP-08: no contradiction. It now refers to both, for the comparison with the First Extraction and for the strictest classification.
- [x] Updated the affected entries in the [glossary](glossary.md) and [verifiability.md](verifiability.md). **They need review by Shay (glossary) and Aviel (verifiability).** The changes under `openspec/` need review by Roni, their code owner.
- [x] Commit.

Verification results:

| Check | Result |
| --- | --- |
| Full diff review | Only the 11 planned documentation files and the improvement log. No Python, dependency or evaluation file changed |
| Relative Markdown links and anchors outside `history/` | None broken. The script reports one link in an earlier entry that starts with `/`; its target exists |
| `openspec validate receiptlens-core-flow --strict` | Valid |
| `uv run pytest` | 322 passed |
| `uv run pyright` | 0 errors |

Errors and deviations:

- The first strict validation failed ([E16](improvement-log.md)): REP-06, REP-12 and EXT-04 were longer than 500 characters. Their text was shortened without changing its meaning. The REP-06 marker therefore only points to ADR 17, question 3, where the open cases are listed; the proposal lists them too.
- The tests that support question 8 cover the Rule Results. The Posting Policy is not implemented yet, so no test covers its review reasons.
- Not changed, because they are outside this task: the open decision in POL-07 (unsuccessful repair, which is broader than Q2), and the places in `verifiability.md` that still call ADRs 3 and 17 Proposed.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Decide the four open trigger cases (ADR 17, question 3) | Whole team | 29.12.26 |
| Review the glossary changes | Shay Hahiashvili | 29.12.26 |
| Review the verifiability changes, and update the outdated ADR statuses there | Aviel Pertsovsky | 29.12.26 |
| Review the OpenSpec changes | Roni Ostrovsky | 29.12.26 |
| Resolve the overlap with PR #23 (markers and length of REP-06 and REP-12, journal) | Whoever merges second |29.12.26 |

#### Personal reflection
- I formulated my own positions regarding the open questions in ADR 17 and discussed them with the team before documenting the agreed decisions.
- I used the agent to update the ADRs and related specifications while ensuring that it did not make architectural decisions on our behalf.
- I deliberately left unresolved questions open rather than allowing the agent to make assumptions.
- Through an independent review of the agent's changes, I identified inconsistencies that the automated checks did not detect. This reinforced my understanding that passing automated checks does not guarantee the semantic correctness of requirements.
- I also learned the importance of coordinating changes with other team members to prevent conflicts and maintain consistency across the project.


Session export: [session](/history/ADR3-and-ADR17-feedback-fixes-tevel.md)

### 2026-12-29 — M1 Feedback Fixes: ADR 7, `eval/contract.yaml`, `verifiability.md`, and ADR 13 (#19)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 |
| Start | 11:39 (Asia/Jerusalem) |
| End | 18:52 (Asia/Jerusalem) |
| Members | Aviel Pertsovsky (absent: Roni Ostrovsky, Shay Hahiashvili, Tevel Schlezinger — individual session with Antigravity) |
| Type | individual work session with Antigravity |
| Related | Issue #19; M1 feedback F1 (journal), F2 (group decisions confirmation), F6 (ADR 7 & ADR 13), F7 (train/dev/optimizer mapping), F9 (threshold sources), F15 (ladder mapping, population & sample) |

#### Planned

- Sync `main` (PR #21, PR #22), create branch `19-m2-eval-contract-and-verifiability`, and verify `uv sync`, `pytest`, and `pyright`.
- Work through all M1 feedback fixes in Issue #19 before starting M2 contract freeze (`m2-contract`).

#### Achieved

- [x] Synced `main` (`0b85907` → `f449e5f`), created branch `19-m2-eval-contract-and-verifiability`, ran `uv sync`, `pytest` (322 passed), and `pyright` (0 errors).
- [x] **ADR 7 (F6, F7):** Updated [docs/adr/0007-dataset-split-and-thresholds.md](adr/0007-dataset-split-and-thresholds.md) and [eval/contract.yaml](../eval/contract.yaml) — primary sealed gate set to `test_official` (100, course-staff approved), `test_extended` (300) reserved/unused, `auto_post_coverage.must` raised to `0.52` to match `min_auto_posted: 52`, added full train/dev/optimizer mapping (`100` fixed seeded receipts from `dev_train` for DSPy optimizer, `400` reserve, `100` `dev_validation` clean), and added `## When to Switch`.
- [x] **`eval/contract.yaml` (F9):** Added `# source: ... | alt: ...` comments to all 17 thresholds (draft until `m2-contract` freeze).
- [x] **`docs/verifiability.md` (F15 + PR #21 sync):** Added Course Ladder Equivalent column to §2.1, added population & sample to stochastic requirement rows (`EXT-01`, `EXT-02`, `EXT-03`, `CAT-06`, `POL-09`), updated `ADR 3–7, 12, 17` statuses to `Accepted`, updated `VAL-02` scenario count (`11`), and synced §8.1/§8.3 to `test_official` / `0.52`.
- [x] **ADR 13 (F6):** Accepted [docs/adr/0013-reprocessing.md](adr/0013-reprocessing.md) (no automatic re-processing on model/prompt change; store `model_id` and `prompt_version` on every `Extraction`, `EXT-07`), with *Alternatives Considered* and *When to Switch*, and updated [docs/adr/README.md](adr/README.md).
- [ ] **Session export (F1):** Export this session into `history/` and link it here at session close.
- [ ] **PR #23 follow-ups:** Add Personal CLI Token (`REV-07`), `CLI-15`, `CLI-16` (`--dry-run`), and `REV-06` Rejection Reason to `docs/verifiability.md` once PR #23 merges.

#### Blockers / Decisions

- **Group decisions confirmation (F2) — Aviel Pertsovsky:**
  - Confirmed agreement with the 2026-12-05 decisions (two posting outcomes only, one `Expense Category` per `Receipt`, exact `Arithmetic Contract` with `Tolerance = 0`, `AP-1`–`AP-8`) and the 2026-12-25/26 accepted ADRs (`ADR 2–7, 12, 16` Python part, `ADR 17`).
  - Decision (ADR 7, 2026-12-29): `test_official` (100) as primary sealed gate (staff approved), `auto_post_coverage.must = 0.52` (staff approved), `test_extended` (300) reserved/unused, `100` fixed seeded receipts from `dev_train` for DSPy optimizer (leaving `400` in reserve and `100` `dev_validation` clean).
  - Decision (ADR 13, 2026-12-29): **Accepted** — no automatic re-processing of old `Receipt`s when the model or prompt changes.
  - Note: *The agent proposed `test_official + test_extended` (400) with `0.40` coverage and a `200`-receipt optimizer slice; Aviel Pertsovsky chose `test_official` (100) with `0.52` coverage (course-staff approved) and `100` receipts from `dev_train` so more receipts stay unseen for evaluation.*

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Write `eval/claims.md` and finalize `eval/contract.yaml` (add `wish` tier, freeze & tag `m2-contract`) | Aviel Pertsovsky | 2026-12-29 |
| Record threshold derivation ADR and create `eval/contract-changes.md` | Aviel Pertsovsky | 2026-12-29 |
| Fold in PR #23 updates to `docs/verifiability.md` once merged | Aviel Pertsovsky | 2026-12-29 |
| Export session log to `history/` and link above | Aviel Pertsovsky | 2026-12-29 |

### 2026-12-29 — Fixes from Tevel's review of PR #23 (#20)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 |
| Start | 20:10 |
| End | 21:00 |
| Members | Roni Ostrovsky, Shay Hahiashvili (absent: Tevel Schlezinger, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |

#### Planned

- Fix the three points of [Tevel's review of PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23).

#### Achieved

- [x] [ADR 15](adr/0015-duplicate-receipts.md), the core-flow design and `web-gui` say that a Reviewer can reject one of two photos of the same receipt only while it Needs Review.
- [x] GUI-05: an Unreadable Field is shown without printed text, because the Extractor schema allows text only for a read Field.
- [x] The `cli` change, the glossary and limit 4 of [ADR 5](adr/0005-reviewer-authorization.md#consequences) say that a Personal CLI Token also allows the Agent commands. The Open decisions for Tevel in the `cli` proposal are closed (task 1.1 of `cli`).
- [x] Updated the handover talk in [m2-ownership.md](m2-ownership.md). The "Handover complete" line is still blank.
- [x] `openspec validate --strict` passes for `receiptlens-core-flow`, `cli` and `web-gui`.
- [x] Session export: [history/2026-12-29-roni-m1-pr23-corrections.txt](../history/2026-12-29-roni-m1-pr23-corrections.txt)

#### Blockers / Decisions

- Decision (Tevel, 2026-12-28, in PR #23): the CLI split is as Roni proposed. `cli` owns the CLI shell and the general commands, and `agent-tools` owns the Agent commands in MCP and in the CLI. Both call the same application services.
- Decision (Tevel, 2026-12-28, in PR #23): a Reviewer can run the Agent commands with a Personal CLI Token, under the same limits as an Agent, and is recorded as the actor. Confirming, rejecting and applying a Correction stay in the GUI.
- Still open: whether a Reviewer may reject a Receipt that is already posted ([ADR 12](adr/0012-event-sourced-ledger.md#open-questions), question 2).

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review PR #23 again | Tevel Schlezinger | TODO (Tevel) |

### 2026-12-28 — Fixes from Shay's review of PR #23 (#20)

| Field | Value |
| --- | --- |
| Date | 2026-12-28 |
| Start | 22:15 (approximate) |
| End | 22:26 |
| Members | Roni Ostrovsky (absent: Tevel Schlezinger, Shay Hahiashvili, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |

#### Planned

- Fix the points of [Shay's review of PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23).

#### Achieved

- [x] Own image copy: ING-10 and [ADR 14](adr/0014-image-retention-and-privacy.md) say that every Receipt, including a Duplicate, has its own stored copy of the image.
- [x] `--dry-run`: new requirement CLI-16 for every CLI command that changes something, and a row in the parity table. Its GUI equivalent is a list of the files before the upload (GUI-14).
- [x] Small fixes: "a user" replaced in the core-flow specs, outdated text in the core-flow proposal and design, ADR 14's risk, and the four limits of ADR 5.
- [x] REV-06 requires a Rejection Reason. Glossary: Monthly Dashboard and the Rejection Reason codes (tasks 1.2 and 1.3 of `web-gui`).
- [x] `openspec validate --strict` passes for `receiptlens-core-flow`, `cli` and `web-gui`.
- [x] ADR 14 and ADR 15 say that the whole team approved them in the group chat on 2026-12-26, as Roni reported.
- [x] Session export: [history/2026-12-28-roni-m1-small fixes.md](../history/2026-12-28-roni-m1-small%20fixes.md)

#### Blockers / Decisions

- Decision (Roni, Tevel and Shay, 2026-12-26, as Shay reports in the review): every Receipt keeps its own stored copy of the image.
- The agent chose three details that Roni did not decide: the outcome name `would_create`, that a dry run sends no image and so does not run the server's checks, and the list before the upload as the GUI equivalent.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Change step 3 of [ADR 11](adr/0011-asynchronous-receipt-processing.md) to one stored image per Receipt | Tevel Schlezinger | TODO (Tevel) |
| Update the REV-06 claim and add one for CLI-16 in [verifiability.md](verifiability.md) | Aviel Pertsovsky | TODO (Aviel) |

### 2026-12-28 — Reviewers use the CLI in their own name (#20)

| Field | Value |
| --- | --- |
| Date | 2026-12-28 |
| Start | 21:47 |
| End | 21:57 |
| Members | Roni Ostrovsky (absent: Tevel Schlezinger, Shay Hahiashvili, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |

#### Planned

- Change the decision of the previous session that the CLI is an Agent interface only: what a person does in the CLI should be recorded in their own name.

#### Achieved

- [x] [cli](../openspec/changes/cli/proposal.md) change: CLI-01 accepts an Agent Token or a Personal CLI Token, and the new CLI-15 records the actor of the token. CLI-02 is unchanged in substance: no Reviewer actions in the CLI.
- [x] REV-07 requires a Reviewer's GUI login session. Its earlier wording, "an authenticated Reviewer", could have let a Personal CLI Token confirm a Receipt.
- [x] [web-gui](../openspec/changes/web-gui/proposal.md) change: parity with the CLI stays (GUI-17, CLI-14), now so that nobody needs the CLI.
- [x] Glossary entries Agent Token and Personal CLI Token (task 1.3 of `cli`).
- [x] The risk is recorded as limit 4 of [ADR 5](adr/0005-reviewer-authorization.md#consequences) and in the [cli design](../openspec/changes/cli/design.md#risks--trade-offs).
- [x] `openspec validate --strict` passes for `receiptlens-core-flow`, `cli` and `web-gui`.
- [ ] Session export in `history/` — not done: Roni exports it after the session.

#### Blockers / Decisions

- Decision (Roni): Agents and Reviewers both use the CLI, each with their own kind of token. This replaces "the CLI is an Agent interface only" in the entry below. The Decision of ADR 5 is unchanged: confirming, rejecting and applying a Correction stay in the GUI.
- Risk: an Agent that can read a Reviewer's Personal CLI Token can upload, read and export in that Reviewer's name, so the history can name the wrong actor. It cannot confirm, reject or apply a Correction. The risk is discussed in the group chat; its outcome is not recorded here yet.
- The agent chose three details that Roni did not decide: the names of the token and its settings, that the Agent Token is sent when both are configured, and the condition for going back to Agent Tokens only.
- Open decision for Tevel (due 2026-12-30): what the Agent commands of `agent-tools` do in the CLI with a Personal CLI Token, and which actor is recorded.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Record the outcome of the group chat on the risk | Roni Ostrovsky | 2026-12-30 |
| Answer on the Agent commands with a Personal CLI Token in [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23), with the CLI split | Tevel Schlezinger | 2026-12-30 |
| Add a Personal CLI Token to the refused callers of the REV-07 claim in [verifiability.md](verifiability.md), and a claim for CLI-15 | Aviel Pertsovsky | TODO (Aviel) |
| Export this session into `history/` | Roni Ostrovsky | 2026-12-29 |

### 2026-12-28 — M1 feedback F3: the `cli` and `web-gui` OpenSpec changes, and main merged into `m1_feedback_fixes` (#20)

| Field | Value |
| --- | --- |
| Date | 2026-12-28 |
| Start | 18:00 |
| End | 21:00 |
| Members | Roni Ostrovsky (absent: Tevel Schlezinger, Shay Hahiashvili, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |

#### Planned

- Read [#20](https://github.com/tevel-schlez/ReceiptLens/issues/20) and plan F3: "Write the CLI and GUI changes as separate OpenSpec changes, and validate them."
- Check the merged M2 pull requests and bring main into `m1_feedback_fixes` if they touch this work.

#### Achieved

- [x] Merged main ([#21](https://github.com/tevel-schlez/ReceiptLens/pull/21), [#22](https://github.com/tevel-schlez/ReceiptLens/pull/22)) into `m1_feedback_fixes` (commit `d28da03`). Conflicts in 8 files: the Priority lines of this branch stay; the Open decision markers of ADRs 3, 4, 5, 12 and the Event-Sourced Ledger are removed, as main removed them for the accepted ADRs (F6); Shay's new markers stay; REV-02 keeps both new scenarios; ING-08 and design.md link to the numbered ADR files of #22.
- [x] New OpenSpec change [cli](../openspec/changes/cli/proposal.md): 14 requirements (CLI-01 to CLI-14).
- [x] New OpenSpec change [web-gui](../openspec/changes/web-gui/proposal.md): 18 requirements (GUI-01 to GUI-18).
- [x] The core-flow [proposal](../openspec/changes/receiptlens-core-flow/proposal.md) and [tasks](../openspec/changes/receiptlens-core-flow/tasks.md) point to the two changes; US-A1 cites CLI-10.
- [x] `openspec validate --strict` passes for `receiptlens-core-flow`, `cli` and `web-gui`; no relative Markdown link outside `history/` is broken.
- [ ] Glossary entries Agent Token and Monthly Dashboard, the Rejection Reason code list, and the Rejection Reason in REV-06 — not done: tasks 1.3 of `cli` and 1.2 and 1.3 of `web-gui`.
- [x] Closed [ADR 14](adr/0014-image-retention-and-privacy.md) and [ADR 15](adr/0015-duplicate-receipts.md) as Accepted, from the positions in the core-flow [design.md](../openspec/changes/receiptlens-core-flow/design.md) that the group agreed to. Each file has its decision, *Alternatives considered* and *When to switch* (F6). Updated the [ADR index](adr/README.md), the README, ADR 11's Deferred list and `m1-shared-context.md`; removed the ING-10 Open decision marker (period: 90 days) and narrowed the EXT-09 marker to ADR 9.
- [ ] Commit, PR and the request to Tevel — not done: waits for Roni.

#### Blockers / Decisions

Decisions by Roni, recorded in the two proposals with their alternatives in the designs:

- Decision: the CLI is an Agent interface only, authenticated with an Agent Token. Condition: every function of the CLI is also possible in the GUI (CLI-14, GUI-17); if that fails, the decision is reopened.
- Decision: `receipts ingest` always looks up the image hash and skips an uploaded image; it takes a folder (JPEG and PNG files directly in it, no subfolders) and `--wait` (exit code 4 for a Receipt still `received` at the time limit). `receipts review list --reason` is in; a month filter is out.
- Decision: exit codes 0 to 5, a `schema_version` in every JSON result, and the Agent Token only from the environment or the configuration file.
- Decision: the GUI shows the image side by side with the Fields, without regions on the image ([ADR 17](adr/0017-shared-extractor-interface.md) has no Field positions).
- Decision: when the arithmetic does not back the total, the Reviewer confirms by entering the total.
- Decision: a Rejection Reason is one of `not_a_receipt`, `unreadable_image`, `same_receipt_twice` and `other`, with text that `other` requires.
- Decision: a Proposed Correction cannot be dismissed. The GUI upload skips uploaded images like the CLI. Each Reviewer chooses whether notifications of decisions also come by email.
- Decision: the Monthly Dashboard is Should. The front end stack and the CLI's language are left to the owner of [ADR 16](adr/0016-technology-stack.md); the session idle time is a setting of `application-api`.
- Decision (group; Roni recorded it on 2026-12-28): ADR 14 and ADR 15 are Accepted as written in the core-flow design.md of 2026-12-26: no metadata and no redaction in model requests, only providers with recorded terms, images deleted 90 days after the Receipt is decided; only an exact SHA-256 match is a Duplicate, with no warning for two photos of one receipt. The date of the group agreement, who was present, the arguments and any dissent are not recorded yet (F2).
- Open decision for Tevel (due 2026-12-30): Roni's position on the CLI split is that `cli` owns the CLI shell and `receipts ingest`, `receipts review list` and `ledger export`, and `agent-tools` owns the Agent commands in MCP and in the CLI, each with a GUI equivalent. Tevel, please answer in the PR of this change.
- The agent proposed that `cli` own every CLI command; Roni chose to split the CLI by owner with `agent-tools`.
- The agent proposed a second click to confirm a Receipt whose rules do not pass; Roni chose entering the total, because the total is the value that must be confirmed.
- The agent proposed Python in `clients/cli` and Next.js in `clients/web`; Roni left both to the owner of ADR 16.
- The agent proposed Must for the Monthly Dashboard because the brief names it; Roni chose Should, as LED-11 and LED-12 are.
- The agent chose two details that Roni did not decide: email notifications are off until a Reviewer turns them on, and an email holds counts and a link but no receipt text.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Commit the two changes, open the PR, and ask Tevel to answer on the CLI split | Roni Ostrovsky | 2026-12-29 |
| Answer on the CLI split in the PR | Tevel Schlezinger | 2026-12-30 |
| Add Agent Token, Monthly Dashboard and the Rejection Reason codes to the glossary, and the Rejection Reason to REV-06 | Roni Ostrovsky | 2026-12-30 |
| Decide the web front end and the CLI's language in ADR 16 | Owner of ADR 16 | TODO (Roni) |
| Review the spec changes of #21 that are marked "pending Roni's review" | Roni Ostrovsky | TODO (Roni) |
| Record in the journal when the group agreed to ADR 14 and ADR 15, who was present, the arguments and any dissent (F2) | Roni Ostrovsky | 2026-12-30 |
| Add the provider and model of ADR 9 to the table of recorded providers in ADR 14 | Tevel Schlezinger | with ADR 9 |

### 2026-12-28 — ADR Restructuring and Reference Alignment (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-28 |
| Start | 14:18 (Asia/Jerusalem) |
| End | 14:40 (Asia/Jerusalem) |
| Members | Tevel Schlezinger (absent: Roni Ostrovsky, Shay Hahiashvili, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |
| Related | Issue #18; M1 grader feedback F5 (ADR structure) and F1 (journal) |

#### Planned

Objectives, recorded before the work started:

- Split the combined ADR document into individual standalone ADRs.
- Resolve duplicate ADR numbering.
- Update the ADR index.
- Repair affected repository references.
- Preserve all existing decisions, statuses, alternatives, open questions and evidence.
- Preserve the architectural updates introduced by PR #21.

Initial repository state:

- Branch `18-m2-build-the-ai-extraction-component-and-decide-the-open-adrs`, commit `7c3cf33de380cd0ac08d20f029fa4e1945557857` (the merge of PR #21), clean working tree.

Constraints given by Tevel in the task prompt:

- Documentation restructuring only. No new or changed architectural decisions, statuses, thresholds, requirements or implementation; no provider, model, Repair Limit or switching-policy choice.
- The only authorised identifier change is ADR 17 for the Shared Extractor Interface, which resolves its collision with ADR 9.
- Contradictions, unclear owners or statuses, and ambiguous links are reported to Tevel, not resolved by the agent.
- No invented dates, authors, agreements, evidence or personal reflections.
- Previous journal entries, raw session exports and committed evaluation evidence stay unchanged.
- The restructuring plan needs Tevel's approval before any file is moved. No commit, push, pull request, merge or branch change without explicit approval.

Initial verification plan:

- Structure: one file per ADR, unique numbers, `NNNN-kebab-title.md` names, and an index that matches the files.
- Content: compare the original ADR text with the restructured files, including statuses, alternatives, open questions and measurements.
- References: check relative Markdown links and heading anchors, and search for the old filenames and the old ADR 9 references.
- Commands: `git status`, `git diff --check`, `git diff --stat`, `openspec validate receiptlens-core-flow --strict`, and, where practical, `uv run pytest` and `uv run pyright`.

#### Session log

- 14:18 — Session started. This entry was created before the ADR files were read or changed.
- 14:22 — Read the repository, issue #18 and PR #21, and prepared the restructuring plan. No ADR file has been changed yet.
  - PR #21 is present: `HEAD` is its merge commit.
  - Checks before any restructuring: 514 relative Markdown links outside `history/` checked, none broken; `openspec validate receiptlens-core-flow --strict` valid; `uv run pytest` 322 passed; `uv run pyright` 0 errors.
  - Found: `data/manifests/cord_v2_splits.json` names the old ADR 7 path, but [eval/contract.yaml](../eval/contract.yaml) pins the hash of that file, so changing the path would invalidate the pinned value.
  - Found: earlier journal entries contain 27 links to ADR files that will move, and this session may not modify earlier entries.
  - Integration risks: Shay's branch for the second PR of #17 and Roni's branch `m1_feedback_fixes` (#20) both contain links to the old ADR filenames.
- Tevel approved the plan with clarifications:
  - Approved: the 17-file mapping, the title format, ADR 17 for the Shared Extractor Interface, `m1-shared-context.md` as a supporting document, and the proposed reference targets.
  - Earlier journal entries: link targets may change, nothing else.
  - `cord_v2_splits.json` and its pinned hash stay unchanged, as a known exception for Aviel. The path in `eval/contract.yaml` may change.
  - Owners: `Not documented` for ADRs 1, 2 and 8, and the owners in the M2 issues for the others. The agent had offered to list Tevel for these three, or to write `Not documented`.
  - Contradictions stay unresolved and are reported.
- Deviation from the original constraints, approved by Tevel: 27 link targets in earlier entries were updated as part of this migration. A comparison with commit `7c3cf33` shows that the rest of their text is identical.
- Problem found and fixed: the migration script redirected 5 in-page links (`#open-points`, `#alternatives`) in ADRs 7, 11 and 16 to sections of the same name in ADR 1. The link check did not notice, because the targets existed. The review of the diff did. All in-page links of the five renamed files were then compared with the originals and are identical.
- 14:38 — Restructuring and checks finished. Waiting for Tevel's review.
- Tevel reviewed the report and asked for final checks before the commit: stage all changes, check the complete staged diff, and record the wrong in-page links in the improvement log.
- The wrong links are recorded as [E15](improvement-log.md). The number continues after E14, because Shay's unmerged branch already uses E5 to E14.
- 14:40 — Final checks finished and all changes staged. The commit waits for Tevel's final approval.

#### Achieved

- [x] Every ADR has its own file and a unique number (ADRs 1 to 17). ADR 17 is the Shared Extractor Interface, and ADR 9 is only the provider and model.
  - Renamed: ADRs 7, 11, 12, 16 and 17.
  - Extracted from `m1-decisions.md`: ADRs 1 to 6 and 8, and the pending ADRs 9, 10, 13, 14 and 15.
- [x] Created [m1-shared-context.md](adr/m1-shared-context.md) for the shared and historical content, and removed `m1-decisions.md` after checking that each of its 566 non-empty lines has a new place.
- [x] Rebuilt the [ADR index](adr/README.md) with the existing statuses.
- [x] Repaired 178 links and 8 plain-text paths in 21 files, not counting the index and the text extracted from the register. They include [CODEOWNERS](../.github/CODEOWNERS), the `adr` path in [eval/contract.yaml](../eval/contract.yaml) and two docstrings.
- [x] Recorded the wrong in-page links and their correction in the [improvement log](improvement-log.md) (E15).
- [ ] Commit — not done: waits for Tevel's final approval.

Verification results:

| Check | Result |
| --- | --- |
| Relative Markdown links and anchors outside `history/` | None broken |
| `openspec validate receiptlens-core-flow --strict` | Valid |
| `uv run pytest` | 322 passed |
| `uv run pyright` | 0 errors |
| `python data/fetch_cord.py --verify-manifest` | OK, manifest unchanged |
| `git diff --cached --check`, with the 13 new files staged | Clean |

#### Blockers / Decisions

- No architectural decision, status, threshold or requirement was changed.
- Known exception: the `adr` field of `data/manifests/cord_v2_splits.json` still has the old path. It has to change together with the pinned hash, under Aviel's review.
- Contradictions found and left as they are:
  - [verifiability.md](verifiability.md) calls ADRs 3 to 7, ADR 12 and the Shared Extractor Interface ADR Proposed or Pending, but they are Accepted (Aviel).
  - `design.md` says that no stack is chosen (Roni), and ADR 11 says that ADR 16 still has to decide the rest of the stack (Tevel), but ADR 16 is Accepted for the Python part.
  - "Dev" is 100 receipts in the glossary and 600 in ADR 7 (Aviel and Roni).
  - ADRs 14 and 15 are Pending here, but the unmerged branch `m1_feedback_fixes` records positions on them (Roni).
- Integration risk: the branches of Shay (second PR of #17) and Roni (#20) add links to the old filenames. Git does not report these as conflicts. In a trial merge in a separate clone, 30 links break with Shay's branch and 4 with Roni's. The improvement log will also need a manual merge with Shay's branch, because both add entries at the top.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Approve the staged changes and this entry, then commit | Tevel Schlezinger | TODO (Tevel) |
| Export the session to `history/` and link it here | Tevel Schlezinger | TODO (Tevel) |
| Update the old ADR links in the branch of the second PR | Shay Hahiashvili | TODO (Tevel) |
| Update the old ADR links in `m1_feedback_fixes` | Roni Ostrovsky | TODO (Tevel) |
| Update the ADR path in the split manifest together with the pinned hash | Aviel Pertsovsky | TODO (Tevel) |

Commit: [PR #22](https://github.com/tevel-schlez/ReceiptLens/pull/22) (merged).

Session export: [feedback fixes](/history/tevel-feedback-F5-fixes.md).

#### Reflection

- I decided to give the task of splitting the ADRs to the agent since this task simply requires following instructions and not making any decisions yourself.
- I supervised the agent's actions so that it wouldn't change any decision the team made, and so that it wouldn't change the ADRs' statuses.
- The automated checks only checked the structure of the links and not their semantic accuracy.

### 2026-12-26 — M1 feedback F4, F6, F11 and F14 in the OpenSpec change (#20)

| Field | Value |
| --- | --- |
| Date | 2026-12-26 |
| Start | 11:55 |
| End | 14:00 |
| Members | Roni Ostrovsky (absent: Tevel Schlezinger, Shay Hahiashvili, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |

#### Planned

- Fix the M1 feedback notes F4, F6, F11 and F14 of [#20](https://github.com/tevel-schlez/ReceiptLens/issues/20) in the OpenSpec change [receiptlens-core-flow](../openspec/changes/receiptlens-core-flow/proposal.md), on branch `m1_feedback_fixes`.

#### Achieved

- [x] F4: added EXT-08 (what is sent to a model provider: the image without its metadata, the versioned prompt, and the rule and Field names or categorizer input; never ids, people, Ledger data or other Receipts), EXT-09 (only providers whose terms ADR 14 records) and ING-10 (image retention). [design.md](../openspec/changes/receiptlens-core-flow/design.md) records the ADR 14 position with its alternatives and the condition for switching.
- [x] F14: ING-03 and ING-08 are now quality attribute (reliability); their unmeasured "responsiveness" moved to the new ING-11 (p95 processing latency, linked to `budget.latency_p95_seconds` in [eval/contract.yaml](../eval/contract.yaml)). VAL-09 is now quality attribute (correctness). New EXT-10: mean model cost per Receipt, linked to `budget.mean_cost_per_receipt_usd`; a call without usage data counts as `unknown`, never 0.
- [x] F11: every requirement has a MoSCoW priority (87 requirements: 73 Must, 14 Should). New "User stories" section in the [proposal](../openspec/changes/receiptlens-core-flow/proposal.md): 8 Reviewer stories, 2 Agent stories and 1 misuse case. Each acceptance criterion cites the requirement that states it, and a traceability table lists each story with its IDs and the uncovered requirements.
- [x] F6: all 15 **Open decision** markers in the specs now name an owner and a due date (2026-12-30). None was resolved, so none was removed. ADR 15 is decided in design.md, with its alternatives and the condition for switching.
- [x] Markers use a compact form, because strict validation counts the Type, Priority and Open decision lines in the 500-character requirement text. `openspec validate receiptlens-core-flow --strict` passes.
- [ ] Rest of the proposal for F6 and F11: the Priority definition table, owners in "Decisions still open", ADR 15 recorded as decided, and the sentence that says numeric targets stay out of the specs — not done: Roni writes them in the next session.
- [ ] Close task 1.2 in [tasks.md](../openspec/changes/receiptlens-core-flow/tasks.md) and add implementation tasks for ING-10, ING-11 and EXT-08 to EXT-10 — not done: the open decisions are already split by owner in #17, #18 and #20, so tasks.md stays as it is for now.
- [ ] ADR 14 and ADR 15 files with *Alternatives considered* — not done: waits for Tevel's split of `m1-decisions.md` into one file per ADR (#18, F5).
- [ ] Glossary entries for Model Provider and Image Retention Period, and the types and new IDs in [verifiability.md](verifiability.md) — not done: next session.

#### Blockers / Decisions

- Decision (Roni, ADR 14 owner): images are deleted a fixed, configured period after the Receipt is `auto_posted`, `posted` or `rejected` (proposed: 90 days); a Receipt that Needs Review keeps its image; metadata is removed before any model call; printed content is not redacted. Alternatives considered: keep images as long as the Receipt; redact before sending.
- Decision (Roni, ADR 15 owner): only an exact SHA-256 match makes a Duplicate. There is no matching of different photos and no warning when Fields match, as in the current ADRs.
- Decision (Roni): MoSCoW priorities; a story's priority is the highest priority of the requirements its criteria cite.
- Decision (Roni): Agent read access to the Review Queue and a Receipt belongs to Tevel's `agent-tools` change. The agreed scope is everything a Reviewer sees except people, and US-A1 marks the gap until then.
- The agent proposed adding the Agent read requirement (REV-11) to this change; Roni chose to leave it to the `agent-tools` change.
- The agent proposed keeping every image as long as its Receipt; Roni chose a fixed retention window.
- Blocker: the team has decided nothing since 2026-12-07, so no Open decision marker could be removed.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Finish the proposal: Priority table, owners in "Decisions still open", ADR 15 decided, numeric-targets sentence | Roni Ostrovsky | 2026-12-27 |
| Add glossary entries for Model Provider and Image Retention Period | Roni Ostrovsky | 2026-12-28 |
| Update the types of ING-03, ING-08 and VAL-09 in `verifiability.md`, and add ING-10, ING-11 and EXT-08 to EXT-10 | Roni Ostrovsky | 2026-12-28 |
| Send Roni the provider's data-retention terms (F4) | Tevel Schlezinger | 2026-12-28 |
| Set the image retention period and record the provider terms in ADR 14; write the ADR 14 and ADR 15 files | Roni Ostrovsky | 2026-12-30 |
| Write the Agent read requirement in the `agent-tools` change (scope: everything except people) | Tevel Schlezinger | 2026-12-30 |
| Decide ADR 3, ADR 4, ADR 12 and the Shared Extractor Interface ADR | Tevel Schlezinger | 2026-12-30 |
| Decide ADR 5 and ADR 6 | Shay Hahiashvili | 2026-12-30 |

Session export: [history/2026-12-26-roni-m1-feedback-f4-f6-f11-f14.md](../history/2026-12-26-roni-m1-feedback-f4-f6-f11-f14.md)

### 2026-12-25 — M2 start: decisions, predictions and project setup (#17)

| Field | Value |
| --- | --- |
| Date | 2026-12-25 |
| Start | 00:13 |
| End | (session in progress) |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |

#### Predictions

**Prediction: gold-label ceiling** (written before the run, 2026-12-25 00:31, Shay Hahiashvili). The run applies the ADR 2 rules, exact, to the CORD labels of `dev_train` (500) and of all 600 `dev` receipts.

> Prediction for dev_train (500): 450 receipts will pass. I did not split the other 50 between fail and not checkable. For all 600, that makes 540 with the known 90. That is the same pass rate as on dev_validation (90%).

**Prediction: fractional amounts, for ADR 6** (written before the run, 2026-12-25 01:24, Shay Hahiashvili). The run counts the `dev` receipts (600) whose CORD labels have at least one amount with a meaningful fractional part. Amounts such as `42000.00` are counted separately and are not part of the predicted number.

> My prediction: about 300 of the 600 dev receipts have at least one fractional amount.

### 2026-12-07 — README overview, decision summary and instructions (B3)

| Field | Value |
| --- | --- |
| Date | 2026-12-07 |
| Start | 22:42 |
| End | 22:55 |
| Members | Tevel Schlezinger (absent: Roni Ostrovsky, Shay Hahiashvili, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |

#### Planned

- Rewrite `README.md` (audit finding `B3` from the 2026-12-07 polish session): explain the project, summarise the team's decisions, and give instructions for the repository.

#### Achieved

- [x] Rewrote [README.md](../README.md) on branch `docs/readme-overview`: what ReceiptLens does, the pipeline and Receipt lifecycle, where AI is and is not used, decided / proposed / pending ADRs with links, the draft evaluation targets from [eval/contract.yaml](../eval/contract.yaml), the repository layout, instructions (dataset verification and fetch, sealed splits, the Arithmetic Contract evidence script, OpenSpec validation, contributing) and the team table.
- [x] Ran every documented command: `fetch_cord.py --verify-manifest` passes, a sealed split is refused with exit code 2, `openspec validate receiptlens-core-flow --strict` passes, and `cord_contract_check.py` reproduces 90 pass / 8 fail / 2 not checkable for the ADR 2 rules.
- [x] Checked the README wording against the glossary's Avoid lists.
- [ ] Cut the `milestone-1` submission branch and prepare the Moodle `.txt` link (`B1`) — not done: waits for this PR to merge.

#### Blockers / Decisions

- Decision (Tevel): the README states plainly that no application code exists yet and points to [tasks.md](../openspec/changes/receiptlens-core-flow/tasks.md) for the implementation plan.
- Blocker (found, not fixed): on a Linux checkout `data/manifests/cord_v2_splits.json` hashes to `11fb8a…`, but [eval/contract.yaml](../eval/contract.yaml) and [data/README.md](../data/README.md) pin `ec7805…`, the hash of the same file with CRLF line endings. Left for Aviel (data owner): add a `.gitattributes` rule or normalise line endings before hashing.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review and merge the README PR into `main` | Whole team | 2026-12-08 |
| Fix the manifest SHA-256 line-ending mismatch | Aviel Pertsovsky | 2026-12-08 |
| Cut the `milestone-1` submission branch from `main` and prepare the Moodle `.txt` link (`B1`) | Tevel Schlezinger | 2026-12-08 |

Session export: [history/2026-12-07-tevel-readme.md](../history/2026-12-07-tevel-readme.md)

### 2026-12-07 — PR #14 review, M1 compliance audit & pre-submission polish

| Field | Value |
| --- | --- |
| Date | 2026-12-07 |
| Start | 16:43 |
| End | 18:25 |
| Members | Aviel Pertsovsky (coordination with Shay Hahiashvili on PR #14; absent: Roni Ostrovsky, Tevel Schlezinger — review, audit, and polish session with Antigravity) |
| Type | review / audit / polish session with Antigravity |

#### Planned

- Review Shay Hahiashvili's stacked [PR #14](https://github.com/tevel-schlez/ReceiptLens/pull/14) (`3-m1-glossary-adr7-alignment` targeting `m1-adr7-dataset-split-and-thresholds`) and land both PR #14 and [PR #13](https://github.com/tevel-schlez/ReceiptLens/pull/13) onto `main`.
- Perform a comprehensive Milestone 1 compliance and quality audit of the entire repository against `llm-se-2027` course specifications and the official Moodle M1 instructions.
- On a new branch (`m1-final-audit-polish`) off updated `main` (`809e7f9`), fix all selected audit findings (`B2`, `M1`–`M4`, `M6`, `P1`–`P6`), export the full ADR 7 and audit/polish transcripts to `history/`, and leave `README.md` (`B3`) and the `milestone-1` submission branch (`B1`) for Tevel Schlezinger to finalize after merge.

#### Achieved

- [x] Reviewed Shay's stacked [PR #14](https://github.com/tevel-schlez/ReceiptLens/pull/14) aligning `docs/glossary.md` and `docs/domain-model.md` with ADR 7; caught two minor defects (a literal `{ADR7}` placeholder in `Total Exact Match` and the glossary Avoid word `"flag"` in `Dataset Split`). After Shay fixed both in [2060708](https://github.com/tevel-schlez/ReceiptLens/commit/2060708), merged PR #14 into `m1-adr7-dataset-split-and-thresholds` and merged [PR #13](https://github.com/tevel-schlez/ReceiptLens/pull/13) into `main` (`809e7f9`).
- [x] Completed an exhaustive Milestone 1 compliance audit across all repository documents, OpenSpec specs, ADRs, glossary, verifiability matrix, data artefacts, journal, and `history/` exports against the `llm-se-2027` course rules and Moodle M1 requirements.
- [x] Fixed `M1` & `P5` in [docs/adr/event-sourced-ledger.md](adr/0012-event-sourced-ledger.md): updated §2 and Open Question 7 to link [docs/verifiability.md §6.2](verifiability.md#62-exact-metric-definitions-failure-accounting--error-bars) and [docs/glossary.md#production-replacement-rate](glossary.md#production-replacement-rate), and replaced the stale `Provisionally Posted` reference with `Production Replacement Rate`.
- [x] Fixed `M4` in [openspec/changes/receiptlens-core-flow/proposal.md](../openspec/changes/receiptlens-core-flow/proposal.md) and [openspec/changes/receiptlens-core-flow/tasks.md](../openspec/changes/receiptlens-core-flow/tasks.md): replaced stale `(ADR 7, pending)` / `M1 gap` markers with links to the delivered ADR 7 artefacts (`docs/adr/dataset-split-and-thresholds.md`, `data/`, `eval/contract.yaml`) and noted that all 82 requirements are now mapped in `docs/verifiability.md` (PR #11).
- [x] Fixed `M3` & `P2` in [docs/glossary.md](glossary.md): added the missing `**Example:**` field under `Reviewer` and collapsed the starter entry template and example into a `<details>` block.
- [x] Fixed `P4` & `P6`: created the ADR index [docs/adr/README.md](adr/README.md) (mapping all 4 standalone ADRs and ADRs 1–16 in `m1-decisions.md` without breaking existing links) and populated [.github/CODEOWNERS](../.github/CODEOWNERS) with real team ownership mappings.
- [x] Fixed `P3` & `M2`: renamed Roni's three `history/` files to consistent kebab-case (`2026-12-02-roni-preliminary-specs.md`, `2026-12-04-roni-aligning-specs-with-reviews.md`, `2026-12-06-roni-fixes-from-pr8.md`) and added/repaired their clickable `Session export:` links in `docs/journal.md`.
- [x] Fixed `B2`, `P1`, & `P2` in [docs/journal.md](journal.md): reversed all 20 existing entries to strict newest-on-top order (`2026-12-07` → `2026-12-02`) per `AGENTS.md` and `Writing guidelines`, renamed `## Official Jorunal` to `## Official Journal`, collapsed `## Entry template` inside `<details>`, removed the fictional `Dana, Noa, Amir` example entry, and fixed the directional session-export reference on the 2026-12-03 review entry.
- [x] Fixed `M6` and added this session's export: regenerated [history/2026-12-07-aviel-adr7.md](../history/2026-12-07-aviel-adr7.md) as the complete ADR 7 session transcript (replacing the earlier summary-only export) and exported all turns since ADR 7 through this polish session into [history/2026-12-07-aviel-m1-audit-and-polish.md](../history/2026-12-07-aviel-m1-audit-and-polish.md).
- [x] Ran the full offline verification suite across all Markdown links/anchors, glossary structure, journal order, ADR 7 manifest/sealing guards, verifiability claims, and privacy/Avoid-word checks.

#### Blockers / Decisions

- Decision (Aviel Pertsovsky, coordinated with Tevel Schlezinger): left `README.md` (`B3`) and cutting the `milestone-1` submission branch + Moodle `.txt` link (`B1`) to Tevel Schlezinger so she can finalize both cleanly once this polish PR merges into `main`.
- Decision: kept existing standalone ADR filenames unchanged and added [docs/adr/README.md](adr/README.md) as a numbered index so zero cross-links break before submission.
- Decision: resolved the team-wide journal ordering note raised in PR #9 by reordering `docs/journal.md` to newest-on-top without altering teammates' substantive session records.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Commit and push `m1-final-audit-polish` and open PR to `main` for review | Aviel Pertsovsky | 2026-12-07 |
| Review and merge `m1-final-audit-polish` into `main` (merge commit) | Tevel Schlezinger / Whole team | 2026-12-07 |
| Update `README.md` navigation/overview (`B3`), cut the `milestone-1` submission branch from `main`, and prepare the Moodle `.txt` link (`B1`) | Tevel Schlezinger | 2026-12-08 |

Session export: [history/2026-12-07-aviel-m1-audit-and-polish.md](../history/2026-12-07-aviel-m1-audit-and-polish.md)

### 2026-12-07 — Review of Aviel's ADR 7 PR #13 and glossary alignment (#3)

| Field | Value |
| --- | --- |
| Date | 2026-12-07 |
| Start | 17:09 |
| End | 17:30 |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel — individual session) |
| Type | review / individual work session with Claude Code |

#### Planned

- Review Aviel's [PR #13](https://github.com/tevel-schlez/ReceiptLens/pull/13) (ADR 7) against the glossary and the domain model.
- Fix our part where ADR 7 needs it, then check the whole repository again before submission.

#### Achieved

- [x] Reviewed PR #13: no contradiction with the glossary or the domain model. Two points for our part: its precision gate counts only Auto-posted Receipts and checks the category, and it uses terms the glossary did not define.
- [x] Glossary: Auto-post Precision now counts only Auto-posted Receipts, checks the Expense Category where the team labelled it, and reports the total-only share beside it ([ec4767e](https://github.com/tevel-schlez/ReceiptLens/commit/ec4767e)).
- [x] Glossary: new entries Dataset Split, Total Exact Match and Production Replacement Rate (66 entries).
- [x] Glossary and domain model: "CORD dev" changed to "CORD validation" where it meant the 100 validation receipts; "dev" now means the ADR 7 development pool. The domain-model §10 heading was kept so the links from ADR 7, `verifiability.md` and `data/README.md` still work.
- [x] Checked all 25 docs (except `history/`): no broken link or anchor; every remaining mention of Provisionally Posted, Category Allocations or a tolerance of 1 explains that it was not adopted. Aviel's files were not changed.
- [x] Posted a comment review on [PR #13](https://github.com/tevel-schlez/ReceiptLens/pull/13) (no approval): no contradictions; both points handled on our side.
- [x] Opened [PR #14](https://github.com/tevel-schlez/ReceiptLens/pull/14) into `m1-adr7-dataset-split-and-thresholds`, reviewer Aviel. Fixed his two review points: a literal `{ADR7}` placeholder in Total Exact Match, and the Avoid word "flag" in Dataset Split ([2060708](https://github.com/tevel-schlez/ReceiptLens/commit/2060708)).
- [ ] Check that the Mermaid diagrams render on GitHub — not done: needs the merged branch.

#### Blockers / Decisions

- Decision (Shay): align the glossary to ADR 7 instead of asking Aviel to change his files.
- Decision (Shay): our PR targets Aviel's branch `m1-adr7-dataset-split-and-thresholds` (as #10 did for Roni), so #13 reaches `main` with both; merge with a merge commit, not squash.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review our PR and merge it into `m1-adr7-dataset-split-and-thresholds` | Aviel Pertsovsky | 2026-12-07 |
| Merge PR #13 into `main` (merge commit) | Whole team | 2026-12-08 |
| Cut the `milestone-1` submission branch and the `.txt` link | Whole team | 2026-12-08 |

Session export: [history/2026-12-07-shay-adr7-alignment.md](../history/2026-12-07-shay-adr7-alignment.md)

### 2026-12-07 — ADR 7: CORD v2 split manifest, checksummed fetch script & draft thresholds

| Field | Value |
| --- | --- |
| Date | 2026-12-07 |
| Start | 14:07 |
| End | 14:35 |
| Members | Aviel Pertsovsky (coordination with Shay Hahiashvili and Tevel Schlezinger via team chat; absent: Roni Ostrovsky) |
| Type | individual work session with Antigravity |

#### Planned

- Take over the remaining Milestone 1 `ADR 7` deliverable (approved by Shay Hahiashvili) on a dedicated branch off updated `main` (`9922557`, after PR #11 and PR #12 merged).
- Create the deterministic offline CORD v2 split manifest (`data/manifests/cord_v2_splits.json`), stdlib-only checksummed fetch script with mechanical sealing guards (`data/fetch_cord.py`), and dataset datasheet (`data/README.md`).
- Write standalone [docs/adr/dataset-split-and-thresholds.md](adr/0007-dataset-split-and-thresholds.md) and commit the draft thresholds-as-code contract in [eval/contract.yaml](../eval/contract.yaml).
- Align [docs/adr/m1-decisions.md](adr/README.md), [docs/verifiability.md](verifiability.md) (including Tevel's optional PR #11 note on `Tax Treatment` slices), [docs/domain-model.md](domain-model.md) §10, and `.gitignore`.
- Run offline verification checks (manifest integrity, sealing guard, SHA-256 parity, 148 relative links/anchors, and glossary Avoid-word scan).

#### Achieved

- [x] Created deterministic CORD v2 split manifest [data/manifests/cord_v2_splits.json](../data/manifests/cord_v2_splits.json) (`seed = 202701`, `splits_sha256 = 1ab7996de6565ef1bf213a3bce55e03c2e4510640321c7646d7309a82e5bef7f`, `manifest_sha256 = ec780597ae93aa7c1b16141a81643bfdb40fb5782c373cbe23684e4496943062`): `dev_validation` (100) + `dev_train` (500) = 600 `dev`, `ci_slice` (30 ⊂ `dev_validation`), sealed `test_official` (100), and sealed `test_extended` (300 disjoint from `dev_train`).
- [x] Wrote stdlib-only [data/fetch_cord.py](../data/fetch_cord.py) with offline `--verify-manifest`, SHA-256 verification/pinning (`--record-checksums`), and a mechanical sealing guard that refuses `test_official` / `test_extended` (exit code 2) without `--i-confirm-unseal-test-for-m2`.
- [x] Wrote dataset datasheet [data/README.md](../data/README.md) (source, CC BY 4.0 licence, sampling, known limitations, label provenance, usage, and errata policy) and added `data/raw/` to `.gitignore`.
- [x] Authored standalone [docs/adr/dataset-split-and-thresholds.md](adr/0007-dataset-split-and-thresholds.md) (`Proposed`) and committed draft [eval/contract.yaml](../eval/contract.yaml) (`0.1-draft`) with one-sided 95% Wilson lower bound (`wilson95_lower_one_sided`, $z = 1.645$, `min_auto_posted: 52`), `slice_floor` (`min_auto_posted: 25`, `below_min_status: insufficient_evidence`), and `on_fail_tax_treatment: block_release` (incorporating Tevel's PR #11 approval note).
- [x] Aligned [docs/adr/m1-decisions.md](adr/README.md) (ADR 7 summary & links), [docs/verifiability.md](verifiability.md) (§1.2, §8.1, §8.3, §9.2, References), and [docs/domain-model.md](domain-model.md) (§10 clarifying `dev_validation` inside the 600-receipt `dev` pool).
- [x] Verified offline: `--verify-manifest` passes, sealing guards exit `2` on both `test_official` and `test_extended`, SHA-256 parity passes across `eval/contract.yaml`, `data/README.md`, and `docs/verifiability.md`, 148/148 relative links and anchors resolve across all 5 Markdown files (0 broken), and 0 glossary Avoid-word hits in the new files.
- [x] Exported this session to [history/2026-12-07-aviel-adr7.md](../history/2026-12-07-aviel-adr7.md).

#### Blockers / Decisions

- Decision (Aviel Pertsovsky, proposed in ADR 7): keep Milestone 1 manifest and verification offline (`payload_sha256: null`, `pending_online_fetch`); pin upstream payload checksums on the first trusted online `dev` fetch in Milestone 2 while keeping `test_official` and `test_extended` strictly sealed.
- Decision (Aviel Pertsovsky, aligned with Tevel's PR #11 note): for `slice_floor` (`n >= 25`), a failing `Repair Source` may be disabled (`REP-02`), whereas a failing `Tax Treatment` blocks release (`block_release`) until an OpenSpec change is proposed.
- Open (carried to Milestone 2 / course staff): confirm with course staff whether `test_extended` (300 held-out `train` receipts) may be sealed alongside `test_official` for the `Auto-post Precision` gate.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Commit on `m1-adr7-dataset-split-and-thresholds`, push, and open ADR 7 PR to `main` with Tevel, Shay, and Roni as reviewers | Aviel Pertsovsky | 2026-12-07 |
| Review and merge ADR 7 PR into `main` (merge commit) | Tevel Schlezinger / Whole team | 2026-12-07 |
| Polish `README.md` and cut the `milestone-1` submission branch from `main` | Tevel Schlezinger / Whole team | 2026-12-08 |

Session export: [history/2026-12-07-aviel-adr7.md](../history/2026-12-07-aviel-adr7.md)

### 2026-12-07 — Review PR #11 and fix the notes for #2 from PR #9

| Field | Value |
| --- | --- |
| Date | 2026-12-07 |
| Start | 13:03 |
| End | 13:56 |
| Members | Tevel Schlezinger (absent: Shay Hahiashvili, Roni Ostrovsky, Aviel — individual session) |
| Type | review / individual work session with Claude Code |

#### Planned

- Review Aviel's [PR #11](https://github.com/tevel-schlez/ReceiptLens/pull/11) (`docs/verifiability.md`, #4) against the OpenSpec change, the glossary, the domain model and the ADRs.
- Fix the notes for #2 that Roni listed in [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9) (journal entry of 2026-12-06): the Shared Extractor and Event-Sourced Ledger ADRs, `README.md`, and the history links in Tevel's journal entries.

#### Achieved

- [x] Reviewed [PR #11](https://github.com/tevel-schlez/ReceiptLens/pull/11) and posted the review as a comment review (13:22):
  - checked mechanically against `main` after PRs #9 and #10: all 82 requirement IDs mapped; AP-1 to AP-8 and the 16 Review Reasons match the glossary; all relative links and anchors in `verifiability.md` resolve; the POL-09 fixture and the CORD numbers (53/100, 90/100) match; no secrets in the history export;
  - one note that affects a decision: with a 100-receipt `test`, the Must gate "95% lower bound of Auto-post Precision ≥ 0.95" needs 0 errors and at least 52 Auto-posted Receipts (one-sided Wilson), or 73 (two-sided), and the document does not say which bound;
  - wording notes: `missing_date` described as present in every Decision Record (POL-07 says otherwise); `first_extraction` and `none` used as Repair Source and Repair Classification values; six requirement types shortened although §3 says "verbatim"; "flag" and "retry" (Avoid words); `tsc --strict` with no TypeScript part decided.
- [x] Re-reviewed PR #11 after Aviel's fixes:
  - 6fe3d76 fixes all six notes. The gate now uses the one-sided Wilson bound, states the minimums (52 Auto-posted with 0 errors, 87 with 1), and proposes `test-official` + `test-extended` as input to ADR 7;
  - asked on the PR (13:48) how `slice_floor` affects release, since a slice needs at least 25 Auto-posted Receipts to reach 0.90;
  - e54998b answers it: slices with n ≥ 25 block release unless their path is disabled; smaller slices are reported as `insufficient_evidence` and do not block. The 25-Receipt minimum was checked (24/24 gives 0.8987, 25/25 gives 0.9023).
- [x] Approved [PR #11](https://github.com/tevel-schlez/ReceiptLens/pull/11) (13:55), with an optional note: turning off a failing Repair Source is allowed by REP-02, but routing a Tax Treatment to Needs Review has no requirement (AP-1 to AP-8 and POL-03 to POL-06 have no Tax Treatment condition), so it needs an OpenSpec change or should be dropped.
- [x] [shared-extractor-interface.md](adr/0017-shared-extractor-interface.md): §5 and Open Question 1 now record "a Baseline miss is Unreadable" as the group decision of 2026-12-05 (EXT-03); the Context notes that AP-8 decided part of ADR 3. Open Question 1 stays in the list, so items 2 to 8 keep their numbers. "illegible", an Avoid word of the Unreadable entry, was replaced in §5 and in the Alternatives table.
- [x] [event-sourced-ledger.md](adr/0012-event-sourced-ledger.md): the LED-10 and REV-06 notes were already fixed by Shay in 3a4a693. The last Open Question, left numbered 10 by that fix, is now 8. Nothing refers to it.
- [x] `README.md`: "flags discrepancies for human review" is now "sends every Receipt it cannot post automatically to human review".
- [x] History: commit ab5ed4f had overwritten `history/2026-12-04-to-05-tevel-issue2.md` (6,289 lines, sections 1–3) with the export of the 2026-12-05 16:04 session. That export is now [history/2026-12-05-tevel-pr7-review.md](../history/2026-12-05-tevel-pr7-review.md), and the consolidated file is restored from 1f5af24, so the section anchors in the journal resolve again.
- [x] Journal: Tevel's 2026-12-04 and 2026-12-05 entries no longer link to the three history files merged in 1f5af24; they name the files as plain text and point to the consolidated history. No other entry was changed.
- [x] Committed and pushed these fixes to `2-m1-align-adrs-after-pr9`.
- [x] Opened [PR #12](https://github.com/tevel-schlez/ReceiptLens/pull/12) for these fixes (part of #2).

#### Blockers / Decisions

- Decision (Tevel): the PR #9 notes for #2 are fixed on a new branch, `2-m1-align-adrs-after-pr9`, because the #2 branch was already merged in PR #7.
- Decision (Tevel): the review of PR #11 does not block M1. The Auto-post Precision gate should be settled before ADR 7 freezes the thresholds.
- Decision (Tevel): no existing journal entry is edited or moved; new entries are appended at the end, as the journal has been kept so far.
- Open: Event-Sourced Ledger ADR Open Question 7 still says `docs/verifiability.md` is empty. Update it to point to `verifiability.md` §6.2 once PR #11 merges.
- Coordination: this branch and PR #11 both append to `docs/journal.md`. Whichever merges second must keep both entries.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Get [PR #12](https://github.com/tevel-schlez/ReceiptLens/pull/12) reviewed and merged | Whole team | 2026-12-08 |
| Merge [PR #11](https://github.com/tevel-schlez/ReceiptLens/pull/11), keeping both sides of the journal conflict with PR #12 | Aviel | 2026-12-08 |
| Decide whether a failing Tax Treatment slice may be routed to Needs Review (needs an OpenSpec change), together with ADR 7 | Whole team | 2026-12-08 |
| Point Event-Sourced Ledger ADR Open Question 7 to `verifiability.md` §6.2 after PR #11 merges | Tevel Schlezinger | 2026-12-08 |

Session export: [history/2026-12-07-tevel-pr11-review-pr9-fixes.md](../history/2026-12-07-tevel-pr11-review-pr9-fixes.md)

### 2026-12-07 — Address PR review comments on `docs/verifiability.md` (#4)

| Field | Value |
| --- | --- |
| Date | 2026-12-07 |
| Start | 13:06 |
| End | 13:55 |
| Members | Aviel Pertsovsky (absent: Shay Hahiashvili, Roni Ostrovsky, Tevel Schlezinger — review follow-up session with Antigravity) |
| Type | review follow-up with Antigravity |

#### Planned

- Finish merging `origin/main` (after approving and merging [PR #10](https://github.com/tevel-schlez/ReceiptLens/pull/10) and [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9)), push branch `#4`, and open [PR #11](https://github.com/tevel-schlez/ReceiptLens/pull/11) for [Issue #4](https://github.com/tevel-schlez/ReceiptLens/issues/4).
- Verify M1 submission branch details and confirm CORD v2 Field-level F1 and Total Exact Match coverage for Issue #4.
- Address every review comment from Tevel Schlezinger on [PR #11](https://github.com/tevel-schlez/ReceiptLens/pull/11) (initial 6 notes plus follow-up comment on `slice_floor` release behavior) in [docs/verifiability.md](verifiability.md), re-run automated verification checks, and update [history/2026-12-06-aviel-issue4.md](../history/2026-12-06-aviel-issue4.md).

#### Achieved

- [x] Approved and merged [PR #10](https://github.com/tevel-schlez/ReceiptLens/pull/10) into `roni/specs` and [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9) into `main`, synced `origin/main` cleanly into branch `4-m1-map-requirements-to-verification-methods-and-define-hook-evaluation`, pushed, and opened [PR #11](https://github.com/tevel-schlez/ReceiptLens/pull/11).
- [x] Addressed all 6 review notes from Tevel Schlezinger in [docs/verifiability.md](verifiability.md):
  - **Note 1 (`Auto-post Precision` `Must` gate, §6.2, §8.1, §8.3):** specified the **one-sided 95% Wilson lower bound** ($z = 1.645$, `wilson95_lower_one_sided`), documented the exact minimum sample size ($N \ge 52$ `Auto-posted` Receipts with 0 errors; $N \ge 87$ with 1 error), and recorded an explicit proposal as input to `ADR 7`: run the gate on `test-official` + `test-extended` combined (up to 400 sealed receipts) if course staff approve `test-extended`, with an explicit fallback on 100-receipt `test-official` stated as 0 errors on $N \ge 52$ `Auto-posted` Receipts.
  - **Note 2 (`missing_date`, §4.1):** aligned wording with `POL-07` and `POL-08` ("date validity is stored in every `Decision Record` (`POL-08`); the `missing_date` reason is added only when the `Receipt` is in the `Review Queue` for another reason (`POL-07`)").
  - **Note 3 (Slice labels vs. defined enum values, §6.2, §7.2):** renamed the unrepaired slice to **First Extraction only (no repair)** / **no repair** instead of listing `first_extraction` or `none` as `Repair Source` / `Repair Classification` enum values (keeping `attempt_type = first_extraction` as an OpenTelemetry span attribute in §7.3).
  - **Note 4 (Spec type wording, §3 intro):** clarified that requirement IDs match the spec files verbatim and requirement types match with constraint explanations shortened in the tables.
  - **Note 5 (Glossary Avoid words):** replaced `flag` with `indicator` (`VAL-13`, `POL-08`), and replaced `retry` alone with spec terms (`second try` in `REP-02`, `requested again` / `another try` in `CAT-02`, `runs again` / `repeated posting runs` in `LED-04` and §5.2, `repeated command` in `LED-16`).
  - **Note 6 (`tsc --strict`, §2.1):** qualified as `(if a TypeScript UI is added, ADR 16)`.
- [x] Addressed Tevel's follow-up comment on [PR #11](https://github.com/tevel-schlez/ReceiptLens/pull/11#issuecomment-7481066749) (`slice_floor` in §8.1 & §8.3): specified `min_auto_posted: 25` (below 25, even 0 errors cannot reach 0.90 under `wilson95_lower_one_sided`), made slices with $n \ge 25$ release-blocking (`block_or_disable_slice`), and defined slices with $n < 25$ as **`insufficient_evidence`** (reporting `k/n` and bound, non-blocking for release, with manual inspection required if ≥ 1 error occurs).
- [x] Re-ran automated verification checks on `docs/verifiability.md` (82/82 requirements, 8/8 `AP-1`–`AP-8`, 9/9 `INV-1`–`INV-9`, 16/16 `Review Reason`s, 49/49 relative links/anchors, 0 unintended Avoid terms) and appended this follow-up session to [history/2026-12-06-aviel-issue4.md](../history/2026-12-06-aviel-issue4.md).

#### Blockers / Decisions

- Decision (Aviel Pertsovsky, proposed input to `ADR 7`): use the one-sided 95% Wilson lower bound (`wilson95_lower_one_sided >= 0.95`, $z = 1.645$) evaluated on `test-official` + `test-extended` combined if approved by course staff, falling back to `0 errors on N >= 52 Auto-posted Receipts` on `test-official` alone.
- Decision (Aviel Pertsovsky, proposed input to `ADR 7`): `slice_floor` (`wilson95_lower_one_sided >= 0.90`) is release-blocking (`block_or_disable_slice`) for slices with $n \ge 25$ `Auto-posted` Receipts; slices with $n < 25$ are reported as `insufficient_evidence` (non-blocking for release, with manual inspection if ≥ 1 error is observed).
- Coordination (merge note): Tevel's branch for the PR #9 follow-up notes also appends to `docs/journal.md` and fixes older history links; whichever PR merges second will resolve the journal conflict by keeping both sides.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Commit and push review fixes, reply to Tevel's 6 review notes on the PR | Aviel Pertsovsky | 2026-12-07 |
| Approve and merge Issue #4 PR into `main` (merge commit) | Tevel Schlezinger / Whole team | 2026-12-07 |
| Freeze `ADR 7` thresholds (incorporating Note 1 input), finish PR #9 follow-up notes, and cut the M1 submission branch from `main` | Whole team | 2026-12-07 |

Session export: [history/2026-12-06-aviel-issue4.md](../history/2026-12-06-aviel-issue4.md)

### 2026-12-07 — PR #10 / PR #9 merge coordination, ADR 7 scope split & full Issue #4 session export (#4)

| Field | Value |
| --- | --- |
| Date | 2026-12-07 |
| Start | 10:07 |
| End | 12:15 |
| Members | Aviel Pertsovsky (coordination with Shay Hahiashvili via team chat; absent: Roni Ostrovsky, Tevel Schlezinger) |
| Type | review / individual work session with Antigravity |

#### Planned

- Coordinate remaining M1 deliverables before the 2026-12-08 deadline with Shay Hahiashvili (`ADR 7`, Tevel's PR #9 follow-up notes, and Issue #4).
- Review and merge [PR #10](https://github.com/tevel-schlez/ReceiptLens/pull/10) into `roni/specs` and [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9) into `main` (merge commits, not squash) so Shay does not self-approve PR #10 and Issue #4 can target an up-to-date `main`.
- Update [docs/verifiability.md](verifiability.md) and [docs/journal.md](journal.md) for author-name consistency (`Aviel Pertsovsky`) and `ADR 7` ownership, and export the complete multi-day session transcript into [history/2026-12-06-aviel-issue4.md](../history/2026-12-06-aviel-issue4.md).
- Commit only Issue #4 files (leaving `ADR 7` files untouched to avoid merge conflicts with Shay) and open the Pull Request for [Issue #4](https://github.com/tevel-schlez/ReceiptLens/issues/4).

#### Achieved

- [x] Agreed with Shay Hahiashvili on M1 split of remaining work: Shay owns closing `ADR 7` (dataset split manifest, checksummed CORD fetch script with `test` sealed, and finalized initial thresholds) in a separate PR; Aviel Pertsovsky commits only Issue #4 deliverables (`docs/verifiability.md`, `docs/journal.md`, `history/2026-12-06-aviel-issue4.md`) to prevent merge conflicts.
- [x] Agreed to review and merge [PR #10](https://github.com/tevel-schlez/ReceiptLens/pull/10) (`3-m1-category-list-followup` → `roni/specs`) and [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9) (`roni/specs` → `main`) using merge commits so PR #10 is peer-approved rather than self-approved by Shay.
- [x] Updated [docs/verifiability.md](verifiability.md) and [docs/journal.md](journal.md) to use `Aviel Pertsovsky` consistently and reflect Shay's ownership of `ADR 7` (§1.2, §9.2).
- [x] Generated the complete exported session transcript in [history/2026-12-06-aviel-issue4.md](../history/2026-12-06-aviel-issue4.md) from the Antigravity conversation log (matching the format and thoroughness of teammates' `history/` exports, with personal phone numbers redacted).
- [x] Re-ran automated checks on `docs/verifiability.md` and `docs/journal.md`: 82/82 OpenSpec requirements, 8/8 `AP-1`–`AP-8`, 9/9 `INV-1`–`INV-9`, 16/16 `Review Reason`s, 0 unintended glossary Avoid terms, and 100% valid relative links and anchors.
- [ ] Merge PR #10 and PR #9 on GitHub, sync `main` into branch `#4`, and open PR (`Closes #4`) — ready to execute immediately after this commit.

#### Blockers / Decisions

- Decision (team chat, 2026-12-07): Shay Hahiashvili takes ownership of `ADR 7` (split manifest, checksummed CORD download script, initial thresholds). Aviel Pertsovsky keeps §8 of `docs/verifiability.md` as draft Planguage input to `ADR 7` and does not commit `ADR 7` files in PR `#4`, avoiding merge conflicts.
- Decision (team chat, 2026-12-07): Aviel Pertsovsky reviews and merges PR #10 → `roni/specs` and PR #9 → `main` via **Create a merge commit** (not squash) so every teammate's commits stay attributed and no author self-approves a PR.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Approve & merge PR #10 into `roni/specs`, then approve & merge PR #9 into `main` (merge commit) | Aviel Pertsovsky | 2026-12-07 |
| Merge updated `origin/main` into `#4` branch, push, and open PR (`Closes #4`) with Shay, Roni, and Tevel as reviewers | Aviel Pertsovsky | 2026-12-07 |
| Review and merge Issue #4 PR into `main` | Shay Hahiashvili, Roni Ostrovsky, Tevel Schlezinger | 2026-12-07 |
| Deliver `ADR 7` (dataset split manifest, checksummed CORD script, initial thresholds) | Shay Hahiashvili | 2026-12-07 |
| Address Roni's PR #9 notes on Tevel's ADRs, README, and journal links; prepare M1 submission branch | Whole team | 2026-12-07 |

Session export: [history/2026-12-06-aviel-issue4.md](../history/2026-12-06-aviel-issue4.md)

### 2026-12-06 — Verification & evaluation plan in `docs/verifiability.md` (#4)

| Field | Value |
| --- | --- |
| Date | 2026-12-06 |
| Start | 19:24 |
| End | 23:59 |
| Members | Aviel Pertsovsky (absent: Shay Hahiashvili, Roni Ostrovsky, Tevel Schlezinger — individual session) |
| Type | individual work session with Antigravity |

#### Planned

- Sync branch `4-m1-map-requirements-to-verification-methods-and-define-hook-evaluation` with the latest aligned specs, glossary, domain model, and ADRs ([PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9) and [PR #10](https://github.com/tevel-schlez/ReceiptLens/pull/10), commit `08ed599`).
- Review all 8 OpenSpec capability specs (82 requirements), [domain-model.md](domain-model.md), [glossary.md](glossary.md), all four ADR files in `docs/adr/`, [cord_contract_check.py](analysis/cord_contract_check.py), and the course evaluation and verification notes.
- Author [docs/verifiability.md](verifiability.md) for [Issue #4](https://github.com/tevel-schlez/ReceiptLens/issues/4): verification ladder and layered CI policy, full requirement-to-verification mapping, `AP-1`–`AP-8` and `INV-1`–`INV-9` cross-walks, `Arithmetic Contract` and bounded `Repair Loop` verification, CORD v2 evaluation and `Baseline` comparison, 4-arm architectural hook experiment, and draft Planguage threshold contracts.
- Run automated checks for requirement coverage, glossary Avoid terms, and relative link/anchor integrity.

#### Achieved

- [x] Synced branch `4-m1-map-requirements-to-verification-methods-and-define-hook-evaluation` to commit `08ed599` (all 2026-12-05/06 group decisions: two posting outcomes only, one `Expense Category` per `Receipt`, exact comparison in the `Arithmetic Contract`, `AP-1`–`AP-8`, 16 `Review Reason`s, 82 OpenSpec requirements).
- [x] Authored [docs/verifiability.md](verifiability.md) (§1–§9):
  - §1–§2: five-part validated claim framework, verification ladder (`L0`–`L5`, PBT, MBT, runtime contracts, replay cassettes, live statistical evaluation, targeted/red-team suites, human-in-the-loop), layered CI diagram, and non-determinism rules (dated snapshots, no retry-until-green, `CODEOWNERS` protection on `tests/acceptance/`).
  - §3: complete requirement-to-verification traceability matrix covering all **82** OpenSpec requirements (`ING-01`–`ING-09`, `EXT-01`–`EXT-07`, `VAL-01`–`VAL-13`, `REP-01`–`REP-12`, `CAT-01`–`CAT-07`, `POL-01`–`POL-09`, `REV-01`–`REV-10`, `LED-01`–`LED-12`, `LED-14`–`LED-16`), marking every open ADR dependency.
  - §4: cross-walk tables for `AP-1`–`AP-8` (and all 16 `Review Reason`s), `INV-1`–`INV-9`, and generative PBT/MBT properties.
  - §5: deterministic verification design for the `Arithmetic Contract` (`VAL-07`–`VAL-13`, citing the 90/100 CORD `dev` upper bound) and bounded `Repair Loop` (`REP-01`–`REP-12`, `REP-06` no-target-leakage payload inspection, three separate limits across `Delivery Attempt` crashes).
  - §6: CORD v2 evaluation protocol (Field-level F1 with `Not Extracted` as miss, Total Exact Match, TED accuracy, labelled `Auto-post Precision` separated from production replacement rate to answer Event-Sourced Ledger ADR Q7, `Auto-post Coverage`, `Baseline` comparison, dual-human Cohen's κ on ≥ 100 receipts, SROIE/team OOD slice, and L4 red-team prompt-injection & smudged-subtotal suites).
  - §7: 4-arm paired architectural hook experiment (Repair Off, Repair Attempts Only, Blind Extractions Only, Combined under one shared `Repair Limit`), McNemar's test and paired bootstrap CIs, broken-item ($c$) inspection, stratified precision by `Repair Source` / `Repair Classification` / `Tax Treatment`, OpenTelemetry token/cost/latency accounting (timed-out unknown usage recorded as `unknown`, not `0`), and `dev` `Repair Limit` sweep for `ADR 10`.
  - §8–§9: draft Planguage threshold contracts, three-state CI gating policy, `eval/contract.yaml` blueprint (input to `ADR 7`), M2 test directory blueprint, and open verification dependencies register.
- [x] Automated verification pass on `docs/verifiability.md`: 82/82 OpenSpec requirements present, 8/8 `AP-1`–`AP-8`, 9/9 `INV-1`–`INV-9`, 16/16 `Review Reason`s, 49/49 relative links and anchors resolved (0 broken), and 0 unintended glossary Avoid terms (caught and replaced 2 hits: `reference model` and `benchmark`).
- [ ] Open PR to `main` — held until [PR #10](https://github.com/tevel-schlez/ReceiptLens/pull/10) → [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9) merge into `main` so the PR diff isolates Issue #4 cleanly.

#### Blockers / Decisions

- Decision (Aviel Pertsovsky, proposed for #4): distinguish labelled `Auto-post Precision` (ground truth total + `Expense Category`, per glossary) from production replacement rate (share of `auto_posted` receipts later replaced by a `Correction`), reporting the latter separately as a live drift indicator (addresses Event-Sourced Ledger ADR Open Question 7).
- Decision (Aviel Pertsovsky, proposed for #4): adopt layered CI (`L0`–`L5`) with replay cassettes on every PR, three-state statistical gates (upper-bound for PRs, lower-bound for releases), and zero retry-until-green for stochastic checks.
- Coordination: open PR for #4 once PR #10 and PR #9 merge into `main` (with a merge commit).

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review and merge PR #10 into `roni/specs` and PR #9 into `main` (merge commit) | Aviel Pertsovsky | 2026-12-07 |
| Export full session transcript to `history/2026-12-06-aviel-issue4.md`, merge `main`, and open PR (`Closes #4`) | Aviel Pertsovsky | 2026-12-07 |

Session export: [history/2026-12-06-aviel-issue4.md](../history/2026-12-06-aviel-issue4.md)

### 2026-12-06 — Check of PR #9, fixes for #3 and the ledger ADR, M1 gap list (#3)

| Field | Value |
| --- | --- |
| Date | 2026-12-06 |
| Start | 11:54 |
| End | 12:20 |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel — individual session) |
| Type | review / individual work session with Claude Code |

#### Planned

- Check Roni's [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9), which closed and supersedes our PR #8, and fix what it asks of #3.
- List what M1 still needs before the 12-08 submission.

#### Achieved

- [x] Verified that #9 contains every commit of #8 unchanged (up to 85d9e89) and changes none of our files. Cross-checked its specs against the glossary: every cited requirement exists, all 16 review reasons are used, and no Provisionally Posted, Category Allocations or `uncategorized` remain.
- [x] Glossary Expense Category, domain-model Q6 and §8: the category list (ADR 8, CAT-01) and the mixed-Receipt rule (CAT-06) are decided (commit c564db1).
- [x] Event-Sourced Ledger ADR: fixed two Open Question references and the 1–5, 8, 9 numbering left by our earlier alignment (8047d02); LED-10 and REV-06 notes match #9 (a rejection appends no Ledger Entry); rejection of a posted Receipt stays conditional on its Open Question 2 (commit 3a4a693).
- [x] Opened [PR #10](https://github.com/tevel-schlez/ReceiptLens/pull/10) into `roni/specs`, so both fixes merge with #9.
- [x] Compared the lecturer's M1 list (Project Topics §1.3) with the repo and sent the group what is left.

#### Blockers / Decisions

- Decision: fixes for #9 go as a PR into `roni/specs`, not as a new PR into `main`.
- Decision: #9 should be merged with a merge commit, not squashed, so each member's commits stay attributed.
- Blocker: M1 gaps without an owner: ADR 7 (dataset split manifest, checksummed fetch script with `test` sealed, draft thresholds), the submission branch and `.txt` link (Tevel unavailable), and Tevel's three small notes from #9. `docs/verifiability.md` (Aviel) is still empty.
- Note: baseline results are an M2 deliverable; M1 only needs the baseline defined, which it is.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Merge #10 into `roni/specs` | Roni Ostrovsky | 2026-12-06 |
| Review #9 and merge it into `main` with a merge commit | Whole team | 2026-12-07 |
| Agree owners for ADR 7, the submission branch and Tevel's notes | Whole team | 2026-12-06 |
| `docs/verifiability.md` | Aviel | 2026-12-07 |
| Update "dev" in the domain model and glossary once ADR 7 fixes the split | Shay Hahiashvili | after ADR 7 |

Session export: [history/2026-12-06-shay-pr9-check.md](../history/2026-12-06-shay-pr9-check.md)

### 2026-12-06 — Align the OpenSpec change and ADRs with the 2026-12-05 group decisions (#1)

| Field | Value |
| --- | --- |
| Date | 2026-12-06 |
| Start | 10:56 |
| End | 11:20 |
| Members | Roni Ostrovsky (absent: Shay Hahiashvili, Tevel Schlezinger, Aviel — individual session) |
| Type | individual work session with Claude Code |

#### Planned

- Check the whole repository for contradictions with the decisions and with the review comments on PRs #5 to #8.
- Merge Shay's [PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8) branch into `roni/specs`.
- Apply Shay's list of spec changes after the 2026-12-05 group decisions: two outcomes, one Expense Category per Receipt, no "Open decision" markers for ADRs 1, 2 and 8.

#### Achieved

- [x] Merged `3-m1-glossary-domain-model-follow-up` (PR #8) into `roni/specs` (fast-forward to 85d9e89).
- [x] Removed Provisionally Posted from LED-02, LED-03, LED-13 (requirement removed), REV-01, REV-05, REV-06, POL-02, POL-03, POL-06 and POL-09. POL-06 now lists its conditions as Needs Review reasons (`line_rule_failed`, `repaired_amount`, `inconsistent_separators`, `no_category`), as in the glossary.
- [x] One Expense Category per Receipt in CAT-01, CAT-02, CAT-05, CAT-06, LED-05, LED-07, LED-09, LED-10 and POL-07. `uncategorized` is gone: a Receipt without a valid category Needs Review with `no_category`. CAT-06 is now the mixed-Receipt rule; REV-05 refuses to confirm a Receipt without a category (LED-07).
- [x] Removed every "Open decision" marker for ADRs 1, 2 and 8 (VAL-07 to VAL-13, POL-02 to POL-06, POL-09, REP-01, REP-08, CAT, LED and REV).
- [x] proposal.md and design.md: two outcomes, no Category Allocations; the "Decisions still open" table keeps only the open ADRs; the ADR 2 pass rate from `domain-model.md` §10 is cited.
- [x] tasks.md: 1.1 and 1.3 marked done (§10 measurement, PR #8); 4.3 and 9.2 removed; 1.2 lists only the decisions still open.
- [x] [m1-decisions.md](adr/README.md): ADR 2 Decided (two outcomes, exact comparison) with its measurement; ADR 1 Not adopted; ADR 8 rewritten for one category per Receipt with the final list. ADRs 3, 5, 6, 7 and 12 no longer route anything to Provisionally Posted or allocations. The per-item category question for course staff was dropped.
- [x] `openspec validate receiptlens-core-flow --strict` passes.
- [x] Journal: "Tzohar" changed to "Aviel" in two of Roni's entries (Shay's request).
- [x] Repository check against the decisions and the review comments of PRs #5 to #8. Fixed in Roni's files:
  - m1-decisions: ADR 3 and ADR 6 statuses say which parts are decided (AP-8; AP-6 and AP-7); the zero or negative total follows VAL-05; the rupiah open point no longer waits for conflict 5;
  - EXT-03 has a scenario for the group decision that a Baseline miss is Unreadable;
  - proposal.md: the "Decisions still open" table now lists LED-09, LED-16 and REP-12; the glossary note describes PR #8; VAL-02's marker no longer cites conflict 5; task 1.2 no longer lists the resolved conflict 9;
  - the mixed-Receipt rule says "highest sum of line amounts" instead of "share", an Avoid word of the glossary.
- [x] Every requirement has a Type, every cited requirement ID exists, and every relative link and anchor in `openspec/` and `m1-decisions.md` resolves.
- [x] Found in teammates' files and left for their owners (listed under Next): see Blockers / Decisions.
- [x] Opened [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9) for #1 with today's changes. It includes the commits of [PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8), which it supersedes; PR #8 was closed.

#### Blockers / Decisions

- Decision (Roni, ADR 8): the final list has 9 categories: `meals`, `groceries`, `household`, `health_personal`, `office`, `electronics`, `clothing`, `transport`, `other`. `drinks` is dropped; a café Receipt is `meals`.
- Decision (Roni, ADR 8, CAT-06): a mixed Receipt gets the category whose items have the highest sum of line amounts; a tie goes to the category first in the list. Human labellers use the same rule. The categorizer therefore receives line amounts as data (CAT-04); its only output is the category.
- Found for **Shay** (#3, `glossary.md`, `domain-model.md`):
  - the Expense Category entry and domain-model Q6 still say the list is open; it is now decided (ADR 8, CAT-01) together with the mixed-Receipt rule (CAT-06).
- Found for **Tevel** (#2, standalone ADRs, README, own journal entries):
  - `event-sourced-ledger.md`: "LED-10 allows a reversal only as part of a Correction or a Reviewer's rejection" and the REV-06 note no longer match LED-10 and REV-06, where a rejection appends no Ledger Entry; the reversal `cause` `rejection` and the alternatives rows "also used by rejection" depend on its Open Question 2; §7 says "see Open Question 4" but means Open Question 2;
  - `shared-extractor-interface.md`: §5 and open question 1 still call "a Baseline miss is Unreadable" a proposal; the group decided it on 2026-12-05 and the glossary's Unreadable entry already says so;
  - `README.md`: "flags discrepancies" uses "flagged", an Avoid word of the Needs Review entry;
  - `journal.md` (entries of 2026-12-04 and 2026-12-05): links to `history/2026-12-04-tevel-issue2.md`, `history/2026-12-05-tevel-issue2-ledger.md` and `history/2026-12-05-tevel-issue2.md`, which were merged into `history/2026-12-04-to-05-tevel-issue2.md` in 1f5af24, and to section anchors that file does not have.
- Found for **Aviel** (#4): `docs/verifiability.md` is still empty.
- Found for **the whole team**: AGENTS.md and the journal's guidelines say "newest on top", but the journal has always been kept oldest first. The team should pick one.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review the PR for #1 | Whole team | 2026-12-07 |
| Mark the category list and mixed-Receipt rule decided in the glossary and domain-model Q6 | Shay Hahiashvili | 2026-12-07 |
| Check the specs against the glossary after the PR for #1 | Shay Hahiashvili | 2026-12-07 |
| Align the Event-Sourced Ledger and Shared Extractor ADRs, the README and the history links in the journal (see Blockers / Decisions) | Tevel Schlezinger | 2026-12-07 |
| Map AP-1 to AP-8 to verifiable claims in `docs/verifiability.md` | Aviel | 2026-12-07 |
| Decide the order of journal entries | Whole team | 2026-12-07 |

Session export: [history/2026-12-06-roni-fixes-from-pr8.md](../history/2026-12-06-roni-fixes-from-pr8.md)

### 2026-12-05 — Reviews of PR #6 and #7, group decisions, #3 follow-up

| Field | Value |
| --- | --- |
| Date | 2026-12-05 |
| Start | 15:17 |
| End | 19:05 |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel — individual session; group decisions taken in the team chat) |
| Type | review / individual work session with Claude Code |

#### Planned

- Re-review [PR #6](https://github.com/tevel-schlez/ReceiptLens/pull/6) and review [PR #7](https://github.com/tevel-schlez/ReceiptLens/pull/7); check them against the glossary and domain model.
- Bring the open questions to the group, then update the glossary and domain model on branch `3-m1-glossary-domain-model-follow-up`.
- Measure the ADR 2 rules on CORD (input for OpenSpec task 1.1).

#### Achieved

- [x] PR #6: all 8 points addressed. PR #7: 3 ADRs reviewed, notes posted. Both posted as comment reviews; both merged into `main`.
- [x] Measured ADR 2 (VAL-08 to VAL-13) on the 100 CORD dev labels: 90 pass exactly, 92 with a tolerance of 1. Each of the 8 failures explained in [domain-model.md](domain-model.md) §10 (commit 23f5e38).
- [x] Glossary: AP-1 to AP-8, full review-reason table, decided / not adopted statuses, 14 new terms (commit 8c5f686).
- [x] Domain model: ADR 2 rules as INV-1/INV-2, class diagram fields, two outcomes, voided items and sub-items, Q1/Q2/Q6/Q7 decided (commit d4c6b5a).
- [x] Improvement log E4: requirement IDs cited from memory, caught before commit.
- [x] Roni answered the follow-up questions: `repaired_amount` accepted; line discounts after the line amount and repeated sub-item prices go to review; he updates the category list. Recorded in domain-model.md §10.
- [x] [Event-Sourced Ledger ADR](adr/0012-event-sourced-ledger.md) aligned with the decisions (no Category Allocations, no Provisionally Posted), because Tevel is unavailable (commit 8047d02).
- [x] Shared Extractor Interface ADR: dropped its one Category Allocations reference (commit 6891d6e).
- [x] Final consistency pass on glossary and domain model: links, term links, requirement IDs, INV/AP/Q references, alphabetical order, avoided words (commit 5001598). Glossary: 63 entries plus 5 Receipt Amounts.
- [x] Opened [PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8) for group review. Then: the #4 owner's name corrected to Aviel (commit 8bed6c3); the category example changed to `meals` and citations of requirements that #1 will remove dropped, so #8 needs no change after Roni's PR (commit ccba320).
- [x] Wrote Roni the full list of spec changes for his PR after #8 (Provisionally Posted in 10 requirements, per-line categories, "Open decision" markers, proposal/design/tasks, ADR statuses).
- [x] At Roni's question, wrote down why the group chose two outcomes and one category per Receipt, with the cost of each, in domain-model.md §8 (commit 85d9e89).
- [ ] Open the follow-up PR — not done: waiting for Shay's OK to push.

#### Blockers / Decisions

- Decision (group, team chat): one list of Auto-posted conditions, AP-1 to AP-5 plus Roni's additions as AP-6 to AP-8; every one must hold. A Receipt is Auto-posted or Needs Review; Provisionally Posted is not adopted.
- Decision (group): one Expense Category per Receipt; Category Allocations and Uncategorized are not adopted.
- Decision (group): exact comparison (Tolerance 0, VAL-09). The measurement shows a tolerance of 1 would add 2 of 100 receipts.
- Decision (group): a Baseline miss on a declared Field is Unreadable.
- Decision (Roni agreed): under two outcomes, a repair classified `one_rule` or `several_fields` (Provisionally Posted in POL-06) Needs Review with `repaired_amount`; `two_rules` and `non_posted_field` repairs can still be Auto-posted, so the hook stays measurable.
- Blocker: the OpenSpec specs still describe Provisionally Posted and per-line categories (POL-02, POL-06, POL-09, LED-03, LED-07, LED-13, CAT-01, CAT-05, CAT-06) and VAL-09 is still "Open decision". Roni fixes them in a separate PR after ours.
- Finding for #1: VAL-10/VAL-11 miss line discounts printed after the line amount (2 CORD receipts), and a sub-item that repeats its parent's price is counted twice (1 receipt).

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Push the follow-up branch and open the PR | Shay Hahiashvili | 2026-12-06 |
| Separate PR: align the specs with the decisions and the category list; close task 1.1 with the §10 numbers | Roni Ostrovsky | 2026-12-07 |
| Check the specs against the glossary after Roni's PR | Shay Hahiashvili | 2026-12-07 |
| Map AP-1 to AP-8 to verifiable claims in `docs/verifiability.md` | Aviel | 2026-12-07 |

Session export: [history/2026-12-05-shay-followup.md](../history/2026-12-05-shay-followup.md)

### 2026-12-05 — Address the PR #7 review comments

| Field | Value |
| --- | --- |
| Date | 2026-12-05 |
| Start | 16:04 |
| End | 16:09 |
| Members | Tevel Schlezinger (individual session) |
| Type | review follow-up with Claude Code |

#### Planned

- Read Shay's review of [PR #7](https://github.com/tevel-schlez/ReceiptLens/pull/7) and map each note to a change, or to the #3 follow-up.
- Fix note 1: glossary wording that states undecided proposals as decided.
- Reply on PR #7 with what changed and what is left to the #3 follow-up.

#### Achieved

- [x] Read Shay's review of PR #7 (Commented, 2026-12-05 13:36, no inline comments). Shay found the three ADRs consistent with the domain model (INV-4 to INV-7, INV-9, reversal plus replacement, Duplicates by image-bytes hash) and marked none of the notes as blocking.
- [x] Note 1, fixed in [glossary.md](glossary.md):
  - **Correction**: a Category Allocation is a posting change only if Category Allocations are adopted (ADR 1, still open).
  - **Repair Attempt**: the rule that the prompt holds no target value is now conditional on the proposed REP-06 (ADR 3, still open), in both the definition and the example.
- [x] Committed and pushed the note 1 fix and this entry to the #2 branch.
- [ ] Reply on PR #7 — not done: left for after the push.

#### Blockers / Decisions

- Decision (Tevel): fix note 1 in PR #7 rather than leave it to Shay's #3 follow-up, because the wording came from this PR.
- Decision (Tevel): notes 2 and 3 need no change in PR #7, as Shay stated. Note 2 (a Baseline miss reported as Unreadable) waits for a team decision on Shared Extractor ADR open question 1.
- Open: ADR 1 (Category Allocations) and ADR 3 (repair, REP-06) are still undecided.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Reply on PR #7: note 1 fixed, notes 2 and 3 left to the #3 follow-up | Tevel Schlezinger | 2026-12-05 |
| #3 follow-up: class diagram, voided Line Items and sub-items (§8 vs EXT-01, VAL-11), review reasons from POL-04, missing terms (Active Posting, Ledger Position, First Extraction, Review Reason) | Shay Hahiashvili | after PR #7 merges |
| Decide Shared Extractor ADR open question 1 (Baseline miss as Unreadable) | Whole team | 2026-12-08 |
| Decide ADR 1 and ADR 3 | Whole team | 2026-12-08 |

### 2026-12-05 — Draft the Event-Sourced Ledger ADR

| Field | Value |
| --- | --- |
| Date | 2026-12-05 |
| Start | 00:42 |
| End | 01:17 |
| Members | Tevel Schlezinger (individual session) |
| Type | Architecture design |

#### Planned

- Review the P1 project brief, the ledger and human-review specs, the domain model, the glossary, and ADR 12 in m1-decisions.md.
- Compare reversal plus replacement with the amendment alternative documented in ADR 12.
- Define which human corrections affect a posting, what history remains visible, and which changes must be saved in one transaction.
- Draft the standalone ADR, align related project documents, and identify decisions the team still needs to make.

#### Achieved

- [x] Reviewed the P1 brief, the expense-ledger, human-review and posting-policy specs, the domain model, the glossary, the accepted [Async ADR](adr/0011-asynchronous-receipt-processing.md) and ADR 12 in [m1-decisions.md](adr/m1-shared-context.md#adr-12-position).
- [x] Wrote the [Event-Sourced Ledger ADR](adr/0012-event-sourced-ledger.md) (Proposed):
  - what a posting and a reversal record, and how the active posting is identified;
  - how INV-7 is enforced: every Ledger write for a Receipt locks its row and checks the expected status, active posting and version, backed by unique constraints and a check at commit. This matches the Async ADR's final-write guard;
  - which Corrections change the Ledger: only those that change posting content;
  - one database transaction per Reviewer command, covering the Correction, the corrected Fields, the reversal, the replacement posting and the active-posting pointer;
  - one Ledger position order for the whole history;
  - the 100 ILS to 110 ILS example, separating current monthly reports from exports reproduced at a saved position, including a date moved from March to April;
  - retries and concurrent Reviewer actions;
  - reversal with a replacement versus a standalone reversal on rejection;
  - a comparison of reversal plus replacement with the ADR 12 amendment alternative.
- [x] Fixed ledger inconsistencies:
  - [glossary.md](glossary.md): Correction, Ledger, Ledger Entry and Posting. The glossary implied every Correction on a posted Receipt appends Ledger Entries; it now matches LED-09.
  - [domain-model.md](domain-model.md): §2 note and multiplicity, §3 lifecycle arrows, and §3 no longer claims Auto-post Precision can be counted from the Ledger.
  - ADR 12 in [m1-decisions.md](adr/m1-shared-context.md#adr-12-position) links the standalone ADR.
  - OpenSpec expense-ledger: LED-09 names the atomic write and marks reversal plus new posting as the proposed mechanism pending ADR 12, with three new scenarios; LED-14 has a new scenario for a corrected date; new LED-16 covers repeated and concurrent Reviewer actions (Proposed).
  - `design.md` and `tasks.md` (4.4, 4.5) updated.
- [x] Checks: `openspec validate receiptlens-core-flow --strict` passes (83 requirements, 191 scenarios); all 93 relative links in the changed files resolve, anchors included.
- [ ] Check against `docs/verifiability.md` — not done: the file is empty.
- [x] Committed and pushed the Ledger work to the #2 branch (commit cc760e6).
- [x] Opened [PR #7](https://github.com/tevel-schlez/ReceiptLens/pull/7) to `main`: "M1: Document ReceiptLens architecture decisions and align OpenSpec". It contains:
  - the Accepted Async ADR and the Proposed Shared Extractor and Event-Sourced Ledger ADRs;
  - the OpenSpec, domain model, glossary, `m1-decisions.md` and journal alignment;
  - the session exports.
  The PR links #2 and supersedes [PR #6](https://github.com/tevel-schlez/ReceiptLens/pull/6), which is left open for the team's review.
- [x] Verified the overlap with PR #6:
  - this branch merges `roni/specs` at its current head `6d76b4f`, including the review fixes `07429e3` (OpenSpec 2.3.0) and `252fb11`, which answer all seven inline review comments;
  - `git log HEAD..origin/roni/specs` is empty;
  - PR #6 has had no review activity since `6d76b4f`; Tevel's "changes requested" review is still formally on record.
- [x] Checks run before opening the PR:
  - `openspec validate receiptlens-core-flow --strict` is valid (83 requirements, 191 scenarios);
  - the branch had no unpushed commits and a clean working tree;
  - no secrets or `.env` files in the diff against `main`.
- [x] Exported this session to `history/2026-12-05-tevel-issue2-ledger.md` (the Ledger portion) and `history/2026-12-05-tevel-issue2.md` (the earlier Shared Extractor portion). Both files were later merged into the consolidated history below (commit 1f5af24).
- [x] Consolidated history: [section 3 of history/2026-12-04-to-05-tevel-issue2.md](../history/2026-12-04-to-05-tevel-issue2.md#3-event-sourced-ledger-adr), through the creation of PR #7 and the final journal update.

#### Blockers / Decisions

- Decision (Tevel): the Event-Sourced Ledger ADR stays Proposed. LED-09 keeps its atomicity guarantee and marks reversal plus new posting as the proposed mechanism pending ADR 12.
- Not changed, waiting for team decisions: INV-9 and the Receipt Status entry omit `provisionally_posted` (ADR 2); the domain model's single `expense_category` versus Category Allocations (ADR 1).
- Open: ADR 12 itself, reversal plus replacement or amendment.
- Open: ADR 1 (Category Allocations) and ADR 2 (Provisionally Posted).
- Open: how to remove an `auto_posted` or `posted` Receipt that should not be in the Ledger; several Corrections in one command giving one reversal and replacement; whether a Correction that makes a rule fail returns the Receipt to the Review Queue; Merchant names in reproduced exports; Reviewer identity (ADR 5); the event store (ADR 11).
- Open: how Auto-post Precision is verified; `docs/verifiability.md` is empty.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review and approve [PR #7](https://github.com/tevel-schlez/ReceiptLens/pull/7); close PR #6 as superseded once the team agrees | Whole team | 2026-12-06 |
| Decide ADR 12 (reversal plus replacement or amendment) and the Event-Sourced Ledger ADR's open questions | Whole team | 2026-12-08 |
| Review the expense-ledger spec changes (LED-09, LED-14, LED-16) against PR #6 | Roni Ostrovsky | 2026-12-06 |
| Review the domain model and glossary changes on Corrections and Ledger Entries | Shay Hahiashvili | 2026-12-06 |
| Document Auto-post Precision verification in `docs/verifiability.md` ([#4](https://github.com/tevel-schlez/ReceiptLens/issues/4)) | Tevel Schlezinger | 2026-12-08 |

### 2026-12-05 — Draft the Shared Extractor Interface ADR

| Field | Value |
| --- | --- |
| Date | 2026-12-05 |
| Start | 00:08 |
| End | 00:36 |
| Members | Tevel Schlezinger (individual session) |
| Type | Architecture design |

#### Planned

- Review the extraction and repair requirements, the domain model, the glossary, and the accepted Async ADR.
- Define the shared input, output, and failure behavior for the VLM and Tesseract baseline.
- Document how the result distinguishes Not Extracted, Not Printed, and Unreadable, and how validation handles each state.
- Explain how the basic extraction interface relates to feedback-guided Repair Attempts and to Blind Extraction if the team adopts it. Preserve the approved shared per-receipt Repair Limit.
- Draft the standalone ADR and align the affected OpenSpec requirements, domain model, glossary, and design documentation. Flag any behavior that still needs a team decision.

#### Achieved

- [x] Reviewed the extraction, validation, repair, ingestion and posting-policy specs, the domain model, the glossary, the accepted [Async ADR](adr/0011-asynchronous-receipt-processing.md) and the relevant sections of [m1-decisions.md](adr/README.md).
- [x] Wrote the [Shared Extractor Interface ADR](adr/0017-shared-extractor-interface.md) (Proposed):
  - one `extract` operation whose request carries only the image;
  - a raw output that must hold exactly the extractor's declared Fields, validated in the adapter, then deterministically completed with Not Extracted for every other Field and validated again;
  - usable partial results kept apart from `schema_invalid`, `extraction_failed` and technical failures;
  - Not Printed, Unreadable and Not Extracted, with a Baseline example (total and date read; Line Items Not Extracted, not an empty list) scoped to that one result;
  - categorization placed outside the extractor as a separate LLM step;
  - Repair Attempts as a separate, optional `repair` operation whose request names the violated rule or the Unreadable Field and holds no values; the Baseline does not support it;
  - Blind Extraction, if adopted, reusing `extract`;
  - call counting: tries of the first Extraction are outside the Repair Limit; every repair call counts, including a failed one or a repeat; counts survive redelivery.
- [x] Aligned the OpenSpec change `receiptlens-core-flow`:
  - receipt-extraction: Purpose, EXT-03 (with a new scenario for output that does not match the declaration) and EXT-04;
  - extraction-repair: the REP-02 "First Extraction is not counted" scenario, two new REP-06 scenarios, and new requirement REP-12 "Every repair call counts", kept separate from REP-02;
  - receipt-ingestion: ING-06 wording;
  - `design.md` and `tasks.md`.
- [x] Updated [glossary.md](glossary.md): Baseline (its source wrongly cited ADR 8), Blind Extraction, Extraction, Not Extracted, Not Printed, Repair Attempt (the example revealed the target value, against REP-06) and Repair Limit. Updated [domain-model.md](domain-model.md) §7, and ADR 3 step 3 and the ADR 9 row in [m1-decisions.md](adr/README.md). No ADR status was changed, and the Async ADR was not edited.
- [x] Checks:
  - `openspec validate receiptlens-core-flow --strict` passes (82 requirements, 184 scenarios);
  - all 92 relative links in the changed files resolve, anchors included;
  - REP-02, REP-11 and REP-12 together state one shared Repair Limit per Receipt, persistence across redelivery, and that failed repair calls count.
- [ ] Check against `docs/verifiability.md` — not done: the file is empty.
- [x] Commit and push 
- [x] Export this session to `history/` 
- [x] Consolidated history: [section 2 of history/2026-12-04-to-05-tevel-issue2.md](../history/2026-12-04-to-05-tevel-issue2.md#2-shared-extractor-interface-adr). Its opening, before the conversation was compacted, is reconstructed from the raw transcript.

#### Blockers / Decisions

- Decision (Tevel): REP-12 stays a separate requirement. Adding its rule to REP-02 would push REP-02 over the 500-character limit of `--strict`.
- Decision (Tevel): every repair call consumes the shared Repair Limit, including one that times out, returns an error or fails schema validation, and a repeat of it. Tries of the first Extraction do not.
- Open (Proposed in the ADR): the ADR itself, which is awaiting team review.
- Open (Proposed in the ADR): what happens after a failed repair call. The proposal is that the Receipt keeps its last schema-valid result, gets no review reason of its own and does not fail the Delivery Attempt (open question 2).
- Open (Proposed in the ADR): whether the Baseline reports a declared Field it does not find as Unreadable, which would need a change to the glossary's Unreadable definition (open question 1).
- Open: which trigger a Repair Attempt names when several apply; whether a Repair Attempt may include earlier values; Blind Extraction with the Baseline; the Baseline as fallback, and fallback during repair.
- Open (unchanged): adopting Blind Extraction and the switching rule (ADR 3), the Repair Limit value (ADR 10), and provider, model and fallback (ADR 9).

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review the changes, commit, push and open the PR for #2 | Tevel Schlezinger | 2026-12-05 |
| Review the Shared Extractor Interface ADR and decide its open questions 1 to 6 | Whole team | 2026-12-08 |
| Review the extraction and repair spec changes (EXT-03, EXT-04, REP-02, REP-06, REP-12) against PR #6 | Roni Ostrovsky | 2026-12-06 |
| Draft the event-sourced ledger ADR | Tevel Schlezinger | 2026-12-08 |

### 2026-12-04 — Draft asynchronous receipt processing ADR

| Field | Value |
| --- | --- |
| Date | 2026-12-04 |
| Start | 19:19 |
| End | 23:14 |
| Members | Tevel Schlezinger (individual session) |
| Type | Architecture design |

#### Planned

- Review the ingestion requirements and existing architecture notes.
- Define what must be saved before the API acknowledges a receipt upload.
- Document how the API hands off work to the worker and how the system handles worker crashes and repeated job delivery.
- Compare the queue alternatives and draft the standalone async ADR.

#### Achieved

- [x] Reviewed the P1 brief, the merged domain model and glossary, and the preliminary specs and ADRs in [PR #6](https://github.com/tevel-schlez/ReceiptLens/pull/6). Listed where they disagreed on the upload hand-off, Duplicates, failed Ledger writes and repair limits.
- [x] Merged PR #6's branch `roni/specs` into the #2 branch, so the specs and `m1-decisions.md` could be aligned with the ADR (commit 3e47612). The journal conflict was resolved by keeping every entry.
- [x] Wrote the [asynchronous receipt processing ADR](adr/0011-asynchronous-receipt-processing.md): a PostgreSQL-backed ProcessingJob queue and a separate worker; the image is stored first, then the Receipt and its ProcessingJob commit in one database transaction before `202 Accepted`; exact-byte Duplicates go straight to `needs_review` with no ProcessingJob, enforced by a partial unique index; claim ownership; Delivery Attempts ending in `processing_failed`; and one shared Repair Limit that survives redelivery.
- [x] Aligned the OpenSpec change `receiptlens-core-flow`: ING-01 to ING-05 revised and ING-06 to ING-09 added; REP-02 revised and REP-11 added; LED-04, POL-01, POL-02 and POL-05 revised; `design.md`, `tasks.md` and `proposal.md` updated. All changed behaviour has Given/When/Then scenarios. `openspec validate receiptlens-core-flow --strict` passes (81 requirements, 180 scenarios).
- [x] Updated [domain-model.md](domain-model.md): the lifecycle shows Duplicates going directly to `needs_review` and the `processing_failed` end state; ProcessingJob is described as infrastructure; Q4 is decided, and Q3 is decided for the shared Repair Limit (its value and the Blind Extraction questions stay open).
- [x] Updated [glossary.md](glossary.md): new technical terms ProcessingJob and Delivery Attempt; Duplicate, Needs Review (`processing_failed`), Repair Limit, Repair Attempt, Blind Extraction and Receipt Status aligned.
- [x] Updated [m1-decisions.md](adr/README.md): ADR 11 links to the async ADR; ADR 3 and ADR 10 describe the shared Repair Limit instead of separate limits. No ADR status was changed.
- [ ] Commit and open the PR for #2 — not done: the changes are waiting for review.
- [x] Exported this session to `history/2026-12-04-tevel-issue2.md`. That file was later merged into the consolidated history below (commit 1f5af24).
- [x] Consolidated history: [section 1 of history/2026-12-04-to-05-tevel-issue2.md](../history/2026-12-04-to-05-tevel-issue2.md#1-asynchronous-receipt-processing-adr). It adds the final check at 23:19, which the export does not contain, reconstructed from the raw transcript.
- [ ] `docs/adr/event-sourced-ledger.md` and `docs/adr/shared-extractor-interface.md` — not done: both files are still empty.

#### Blockers / Decisions

- Decision (team approved, final): the [asynchronous receipt processing ADR](adr/0011-asynchronous-receipt-processing.md) is Accepted.
- Decision (team approved, final): each Receipt has exactly one shared Repair Limit. Every Repair Attempt, and every Blind Extraction if Blind Extraction is adopted, consumes one attempt from it, the first Extraction is outside it, and job redelivery does not reset it. There is no separate Blind Extraction limit.
- Decision: `m1-decisions.md` stays. ADR 3 and the Blind Extraction glossary entry stay Proposed; the other ADRs keep their statuses.
- Open: whether to adopt Blind Extraction at all (ADR 3).
- Open: the rule for switching from Blind Extractions to Repair Attempts, and the Repair Limit value (proposed default 4; ADR 10).
- Open: the HTTP status code for a Duplicate upload, and whether an upload that matches a rejected original is a Duplicate.
- Open: every numeric setting in the ADR (lease, Delivery Attempts, backoff, posting runs) is a proposed default until measured on `dev`.
- Open: ADR 11 still has to decide the event store and the object store; ADR 16 the rest of the stack (PostgreSQL is fixed).
- Coordination: this branch now contains PR #6 and edits Roni's spec files. New commits on `roni/specs` may conflict with it.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review the changes, commit, push and open the PR for #2 | Tevel Schlezinger | 2026-12-05 |
| Review the ingestion, repair, ledger and posting-policy spec changes against PR #6 | Roni Ostrovsky | 2026-12-06 |
| Review the domain model and glossary changes (lifecycle, ProcessingJob, Delivery Attempt, review reasons) | Shay Hahiashvili | 2026-12-06 |
| Decide whether to adopt Blind Extraction and, if so, the switching rule | Whole team | 2026-12-08 |
| Decide the Duplicate HTTP status code and the rejected-original case | Whole team | 2026-12-08 |
| Draft the event-sourced ledger and shared extractor interface ADRs | Tevel Schlezinger | 2026-12-08 |

### 2026-12-04 — Addressing the PR #6 review of the preliminary specs (#1)

| Field | Value |
| --- | --- |
| Date | 2026-12-04 |
| Start | 14:18 |
| End | 15:35 |
| Members | Roni Ostrovsky (absent: Shay Hahiashvili, Tevel Schlezinger, Aviel — individual session; ADR ownership agreed with Tevel separately) |
| Type | review follow-up with Claude Code |

#### Planned

- Map every comment of the [PR #6](https://github.com/tevel-schlez/ReceiptLens/pull/6) review (Shay's 8 points, Tevel's 7 inline comments) to a change, and leave none unaddressed.
- Bring `roni/specs` up to date with `main` (INV-9 and the new INV-6 from #5).

#### Achieved

- [x] Merged `main` into `roni/specs` (commit 2c2182d).
- [x] Upgraded the OpenSpec CLI from 1.16.0 to 2.3.0 and ran `openspec update`: the 1.x `.claude/commands/opsx/*` were removed and the skills refreshed (Shay 6b).
- [x] Gave all 76 requirements a stable ID (ING, EXT, VAL, REP, CAT, POL, REV, LED) and a type: functional, quality attribute or constraint (Shay 8).
- [x] Marked every requirement that depends on an undecided ADR with **Open decision**, and listed them in the [proposal](../openspec/changes/receiptlens-core-flow/proposal.md). ADR 2 is now `Needs group decision` (Shay 4, Tevel on categories and tolerance).
- [x] Posting: the Posting Policy only decides; the Receipt Status and the posting Ledger Entry are written in one atomic write, and a failed write leaves the Receipt `received` (LED-03, LED-04; Shay 3, Tevel on the stored status).
- [x] Repair: repairs are classified by evidence, not by the step that produced the value, and the repair source is stored. Repair Attempts are the brief's Repair Loop; Blind Extractions are an extra arm. Four evaluation arms (REP-08 to REP-10; Shay 1 and 2).
- [x] Dates no longer change the outcome: an undated Receipt can be Auto-posted and is Undated (ADR 4; Shay 5).
- [x] Agents can no longer reverse a posting (ADR 5, LED-10; Tevel on reversal without replacement).
- [x] Amount scenarios state currency and integer, for IDR and ILS (VAL-02; Tevel).
- [x] Added the Field state Not Extracted for the Baseline, with a proposed glossary entry (EXT-03; Tevel).
- [x] Upload waits until the image is stored and the job queued, not for the model (ING-03).
- [x] Removed `openspec/Project Topics.md`; the proposal links to the course file instead (Shay 6a).
- [x] `openspec validate receiptlens-core-flow --strict` passes with CLI 2.3.0 (76 requirements, 164 scenarios).
- [ ] Glossary entries Receipt Status, Needs Review, Review Queue, the lifecycle and the class diagram — not done: deferred to the follow-up PR after the ADR 2 and conflict 3 decisions, as Shay asked (task 1.3).
- [x] Settled the ownership of the final ADR files with Tevel: they are Tevel's (#2). Recorded in [adr/m1-decisions.md](adr/m1-shared-context.md) and task 1.7 (Shay 7).
- [x] Committed and pushed to `roni/specs`: 07429e3 (OpenSpec tooling) and 252fb11 (review changes).
- [x] Replied on [PR #6](https://github.com/tevel-schlez/ReceiptLens/pull/6) with a [table mapping every review comment to its change](https://github.com/tevel-schlez/ReceiptLens/pull/6#issuecomment-7412941527), a reply in each of Tevel's 7 inline threads, and a [comment marking ADR 2 as a group decision](https://github.com/tevel-schlez/ReceiptLens/pull/6#issuecomment-7412794555).
- [ ] Export the session history to `history/` — not done: the session was still open when this entry was written.

#### Blockers / Decisions

- Decision (Roni, proposed): a repair is judged by its evidence, whichever step produced it, so a Repair Attempt can lead to an Auto-posted Receipt ([ADR 3](adr/0003-repairing-a-failed-receipt.md)).
- Decision (Roni, proposed): a missing date never changes the outcome ([ADR 4](adr/0004-missing-or-invalid-dates.md)).
- Decision (Roni, proposed): Agents cannot reverse postings ([ADR 5](adr/0005-reviewer-authorization.md)).
- Decision (Roni and Tevel): Tevel owns the final ADR files. Each ADR moves there from `m1-decisions.md` once the team decides it.
- Blocker: ADR 2 (outcomes, rules, tolerance) needs a group decision. Measure the rules on CORD first (task 1.1).

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Measure the ADR 2 rules on the CORD dev labels (task 1.1) | TBD | TBD |
| Decide ADR 2 as a group | Whole team | TBD |
| Move decided ADRs into Tevel's ADR files (task 1.7) | Tevel | TBD |
| Export this session into `history/` | Roni | 2026-12-04 |

Session export: [history/2026-12-04-roni-aligning-specs-with-reviews.md](../history/2026-12-04-roni-aligning-specs-with-reviews.md)

### 2026-12-03 — PR #5 review fixes and review of PR #6 (#3)

| Field | Value |
| --- | --- |
| Date | 2026-12-03 |
| Start | 12:45 |
| End | 13:40 |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel — individual session) |
| Type | review |

#### Planned

- Address Tevel's "changes requested" on [PR #5](https://github.com/tevel-schlez/ReceiptLens/pull/5).
- Review Roni's [PR #6](https://github.com/tevel-schlez/ReceiptLens/pull/6).

#### Achieved

- [x] INV-6 now separates Corrections (by a Reviewer) from Repair Attempts (while `received`). New INV-9: the status and the posting entry are written in one transaction (commit 46c144a). Replied to both comments and asked for a new review.
- [x] Posted an 8-point review on PR #6: repaired receipts and Auto-posted, the missing "Repair Attempts only" evaluation arm, the transactional Ledger write, categories, undated receipts vs CORD, the Project Topics copy and `/opsx` version, ADR ownership vs #2, requirement IDs.

#### Blockers / Decisions

- Decision: the glossary conflicts with PR #6 are handled in the #3 follow-up PR, not inside PR #6.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Re-review PR #6 after Roni's fixes | Shay Hahiashvili | 2026-12-05 |

Session export: [history/2026-12-03-shay-roni-conflicts.md](../history/2026-12-03-shay-roni-conflicts.md) (same file as the meeting below).

### 2026-12-03 — Glossary and ADR conflicts with Roni (#3, #1)

| Field | Value |
| --- | --- |
| Date | 2026-12-03 |
| Start | 12:11 |
| End | 12:45 |
| Members | Shay Hahiashvili (Shayhha), Roni Ostrovsky (absent: Tevel Schlezinger, Aviel) |
| Type | meeting |

#### Planned

- Go through the 9 conflicts that Roni listed in [adr/m1-decisions.md](adr/m1-shared-context.md#conflicts-with-the-team-documents) between his proposed ADRs and our [glossary](glossary.md) and [domain model](domain-model.md).
- Agree on who changes which file, so the two PRs do not overwrite each other.

#### Achieved

- [x] Agreed to add the Line Rule and the four Rule Results (`pass`, `fail`, `not_applicable`, `uncheckable`) with the Not Printed / Unreadable distinction.
- [x] Agreed that Roni's proposed glossary entries stay marked "Proposed", and that Shay updates the glossary and domain model in one follow-up PR after the merges.
- [ ] Outcomes (Provisionally Posted) and Expense Category per Receipt vs per Line Item — not decided: they change the core of the model, so they go to the whole group.
- [ ] Tolerance 0 vs 1 — not decided: first measure Roni's rules on CORD with `docs/analysis/cord_contract_check.py`.

#### Blockers / Decisions

- Decision: Line Rule and Rule Results adopted in principle (ADR 2).
- Decision: one follow-up PR on #3 after PR #5 and Roni's PR merge, to avoid conflicts in `glossary.md`.
- Blocker: conflicts 1 (outcomes) and 3 (categories) need the whole group.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Ask the group about outcomes, categories and tolerance | Shay Hahiashvili | 2026-12-05 |
| Measure ADR 2 rules at tolerance 0 and 1 | Shay Hahiashvili | 2026-12-05 |

Session export: [history/2026-12-03-shay-roni-conflicts.md](../history/2026-12-03-shay-roni-conflicts.md)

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

### 2026-12-02 — Domain model, glossary and AGENTS.md (#3)

| Field | Value |
| --- | --- |
| Date | 2026-12-02 |
| Start | 19:49 |
| End | 21:27 |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel — individual session) |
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

### 2026-12-02 — Preliminary OpenSpec specs and proposed M1 ADRs (#1)

| Field | Value |
| --- | --- |
| Date | 2026-12-02 |
| Start | 15:30 |
| End | 23:00 |
| Members | Roni Ostrovsky (absent: Shay Hahiashvili, Tevel Schlezinger, Aviel — individual session) |
| Type | individual work session with Claude Code |

#### Planned

- Split ReceiptLens into OpenSpec capabilities, with what is in and out of scope for each.
- Mark which parts use AI and which must stay deterministic.
- List the open questions and assumptions that need an ADR.
- Write preliminary M1 specs that use the team glossary (issue [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)).

#### Achieved

- [x] Split the system into 14 capabilities: 8 for the core flow, 6 left for later changes. Scope and AI boundary are in the [proposal](../openspec/changes/receiptlens-core-flow/proposal.md).
- [x] Wrote proposed ADRs 1–6 and 8 with alternatives, consequences and open points. ADR 7 and ADRs 9–16 are recorded as pending ([adr/m1-decisions.md](adr/README.md)).
- [x] Merged the domain model and glossary branch (#3) into `roni/specs` (commit 8c11f2c) and compared them with the ADRs. Listed 9 conflicts, with the position the preliminary specs use for each.
- [x] Corrected the ADRs using the CORD evidence in [domain-model.md](domain-model.md) §10: the Subtotal Rule now accepts line prices that include tax, and currency normalisation covers spaces and repeated separators.
- [x] Added 22 proposed glossary entries. Existing entries were not changed.
- [x] Added the glossary to `openspec/config.yaml`.
- [x] Created the OpenSpec change [receiptlens-core-flow](../openspec/changes/receiptlens-core-flow/): proposal, 8 specs (73 requirements, 144 scenarios), design and draft tasks. `openspec validate --strict` passes.
- [ ] Measure the proposed arithmetic rules on CORD labels — not done: an attempt to read the CORD train labels did not succeed, and the measurements in domain-model.md §10 are for a different set of rules. Added as task 2.1.
- [ ] Commit and open a PR — not done: the files still need review.
- [ ] Export the session history to `history/` — not done: the session was still open when this entry was written.

#### Blockers / Decisions

All decisions below are Roni's proposals and need a team decision. Links to alternatives are in [adr/m1-decisions.md](adr/README.md).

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

Session export: [history/2026-12-02-roni-preliminary-specs.md](../history/2026-12-02-roni-preliminary-specs.md)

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
