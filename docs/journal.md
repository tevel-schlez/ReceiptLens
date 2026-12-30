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

### 2026-12-30 — Submission of M2: merges without Aviel's confirmation, index and report (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 23:01 |
| End | 23:17 |
| Members | Tevel Schlezinger (individual session with Claude Code) |
| Type | Review and submission |

#### Planned

- Find out what can be merged without Aviel, who is not available, and submit M2 in a coherent state before the deadline.
- Merge [PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29), [PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28) and [PR #32](https://github.com/tevel-schlez/ReceiptLens/pull/32) in this order, and adapt [PR #30](https://github.com/tevel-schlez/ReceiptLens/pull/30) to the categorizer.
- Limits: no paid run, no new feature, no decision in Aviel's name, no reflection written for a member, and no `m2` tag.

#### Achieved

- [x] Checked the rules: no document asks for the approval of all four members before a merge. The condition was only in PRs #28 and #29.
- [x] Merged PR #29 (`1666ef3`) and PR #28 (`4a3305f`). The approvals and the missing confirmation are written in both PRs, in [ADR 8](adr/0008-expense-categories.md#open-points) and in the [agent-tools proposal](../openspec/changes/agent-tools/proposal.md).
- [x] Resolved the conflicts in this journal entry by entry. A script checked that every entry of both sides is kept.
- [x] Wrote the [M2 index](m2-index.md) and an [evaluation report](m2-eval-report.md) that has only the Baseline results and says "not measured" for everything else.
- [x] Adapted PR #30 (`ad6fb47`): `"categorization": null` in the seven configurations, the check of the audit file that Shay asked for, the categorizer in `experiment.py check`, and a refusal in `repair_sweep.py` for runs whose cost it would report too low. 1822 tests pass and 2 are skipped, and pyright reports 0 errors.
- [x] Merged PR #32 (`aaab633`), then ran every check on `main`: 1776 tests pass and 2 are skipped (no Tesseract on this machine), strict pyright reports 0 errors, and the strict OpenSpec validation, `uv lock --check` and the whitespace check pass.
- [x] Corrected a wrong test count of this session (1825 instead of 1822), and recorded it in the improvement log (E36).
- [x] Corrected the project status in the README and the outdated rows in §8 of the [decomposition](m2-decomposition.md#8-before-this-is-complete).
- [ ] Live runs, compiled program, hook experiment, labelling, agreement, judge, calibration and the single `test` run — not done: no provider, key or budget is approved, and there are no labels.
- [ ] Reflections of Tevel, Roni and Aviel — not done: each member writes their own.
- [ ] Session exports of Tevel's sessions of this evening — not done: this session has to end first.

#### Blockers / Decisions

- Decision (Roni, Shay and Tevel, reported by Tevel): go on without waiting for Aviel, because of the deadline. Tevel also reports that the course staff told the team to give priority to the most urgent deliverables, and that M2 is submitted incomplete.
- **Provisional until Aviel confirms:** the ten questions of PR #29, and W1 to W4 of PR #28. Roni, Shay and Tevel approve them. Aviel has not answered, and no decision is attributed to Aviel.
- Not decided: ADR 9, ADR 10, the decomposition ADR, the [Retry and Fallback Policy](retry-fallback-policy.md), what a Retry changes after a schema failure, and S3. So the aim that no ADR stays Proposed is not met.
- PR #32 has no review by another member.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review PR #30 | Shay Hahiashvili | 2026-12-30 |
| Confirm or reject the provisional decisions, and check the evaluation report | Aviel Pertsovsky | When available |
| Write the own reflection | Tevel Schlezinger, Roni Ostrovsky, Aviel Pertsovsky | Before the `m2` tag |
| Export the sessions of this evening | Tevel Schlezinger | Before the `m2` tag |
| Write the rubric, then label at least 100 Receipts | Roni Ostrovsky, Tevel Schlezinger | After the submission |
| Decide ADR 9 and the budget, then start the live runs | Whole team | After the submission |

#### Personal reflection


### 2026-12-30 — Shay's approval of W1 to W4 recorded, PR #28 (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 22:51 |
| End | 22:53 |
| Members | Tevel Schlezinger (individual session with Claude Code) |
| Type | Review |

#### Planned

- Finish the [agent-tools](../openspec/changes/agent-tools/proposal.md) change of [PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28), so that it can be merged.
- Record the new answers on W1 to W4, and check the earlier approvals of Roni and Tevel against the documents.
- Limits: no approval is assumed, S3 stays open, no M3 work, and no merge.

#### Achieved

- [x] Read all comments of PR #28. New since the last session: [Shay's approval](https://github.com/tevel-schlez/ReceiptLens/pull/28#issuecomment-8234082029) of W1 to W4. Aviel has not answered there. The PR has no review and no inline comment.
- [x] Recorded Shay's approval in the proposal, the design, the open-decision lines of AGT-04, AGT-12 and AGT-13, and the tasks. Task 1.4 now names Shay's request to record the MCP server in ADR 16 before the work in M3 starts.
- [x] Compared Roni's [answers](https://github.com/tevel-schlez/ReceiptLens/pull/28#issuecomment-8232941318) with the documents: R1 to R5, S1, S4, the CLI names, "function" in the glossary and the row of the `cli` proposal are recorded as approved.
- [x] Corrected one outdated sentence in the proposal: it said that nothing outside its folder was changed, although the glossary and one row of the `cli` proposal are.
- [x] `main` is still at `ac3526f`, which this branch already contains.
- [x] Checks: `openspec validate --all --strict` passes for all four changes, no relative link or anchor in the changed documents is broken, every requirement ID that the change cites exists, and `git diff --check` reports nothing. Tests were not run, because no code changed.
- [ ] W1 to W4 as decided, and the changes that follow from them (tasks 1.2, 2.3, 2.6 and 2.8) — not done: Aviel's answer is missing.
- [ ] New wording in Roni's documents (tasks 2.2 and 2.4) — not done: it belongs to Roni and does not block the merge.
- [ ] Session exports of this session and of the session of 22:04 — not done: this session has to end first, and Tevel has not exported the earlier one yet.

#### Blockers / Decisions

- Decision (Shay): W1 to W4 are approved. With Roni and Tevel, three of four members approve.
- Blocker for the merge: Aviel's answer on W1 to W4.
- S3 stays open until ADR 12 question 3 is resolved. It does not block the merge.
- Trial merges with PRs [#29](https://github.com/tevel-schlez/ReceiptLens/pull/29) and [#32](https://github.com/tevel-schlez/ReceiptLens/pull/32) conflict only in this file. [PR #30](https://github.com/tevel-schlez/ReceiptLens/pull/30) also conflicts in the improvement log, where both sides add entries with different numbers, and in the ADR index, where it already conflicts with `main`. All entries have to be kept.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Answer W1 to W4 | Aviel Pertsovsky | Before the merge of PR #28 |
| Record the answer, mark W1 to W4 as decided and take PR #28 out of draft | Tevel Schlezinger | After Aviel's answer |
| Write the new wording of the core-flow and `web-gui` requirements (tasks 2.2 to 2.4 and 2.6) | Roni Ostrovsky | Not set |
| Record the MCP server in ADR 16 (task 1.4) | Tevel Schlezinger, Shay Hahiashvili | Before the work in M3 starts |

#### Personal reflection


### 2026-12-30 — Tevel's confirmation of the group decisions (F2, #18)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 22:36 |
| End | 22:38 |
| Members | Tevel Schlezinger (individual session with Claude Code) |
| Type | Individual work session |

#### Planned

- Record Tevel's own position on the group decisions (M1 feedback F2, [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18)), after checking it against the ADRs and this journal.
- Limits: no change to a requirement, an ADR or the code.

#### Achieved

- [x] Tevel reviewed the decisions and gave the confirmation below. Claude Code compared it with the recorded status of each ADR and wrote it down.
- [x] Checks: `openspec validate --all --strict` passes, and no relative link outside `history/` is broken. The tests were not run, because no code changed.

#### Blockers / Decisions

**Confirmation of the group decisions (F2) — Tevel Schlezinger, 2026-12-30.** This is only Tevel's position on the date of this entry. It does not say who took part when a decision was made.

Tevel agrees with these accepted decisions:

- The group decisions of 2026-12-05: two posting outcomes, one Expense Category per Receipt, exact arithmetic (Tolerance 0), AP-1 to AP-8, and, with the reservation below, that a Baseline miss is Unreadable.
- ADR 2 to 8 and ADR 11 to 18, with their accepted updates and the questions marked there as decided. ADR 18 is the [threshold derivation](adr/0018-threshold-derivation.md).
- The frozen [evaluation contract](../eval/contract.yaml), version 1.0.0, and its evaluation methodology.

Not part of this confirmation:

- [ADR 9](adr/0009-provider-and-model.md) and [ADR 10](adr/0010-repair-limit.md), which are Pending. The model and the Repair Limit of 4 in the contract are a placeholder and a proposed default.
- The [decomposition of the AI component](adr/0019-ai-decomposition.md), which is Proposed. It is also numbered 18 on `main`, and [PR #30](https://github.com/tevel-schlez/ReceiptLens/pull/30) renumbers it to ADR 19.
- Every question or point that an accepted ADR leaves open.

**Personal reservation — Baseline failures.** Tevel agrees that a printed Field whose value cannot be extracted is Unreadable. If there is evidence that the Field is absent from the receipt, it should be Not Printed. A failed extraction alone is not such evidence. The accepted rule is unchanged: the Baseline reports a declared Field that it does not find as Unreadable, never Not Printed (EXT-03, [ADR 17](adr/0017-shared-extractor-interface.md#open-questions), question 1).

**Tevel's proposals for later.** The team has not discussed or approved them, and nothing is implemented:

- **Name of `post_to_ledger`:** Tevel agrees that it only reports the outcome and never posts ([ADR 12](adr/0012-event-sourced-ledger.md#open-questions), question 9). In M3, consider the name `get_posting_status`, if the course requirements permit it.
- **The same receipt posted twice:** Tevel agrees with the current duplicate detection ([ADR 15](adr/0015-duplicate-receipts.md)). Later, consider letting a Reviewer reverse one of the postings when both Receipts are already posted, with the Ledger history kept and the reason recorded. This is the subject of [ADR 12](adr/0012-event-sourced-ledger.md#open-questions), question 2, which stays open.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Tick the F2 task in [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18) | Tevel Schlezinger | After this entry is in `main` |
| Export this session to `history/` | Tevel Schlezinger | 2026-12-30 |
| Raise the two proposals with the team | Tevel Schlezinger | M3 |

#### Personal reflection


### 2026-12-30 — Separate commits for the M2 readiness documentation and the labelling files (#18, #20)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 22:16 |
| End | 22:20 |
| Members | Tevel Schlezinger (individual session with Claude Code) |
| Type | Review |

#### Planned

- Check the uncommitted changes of the readiness review against `main` and the approved decisions, and commit them apart from [PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28).
- Keep the labelling files on their own branch.
- Limits: no human labels, no change to personal reflections or session exports, and no new PR.

#### Achieved

- [x] Readiness documentation: commit `afd5290` on the new branch `18-m2-readiness-docs`, based on `main`.
- [x] Labelling: commit `3e6e0be` adds the journal entry to `20-m2-human-labelling-setup`, after the labelling files (`e5eb6f5`). All label cells are empty.
- [x] Corrected the note on the session log in the [first versions](m2-first-versions.md): the Signature critiques and the first report on the policy come from an earlier, separate session. The contract is now also called frozen in the file table of the README and in [ADR 17](adr/0017-shared-extractor-interface.md).
- [x] Restored two empty reflection headings that an uncommitted edit had removed. No existing journal entry changed.
- [x] Prepared a template for Tevel's confirmation of the group decisions (F2).
- [x] Checks: `openspec validate --all --strict` passes, and no relative link outside `history/` is broken. The tests were not run, because no code changed.
- [ ] The status line at the top of the README still says "draft evaluation contract" — not corrected: [PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29) changes the same line.

#### Blockers / Decisions

- Decision (Tevel): the readiness documentation and the labelling files go on two separate branches, outside the open PRs.
- Finding: trial merges with PRs #28, #29 and #30 conflict only in this journal. All entries have to be kept.
- Update to the entry below: Tevel approved PR #29 at 22:12, after the readiness review.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Confirm the position on the group decisions (F2) | Tevel Schlezinger | 2026-12-30 |
| Export this session and the session with the Signature critiques to `history/`, and link the critiques in the first versions | Tevel Schlezinger | 2026-12-30 |
| Open the PRs of the two branches | Tevel Schlezinger | Not set |
| Correct the status line of the README and the outdated row in §8 of the [decomposition](m2-decomposition.md#8-before-this-is-complete) | Tevel Schlezinger | After the merges of PRs #29 and #30 |

#### Personal reflection


### 2026-12-30 — Roni's answers on PR #28 recorded, and PR #29 approved (#18, #20)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 22:04 |
| End | 22:13 |
| Members | Tevel Schlezinger (individual session with Claude Code) |
| Type | Review |

#### Planned

- Record Roni's [answers of 21:58](https://github.com/tevel-schlez/ReceiptLens/pull/28#issuecomment-8232941318) in the [agent-tools](../openspec/changes/agent-tools/proposal.md) change of [PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28).
- Add the glossary entry Agent Tool.
- Review Roni's corrections in [PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29) again.
- Limits: W1 to W4 stay pending until Shay and Aviel answer, and Roni's requirements change only where Roni authorized it.

#### Achieved

- [x] Recorded the approval of R1 to R5, S1, S4 and the CLI names, with source and date. Tasks 1.1, 1.8, 2.1 and 2.5 are done.
- [x] AGT-09 now refuses a Proposed Correction for a Receipt without a successful Extraction, with a scenario for a Duplicate and one for a failed Extraction (S4). The new error kind is `no_extraction`.
- [x] Added [Agent Tool](glossary.md#agent-tool) to the glossary, and updated [Correction](glossary.md#correction) and [Proposed Correction](glossary.md#proposed-correction) for the Expense Category and several changes.
- [x] One wording for both: Agent Tools are in MCP, and Agent commands are in the CLI. This also changed one row of the `cli` proposal, as Roni asked.
- [x] Checks: `openspec validate --all --strict` passes for all four changes, no relative link or anchor in the changed documents is broken, and `git diff --check` reports nothing. Tests were not run, because no code changed.
- [x] Reviewed PR #29 again at `bc044a8`, in a temporary checkout that was removed afterwards. Every correction that Tevel asked for is resolved, and the new texts match the code: CAT-03 and ADR 8, CAT-05, CAT-08, §1 of the [Retry and Fallback Policy](retry-fallback-policy.md), `store: false`, and the conflict with `main`.
- [x] Checks of PR #29: 1776 tests pass and 2 are skipped, strict pyright reports 0 errors, and the strict OpenSpec validation passes. No existing test was weakened, and no live model was called.
- [x] Submitted Tevel's [approval of PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29#pullrequestreview-6565795505), with the remaining actions.
- [ ] Changes to LED-02, LED-08, REV-03, REV-09, GUI-06, GUI-09, the parity table and the domain model — not done: Roni approved the decisions, but has not authorized a new wording (tasks 2.2 and 2.4).
- [ ] Change to ING-01 — not done: Roni asked for it together with W2, which the whole team has not approved yet (task 2.3).
- [ ] Session export into `history/` — not done: the session has to end first.

#### Blockers / Decisions

- Decision (Tevel and Roni): R1 to R5, S1, S4 and the four CLI names are approved.
- Decision (Roni, accepted by Tevel): "function" is not on the *Avoid* list of Agent Tool, because GUI-17 and the `cli` and `web-gui` documents use the word.
- Roni also approved W1 to W4. Blocker for the merge: the answers of Shay and Aviel on W1 to W4.
- Decision (Tevel): approve PR #29 at `bc044a8`, with CAT-08 as Must and the glossary entry Retry extended to categorization. This does not replace the approvals of the other members.
- Blocker for the merge of PR #29: Aviel's answers and approval, and Shay's confirmation of the updated requirements.
- PRs #28 and #29 conflict only in this file, so the one that is merged second has to resolve it.
- S3 stays open until ADR 12 question 3 is resolved.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Answer W1 to W4 | Shay Hahiashvili, Aviel Pertsovsky | Before the merge of PR #28 |
| Write the new wording of the core-flow and `web-gui` requirements (tasks 2.2 and 2.4) | Roni Ostrovsky | Not set |
| Update ING-01 (task 2.3) | Roni Ostrovsky | After the approval of W2 |
| Answer the ten questions of PR #29, and approve its new texts | Aviel Pertsovsky | Before the merge of PR #29 |
| Confirm the updated requirements of PR #29 | Shay Hahiashvili | Before the merge of PR #29 |
| Add the row for CAT-08 to [verifiability.md](verifiability.md) | Roni Ostrovsky or Aviel Pertsovsky | Not set |
| Check that the real Gemini API works with `store: false`, if Gemini is selected | Aviel Pertsovsky | Before the first Gemini run |
| Integrate the categorizer with [PR #30](https://github.com/tevel-schlez/ReceiptLens/pull/30) | Aviel Pertsovsky | Before any live evaluation |

#### Personal reflection


### 2026-12-30 — M2 submission-readiness review (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 21:56 |
| End | 21:59 |
| Members | Tevel Schlezinger (individual session with Claude Code) |
| Type | Review |

#### Planned

- Compare the project with the M2 brief, the M1 feedback, issue [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18), the ownership map and the open PRs #28, #29 and #30.
- Correct small gaps in Tevel's own documents, and report everything else.
- Limits: no team decision, paid run, sealed data, human labelling or M3 work. Personal reflections and session exports are left out.

#### Achieved

- [x] Checked every document of the M2 brief. Of 30 mandatory items (the starred items 19 to 21, the session exports and the reflections are not counted), 12 are complete on `main`. An item that is only on an open PR, or that waits for an approval, does not count as complete.
- [x] Checked the M1 feedback of #18. F5 is done. F3 and F6 wait for the team, and the provider terms of F4 are in [PR #30](https://github.com/tevel-schlez/ReceiptLens/pull/30). F2 needs Tevel's own confirmation, which this journal does not have yet.
- [x] Checked Roni's commits `bc044a8` and `1465044` on [PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29) against Tevel's review: every requested change is there. Tevel's approval is still needed.
- [x] Corrected: the overrules of 2026-12-29 are now in [ADR 3](adr/0003-repairing-a-failed-receipt.md#switching-conditions) and [ADR 17](adr/0017-shared-extractor-interface.md#switching-conditions), the evaluation contract is called frozen in the README and in the [decomposition](m2-decomposition.md), and the [first versions](m2-first-versions.md) say which session log exists.
- [x] Checks: strict pyright reports 0 errors, `openspec validate --all --strict` passes, and no relative link outside `history/` is broken. The tests were not run, because no code changed.
- [ ] The row "Freeze the evaluation contract" in §8 of the [decomposition](m2-decomposition.md#8-before-this-is-complete) is outdated — not corrected: a trial merge showed that it would conflict with PRs #29 and #30.

#### Blockers / Decisions

- No decision was taken in this session.
- Blocker: no live run can start. The finalists, the provider terms (ADR 14), the API keys and the budget are not approved. The compiled program, the hook experiment, the `test` run and the evaluation report depend on this.
- Blocker: the brief says that a Retry must change something. After a schema failure our Retry sends the same request. This is a team decision.
- Finding: the critiques of the two Signatures are not in `history/`, although the brief asks for a link to them.
- Finding: `docs/m2-index.md`, the rubric, the judge and its ADR do not exist yet (Roni, [#20](https://github.com/tevel-schlez/ReceiptLens/issues/20)). [verifiability.md](verifiability.md) has no row for EXT-08 to EXT-10, ING-10, ING-11 and REP-13 to REP-16 (Aviel, [#19](https://github.com/tevel-schlez/ReceiptLens/issues/19)).

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Approve PR #29 | Tevel Schlezinger | 2026-12-30 |
| Confirm the position on the group decisions (F2) | Tevel Schlezinger | 2026-12-30 |
| Export the session with the two Signature critiques, and link it in the first versions | Tevel Schlezinger | 2026-12-30 |
| Answer the open questions of PRs #28, #29 and #30 | Roni Ostrovsky, Shay Hahiashvili, Aviel Pertsovsky | Before the merges |
| Add the Signature of the categorizer to the decomposition, and correct the outdated row in §8 | Tevel Schlezinger | After the merges of PRs #29 and #30 |

### 2026-12-30 — Update and review of the `agent-tools` change, PR #28 (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 21:25 |
| End | 21:37 |
| Members | Tevel Schlezinger (individual session with Claude Code) |
| Type | Review |

#### Planned

- Close the PR #29 review session, and move its journal entry and export to this branch.
- Bring `18-m2-agent-tools-spec` up to date with `main`.
- Check the [agent-tools](../openspec/changes/agent-tools/proposal.md) change of [PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28) against M1 feedback F3, the accepted requirements and the recent ADR changes.
- Find out which pending decisions are answered, and complete the documentation that does not wait for them.
- Limits: documents only, no decision taken for other members, and no commit or push without Tevel's approval.

#### Achieved

- [x] Moved the PR #29 review entry here from the working copy of `18-m2-experiment-tools`, and added its export. Nothing was committed to that branch.
- [x] Merged `main` (`ac3526f`) into this branch. The only conflicts were in this file and the [improvement log](improvement-log.md), and every entry of both sides is kept.
- [x] Checked F3: the change covers the six tools of the brief and starts with the two that LED-02 and REV-09 depend on.
- [x] Updated outdated references: the CLI language (ADR 16) and `post_to_ledger` (ADR 12, question 9) are decided. Task 2.7 is done.
- [x] Corrected the change: AGT-05 names every requirement of the CLI shell, AGT-12 no longer contradicts its own scenario, and two result types cover a Receipt without an Extraction and a total without a known currency.
- [x] Added what was missing: an upload cannot be undone by an Agent, GUI-06 does not name the Expense Category (task 2.4), and W1 replaces a scope that two documents call agreed (task 2.6).
- [x] Checked the glossary entry Agent Tool. Its text now explains Agent command, and *Avoid* no longer lists "action" and "skill", which our documents use with another meaning.
- [x] Added the export of the first `agent-tools` session, [agent-tools-tevel.md](../history/agent-tools-tevel.md), which PR #28 still needed.
- [x] Recorded one agent error in the improvement log (E35).
- [x] Checks: `openspec validate --all --strict` passes for all four changes, no relative link or anchor in the changed documents is broken, every cited requirement ID exists, and `git diff --check` reports nothing. Tests were not run, because no code changed on this branch.
- [ ] Glossary entry in [glossary.md](glossary.md) — not done: it waits for Roni's agreement (R5, task 2.1).
- [x] Recorded Tevel's reasons for the CLI names in the [design](../openspec/changes/agent-tools/design.md#agent-commands-in-the-cli).
- [x] Pushed the merge and the documents, updated the description of PR #28, and asked Roni, Shay and Aviel for the missing answers in one comment there. The PR stays a draft.
- [x] Session export: [2026-12-30-tevel-pr28-update.md](../history/2026-12-30-tevel-pr28-update.md). It ends before the last commit and push.
- [x] Review of the drafted reasons and conditions for switching (task 1.6): Tevel approved all 16, six of them with changes, and the [design](../openspec/changes/agent-tools/design.md#decisions) has the new text.

#### Blockers / Decisions

- Decision (Tevel): the CLI names describe each operation explicitly, keep the existing command hierarchy, and separate proposing a Correction from applying it, and reporting the posting status from executing a posting. The names still need Roni's agreement.
- Decision (Tevel): approve the 16 reasons and conditions for switching of the design, with these changes. This covers only the reasoning. It settles no pending team decision and changes no requirement.
  - A `rejected` Receipt gives a non-retryable error.
  - The main reason for Proposed Corrections only while a Receipt Needs Review is the human-review workflow and the limits of an Agent.
  - Access to an image stays subject to the privacy and authorization requirements.
  - A remote server could receive uploaded images, but adds infrastructure, authorization and data transfer.
  - The CLI names get a new condition for switching. The agent had first drafted "Roni finds a conflict with the CLI", which is a check done once and not a condition.
  - Pages are approved in principle, and the limits are left for the evaluation in M3.
- Already answered: ADR 12 question 9 (whole team) and the language of the CLI (ADR 16). Neither answers R1 to R5, S1, W1 to W4 or the CLI names.
- Blocker: nobody has answered in PR #28 yet. Roni's answers on R1 to R5, S1 and the CLI names, and the whole team's answers on W1 to W4, are missing.
- New open question S4: can an Agent propose values for a Receipt that has no Extraction? It stays pending. The agent and Tevel recommend no, until the core requirements define this. It does not block the merge.
- S3 stays open until ADR 12 question 3 is resolved.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Answer R1 to R5, S1 and the CLI names | Roni Ostrovsky | Before the merge of PR #28 |
| Answer W1 to W4 | Whole team | Before the merge of PR #28 |
| Add Agent Tool to the glossary (task 2.1) | Tevel Schlezinger, Roni Ostrovsky | After R2 and R5, before the merge of PR #28 |
| Decide S4 (task 1.8) | Tevel Schlezinger, Roni Ostrovsky | Before task 4.2 (M3) |

#### Personal reflection


### 2026-12-30 — Review of PR #29, the expense categorizer (#20)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 21:06 |
| End | 21:25 |
| Members | Tevel Schlezinger (individual session with Claude Code) |
| Type | Review |

#### Planned

- Answer the ten open questions of [PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29).
- Review how the categorizer uses the pipeline, Retry and Fallback, the provider check, the telemetry and the Posting Policy.
- Check whether it fits the experiment tools of [PR #30](https://github.com/tevel-schlez/ReceiptLens/pull/30).
- Limits: no change to the branches of other members, no live model call, and nothing submitted without Tevel's approval.

#### Achieved

- [x] Reviewed PR #29 at `c251be1` in temporary checkouts, which were removed afterwards. No defect in existing behaviour was found.
- [x] Offline tests: 1774 pass and 2 are skipped, for the PR alone and merged with `main` at `ac3526f`. Pyright reports 0 errors on the merged version.
- [x] Trial merge with PR #30: 19 tests fail, because its seven configurations have no `categorization`. With `null` in them, 1817 tests pass and 2 are skipped.
- [x] Tested the merged tools with the categorizer on, against a local fake server. `run_report.py` refuses the run, `repair_sweep.py` leaves out the categorization cost, `experiment.py check` does not check the categorizer model or its key, and categorizer requests do not send `store: false`.
- [x] Submitted the [review of PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29#pullrequestreview-6565276263) as a comment with the required corrections, with Tevel's approval. It is not an approval of the PR.
- [x] Explained the findings for PR #30 to Aviel in a [separate comment](https://github.com/tevel-schlez/ReceiptLens/pull/30#issuecomment-8232071814).
- [x] Session export: [2026-12-30-tevel-pr29-review.md](../history/2026-12-30-tevel-pr29-review.md). A script made it from the local session log, and long tool input and output are shortened.

#### Blockers / Decisions

- Decision (Tevel): approve all ten proposals. Points 2, 4, 5, 7 and 9 need changes to CAT-03, CAT-05, a new CAT-08, [ADR 8](adr/0008-expense-categories.md) and the [Retry and Fallback Policy](retry-fallback-policy.md). The team still has to approve these changes.
- Decision (Tevel): a Retry after an invalid answer follows the shared policy, and its effect is measured. Whether a Retry changes the prompt remains a team decision.
- Decision (Tevel): accept that the categorizer has no hard deadline, document it, and reconsider it if the evaluation shows a problem.
- Decision (Tevel): the categorizer runs after the Repair Loop on the final extraction result, and `categorization` stays a required setting.
- Decision (Tevel): keep the import of the private `_GatedLM` for now, and make it public after PR #30 is merged.
- Recommendation: merge PR #29 before PR #30, and start no live experiment before the integration is verified.
- Blocker: Aviel's answers to the ten questions are missing, and PR #29 conflicts with `main` in this file.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Make the required corrections in PR #29 and resolve the conflict with `main` | Roni Ostrovsky | Before the merge of PR #29 |
| Answer the ten questions of PR #29 | Aviel Pertsovsky | Before the merge of PR #29 |
| Approve the changes to the requirements, ADR 8 and the Retry and Fallback Policy | Whole team | Before the merge of PR #29 |
| Check the corrections, then approve PR #29 | Tevel Schlezinger | After the corrections |
| Adapt PR #30 to the categorizer | Aviel Pertsovsky | After the merge of PR #29, before any live experiment |
| Make `_GatedLM` public | Not assigned | After the merge of PR #30 |

#### Personal reflection


### 2026-12-30 — VLM selection, compiled program and hook experiment prepared (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 13:09 |
| End | 14:35 |
| Members | Tevel Schlezinger (individual session with Claude Code) |
| Type | Research, implementation and documentation |

#### Planned

State at the start: branch `18-m2-vlm-evaluation` at `df8f645`, clean and equal to the remote branch. One other
Claude Code session was open in the same folder. It was idle and had finished its work.
At about 13:31 it became active again on this branch: it pulled Roni's commit `5957b0a` and edited other files.

- Find up to three VLM candidates in the official provider documentation, and recommend two finalists.
- Prepare a controlled experiment on `dev_validation`: configurations, commands, measures and costs.
- Prepare the proposal for ADR 9, with recommendations kept apart from approved decisions.
- Added during the session, because of the deadline: close the M2 gaps of #18 that need no live model.
- Added later: postpone the choice of the model, and complete the tools for the experiments so that they can start once it is approved.
- Added at the end: review the work, move it to a new branch from the latest `main`, commit it, and write a handover for Aviel.
- Limits: no live model call, no sealed data, no change to accepted requirements, and no push or PR without Tevel's approval.

#### Achieved

- [x] Compared GPT-5.4 mini, Claude Haiku 4.5 and Mistral Small 4 on image input, structured output, DSPy, dated versions, temperature, price and retention. The table and the sources are in [ADR 9](adr/0009-provider-and-model.md#candidates).
- [x] Checked Google Gemini as a zero-cost option, at Tevel's request. It cannot replace a finalist: it has no dated version, and its free tier trains on inputs, which EXT-09 forbids ([ADR 9](adr/0009-provider-and-model.md#gemini-as-a-zero-cost-option)). An earlier draft of ADR 9 said that Google gives no retention period. That was wrong: it is 55 days.
- [x] Checked the $10 monthly developer credits of a member's Google AI Pro student plan. They would cover the planned runs with Gemini 3.1 Flash-Lite under the paid privacy terms, after a prepayment of usually $5. Google does not say explicitly that student plans qualify. The missing dated ID remains.
- [x] Rewrote [ADR 9](adr/0009-provider-and-model.md) as a proposal, and updated its row in the [ADR index](adr/README.md). Its Decision section is empty.
- [x] Prepared the [experiment](../eval/experiments/adr-0009/README.md): two configurations that differ only in the model, a smoke test of two calls per model and a decision rule. Estimated cost: about 1.75 USD, and 3.20 USD in the high case. All M2 runs of the VLM together: about 14 to 25 USD.
- [x] Completed the tools for the experiments: [experiment.py](../eval/experiment.py) refuses a run and lists what is missing, such as an approval, a key, the contract tag or the prediction. [run_report.py](../eval/run_report.py) counts tokens, cost and failures of every kind of call. [repair_sweep.py](../eval/repair_sweep.py) calculates the Repair Limits 0 to 4 from one run. The harness and the metrics are unchanged.
- [x] The audit file now saves the model that the provider reports for every call. The shared interface is unchanged.
- [x] [Tested the complete workflow offline](../eval/test_experiment.py) with a fake server: two candidates, the Baseline comparison, all four repair configurations, Retry and Fallback, and the sweep against separate runs that get the same answers, also with several triggers and random answers. This checks the tools, not the models, and not how much a live model varies.
- [x] Checks, all offline: 1680 tests pass and 2 are skipped, strict pyright reports 0 errors, and `uv lock --check` and `git diff --check` pass. The OpenSpec change was not touched.
- [x] Found that EXT-08 rules out few-shot optimizers, because an example would send another Receipt to the provider. [optimize.py](../eval/optimize.py) therefore uses GEPA, which only rewrites the instructions. The pipeline can run a compiled program and refuses one with examples.
- [x] The requests now send `store: false`, so OpenAI does not keep the response for 30 days.
- [x] Prepared the four arms and the plan of the [hook experiment](m2-hook-experiment.md), the [run order with costs](../eval/experiments/README.md), and [ADR 10](adr/0010-repair-limit.md) as a proposal.
- [x] Renumbered the decomposition ADR from 18 to [19](adr/0019-ai-decomposition.md). The frozen contract links to the other ADR 18.
- [x] Reviewed the work before the commit. The tests of the sweep did not cover several triggers, and the text claimed too much. Both are fixed ([E33](improvement-log.md)). E34 records a wrong statement in a draft of ADR 9.
- [x] Moved the work to the branch `18-m2-experiment-tools`, from `main` at `7cc83de`, with the code and the documentation in separate commits. The files were compared with a backup.
- [x] Wrote the [handover for Aviel](m2-aviel-handover.md).
- [x] Wrote temporary [instructions for Aviel](aviel-instructions.md), who takes over the remaining evaluation work. The file is deleted when its checklist is done.
- [x] Pushed the branch and opened [PR #30](https://github.com/tevel-schlez/ReceiptLens/pull/30) against `main`, with Tevel's approval. Aviel, Shay and Roni are asked to review it.
- [ ] Compiled program, hook experiment and `test` run — not done: they need a live model. The harness also cannot open `test_official` yet.
- [ ] The experiment — not run: it waits for the approvals in [ADR 9](adr/0009-provider-and-model.md#approvals-needed-before-the-experiment).
- [ ] Prediction — not written: a member writes it before the run. The template is in the experiment plan.
- [x] Session export: [2026-12-30-tevel-m2-experiment-tools.md](../history/2026-12-30-tevel-m2-experiment-tools.md). It starts in the middle of the session, after the model research, and long outputs are shortened.

#### Blockers / Decisions

- Decision (Tevel): the choice of the provider and the model is postponed until the course staff answer, the student credits are checked and the team approves. ADR 9 stays proposed.
- Decision (Tevel): Aviel continues the remaining evaluation work of #18 and #19.
- No team decision was made in this session. Every recommendation below is the agent's, and approval is pending.
- Decision (Tevel): PR #27 was merged into `main` during this session, so this work goes into a new branch and not into the old one.
- Recommendation: the finalists are `gpt-5.4-mini-2026-03-17` and `claude-haiku-4-5-20251001`. They meet the dated version and temperature 0 with configuration only. Newer and cheaper models, such as Claude Haiku 5.5 and GPT-6 Luna, do not have a dated ID.
- Note: Claude Code is made by Anthropic, the provider of one finalist. The decision rule is therefore fixed before the run.
- Risk: Anthropic may reject our output schema, because it limits the number of union types. The smoke test settles this.
- Blocker: ADR 14 adds a row only after ADR 9 chooses a model, and reconsiders redaction when a provider keeps inputs. Both finalists keep them for up to 30 days. The team has to settle both points.
- Blocker: the evaluation contract is not frozen on `main`, and the tag `m2-contract` does not exist. The M2 rules require it before the first full `dev` run.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Ask the course staff whether `gemini-3.1-flash-lite` satisfies M2 rule 4 | Tevel Schlezinger | Before the contract is tagged |
| Check whether the developer benefits page shows the $10 credit | The member with Google AI Pro | Before the run |
| Approve or change the finalists, the decision rule and the proposed budget of 30 USD | Whole team | Before the run |
| Approve the terms of both providers for CORD v2, and add the rows to ADR 14 | Whole team, Roni Ostrovsky | Not set |
| Merge the frozen contract and set the tag `m2-contract` | Aviel Pertsovsky | Before the run |
| Decide what a Retry changes after a schema failure, and approve ADR 19 and the Retry and Fallback Policy | Whole team | Before the `m2` tag |
| Let the harness open `test_official` once | Shay Hahiashvili, Aviel Pertsovsky | Before the `test` run |
| Review the PR of `18-m2-experiment-tools` | Aviel Pertsovsky, Shay Hahiashvili, Roni Ostrovsky | Before the `m2` tag |
| Hold the handover talk and record it in the [handover](m2-aviel-handover.md) | Tevel Schlezinger, Aviel Pertsovsky | Before the first run |
| Write the prediction, then run the smoke test and the experiment | Aviel Pertsovsky | After the approvals |
| Record the decision in ADR 9 | Whole team | After the run |

#### Personal reflection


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
- [x] Session export: [agent-tools-tevel.md](../history/agent-tools-tevel.md). It was added in the evening session of the same day. A script made it from the local session log, and long tool input and output are shortened.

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

#### Personal reflection


### 2026-12-30 — Evaluation Contract Freeze (`m2-contract`) & PR #23 Approvals (#19)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 11:02 (Asia/Jerusalem) |
| End | 12:40 (Asia/Jerusalem) |
| Members | Aviel Pertsovsky (individual session with Antigravity) |
| Type | individual work session with Antigravity |
| Related | Issue #19; PR #23 approvals (`ADR 17` Q2–Q5, `post_to_ledger`, `REP-13`, `REP-08`); tag `m2-contract` |

#### Planned

- Fix cross-OS `manifest_sha256` mismatch (CRLF vs. LF) and stale `ADR 3` conditional wording in `docs/verifiability.md §7.1`.
- Freeze `eval/contract.yaml` (`1.0.0`), finalize `eval/claims.md` and `eval/contract-changes.md`, and write `docs/adr/0018-threshold-derivation.md`.

#### Achieved

- [x] Posted approvals on PR #23 for `ADR 17` (Q2, Q3 rule order, Q4, Q5), `post_to_ledger` (Option A), `REP-13`, and Tevel's seven `REP-08` refinements.
- [x] Normalised `manifest_sha256` to LF bytes in `data/fetch_cord.py` (`11fb8a5f886d9fe94eb64d2401fa227787f313102ff5f8340c142628df5a0869`) and synced `eval/contract.yaml`, `data/README.md`, and `docs/verifiability.md`.
- [x] Updated `docs/verifiability.md §7.1` to reflect accepted `ADR 3` (`Blind Extraction` adopted).
- [x] Froze `eval/contract.yaml` at `version: "1.0.0"` (`scale`, `meter`, `Must`/`Plan`/`Wish`, real Baseline references `50/98 = 51.0%` and `10.0%` F1, and Option A point-threshold rationale on `n = 100`).
- [x] Created `eval/claims.md` (`C-01`–`C-10`), `eval/contract-changes.md` (`"none"`), and [docs/adr/0018-threshold-derivation.md](adr/0018-threshold-derivation.md) (`Accepted`); updated [docs/adr/README.md](adr/README.md) and [docs/verifiability.md](verifiability.md).

#### Blockers / Decisions

- Decision (ADR 18, 2026-12-30): Kept `Auto-post Coverage` (`0.52`) and `Total Exact Match` (`0.90`) as point thresholds on `n = 100` (with 95% Wilson CIs reported alongside), because one-sided 95% Wilson lower bounds would require `61/100` and `95/100` (exceeding `Plan`).

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Open PR for `19-m2-contract-freeze`, merge to `main`, and tag `m2-contract` | Aviel Pertsovsky | 2026-12-30 |
| Optimize DSPy program on `eval/optimizer_slice.json` and run `dev` / paired / single `test_official` evals | Aviel Pertsovsky | 2026-12-30 |
| Run hook experiment with Tevel (`docs/m2-hook-experiment.md`) and write `docs/m2-eval-report.md` | Aviel Pertsovsky | 2026-12-30 |

### 2026-12-30 — Posting integration, the approved repair rules and privacy safeguards (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 12:42 |
| End | 13:00 |
| Members | Tevel Schlezinger (individual session with Claude Code) |
| Type | Implementation and documentation |

#### Planned

State at the start: branch `18-m2-posting-integration` at `80ea57c`, which holds the local commits of
`18-m2-vlm-evaluation` and `main` at `bc3c25f`. Roni's spec commit `7201a42` is only on the remote branch.

- Bring Roni's commit into this branch without a force-push and without a change to `18-m2-vlm-evaluation`.
- Implement the approved repair rules (REP-06, REP-08, REP-14 to REP-16).
- Connect the pipeline to the receipt checks, the Posting Policy and the metrics.
- Remove image metadata before a model call (EXT-08), and refuse providers that ADR 14 does not list (EXT-09).
- Record the sampling parameters and the context of every model call.
- Update ADR 3, 11, 12 and 17, the decomposition and the ADR index.
- Verification plan: offline tests only, then `pytest`, `pyright`, strict OpenSpec validation, `uv lock --check`
  and `git diff --check`. No live model call and no sealed data. No experiment is run, so no prediction is needed.

#### Achieved

- [x] Merged Roni's spec commit `7201a42` into this branch, without a conflict and without a change to `18-m2-vlm-evaluation`.
- [x] Repair Loop: the approved rules of REP-06, REP-08 and REP-14 to REP-16. Values are compared after normalisation, equal values keep the text of the First Extraction, nothing is applied from a call with another currency, and every applied repair that passes the needed rules gets a classification. The proposed versions of these rules are removed.
- [x] The result of the pipeline now goes through the receipt checks and the Posting Policy of the core, with the core's types for the repair. `decide` returns a Decision Record and posts nothing.
- [x] `metrics.py` reads the repair of every Receipt from the audit file of a run. All four experiment configurations run offline with the harness and the metrics.
- [x] EXT-08: the image is encoded again without its metadata before a call. The stored image does not change.
- [x] EXT-09: a model that ADR 14 does not list is refused at start-up, and a call can only go to the recorded address. The list is empty, because no provider is selected.
- [x] The prompt and the sampling parameters of a call are kept in its provenance. The configuration has to state the temperature.
- [x] ADR 3, ADR 12 (question 9) and ADR 17 (questions 2 to 5) now record what the whole team approved. ADR 11 stores one image per Receipt, as ING-10 and ADR 14 require. The ADR index, the shared context and the `cli` and `web-gui` designs follow ADR 16.
- [x] Updated [m2-decomposition.md](m2-decomposition.md), the [Retry and Fallback Policy](retry-fallback-policy.md) (still Proposed) and the README.
- [x] Checks, all offline: 1637 tests pass and 2 are skipped (1516 passed before the changes), strict pyright reports 0 errors, and the strict OpenSpec validation, `uv lock --check` and `git diff --check` pass.
- [ ] Categorizer — not integrated: [PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29) has open team questions and is not to be merged yet.
- [ ] First run with a live model — not done: no provider, key or budget (ADR 9). No experiment was run, so no prediction was needed.
- [x] Session export: [posting-integration-tevel.md](../history/posting-integration-tevel.md). It starts in the middle of the session, after the implementation, and long outputs are shortened.

#### Blockers / Decisions

- Decision (whole team, 2026-12-30): the four proposals of ADR 17, question 3, and the seven refinements of REP-08. Tevel, Shay and Aviel approved them in [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23), and Roni in the group chat.
- Decision (suggested by the agent, approved by Tevel, confirmed by Roni): a unit price that changes together with a quantity is `several_fields`, the stricter reading. Roni had asked about it in [PR #27](https://github.com/tevel-schlez/ReceiptLens/pull/27) and added the case to REP-08 (`5957b0a`).
- Decision (suggested by the agent, approved by Tevel, agreed by Roni, now in REP-01): no repair call is made when the core finds no currency for the First Extraction, because REP-16 would not let any value be applied. A receipt without a Currency Marker has the Default Currency and is repaired as usual.
- No recommendation of the agent was overruled in this session.
- Failures of the agent: [E31 and E32](improvement-log.md). E28 to E30 are used on the branch `18-m2-agent-tools-spec`.
- Limitation: encoding the image again was tested with generated images only, because the dataset is not on this computer. Its effect on the extraction is not measured.
- Limitation: a discount that is written with another sign counts as another value.
- Blocker: ADR 9, with the terms of the provider in ADR 14, blocks every live run. ADR 10 needs those runs.
- Blocker: `19-m2-contract-freeze` adds another ADR with number 18.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Review [PR #27](https://github.com/tevel-schlez/ReceiptLens/pull/27) again (Roni approved it on 2026-12-30) | Shay Hahiashvili | Not set |
| Decide ADR 9, record the terms in ADR 14, arrange the key and the budget | Whole team | Not set |
| Approve or reject ADR 18 and the Retry and Fallback Policy | Whole team | Not set |
| Decide what a Retry changes after a schema failure | Whole team | Not set |
| Give one of the two ADRs with number 18 another number | Tevel Schlezinger, Aviel Pertsovsky | Not set |
| Write a prediction, then run the four configurations on `dev` | Tevel Schlezinger | After ADR 9 |
| Update the rows of ADR 17 and ADR 5 in `verifiability.md`, and add REP-14 to REP-16 | Aviel Pertsovsky | Not set |

#### Personal reflection


### 2026-12-30 — Review of PR #27 with spec changes to it, and the categorizer (#20)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 11:00 |
| End | 16:11 |
| Members | Roni Ostrovsky (absent: Tevel Schlezinger, Shay Hahiashvili, Aviel Pertsovsky — individual session with Claude Code) |
| Type | PR review and individual work session, with Claude Code |

#### Planned

- Build a first version of the expense categorizer, tested with a temporary stub model instead of a real one.
- Review Tevel's [PR #27](https://github.com/tevel-schlez/ReceiptLens/pull/27) (the Repair Loop, Retry and Fallback, telemetry and the evaluation pipeline) against the specs, and contribute the spec changes that it needs.

#### Achieved

Categorizer:

- [x] Built the first version in `services/ai/src/receiptlens_ai/categorizer.py` ([`3733e61`](https://github.com/tevel-schlez/ReceiptLens/commit/3733e61)): one Expense Category per Receipt from the closed list (CAT-01 to CAT-07), with validated output, a limited number of tries and a record of every call.
- [x] Tested it against a local stub model. With `main` at `bc3c25f`, 1290 tests pass and 2 are skipped, and strict pyright reports 0 errors. No live model was called, so the tests do not show that a real model follows the prompt.
- [x] Listed ten questions that the specs leave open, with Roni's opinion on each, in [ADR 8](adr/0008-expense-categories.md#open-points) ([`9184d6f`](https://github.com/tevel-schlez/ReceiptLens/commit/9184d6f)), and opened [PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29) to ask the team.
- [x] After PR #27 was merged, merged `main` (`7cc83de`) into the branch and used its modules in the categorizer ([`4916f4d`](https://github.com/tevel-schlez/ReceiptLens/commit/4916f4d)): only providers that ADR 14 records (EXT-09), the failure classification and the waits of the [Retry and Fallback Policy](retry-fallback-policy.md) (§3 and §5), an OpenTelemetry span for every try, and a record of what was sent. 1759 tests pass and 2 are skipped, and strict pyright reports 0 errors. No live model was called.
- [x] Added `CATEGORY_LIST_VERSION = "v1"` to the core, with a test that ties the list and its order to it, as Shay asked in the review ([`1bf37db`](https://github.com/tevel-schlez/ReceiptLens/commit/1bf37db)).
- [x] Connected the categorizer to the evaluation pipeline, also from Shay's review ([`3df0f77`](https://github.com/tevel-schlez/ReceiptLens/commit/3df0f77)). It runs on the result after repair. A run saves one Expense Category per Receipt in the audit file, its cost counts in the mean cost per Receipt (EXT-10), and `eval/metrics.py` reads the categories for the Auto-post figures. The pipeline configuration must now state `categorization`. 1774 tests pass and 2 are skipped, and strict pyright reports 0 errors.
- [x] Changed the wording of CAT-03, CAT-06 and their rows in [verifiability.md](verifiability.md), as Shay asked and with Aviel's consent ([`6e898a0`](https://github.com/tevel-schlez/ReceiptLens/commit/6e898a0)). `openspec validate --strict` passes.
- [x] Explained the changes to shared files in [a comment on PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29#issuecomment-8223553726), and asked the team to approve them.
- [ ] A run with a live model — not done: no provider is recorded in ADR 14 yet.

Review of PR #27, and Roni's two commits to it (documents only, no code):

- [x] Contributed the repair rules that the whole team approved ([`7201a42`](https://github.com/tevel-schlez/ReceiptLens/commit/7201a42)): REP-06 and REP-08 changed, REP-14 to REP-16 are new.
- [x] Reviewed Tevel's changes and decisions at `df8f645`, and [approved the PR](https://github.com/tevel-schlez/ReceiptLens/pull/27#pullrequestreview-6559390018). The code follows REP-06, REP-08 and REP-14 to REP-16, and no bugs were found. In a separate clone, 1637 tests pass and 2 are skipped, strict pyright reports 0 errors, and the strict OpenSpec validation passes.
- [x] Contributed what the review found missing in the specs ([`5957b0a`](https://github.com/tevel-schlez/ReceiptLens/commit/5957b0a)): REP-01 now says that repair does not start for a Receipt without a currency, and REP-08 names a unit price that changes together with a quantity.
- [x] Session export — not done yet: Roni exports the session into `history/` and links it here.

#### Blockers / Decisions

- Decision (Tevel, confirmed by Roni): a unit price that changes together with a quantity is `several_fields`, because a unit price is an Amount (REP-08).
- Decision (Tevel, agreed by Roni): no repair call is made for a Receipt without a currency (REP-01).
- The approval of PR #27 does not cover its open proposals: ADR 18, the Retry and Fallback Policy, and the image key `images/<receipt_id>`. They need the whole team.
- PR #27 is merged. Shay approved it on 2026-12-30, after the changes that Shay had requested on 2026-12-29.
- Shay [answered the ten questions](https://github.com/tevel-schlez/ReceiptLens/pull/29#issuecomment-8219831135) of PR #29: points 1 to 4 and 6 to 10 are approved, some with additions. For point 5 (the wait before another try), Shay asked for the rules of PR #27. The code now follows them. Shay [confirmed this](https://github.com/tevel-schlez/ReceiptLens/pull/29#issuecomment-8222417085) and the check for recorded providers. This is not a team decision yet.
- Decision (Roni): saving the categories in an evaluation run belongs in PR #29, because it is part of the categorizer.
- Open: after an invalid answer, the same request is sent again with temperature 0, so the answer may be the same. PR #27 does the same.
- Blocker: PR #29 is not to be merged before Tevel and Aviel have answered its ten questions, and the team has approved the changes to shared files.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Answer the ten questions in PR #29 | Tevel Schlezinger, Aviel Pertsovsky | Not set |
| Approve the changes to `pipeline.py` and the required `categorization` setting | Tevel Schlezinger | Not set |
| Approve points 8 and 9 and the change to `eval/metrics.py` | Shay Hahiashvili | Not set |
| Approve the final wording in `docs/verifiability.md` | Aviel Pertsovsky | Not set |
| Decide what a Retry changes after an invalid answer, for the extractor and the categorizer | Whole team | After the first `dev` run |
| Export the session into `history/` and link it here | Roni Ostrovsky | Not set |

### 2026-12-30 — Approvals on PR #23, the review of PR #27, and the fixes from Tevel's review of PR 2 (#17)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 to 2026-12-30 |
| Start | 23:06 (2026-12-29) |
| End | 12:17 (with breaks, the longest from 00:50 to 08:48) |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel Pertsovsky — individual session with Claude Code) |
| Type | PR review and individual work session, with Claude Code |

#### Planned

- Answer Roni's two questions on PR #23.
- Review Tevel's PR #27, and check how it fits our code.
- Answer Tevel's review of PR 2, and prepare its last update.

#### Achieved

On the night of 29 December:

- [x] [Answered Roni](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8200080739) on [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23). Shay agreed with Roni on both questions, and approved questions 2, 4 and 5 of [ADR 17](adr/0017-shared-extractor-interface.md#open-questions) and the order of the rules in question 3. The answer also lists the places in Roni's files that still showed Shay's decisions in ADR 6 as not confirmed.
- [x] Reviewed [PR #27](https://github.com/tevel-schlez/ReceiptLens/pull/27) (the Repair Loop and the evaluation pipeline) at `3eb5038`, and posted the [review](https://github.com/tevel-schlez/ReceiptLens/pull/27#pullrequestreview-6552506828) as "Request changes" after Shay approved the text. Claude Code ran the checks in a separate clone, without a real model:
  - The error text of the provider was saved in `predictions.jsonl` and in the audit file. With a made-up key in the error message, the key was saved too. This is the one fix asked for before the merge.
  - A correct repair was rejected, or classified too strictly, when the answer also wrote something else differently, such as a description in capitals.
  - After a rejected key, the Repair Loop still made all its calls.
  - On our side, `decide_posting` let a `risky` repair with the type of PR #27 pass ([E27](improvement-log.md)).
  - Merged with `main`, PR #23 and PR 2, all 1388 tests pass, strict pyright reports 0 errors, and the strict OpenSpec validation passes.
- [x] [Accepted](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8202461928) the new requirement REP-13 with Tevel's condition: the Repair Loop stops when no Retry is permitted, even if Fallback is.

On 30 December:

- [x] Checked Tevel's fixes in PR #27 at `2a3cf68`. The key is no longer saved, and the Repair Loop stops after the first rejected call. The same merge passes 1420 tests.
- [x] Checked Tevel's four proposals for ADR 17, question 3, and the proposed change to REP-08 against the specs, ADR 3 and the Posting Policy. Shay [approved them](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8213191952) with additions (see below).
- [x] Tevel answered with [seven refinements](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8215992743). Claude Code compared them with Shay's approval and found no difference, and Shay [confirmed them](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8216178881).
- [x] Tevel [requested changes](https://github.com/tevel-schlez/ReceiptLens/pull/26#pullrequestreview-6557495462) on PR 2, with five points. Claude Code confirmed all five:
  - **Fixed, test first** (`fcc726a`): dates with a weekday, a time or `Nopember` are now read. Two-digit years stay Unreadable. The line about the accepted formats in [ADR 4](adr/0004-missing-or-invalid-dates.md) is updated.
  - **Recorded as known limitations**, without a code change (`ee69b36`): the other four, in [ADR 6](adr/0006-currency-and-amount-normalisation.md), the [Baseline README](../eval/baseline/README.md) and the [harness README](../eval/README.md).
  - No saved result or reported number changes. The saved Baseline runs contain no date text.
- [x] Fixed the `risky` comparison in `decide_posting`, test first (`fcc726a`).
- [x] Recorded in ADR 6 and the documents that refer to it that the group approved its settings (`c2e9737`).
- [x] Prepared the last update of PR 2, after Tevel approved PR #23 at 10:59 and Roni merged it at 11:47:
  - Merged `main` into the branch (`2cc387c`). Three files had conflicts, and both sides were kept. PR #27 already uses E21 to E24 in the improvement log, so our E21 and E22 are now E25 and E26.
  - Closed the places in the specs, the design documents and the glossary that still showed Shay's decisions in ADR 6 as not confirmed (`25590f5`). The marks of all other decisions stay.
  - Updated the glossary entry *Dataset Split*, the handover line in [m2-ownership.md](m2-ownership.md), and the old lines in the README and the [datasheet](../eval/datasheet.md) (`3aec7d9`). The glossary and the domain model now name Roni as their owner (`231e85f`).
- [x] After the merge, all 1191 tests pass, strict pyright reports 0 errors, and the strict OpenSpec validation passes for the three changes. In a trial merge with PR #27 at `273f008`, only the improvement log and the journal have conflicts, and all 1518 tests pass.
- [x] Pushed the update at 12:17, with [an answer to Tevel's review](https://github.com/tevel-schlez/ReceiptLens/pull/26#issuecomment-8217641906). Tevel approved PR 2 and merged it at 12:27 (`bf3ed68`). Tevel's approval has two comments about date formats that are still not read or are misread, such as `25/12/2026 14:30 WIB`. They did not block the merge, and are not handled yet.
- [x] Exported the session in [export 07](../history/2026-12-30-shay-m2-pr2-07.md) (29 December 22:08 to 30 December 12:17), built like exports 05 and 06. It was added after the merge, directly on `main`, as Shay asked.

#### Blockers / Decisions

- Decision (group, reported by Shay): the group approved Shay's individual decisions in ADR 6 earlier. The exact date was not recorded. The two settings of ADR 4 are still Shay's individual decisions. Tevel agreed with them on 29 December.
- Decision (whole team, on PR #23): questions 2, 4 and 5 of ADR 17, the order of the rules in question 3, EXT-04, REP-13, and `post_to_ledger` only reports the outcome (LED-02). [Tevel](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8201823248), [Roni](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8202062048) and [Aviel](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8202392824) approved after Shay.
- Decision (Shay and Tevel, waiting for Roni and Aviel): the four proposals of question 3, and the change to REP-08 with the seven refinements. Claude Code suggested the additions below, and Shay approved them:
  - A repair or a Blind Extraction that gives another currency than the First Extraction is not applied.
  - A Field with an equal value keeps the text of the First Extraction.
  - Every repair that fits no other classification is `risky`.
- Decision (suggested by Claude, approved by Shay): in `decide_posting`, only `non_posted_field` and `two_rules` pass, as AP-8 says. Any other value, also an unknown one, sends the Receipt to Needs Review.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Check PR #27 again after the change to REP-08 | Shay Hahiashvili | Not set |
| Decide what to do with Tevel's two comments about date formats | Shay Hahiashvili | Not set |

### 2026-12-30 — AI Decomposition and ADR 18 (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-30 |
| Start | 00:36 |
| End | 01:36 |
| Members | Tevel Schlezinger (individual session) |
| Type | Documentation |

#### Planned

- Write the decomposition, the contracts and the degradation table of the AI component
  ([#18](https://github.com/tevel-schlez/ReceiptLens/issues/18)).
- Write an ADR for the decomposition.

#### Achieved

- [x] [m2-decomposition.md](m2-decomposition.md): a diagram with deterministic and
  LLM/VLM steps, the contracts of Extraction and Repair Attempt, validation at each
  boundary, the degradation table, and what is not finished. Categorization is not
  built, so its section only points to the requirements.
- [x] [ADR 18](adr/0019-ai-decomposition.md), with status Proposed, and its row in the
  [ADR index](adr/README.md).
- [x] The [Retry and Fallback Policy](retry-fallback-policy.md) no longer lists the
  Evaluation Harness integration as deferred, because it is implemented.
- [x] Tevel reviewed the drafts of Claude Code in two rounds before any file was
  written. The corrections include all four repair configurations in the diagram,
  the missing grounding check as a known limitation, and `CallNotStarted` separate
  from `ExtractorFailure`.
- [x] Verification: relative links and heading anchors resolve, the requirement IDs
  exist (REP-13 only in [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23)),
  and the diagram renders with Mermaid 13.0.0 in Chrome. At `2a3cf68`, 684 pytest
  tests passed and Pyright reported zero errors. No code was changed.
- [ ] Glossary entry for Degraded Mode — not done: a definition is proposed, but the
  owner of the glossary is not clear. [#20](https://github.com/tevel-schlez/ReceiptLens/issues/20)
  names Roni, and `.github/CODEOWNERS` names Shay.

#### Blockers / Decisions

No whole-team decision was made in this session. The decisions are Tevel's:

- Decision: Tevel's positions in ADR 18 are one complete Extraction call, a VLM that
  gets the image without a mandatory OCR step, and separate categorization. ADR 18
  stays Proposed until the whole team approves it.
- Decision: Arithmetic Validation is not described as proof of grounding.
- Open: A Retry after a schema failure sends the same request again. This does not
  clearly meet the M2 requirement that a Retry changes something. Sampling
  parameters are neither set nor recorded.
- Blocker: Provider and model selection remain open under
  [ADR 9](adr/0009-provider-and-model.md). No live model calls were made.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Approve or reject ADR 18 | Whole team | TODO |
| Decide what a Retry after a schema failure changes | Whole team | TODO |
| Confirm the glossary owner and decide on Degraded Mode | Roni and Shay | TODO |

Commit: [`3c0b038`](https://github.com/tevel-schlez/ReceiptLens/commit/3c0b03817f2e72bc9b16beab543071eeeb6eed4d)

Session export: [documentation-tevel.md](../history/documentation-tevel.md)

### 2026-12-30 — Evaluation Harness Integration (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 to 2026-12-30 |
| Start | 23:20 |
| End | 00:24 |
| Members | Tevel Schlezinger (individual session) |
| Type | Implementation |

#### Planned

- Integrate the AI extraction component with the Evaluation Harness.
- Connect First Extraction, Retry and Fallback, validation and Repair Loop.
- Preserve provenance and aggregate model call usage.
- Ensure no gold labels are passed to the model.
- Verify integration using offline tests.

#### Achieved

- [x] An extraction pipeline that the Evaluation Harness can run without any change
  to the harness. It connects the First Extraction with Retry and Fallback,
  Arithmetic Validation and the Repair Loop. The public Extractor interface is unchanged.
- [x] Total tokens, cost and latency per Receipt, including failed calls and waiting
  time. If one call does not report its usage or cost, that total is unknown, never 0.
- [x] No gold label reaches the model. A test runs the harness and looks for the
  label in the model request.
- [x] An audit file with one record per Receipt: every try and repair call with its
  output, triggers, Rule Results, applied changes with the values before and after,
  the repair source and classification, and the configuration. An existing file is
  never overwritten.
- [x] All four repair configurations can be selected: repair off, Repair Attempts
  only, Blind Extractions only, and both.
- [x] Code review by Claude Code of the first version: 0 Blocking, 3 Major and
  6 Minor findings. Tevel approved the corrections, except the deferred Minor 2,
  and Claude Code applied them:
  - One call that could not start ended the whole evaluation run. The pipeline now
    waits for a free worker before each Receipt, within a configured time (M1).
  - The audit had no Rule Results, no values of the changes, and no record of a
    permitted call that did not start (M2).
  - Regression tests were missing for applied and failed repairs, the audit, known
    cost, Blind Extractions and repair after Fallback (M3).
  - The audit path is checked before the first model call (Minor 1).
  - Configurations whose Blind Extractions cannot reach `min_occurrences`, and a
    switching threshold without both repair steps, are rejected (Minor 3 and 4).
  - The extractor version in `run.json` ends with a hash of the configuration, so
    that the experiment configurations can be told apart (Minor 5).
  - A redundant condition was removed, and the imports were organised (Minor 6).
- [x] The original failure of M1 was replayed through the harness with a local fake
  server. Without waiting, the run stopped after 1 of 3 Receipts. With a wait of
  5 seconds, all 3 finished.
- [x] One agent error recorded in the [improvement log](improvement-log.md) (E24).
- [x] Verification: 652 pytest tests passed in one run, Pyright reported zero
  errors, and strict OpenSpec validation and `git diff --check` passed.

No live model calls were made. The component is in
[pipeline.py](../services/ai/src/receiptlens_ai/pipeline.py). The wait for a worker is in
[vlm_extractor.py](../services/ai/src/receiptlens_ai/vlm_extractor.py).

#### Blockers / Decisions

No whole-team decision was made in this session. The decisions are Tevel's:

- Decision: Repair calls use the model that produced the successful First
  Extraction. This is not a fallback during repair, which stays open
  ([ADR 17](adr/0017-shared-extractor-interface.md#open-questions), question 6).
- Decision: Waiting for a worker before a Receipt has its own time limit, outside
  the execution time budget of the First Extraction. It is not a try, and it counts
  in the total latency. If no worker is free in time, the run stops with a technical error.
- Decision: The switching threshold is experimental and has no default value.
  [ADR 10](adr/0010-repair-limit.md) stays open.
- Decision: A Repair Limit of 0 with only Blind Extractions enabled stays valid,
  because 0 turns repair off (REP-02).
- Decision: The wait for a worker is a public function of the extractor module.
  Claude Code had used the private worker limit from the pipeline.
- Blocker: Provider and model selection remain open under
  [ADR 9](adr/0009-provider-and-model.md).
- Known limitation (privacy): The audit file and `predictions.jsonl` store the error
  messages of the provider as received. They are not filtered, so they could contain
  credentials or receipt text. This needs a follow-up before live evaluation.
- Known limitation: An unexpected programming error loses the audit record of that
  Receipt, including calls that were already paid for (Minor 2, deferred).
- Known limitation: A stopped run cannot be resumed. If it stops during its first
  Receipt, an empty audit file can remain, and the next run needs a new path.
- Known limitation: The configuration hash does not cover the code version or a
  provider address set in the environment. `run.json` records the Git SHA separately.
- Known limitation: Repair calls have no hard deadline and do not use the worker
  limit. With a time limit of 0.5 seconds, a slowly arriving answer took 4 seconds.
- Known limitation: The rejection of an audit folder without write permission has no test.
- Deferred: Posting Policy integration, logging of the full assembled context, the
  additional metrics of the evaluation team, and production telemetry and retention.

#### Reflection
- I learned how to integrate independent components while preserving their existing interfaces and policies.
- I understood the importance of recording every model call, including failures, for reliable evaluation.
- The code review highlighted the importance of validating configurations and handling resource limitations before running experiments.
- Offline testing allowed me to verify the complete pipeline without selecting a provider or spending money on model calls.
- The main remaining challenge is evaluating the pipeline on real receipts and choosing configuration values based on measured results.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Filter or leave out provider error messages in the saved files, before live evaluation (privacy) | Not assigned | Not set |
| Decide the provider, model and fallback (ADR 9) | Whole team | Not set |
| Decide whether repair calls also need a hard deadline | Whole team | Not set |
| List the Receipts seen during development (`SEEN`) before tuning on `dev`, so that the held-out result is known | Not assigned | Not set |
| Run the four repair configurations on `dev`, then decide the Repair Limit and the switching threshold (ADR 10) | Whole team | Not set |
| Integrate the Posting Policy | Not assigned | Not set |

Commit: [`38e308d`](https://github.com/tevel-schlez/ReceiptLens/commit/38e308d1bd57174cd8b5f9e0d5b1455f6dad993d)

Session export: [evaluation-harness-tevel.md](../history/evaluation-harness-tevel.md)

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

### 2026-12-29 — OpenTelemetry and Model Call Provenance (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 |
| Start | 22:21 |
| End | 23:16 |
| Members | Tevel Schlezinger (individual session) |
| Type | Implementation |

#### Planned

- Add an OpenTelemetry span for every model call.
- Record model identity, token usage, cost and latency.
- Preserve provenance for successful and failed calls.
- Preserve the existing Extractor interface and repair behaviour.
- Test the implementation offline.

#### Achieved

- [x] A span for every operation of the model, with the requested model, the
  answering model, tokens, cost and latency. An unknown value is left out, never 0.
- [x] An outer span for every extraction call of the F:irst Extraction, the Blind
  Extractions and the Repair Attempts, with its type, index, model role and outcome.
- [x] Provenance for successful and failed calls: tokens, cost, raw output and
  prompt version (EXT-07, REP-10). Storing it is not part of this session.
- [x] Trace context is passed to the worker threads of the First Extraction.
- [x] Code review by Claude Code of the first version: 0 Blocking, 2 Major and
  5 Minor findings. Tevel approved all of them, M1 with a different solution,
  and Claude Code applied the corrections:
  - A setup failure was traced as a model call, although no request was sent.
    It now has its own span name and does not count as a call or a try (M1).
  - The raw output and the prompt version were never recorded (M2).
  - Spans did not show the outcome or the type of the call (m1).
  - The model that answered was not recorded (m2).
  - Regression tests were missing (m3).
  - The OpenTelemetry SDK was a runtime dependency, although only the tests use
    it. It is now a dev dependency, and both packages are pinned (m4).
  - Lost comments were restored, and a worker is released even if the trace
    context cannot be attached (m5).
- [x] Offline regression tests, using a local fake server and a stubbed price:
  setup failures, timeouts and late answers, missing usage, concurrent calls,
  the real Repair Loop, and the absence of receipt text and credentials in spans.
- [x] Retry, Fallback and Repair behaviour is unchanged. Claude Code removed the
  tracing from the new code and compared the rest with commit `6d26177`. In
  `repair.py` only imports differ. In `retry_fallback.py` the setup-failure
  classification was moved in, and the check for a late answer moved into the
  span, with the same condition and result.
- [x] One agent error recorded in the [improvement log](improvement-log.md) (E23).
- [x] Verification: 616 pytest tests passed in one run, Pyright reported zero
  errors, and strict OpenSpec validation passed. `uv lock --check` and
  `git diff --check` passed. The workspace installs with and without the dev
  dependencies.

No live model calls were made. The component is in
[telemetry.py](../services/ai/src/receiptlens_ai/telemetry.py) and
[vlm_extractor.py](../services/ai/src/receiptlens_ai/vlm_extractor.py).

#### Blockers / Decisions

No whole-team decision was made in this session. The decisions are Tevel's:

- Decision: Keep the span active during the operation, and rename it if the setup
  failed. Claude Code had proposed creating the span after the call. The active
  span keeps the trace context for anything that runs inside the call.
- Decision: A started call means that no setup failure is known. It does not
  prove that a request was sent.
- Decision: The prompt version is a SHA-256 hash of the instructions and the
  input and output fields of the Signature, without any receipt data.
- Decision: Raw output is kept in the provenance only. Prompts, images, raw output
  and error messages are never put in a span.
- Decision: Record the type and outcome of each call now, instead of deferring it
  to the Evaluation Harness as Claude Code had recommended.
- Blocker: Provider and model selection remain open under
  [ADR 9](adr/0009-provider-and-model.md).
- Known limitation: A missing backend or model id fails before the operation
  begins. Only the outer span shows it, as not started.
- Known limitation: Direct `extract()` and `repair()` calls have no outer span, so
  their type and validated outcome are not traced.
- Known limitation: An unexpected local error inside DSPy counts as a started call.
- Known limitation: The span of a hanging call is exported only when the call ends,
  and is lost if the process stops first. The outer span still shows the timeout.
- Known limitation: The prompt version does not cover the text that the DSPy
  adapter adds. A DSPy or Pydantic upgrade can change it.
- Known limitation: The attribute names differ from
  [verifiability.md](verifiability.md) §7.3, for example for latency.
- Known limitation: The global history of DSPy keeps requests, including receipt
  images, in memory. This was already so before this session.
- Deferred: Verification of real provider prices, tracer configuration and export,
  cumulative token and cost aggregation, and Evaluation Harness integration.

#### Reflection
#### Reflection

- I learned the importance of distinguishing a successful model call from a successful extraction.
- I chose to keep the span active during execution while distinguishing setup failures from actual model calls.
- I chose to record the original model output and use a hash to identify the prompt version for reproducibility.
- The review helped improve the reliability of telemetry, especially when handling concurrent calls, failures and timeouts.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Decide the provider, model and fallback (ADR 9), then verify the real prices | Whole team | Not set |
| Configure the tracer and choose where spans are exported | Not assigned | Not set |
| Aggregate tokens and cost, and connect the Evaluation Harness | Not assigned | Not set |
| Align the attribute names of the spans and `verifiability.md` §7.3 | Not assigned | Not set |
| Decide how long raw output is kept, and limit the DSPy history (privacy) | Not assigned | Not set |

Commit: [`7ce7236`](https://github.com/tevel-schlez/ReceiptLens/commit/7ce7236e22c7e5d6812d8d16b3b5bb1e905ac19f)

Session export: [opentelemetry-tracing-tevel.md](../history/opentelemetry-tracing-tevel.md)

### 2026-12-29 — Retry and Fallback Implementation (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 |
| Start | 21:15 |
| End | 22:15 |
| Members | Tevel Schlezinger — Individual work session |
| Type | Implementation |

#### Planned

- Implement the Retry and Fallback component according to
  [retry-fallback-policy.md](retry-fallback-policy.md).
- Implement configuration parameters and configuration validation.
- Classify model failures and determine Retry and Fallback eligibility.
- Implement bounded retries and exponential backoff.
- Implement irreversible switching to a configured fallback model.
- Enforce shared extraction try and execution time limits.
- Preserve the single-call Extractor interface and keep Retry and
  Fallback separate from the Repair Loop.
- Record successful and failed extraction tries.
- Add offline unit and integration tests using stubbed model outputs.
- Verify that existing functionality remains unchanged.

#### Achieved

- [x] Configuration and validation, including rejection of a fallback
  that is the same as the primary model.
- [x] Failure classification.
- [x] Retry mechanism.
- [x] Backoff policy, including provider-requested waiting periods.
- [x] Fallback mechanism with an irreversible switch.
- [x] Execution time and extraction try limits, with a hard deadline
  for each call of the First Extraction.
- [x] Extraction try records. Calls that never started are not counted.
- [x] Offline unit and integration tests, using stubs and a local fake server.
- [x] Code review by Claude Code: 2 Blocking, 4 Major and 4 Minor findings.
  Claude Code applied the corrections that Tevel approved:
  - A model call can no longer start after its deadline (B1).
  - A setup failure of the fallback no longer loses the last actual
    failure or the try records (B2).
  - A late failure keeps its classification, and a late success is discarded (M1).
  - `ContextWindowExceededError` permits the fallback (M2, partly approved).
  - Outstanding workers are limited for the whole process (M3).
  - Regression tests were added for the findings (M4), and the four Minor
    findings were corrected.
- [x] Follow-up corrections: malformed model names, threads that cannot start,
  and changes of the worker limit while workers are active.
- [x] The [policy](retry-fallback-policy.md) was updated with the four changes
  that Tevel approved. It is still proposed.
- [x] Two agent errors recorded in the [improvement log](improvement-log.md) (E21, E22).
- [x] Verification: 554 pytest tests passed, Pyright reported zero errors,
  and strict OpenSpec validation passed.

No live model calls were made. The component is in
[retry_fallback.py](../services/ai/src/receiptlens_ai/retry_fallback.py) and
[vlm_extractor.py](../services/ai/src/receiptlens_ai/vlm_extractor.py).

#### Blockers / Decisions

No whole-team decision was made in this session. The decisions are Tevel's:

- Decision: Implement the existing proposed Retry and Fallback
  Policy. The approved corrections later refined it.
- Decision: Keep the conservative fallback classification. An unknown
  restriction does not permit the fallback, even with a different provider.
  Claude Code had recommended permitting it for a different provider.
  Provider-specific classification is deferred to [ADR 9](adr/0009-provider-and-model.md).
- Decision: Use one configurable worker limit, shared by all First
  Extractions in the process. It must be set explicitly, and it cannot
  change while workers are outstanding. Multiprocessing was excluded.
- Decision: Waiting for a worker counts toward the time limit of the call
  and toward the execution time budget.
- Blocker: The policy is still pending whole-team approval.
- Blocker: Provider and model selection remain open under ADR 9.
- Blocker: Final numerical configuration values, including the worker
  limit, require Dev experiments.
- Known limitation: A call that starts just before its deadline can reach
  the network just after it, and counts as a try.
- Known limitation: A provider that sends data very slowly keeps its worker
  occupied until the connection ends.
- Known limitation: Direct `extract()` and `repair()` calls, including
  Blind Extractions, still limit inactivity rather than the entire model call.
- Deferred: OpenTelemetry, token and cost aggregation, Evaluation Harness
  integration, and keeping the try budget across Delivery Attempts.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Approve or reject the Retry and Fallback Policy, including the early end and the last-failure rule of EXT-04 | Whole team | Not set |
| Review the early end and the last-failure rule of EXT-04 | Roni Ostrovsky | Not set |
| Decide the provider, model and fallback (ADR 9), then the provider-specific classification | Whole team | Not set |
| Choose the configuration values and the worker limit with Dev experiments | Tevel Schlezinger | Not set |
| Set the worker limit at startup when the component is integrated | Tevel Schlezinger | Not set |
| Decide whether repair calls also need a hard deadline | Whole team | Not set |
| Add OpenTelemetry spans, tokens and cost for every model call | Tevel Schlezinger | Not set |

#### Reflection

- I learned that passing tests does not necessarily guarantee correctness, especially when dealing with concurrency and time limits.
- I chose to keep the conservative fallback policy because provider-specific restrictions are still unknown.
- I preferred a shared worker limit over multiprocessing to keep the implementation simpler while controlling resource usage.
- The code review helped identify missing edge cases and improve the reliability of the implementation.

Commit: [`3da30b4`](https://github.com/tevel-schlez/ReceiptLens/commit/3da30b4470db05e85d09e0da98a7f85c2196bca8)

Session export: [retry-fallback-implementation-tevel.md](../history/retry-fallback-implementation-tevel.md)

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

### 2026-12-29 — AI Extraction Integration and Repair Loop (#18)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 |
| Start | 18:18 |
| End | 20:26 |
| Members | Tevel Schlezinger — Individual work session |
| Type | Implementation |

#### Planned

- Complete the integration between the VLM Extractor and the deterministic core.
- Use `complete()`, `normalise()` and `validate_arithmetic()` without duplicating the existing core logic.
- Test the complete extraction and arithmetic validation flow using a Stub LM.
- Implement the Repair Trigger selection according to the existing requirements and decisions.
- Begin implementing the bounded Repair Loop.
- Add offline tests for the implemented functionality.
- Verify that pytest and Pyright pass.

#### Achieved

- [x] Integration with the deterministic core using `complete()`,
  `normalise()` and `validate_arithmetic()`.
- [x] Arithmetic validation integration tests using stubbed model outputs.
- [x] Deterministic Repair Trigger selection.
- [x] Bounded Repair Loop implementation with a shared in-memory Repair Limit.
- [x] Blind Extractions, Candidate Value collection and unique single-Field repair selection.
- [x] Repair Attempts with typed triggers, acceptance checks and failure handling.
- [x] Deterministic change detection, Repair Classification and Repair Source.
- [x] Configuration support for all four repair experiment arms.
- [x] Code review, evaluation of findings and implementation of approved corrections.
- [x] Regression tests for the reviewed defects.
- [x] Verification: 432 pytest tests passed, Pyright reported zero errors,
  and strict OpenSpec validation passed.

No live model calls were made.

#### Blockers / Decisions

- Decision: A failing Line Rule prevents arithmetic eligibility,
  in accordance with POL-06.
- Decision: A not_applicable Total Rule does not start repair
  and does not consume the Repair Limit.
- Decision: Unreadable amounts belonging to Voided Line Items
  do not generate dedicated Unreadable Field triggers.
- Decision: Unexpected model errors are returned as typed
  extraction failures. Configuration errors are not hidden.
- Decision: Candidate Values are collected only for Fields
  relevant to arithmetic validation.
- Decision: Preserve raw printed text comparisons for Candidate
  Values and Repair Classification. Normalised comparisons
  were considered but not adopted.
- Proposed position, pending team approval: Extend existing
  repair classifications to accommodate complex successful
  repairs safely, with human review when evidence is insufficient.
- Proposed position, pending team approval: Repairs that discover
  additional Line Items should be eligible for human review,
  rather than automatic posting.
- Blocker: Unclassified successful repairs and repairs that add
  Line Items remain rejected until the classification and
  acceptance policies are agreed upon.
- Blocker: Trigger rotation and the proposed repair acceptance
  policy remain pending whole-team approval.
- Blocker: Repair Limit persistence, telemetry, Posting Policy
  integration and Evaluation Harness integration are incomplete.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Implement Retry and Fallback orchestration | Tevel Schlezinger | TODO |
| Add OpenTelemetry to model calls | Tevel Schlezinger | TODO |
| Decide remaining repair classification and acceptance questions | Whole team | TODO |
| Integrate the Repair Loop with the Evaluation Harness | Tevel and Aviel | TODO |
| Align repair results with the Posting Policy | Tevel and Shay | TODO |

#### Personal Reflection
- I implemented the Repair Loop incrementally, testing each component before integrating it into the complete workflow.
- The code review demonstrated that passing all tests does not necessarily guarantee compliance with every requirement, especially when integration scenarios are missing.
- I preferred conservative repair decisions to increasing Auto-post Coverage at the risk of introducing incorrect financial information.
- I decided to preserve raw-text comparisons rather than use normalised values for Repair Classification.
- I deferred changes requiring group approval instead of introducing new architectural decisions independently.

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
- [x] **Session export (F1):** Saved to [history/2026-12-29-aviel-m1-fixes.md](../history/2026-12-29-aviel-m1-fixes.md).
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

### 2026-12-29 — Handover talk on the glossary and the domain model (#17, #20)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 |
| Start | 20:10 (approximate) |
| End | 21:00 (approximate) |
| Members | Shay Hahiashvili, Roni Ostrovsky (absent: Tevel Schlezinger, Aviel Pertsovsky) |
| Type | meeting |

#### Planned

- Hand the [glossary](glossary.md) and the [domain model](domain-model.md) over from Shay to Roni.

#### Achieved

- [x] Shay asked three questions about the glossary and the domain model, and Roni answered:
  1. What happens when an amount that is already posted in the Ledger turns out to be wrong? Shay corrected the answer: the reversal is of the Ledger Entry, not of the Receipt, and the Receipt is not uploaded again.
  2. What is the difference between Not Printed, Unreadable and Not Extracted? The answer was correct.
  3. What can a Reviewer do that an Agent cannot? The answer was correct.
- [x] The questions and answers are in [m2-ownership.md](https://github.com/tevel-schlez/ReceiptLens/blob/00be12284950470f6a8042c21c465469aeebe8e8/docs/m2-ownership.md), which Roni pushed to [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23) (`00be122`).
- [x] The handover is complete. Shay confirmed it after the talk.

#### Blockers / Decisions

- Decision (Shay and Roni): only Shay asks, as the course requires: the M2 spec asks for the questions that the incoming owner was asked. This changes the earlier plan: [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17) said "in both directions" until its wording was changed after the talk, and the [entry of 2026-12-25](#2026-12-25--m2-start-decisions-predictions-and-project-setup-17) says that both use *Questions for a teammate*.
- **Confirmation of the group decisions (F2) — Shay Hahiashvili:** Shay confirms having agreed to the decisions below. This is only Shay's confirmation, not Roni's.
  - The group decisions of 2026-12-05: two posting outcomes, one Expense Category per Receipt, and exact arithmetic without a tolerance.
  - ADR 2 to 7, 12, 13, 16 and 17, of 2026-12-25 to 2026-12-29. The text of ADR 13 is in [PR #25](https://github.com/tevel-schlez/ReceiptLens/pull/25), which is not merged yet.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| In PR 2, after #23 is in `main` and `main` is merged into the PR 2 branch: set the last line of `docs/m2-ownership.md` to "Handover complete: 2026-12-29, confirmed by Shay." Roni asked Shay to do this | Shay Hahiashvili | Not set |
| In PR 2, at the same point: update the glossary entry *Dataset Split*. The precision gate uses only `test_official`, and `test_extended` is not used in M2 | Shay Hahiashvili | Not set |

### 2026-12-29 — Reviews of PR #23 and PR #24, and preparing PR 2 (#17)

| Field | Value |
| --- | --- |
| Date | 2026-12-29 |
| Start | 18:04 |
| End | 22:14 (with a break for the handover talk above) |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel Pertsovsky — individual session with Claude Code) |
| Type | PR review and individual work session, with Claude Code |

#### Planned

- Review Tevel's PR #24 and check that the VLM extractor works with the core and the harness.
- Prepare PR 2 for opening.

#### Achieved

- [x] On the evening of 28 December: Roni fixed all the points of Shay's review of [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23) in `058a753`. Claude Code checked each point, and Shay [approved](https://github.com/tevel-schlez/ReceiptLens/pull/23#pullrequestreview-6536264784) the PR.
- [x] Later that evening, Tevel [answered](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8165338279) the two open questions about the agent tools and [requested changes](https://github.com/tevel-schlez/ReceiptLens/pull/23#pullrequestreview-6536973952). PR #23 is still open. Tevel asks for three text fixes:
  - ADR 15: one of two photos of the same receipt can be rejected only while it Needs Review. The case where both are already posted stays open in ADR 12.
  - GUI-05: an Unreadable Field has no text, so the scenario can't show its printed text.
  - The Personal CLI Token may also allow agent-specific operations, under the same constraints. Confirming, rejecting and applying a Correction stay only in the GUI.
- [x] Reviewed Tevel's [PR #24](https://github.com/tevel-schlez/ReceiptLens/pull/24) (the VLM extractor) at `c421412`. Claude Code ran the checks in a separate clone:
  - Its 345 tests pass, strict pyright reports 0 errors, and the strict OpenSpec validation passes.
  - Merged with PR 2, all 1080 tests pass. Only [m2-first-versions.md](m2-first-versions.md) conflicts, because both PRs add a section to it.
  - 12 more tests ran the extractor with our harness, core and metrics against a fake model server on the same computer, with made-up receipts. **No real model was called.** These tests are not in the repository.
- [x] After Shay approved the text: posted the [review](https://github.com/tevel-schlez/ReceiptLens/pull/24#pullrequestreview-6547766521) as "Request changes". The extractor fits the interface. The review asks for these fixes before the merge:
  - A real timeout is returned as `error` instead of `timeout`.
  - An answer that the provider cut off is accepted. The test got `Rp 24.0` instead of `Rp 24.000`.
  - One malformed answer from the provider stops the whole harness run.
  - The PR is linked to #18, so merging it would close that issue.
- [x] Shortened the docstring of `RawExtraction` in [extraction.py](../services/core/src/receiptlens_core/extraction.py), test first. DSPy sends it to the model, and it said that null is accepted for some Fields, while Tevel's prompt forbids null. The explanation is now a code comment, and the behaviour is the same. The fake model server confirmed that the text is no longer sent.
- [x] All 1058 tests pass, strict pyright reports 0 errors, and the strict OpenSpec validation passes.
- [x] Updated part 1 of [Shay's M2 reflection](reflections/m2-shay.md) with these reviews and with Shay's own words about them.
- [x] Reviewed Aviel's [PR #25](https://github.com/tevel-schlez/ReceiptLens/pull/25) at `af86123`. After Shay approved the text: posted the [review](https://github.com/tevel-schlez/ReceiptLens/pull/25#pullrequestreview-6548659733) as "Request changes". Four fixes are needed before the merge: the two missing Review Reasons, the wording about the Decision Record in ADR 13, the optimizer slice in ADR 7, and the old 0.40 in the README. Three more points can be a later commit, before the `m2` tag. Shay agrees with ADR 13 and with 0.52 as the Must for Auto-post Coverage.
- [x] Tevel [fixed](https://github.com/tevel-schlez/ReceiptLens/pull/24#issuecomment-8196366236) the four points of the review of PR #24 in `78d4e83`. Claude Code checked them again at `efc904e` in a separate clone, with the fake model server and our harness. All four hold:
  - Our own time limit returns `timeout`, a cut-off answer returns `schema_invalid`, and a malformed answer returns `error`. This is the same for `extract()` and `repair()`.
  - The harness finishes a run with such failures, and scores the receipts after them.
  - The PR is no longer linked to #18, and #18 is open.
  - The PR's 357 tests pass. Merged with PR 2, all 1093 tests pass, and so do 13 more tests that are not in the repository. Strict pyright reports 0 errors and the strict OpenSpec validation passes on both. **No real model was called.**
- [x] [Approved](https://github.com/tevel-schlez/ReceiptLens/pull/24#pullrequestreview-6550189557) PR #24. Tevel merged it into `main` at 22:10, with a merge commit (75b3d85).
- [x] Checked PR #23 at `894413b`. Roni fixed the three points of Tevel's review, and the strict OpenSpec validation passes for its three changes. Tevel has not reviewed the fixes yet.
- [x] Changed the wording of the handover task in [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17), as decided in the handover talk.
- [x] Repeated the trial merge in a separate clone, in the order #24, #25, #23, PR 2. After it, all 1093 tests pass and strict pyright reports 0 errors. The strict OpenSpec validation fails, because REP-12 and EXT-04 become too long when #23 and #24 are both merged (see below).
- [x] Updated the description of PR 2 and parts 1 and 6 of [Shay's M2 reflection](reflections/m2-shay.md).
- [x] Aviel [fixed](https://github.com/tevel-schlez/ReceiptLens/pull/25#issuecomment-8197731685) the four required points of the review of PR #25 in `de44aca`. Claude Code checked them in a separate clone, and all four hold:
  - The verification plan has all 18 Review Reasons, and ADR 13 says correctly what the Extraction and the Decision Record store.
  - The seed gives the same 100 receipts for the optimizer slice. All of them are in `dev_train`, and none is in `test_extended`.
  - The README says 0.52. The PR's 322 tests pass.
- [x] [Approved](https://github.com/tevel-schlez/ReceiptLens/pull/25#pullrequestreview-6550566571) PR #25. It is not merged yet. Points 5 to 7 of the first review stay open until the `m2` tag, and the two notes about the contract until the `m2-contract` tag.
- [x] Checked our side once more before opening PR 2: the tasks of #17, this journal, the reflection, the improvement log, the other documents and the content of the branch. No API key, private file or sealed data was found. Four things were missing or out of date:
  - The improvement log had no entry for five mistakes of the agent, found on 28 and 29 December. They are now in [E25 and E26](improvement-log.md). They were E21 and E22 until 30 December, when they were renumbered because PR #27 uses E21 to E24.
  - The entry of 28 December about PR #23 stopped at 22:14. It now covers the whole evening.
  - The description of PR 2 did not have Aviel's fixes yet. It is updated.
  - The status text at the top of #17 is from 26 December. Shay approved a new one, to be used when PR 2 is open.
- [x] Repeated the trial merge with the new commit of PR #25 and these changes. The improvement log now conflicts too, because PR #24 also adds entries at the top. Both sides are kept. The other results are the same.
- [x] PR 2 is open for review since 21:59: [PR #26](https://github.com/tevel-schlez/ReceiptLens/pull/26). Reviews are requested from Tevel and Aviel. Merging it will not close #17. Its link is in part 1 of the reflection, and #17 has the new status text.
- [x] Exported the session in [export 06](../history/2026-12-29-shay-m2-pr2-06.md) (18:04 to 22:00), built like export 05. Only the closing step, which adds the two exports and updates this journal, comes after it.
- [ ] A run with a real model — not done: the full dev run belongs to Aviel (#19), after the `m2-contract` tag.

#### Blockers / Decisions

- Decision (group, confirmed by Shay): the update of [ADR 16](adr/0016-technology-stack.md) is approved. The CLI will be in Python in `services/cli/`, and the web front end in Next.js in `apps/web/`. The event store and the object store stay open.
- Decision (Shay, on Tevel's follow-up in ADR 4): the caller passes the original upload date as `today`, also when the checks run again after a Correction. Our code already takes the date from the caller.
- Not known yet: how a real model follows the prompt, its cost and latency, and whether a real provider accepts the schema.
- Known limit, found by Tevel: `timeout_seconds` limits the time without new data, not the whole call. Tevel plans to solve this with the Retry and Fallback component.
- Not possible yet: the Auto-post figures for the VLM. They need the categorizer and the Repair Loop.
- PR #23 and PR #24 conflict in the specs `extraction-repair` and `receipt-extraction`. Each passes the strict validation alone. Together, REP-12 and EXT-04 are longer than 500 characters and it fails.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Merge PR 2 last. Merge order that Shay suggested to the group: #24 (merged), #25, #23, PR 2, with `main` merged into the PR 2 branch before its own merge | Shay Hahiashvili | Not set |

### 2026-12-28 — Review of PR #23 and the cost of a run (#17)

| Field | Value |
| --- | --- |
| Date | 2026-12-28 |
| Start | 21:58 |
| End | 23:01 |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel Pertsovsky — individual session with Claude Code) |
| Type | PR review and individual work session, with Claude Code |

#### Planned

- Review Roni's PR #23 and check it against the code of PR 2.
- While PR #23 is open: report the cost of a run as EXT-10 in PR #23 asks.

#### Achieved

- [x] Reviewed Roni's [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23) at `5a42e3f` (feedback F3, F4, F6, F11 and F14). Claude Code ran the checks:
  - The strict OpenSpec validation passes for `receiptlens-core-flow`, `cli` and `web-gui`, and no new link is broken.
  - A trial merge with PR 2 in a separate clone conflicts only in this journal, and all tests pass on the merged code.
- [x] After Shay approved the text: posted the [review](https://github.com/tevel-schlez/ReceiptLens/pull/23#pullrequestreview-6535797580) as "Request changes". It asks for two text fixes before the merge:
  - A `--dry-run` for every CLI command that changes something. The course brief asks for it, and `receipts ingest` has none.
  - ING-10 and ADR 14 have to say what the entry of 2026-12-26 records about stored images.
- [x] The review also approves the changes to the glossary and ADR 5, which Shay owns.
- [x] Changed the cost in [harness.py](../eval/harness.py), test first. `run.json` now also has the mean cost per Receipt, and the number of Receipts whose cost is unknown. An unknown cost is left out of the mean and is never counted as 0. The total cost keeps its meaning: it is `null` when one cost is unknown.
- [x] All 1057 tests pass, and strict pyright reports 0 errors. The saved runs are unchanged and still load.
- [x] Later the same evening: drafted the update of ADR 16, checked Roni's fixes to PR #23 and approved it (see the entry of 2026-12-29), and updated part 1 of the M2 reflection.
- [x] Exported the session in [export 05](../history/2026-12-28-shay-m2-pr2-05.md), the same file as for the earlier #17 entry of this day. It ends at 23:01.

#### Blockers / Decisions

- Decision (Roni and Shay): a person can use the CLI in their own name. Confirming, rejecting and applying a Correction stay only in the GUI, as [ADR 5](adr/0005-reviewer-authorization.md) says. The requirements for this are in PR #23, which is not merged yet.
- Known limit: EXT-10 counts the model calls with an unknown cost. The harness counts Receipts, because an extractor reports one cost for each Receipt.
- Not covered yet: the harness does not compare the cost or the latency with the budget in [contract.yaml](../eval/contract.yaml). It also measures only the extractor, while EXT-10 and ING-11 include repair and categorization.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Check the new commits of PR #23 after Roni's fixes | Shay Hahiashvili | Not set |
| After PR #23 is merged: merge `main` into the PR 2 branch and update the description of PR 2 | Shay Hahiashvili | Not set |

### 2026-12-28 — Tevel's review of PR 1, its four fixes, and the review of PR #22 (#17)

| Field | Value |
| --- | --- |
| Date | 2026-12-28 |
| Start | 13:41 |
| End | 15:41 |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel Pertsovsky — individual session with Claude Code) |
| Type | review follow-up and PR review, with Claude Code |

#### Planned

- Fix the four findings of Tevel's review on the PR 1 branch, test first, with one commit per finding.
- Bring the fixes into PR 2 and draft a reply to Tevel.
- Added later the same day: review Tevel's PR #22 and check its effect on PR 2.

#### Achieved

- [x] On 27 December, Shay reminded Tevel, Roni and Aviel to review PR 1, and sent Roni a one-page handoff for the glossary and the domain model. Roni will create `docs/m2-ownership.md` after the talk, with the questions and answers. The talk had not taken place by then.
- [x] Tevel reviewed [PR #21](https://github.com/tevel-schlez/ReceiptLens/pull/21) at `a4b446e` and [requested changes](https://github.com/tevel-schlez/ReceiptLens/pull/21#pullrequestreview-6529760350): three high findings and one medium. All four were reproduced on that commit.
- [x] Finding 1, REP-06 (57857d6): a repair request accepted free text such as `total=45000` as a Field path. It now accepts only real Field paths, and the line index must fit the violated rule.
- [x] Finding 2, media type (4640e50): the harness sent every image as JPEG. It now detects JPEG or PNG from the image bytes, and another format stops the run.
- [x] Finding 3, dataset (b1a6caa): a split with missing or repeated receipts was scored without a warning. Every function of the harness that reads the dataset now refuses it, before a run folder is created or a receipt is sent. The same photo under two different IDs stays allowed, as before.
- [x] Finding 4, raw output (34097a0): blank text in the state `read` is now rejected, and the code says what `null` means.
- [x] Updated the [Shared Extractor Interface ADR](adr/0017-shared-extractor-interface.md) only where the fixes made its text incomplete. Tevel owns this file.
- [x] Checked the open data with the new code: all 600 receipts are JPEG, and `dev_validation` and `dev_train` are complete without repeated receipts. Both saved Baseline runs still load, and they hold no blank text. No Baseline and no gold-label run was repeated, and no sealed split was read.
- [x] Merged PR 1 into PR 2 locally (2c15ded). Three test files of PR 2 needed a small change, because the made-up images now start like a real JPEG.
- [x] Results: PR 1 has 322 passing tests and PR 2 has 1054. Strict pyright reports 0 errors and `openspec validate --strict` passes on both.
- [x] After Shay approved the texts: pushed both branches without a force push (PR 1 ends at `34097a0`, PR 2 at `2c15ded`), [replied to Tevel](https://github.com/tevel-schlez/ReceiptLens/pull/21#issuecomment-8149750199), updated the description of PR #21 where the fixes made it outdated, and asked Tevel for a new review.
- [x] Tevel confirmed that all four findings are resolved ([follow-up review](https://github.com/tevel-schlez/ReceiptLens/pull/21#issuecomment-8149863306)) and approved PR 1. Tevel repeated targeted checks, not the entire test suite.
- [x] PR 1 is merged into `main` with a merge commit (7c3cf33). Tevel merged it. Roni and Aviel did not review it.
- [ ] PR 2 is not opened yet. It waits until Tevel's VLM extractor is ready, or until the evening of 29 December. Its branch is on GitHub.
- [x] Reviewed Tevel's [PR #22](https://github.com/tevel-schlez/ReceiptLens/pull/22) at `4691ea0` (feedback F5: one file per ADR). Claude Code ran the checks. No blocker was found in the files:
  - No ADR text, status or decision was lost or changed, and every changed link points to the matching ADR.
  - The glossary, the domain model, OpenSpec, the contract and the code changed only in references. The split manifest and its pinned hash are unchanged.
  - 322 tests pass, strict pyright reports 0 errors and `openspec validate --strict` passes.
- [x] Checked the effect of PR #22 on PR 2 with a trial merge in a separate clone. Nothing changed on the PR 2 branch:
  - Two files conflict: this journal and the [improvement log](improvement-log.md). Both sides added entries at the top, so both are kept.
  - 31 links in our files would break, and git does not report them: 26 in this journal (one of them in this entry), 3 in the improvement log, 1 in the [reflection](reflections/m2-shay.md) and 1 in the [datasheet](../eval/datasheet.md). Each has a known new target.
  - No text of ours calls the Extractor interface "ADR 9". It becomes ADR 17.
  - The merged code passes all 1054 tests, and strict pyright reports 0 errors.
- [x] After Shay approved the text: posted the [approving review](https://github.com/tevel-schlez/ReceiptLens/pull/22#pullrequestreview-6531032297) of PR #22.
- [x] PR #22 is merged into `main` with a merge commit (f449e5f). Shay merged it. Roni and Aviel did not review it.
- [x] The merge closed issue #18, because the issue was linked to the PR. It was reopened right away, since most of its tasks are still open.
- [x] Merged `main` (f449e5f) into the PR 2 branch, committed and pushed at 15:41 (e1c7d49). This journal and the improvement log conflicted, and the entries of both sides were kept.
- [x] Updated the 31 links to the new ADR files. Each one was checked against the ADR and the section that its sentence is about. In older entries only the link targets changed.
- [x] Checks on the merged branch: all 1054 tests pass, strict pyright reports 0 errors and `openspec validate --strict` passes. No relative link outside `history/` broke because of the merge. The diff of PR 2 against `main` contains no file of another owner.
- [x] Updated the draft description of PR 2 for the merged PRs, the new ADR names and the test count. It is not published, because PR 2 is not opened yet.
- [x] Exported the session in [export 05](../history/2026-12-28-shay-m2-pr2-05.md) (26 December 17:09 to 28 December 23:01). It covers both #17 entries of 28 December, and also the closing step of 26 December and the read-only check and backup of 27 December. A script built it from the local session log, like exports 03 and 04. Long tool output is shortened. Private details are left out, and the file marks each place. The file was added on 29 December.

#### Blockers / Decisions

- Decision (Shay): `null` in raw output means that the Field is absent, as the interface ADR already says. An undeclared Field with `null` is accepted and becomes Not Extracted. A declared Field with `null` is still rejected.
- Decision (Shay): the harness has no switch that turns the check for missing and repeated receipts off.
- Decision (Shay, 28 December): PR 2 waits for Tevel's VLM extractor. If there is no working version by the evening of 29 December, PR 2 is merged without it and says openly that the integration check is missing.
- Open: the spec changes of PR 1 that are marked as pending Roni's review (dea7557 and 3f48283) are now in `main` without that review. It is part of the handoff with Roni.
- Choice of the coding agent: a request about the Line Rule may name only Fields of its own line, so `total` is refused there too.
- Known limit: a repair request does not know how many lines a receipt has, so it cannot refuse the index of a line that does not exist. The Repair Loop has to take the index from the Extraction.
- Found in the review of PR #22, and older than that PR: the pinned `manifest_sha256` in [eval/contract.yaml](../eval/contract.yaml) fits the split manifest only with Windows line endings. With the line endings stored in git, the hash is different. No code compares the two today, and `splits_sha256` is not affected. Aviel owns both files.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Check whether Tevel's VLM extractor has a working version, and finish PR 2 as decided above | Shay Hahiashvili | 2026-12-29 |
| Tell Aviel about the line endings behind the pinned manifest hash, before the contract is frozen | Shay Hahiashvili | Not set |
| The open tasks in the entry of 2026-12-26 stay open, except the merge of PR 1, which is done | See there | See there |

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

### 2026-12-26 — PR 2: documentation commits and the shared harness (#17)

| Field | Value |
| --- | --- |
| Date | 2026-12-26 |
| Start and end, first interval | 00:01–01:07 |
| Start and end, second interval | 10:44–17:15 |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |

#### Planned

- Commit the remaining documents of PR 2 in small groups, with the journal last.
- Bring the shared evaluation harness of PR 1 into PR 2.
- Complete Shay's personal writing and prepare the coordination with the team.

#### Achieved

- [x] Committed the documents locally: the README and [ADR 16](adr/0016-technology-stack.md) (abf2640), the glossary and the domain model (c990d21), the session history of 2026-12-25 (3932811), E10, E11 and the first versions (6529c5d), the Baseline README (966a616) and the journal (d7da69e).
- [x] Corrected three statements before these commits. The README and the glossary no longer say or imply that the new text of ADR 5 is in the ADR. The glossary entry [Voided Line Item](glossary.md#voided-line-item) now also names a Not Extracted amount, as POL-04 and the code do.
- [x] Merged PR 1 (ee364fd) into PR 2 (3f33851). The merge had 23 conflict blocks, all in `eval/harness.py` and `eval/test_harness.py`.
- [x] Took over the harness of PR 1 unchanged, and moved the M2 metrics of PR 2 to [eval/metrics.py](../eval/metrics.py) (5784574). One command still runs an extractor and calculates every metric. The Baseline lists the receipts it has seen in `SEEN`, so the harness needs no Baseline code.
- [x] Checked the result: 957 tests pass, strict pyright reports 0 errors, and `openspec validate --strict` passes. For both saved Baseline runs, the old and the new code give the same Auto-post and overall coverage figures. No Baseline was run again, field-level F1 was not calculated again, and no sealed split was read.
- [x] Fixed a bug in the M2 metrics, test first (6e6e5e0). The metrics of a saved run counted the age of a receipt from the day of the calculation, not from the day of the run ([improvement log, E12](improvement-log.md)). The Auto-post figures of both saved Baseline runs did not change. 958 tests pass.
- [x] Added Shay's four additions to [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md#additions-of-2026-12-25), marked as waiting for the group's validation, and the group's decisions on confirming a Receipt to [ADR 5](adr/0005-reviewer-authorization.md) (3baf54c). The group approved those decisions, not the new text of ADR 5. The ADR index, the README and the glossary say the same.
- [x] Added Shay's reasons for the settings in [ADR 4](adr/0004-missing-or-invalid-dates.md#maximum-receipt-age) and [ADR 6](adr/0006-currency-and-amount-normalisation.md#default-currency) (4c2170c). No setting changed.
- [x] Sent the request: the team was asked in the group chat to review and approve ADR 2, ADR 5 and ADR 16. This records only the request, not an approval.
- [x] Wrote the [M2 reflection](reflections/m2-shay.md) and the two open answers to "What I believed that was wrong" in the entry of 2026-12-25. Shay gave the answers in Hebrew. Claude translated and edited them, and added facts from the records. Parts 1 and 6 of the reflection are updated at the end of M2.
- [ ] PR 2: the branch is now on GitHub (8ba8264). No PR is open for it yet. It opens after PR 1 is merged into `main`.
- [x] The group approved ADR 2, with the four additions, and ADR 5 in the group chat. Both are now Accepted in the ADRs, the ADR index, the README, the glossary and the domain model.
- [ ] The group's decision on [ADR 16](adr/0016-technology-stack.md) — still open, so ADR 16 stays Proposed.
- [x] Marked the other approved ADRs as Accepted: ADR 3, ADR 4, ADR 7, ADR 12 and the Shared Extractor Interface ADR, in the ADRs, the ADR index, the README, the glossary, the domain model and the specs. Their own open questions stay open. Committed locally in PR 2 (00324bc, 436ee43, 35fcac6 and 68aaba5, together with ADR 2 and ADR 5).
- [x] Moved `ExpenseCategory` to its own file (64a55a3), and added the missing test for a passing line beside an `uncheckable` one in the Line Rule (630f48a). PR 2: 959 tests pass, and strict pyright reports 0 errors.
- [x] Brought PR 1 up to date with the approvals, the arithmetic fixes and the Expense Categories, in seven commits (86d4376, dea7557, 863db15, 6146176, 4c34df8, 3f48283 and ec3f4bc). The two spec commits (dea7557 and 3f48283) are marked as pending Roni's review. 227 tests pass. Shay approved the push, and [PR #21](https://github.com/tevel-schlez/ReceiptLens/pull/21) now ends at `ec3f4bc`.
- [x] Updated GitHub after Shay approved the exact texts: the description of PR #21, a [comment](https://github.com/tevel-schlez/ReceiptLens/pull/21#issuecomment-8092709093) to Tevel, Roni and Aviel that updates the three review requests, a note at the top of each old request, and the status lines of [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17). PR #21 is open, and nobody has reviewed it yet.
- [x] Compared Roni's new branch `m1_feedback_fixes` (cfaac25) with PR 1. They conflict in 7 files: this journal, `design.md` and five specs. In a trial merge in a scratch copy, 22 conflict blocks were resolved, and `openspec validate --strict` passes. Nothing was merged, and Roni's branch was not changed.
- [x] Exported the session in three files: [export 02](../history/2026-12-26-shay-m2-pr2-02.md) (10:44 to 11:08), [export 03](../history/2026-12-26-shay-m2-pr2-03.md) (01:01 to 01:06, and 11:10 to 14:23) and [export 04](../history/2026-12-26-shay-m2-pr2-04.md) (14:30 to 16:59). `/export` returned only the end of the session, so a script built exports 03 and 04 from the local session log. Long tool output is shortened. Private details and some messages are left out, and the files mark each place. Only the closing step of the session comes after export 04.
- [x] The group approved [ADR 16](adr/0016-technology-stack.md) later the same day, and Shay confirmed it. ADR 16 is now Accepted in the ADR, the ADR index, the M1 register and the README. This closes the line above that calls it open. `design.md` and the asynchronous processing ADR keep their old wording about the stack, because they belong to Roni and Tevel.
- [x] Committed the ADR 16 change in PR 1 (a4b446e) and PR 2 (5bceb98). Shay approved the push of PR 1, so PR #21 now ends at `a4b446e`. Its description, the comment of 26 December and #17 now say that ADR 16 is Accepted.
- [x] Sent the request: Shay asked the team in the group chat to review PR 1 ([#21](https://github.com/tevel-schlez/ReceiptLens/pull/21)). This records only the request. Nobody has reviewed it yet.

#### Self-check on the M2 topics

For the self-placement in the [M2 reflection](reflections/m2-shay.md#2-self-placement), Claude asked Shay one question on each topic. Shay answered in Hebrew, without documents. The answers are translated here. Claude reviewed them and suggested the levels, and Shay accepted the levels.

| Topic | Shay's answer | What was wrong or missing | Level |
| --- | --- | --- | --- |
| AI component: the total does not match the lines | "It goes to a check according to our conditions." | Missing: the repair step before Needs Review, and that model output is not trusted until it passes the checks | 2, Understand |
| Prompt program: a DSPy signature and an optimizer | "A regular prompt has no specific schema and checks like in DSPy. The optimizer gets examples of prompts and chooses some of them to optimize." | Wrong: an optimizer gets examples with correct answers, and a metric | 1, Remember |
| Evaluation: does 50 against 48 correct totals prove that version 2 is better? | "Right, it is better, but we also need to look at the size of the improvement, and check the growth compared with the previous time." | Wrong: version 2 was written for these receipts, and a difference of two can be chance | See below |
| Judge and agreement: 90% agreement when almost all receipts are `meals` | "The agreement looks good, but the large majority is of one kind. Cohen's kappa can show a much lower agreement, because one person could just guess `meals`." | Nothing important | 2, Understand |

After Claude explained the mistake in the third answer, Shay answered it again: "If we checked on the same receipts, we improved our results on this set. That does not necessarily mean an improvement on a set we did not check. So both the old and the new rules have to run on a new set of receipts." This answer is right, and gives level 2, Understand.

#### Blockers / Decisions

- Decision (Shay): the new texts of ADR 2 and ADR 5 and the changes to the ADR index stay out of the commits, for Tevel. How they reach Tevel is open. Until then the committed ADR 5 still describes a typed secret for the CLI, while the glossary, the domain model and REV-07 follow the group's decision (GUI only, individual accounts).
- Decision (Shay, later the same day): the whole team reviews ADR 2, ADR 5 and ADR 16 together in the group chat, and PR 2 does not ask for the same approvals again. The new texts of ADR 2 and ADR 5 are now committed in PR 2 (3baf54c). This replaces the decision above.
- Decision (group, in the group chat): ADR 2, with Shay's four additions, and ADR 5 are approved. ADR 16 is not approved yet.
- Decision (Shay): commits from this session on have no co-author line for Claude. They were still prepared with Claude Code, like the earlier ones.
- Decision (group, confirmed by Shay): every ADR that was presented for approval is approved, except ADR 16. ADR 6 was accepted on 2026-12-25, and ADR 2, ADR 3, ADR 4, ADR 5, ADR 7, ADR 12 and the Shared Extractor Interface ADR on 2026-12-26. The replies are in the group chat. Who replied, and when, is not recorded here yet.
- Decision (Shay): PR 2 is prepared but not opened until its order with PR 1 and Roni's branch is clear. The [verification plan](verifiability.md) stays with Aviel.
- Blocker: Roni's branch and PR 1 change the same OpenSpec files, so one has to be merged before the other is adapted.
- Open question for Roni and Tevel: Roni's branch deletes a Receipt's image after a retention period (ING-10, ADR 14), but the [asynchronous processing ADR](adr/0011-asynchronous-receipt-processing.md) stores identical images once. Deleting the original's image would also delete the image of a Duplicate that still Needs Review. The coding agent found this in the comparison.
- Decision (group, confirmed by Shay): ADR 16 is approved. This replaces the lines above that keep it open. Only the Python part is decided: one uv workspace with `services/core/` and `services/ai/`. The web front end, the event store and the object store stay open. Who replied, and when, is not recorded here yet.
- Decision (group, confirmed by Shay): all four members approved in the group chat. Every presented ADR except ADR 16 was approved by 13:05 on 2026-12-26, and ADR 16 by 14:56. These are the times when Shay reported the approvals, not the times of the replies. ADR 6 was already accepted on 2026-12-25. This adds what the two lines above leave open about who replied and when.
- Decision (Roni and Shay): every Receipt keeps its own stored copy of the image, even when two uploads are identical. Deleting one Receipt's image (ING-10) then never removes the image of another Receipt. Duplicate detection by content hash does not change. This answers the open question above. Tevel's agreement is still open, and the asynchronous processing ADR and ING-10 are not changed yet.
- Decision (Tevel, confirmed by Shay): Tevel agreed that every Receipt keeps its own stored copy of the image. This closes the line above that leaves Tevel's agreement open. Step 3 of the [asynchronous processing ADR](adr/0011-asynchronous-receipt-processing.md) still has to change, and Tevel owns that file.
- Decision (Shay), made before the final count: for Shay's M1 commitment, "fewer" means the number of alignment-only PRs, not their share of all PRs. At the end, the total number of PRs is also written next to it. This answers what the entry of 2026-12-25 leaves open.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Update parts 1 and 6 of the M2 reflection: PR 2, the review of Tevel's AI component, and the number of alignment-only PRs | Shay Hahiashvili | End of M2 |
| Merge PR 1 into `main` with a merge commit, after the reviews | Shay Hahiashvili | Not set |
| Open PR 2 | Shay Hahiashvili | Not set |
| Decide who builds the majority-class and keyword baselines for the Expense Category | The team | Not set |
| Hold the handoff with Roni: the review of the spec changes, the order of PR 1 and Roni's branch, and the glossary and domain model | Shay Hahiashvili | Not set |
| Tell Aviel that the verification plan counts 16 Review Reasons and that there are 18 | Shay Hahiashvili | Not set |
| Update step 3 of the [asynchronous processing ADR](adr/0011-asynchronous-receipt-processing.md), which stores identical images once | Tevel Schlezinger | Not set |
| Add a sentence to ING-10: every Receipt has its own stored copy of the image | Roni Ostrovsky | Not set |
| The coordination tasks in the entry of 2026-12-25 stay open | Shay Hahiashvili | See there |

### 2026-12-25 — M2 start: decisions, predictions and project setup (#17)

| Field | Value |
| --- | --- |
| Date | 2026-12-25 |
| Start and end, first interval | 00:13–03:13 |
| Start and end, second interval | approximately 08:54–23:59 |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |

#### Planned

- Record the M2 decisions of 2026-12-24.
- Write the gold-label prediction before the run.
- Start the project setup of [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17).

#### Predictions

**Prediction: gold-label ceiling** (written before the run, 2026-12-25 00:31, Shay Hahiashvili). The run applies the ADR 2 rules, exact, to the CORD labels of `dev_train` (500) and of all 600 `dev` receipts.

> Prediction for dev_train (500): 450 receipts will pass. I did not split the other 50 between fail and not checkable. For all 600, that makes 540 with the known 90. That is the same pass rate as on dev_validation (90%).

**Observed** (after the run, [gold-dev-2026-12-25](../eval/runs/gold-dev-2026-12-25/run.json), 174a820): 408 of 500 `dev_train` receipts pass, and 498 of all 600. The prediction was 42 receipts too high.

| Receipts | Pass | Fail | Not checkable | Pass rate (95% interval) |
| --- | ---: | ---: | ---: | --- |
| `dev_validation` (100) | 90 | 8 | 2 | 90.0% (82.6% to 94.5%) |
| `dev_train` (500) | 408 | 57 | 35 | 81.6% (78.0% to 84.8%) |
| All open receipts (600) | 498 | 65 | 37 | 83.0% (79.8% to 85.8%) |

- `dev_validation` gives the M1 result again.
- The arithmetic rules were refined on `dev_validation`, not on `dev_train`. The two intervals overlap slightly.
- `dev_train` passes 8.4 percentage points less than `dev_validation`. Of these, 5.0 are receipts that are not checkable (7.0% against 2.0%), and 3.4 are receipts that fail (11.4% against 8.0%).
- Failures in `dev_train`, by rule: only the Total Rule 30, only the Subtotal Rule 7, only the Line Rule 4, two rules 16. The receipts were not looked at one by one, so the causes are not known.
- Not checkable in `dev_train`: 17 have no labelled total. In 11 the tax or discount label is not a plain amount, such as `-`, `0)` or `10% 4,818`. In the other 7 the total, the subtotal or a line amount cannot be read as an amount, such as `57,0000` or `---`.
- The breakdown comes from the saved results and the labels. The rules were applied once.
- The script was not committed at the time of the run. Its SHA-256 is `19b995c85443aaaa0ed82fb856f3c940ae41607615e97f5e7ae97b7317bf51ca`.

**What I believed that was wrong:**

> I expected the rules to achieve a similar pass rate on dev_train as on dev_validation. I didn’t account enough for the fact that the rules had been refined using dev_validation, so its 90% result was likely an optimistic estimate of how well they would generalize to dev_train.

**Prediction: fractional amounts, for ADR 6** (written before the run, 2026-12-25 01:24, Shay Hahiashvili). The run counts the `dev` receipts (600) whose CORD labels have at least one amount with a meaningful fractional part. Amounts such as `42000.00` are counted separately and are not part of the predicted number.

> My prediction: about 300 of the 600 dev receipts have at least one fractional amount.

**Observed** (after the run, [idr_fraction_check.py](analysis/idr_fraction_check.py), ccdaf15): 5 of 600 receipts have a meaningful fraction (1 in `dev_validation`, 4 in `dev_train`). Another 28 have only zero decimals, such as `42000.00`. No Rule Result changes between 0 and 2 decimal places: of the 5 receipts, 1 passes, 3 fail and 1 is not checkable under both settings, and `dev_validation` gives 90 / 8 / 2 under both.

**What I believed that was wrong:**

> My prediction was influenced by my experience with Israeli receipts, where it is not unusual to encounter amounts with decimal fractions. I assumed this would also be relatively common in Indonesian receipts. The measurement showed that this assumption was wrong: meaningful fractional amounts are much less common in the Indonesian receipts we examined.

**Prediction: Baseline on `dev_validation`** (written before the run, 2026-12-25 08:57, Shay Hahiashvili). One run of the frozen Baseline (c580676, `regex-1`) on the 98 receipts with a labelled total.

> - Correct totals: 49 of 98
> - Wrong: 24
> - Not found: 24
> - Failed: 1
> - Expected causes of failure:
>   1. OCR digit confusion, such as 7 being read as 1.
>   2. Unusual or unsupported total labels and receipt layouts.
>   3. Multiple amounts or misleading nearby labels.
> - Time per receipt, 95th percentile: I don't know; I don't have enough evidence to make a prediction.
> - Reason: The frozen baseline correctly extracted 10 of 20 totals on the held-out development check, so I expect approximately 50% correct on this evaluation, while recognizing that the sample was small.

**Observed** (after the run, [baseline-dev-2026-12-25](../eval/runs/baseline-dev-2026-12-25/run.json), f01e161): 48 of 100 receipts covered (48.0%, 95% interval 38.5% to 57.7%). Total Exact Match, which leaves out the two receipts without a labelled total (`dev_validation/29` and `/49`): 48 of 98 (49.0%, 95% interval 39.3% to 58.7%), with 13 wrong, 37 not found, 0 failed. Without `dev_validation/0`: 48 of 97 (49.5%, 39.7% to 59.3%). Time per receipt: median 0.59 s, 95th percentile 4.15 s. Cost 0.

Causes, counted from the saved outputs without looking at the photos: of the 13 wrong totals, 5 have one misread digit, 4 lost digits, and 4 are unclear. Of the 37 not found, 27 have no total label in the OCR text. In 6 the OCR text has both a label and the right amount, but the rules did not connect them. In 4 it has a label but not the right amount. Correction, after the run of version 2: of these 6, only receipt 41 fails because of the rules alone. In 4 the amount beside the label is damaged and the right one is on another line, and in 1 the matched label is noise.

**What I believed that was wrong:**

> I expected the baseline to produce more incorrect totals and fewer missing totals. The results showed that it is more conservative than I expected: it usually fails to extract a total rather than returning an incorrect one. This suggests that OCR recognition and coverage of receipt layouts are the main limitations.

**Prediction: Baseline version 2 on `dev_validation`** (written before the run, 2026-12-25 15:23, Shay Hahiashvili). One run of `regex-2` on the 98 receipts with a labelled total, compared with the saved run of version 1. This is not an independent evaluation: version 1's 50 failures on these receipts were inspected before version 2 was written.

> - Correct: 50
> - Wrong: 13
> - Not found: 35
> - Failed: 0
> - Expected to become correct: 2
> - Expected to stop being correct: 0
> - p95: I don’t know.
> - Reason: The new pattern may recover two damaged Total labels, but it cannot fix OCR digit errors or totals missing from the OCR output.

**Added before the run** (2026-12-25 17:55), because the prediction format of the M2 spec (§4.6) also asks for the three most common failures and the cost. The coding agent wrote this part at Shay's request, from the saved results of version 1. Shay's lines above are unchanged.

- The three most common failures, most common first:
  1. The OCR text has no total label, so the total is not found (27 receipts in version 1). Shay's reason above already names it.
  2. OCR misreads or loses digits, so the total is wrong (9 receipts in version 1). Shay's reason above already names it.
  3. The OCR text has a label and the right amount, but the rules do not connect them, so the total is not found (6 receipts in version 1). The agent added this one.
- Cost per receipt: 0 USD. Tesseract runs on the local computer, and version 1 cost 0.
- The 95th percentile stays "I don't know", as Shay wrote.

**Observed** (after the run, [baseline-v2-dev-2026-12-25](../eval/runs/baseline-v2-dev-2026-12-25/run.json), d853a0f): 50 of 100 receipts covered (50.0%, 95% interval 40.4% to 59.6%). Total Exact Match: 50 of 98 (51.0%, 41.3% to 60.7%), with 13 wrong, 35 not found and 0 failed. Compared with version 1, 2 receipts became correct (26 and 79) and none stopped being correct. Time per receipt: median 0.59 s, 95th percentile 4.40 s. Cost 0.

- Every number of the prediction was right, and the three failure groups came in the predicted order: 25, 9 and 6 receipts. This proves little: OCR gives the same text each time, and the two receipts were known before the pattern was written.
- The difference is +2.0 percentage points (paired 95% interval 0.0 to 5.0), and the exact McNemar test gives p = 0.5 ([comparison](../eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json)). It does not show an improvement on other receipts.
- The run was made once and not repeated.

**What I believed that was wrong:**

> None of my numbers was wrong. I predicted exactly two more correct totals, because I had already seen the failures of version 1. The third cause, which the agent added, was mostly wrong: in 5 of its 6 receipts the OCR text was damaged or noisy, so the rules alone were not the problem.

**Claude's prediction: field-level F1 of both Baseline versions** (written before the calculation, 2026-12-25, by Claude, the coding agent). This is not Shay's prediction. The calculation uses the saved outputs of both versions on `dev_validation`. Nothing is run again.

- Micro-F1 of version 1: about 9.6% (95% interval about 7.5% to 12%).
- Micro-F1 of version 2: about 10.0% (95% interval about 8% to 12%).
- F1 of the total alone: about 60% for version 1 and 62% for version 2.
- The three most common failures, most common first:
  1. Labelled values in Fields that the Baseline never reads (841 of 939).
  2. Totals that were not found (37 in version 1, 35 in version 2).
  3. Wrong totals (13 in each version).
- Cost: 0. There is no new latency, because nothing is run again.
- Reason: the Baseline reads only one of the Fields that CORD labels.

This is close to a calculation by hand, not a real forecast. Claude counted the matches, wrong values and misses in the saved results first, and put them into the F1 formula. If the measured values differ, the counting or the code is the first thing to check. Only the intervals are a guess.

**Prediction: field-level F1 of both Baseline versions** (written before the calculation, 2026-12-25 18:29, Shay Hahiashvili). Shay wrote it after seeing Claude's estimates and the counts behind them.

> My Field F1 prediction, written after reviewing Claude’s supporting counts:
>
> - Version 1 Micro-F1: approximately 9.6%.
> - Version 2 Micro-F1: approximately 10.0%.
> - 95% confidence intervals: I don’t know.
> - Most common failures:
>   1. Labelled values in Fields the Baseline does not extract.
>   2. Missing totals.
>   3. Incorrect totals.
> - Cost: 0.
> - Reason: The Baseline extracts only the Total Field, while the dataset contains many labelled values across other Fields. Therefore, most false negatives come from Fields the Baseline does not attempt to extract. Version 2 is expected to improve slightly because it correctly finds two additional totals.
>
> This prediction was written after reviewing Claude’s supporting counts, so it is not an independent blind prediction.

**Observed** (after the calculation, [result](../eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json), 09b5530), for both predictions above:

| | Version 1 | Version 2 |
| --- | --- | --- |
| Micro-F1 (95% interval) | 9.6% (7.4% to 12.0%) | 10.0% (7.8% to 12.3%) |
| F1 of the total alone (95% interval) | 60.4% (50.3% to 69.6%) | 62.1% (52.2% to 71.3%) |
| Matched / extracted / labelled values | 48 / 61 / 939 | 50 / 63 / 939 |

- Both micro-F1 values are as predicted, and the three failure groups came in the predicted order: 841 values in Fields that the Baseline never reads, then 37 and 35 totals not found, then 13 wrong totals in each version. Cost 0.
- This confirms the counting and the code, not a forecast: the counts were known before the predictions were written.
- F1 was calculated once for each version. The Baseline was not run again, and the saved run folders are unchanged.
- Donut's published 84.1% and the reasons for the gap are in the [Baseline README](../eval/baseline/README.md#beside-the-published-numbers).

**What I believed that was wrong:**

> I can't say. I wrote my prediction after seeing Claude's counts, so its match with the result doesn't test what I believed before.

**Prediction: alignment-only PRs in M2** (2026-12-25, Shay Hahiashvili). It will be compared with M1's count at the end of M2, to check Shay's M1 commitment: split the work so that members don't have to rework their parts after each other's changes.

> I predict fewer than in M1 (about 6 of 12), because each member now has specific tasks, so there should not be too much overlap.

The M1 count is judged by PR titles. Left open by Shay: whether "fewer" means the number of PRs or their share of all M2 PRs.

#### Achieved

- [x] Committed the gold-label prediction before the run (ccd6d8c).
- [x] Recorded the decisions below.
- [x] Set up the uv workspace with `services/core/` and `services/ai/` (54ab97a). A test fails if `core` imports or depends on an LLM library. pytest and strict pyright pass.
- [x] Fixed `data/fetch_cord.py` (98b354e). It saved the dataset server's temporary image links, which change on every request, so a pinned `payload_sha256` failed on the next fetch. It now saves the images and records each one's SHA-256. A new test fails on the old script and passes on the new one, and `ci_slice` was pinned and verified against the live server with a temporary manifest.
- [x] Installed Tesseract 5.4.0.20240606 with `eng` and `ind` from the official installer, on the second try: Windows cancelled the first one at the administrator prompt. Both language files match the official `tessdata_fast` files. A smoke test on one open `dev_validation` receipt with `eng+ind` returned text. The README lists the prerequisite (07cb98e).
- [x] Fixed a second fault in `data/fetch_cord.py` (e839408): the dataset server refuses every CORD `train` batch on the endpoint the script used, so `dev_train` could not be fetched. The first fix was tested live only on `ci_slice`, which did not show it. All 600 `dev` receipts are now fetched locally, with no checksum pinned yet.
- [x] Wrote the PR 1 code: the Extractor interface, amount parsing and the arithmetic rules, with tests for VAL-01, VAL-02 and VAL-07 to VAL-13 (0c26f88). It gives the M1 result on `dev_validation`: 90 pass, 8 fail, 2 not checkable.
- [x] Measured the fractional amounts for ADR 6 (ccdaf15).
- [x] Implemented the rule decisions below, with their VAL-02, VAL-10 and VAL-11 scenarios: the calculated line amount is rounded, and a subtotal without Line Items is not checkable (4b9514c). VAL-02 and ADR 6 state the digit limit for `1071.000` (ea9a896, d976560).
- [x] Closed four gaps found in the PR 1 review:
  - Printed whitespace and line breaks around an amount are accepted, and `¤` is rejected (df563ee).
  - Output without the sub-item or voided flag is rejected, and an error in our own code is never reported as `schema_invalid` (5b22e39).
  - All 17 glossary code names used by the core match the code; 4 of them were wrong (3cbe27f).
- [x] Built version 1 of the Tesseract + regex Baseline (c580676): [extractor, rules, settings and known limits](../eval/baseline/README.md). Shay gave the rules in words, formulated with ChatGPT's help, and the coding agent wrote the patterns and the tests.
  - Tesseract settings compared on 40 `dev_train` photos: 25 totals correct and 2 wrong with the chosen settings, against 3 correct and 3 wrong with the defaults. The totals were read from the photos by the agent, not from the labels.
  - One check on 20 other `dev_train` photos after everything was fixed: 10 correct, 5 wrong, 5 not found. Most of the failures are OCR errors. The rules were not changed afterwards.
- [x] Built the harness for Total Exact Match (c580676), tested only on made-up receipts: [eval/harness.py](../eval/harness.py). It saves every prediction before it opens a label, and it refuses sealed splits.
- [x] Ran the frozen Baseline once on `dev_validation`, after committing Shay's prediction (f01e161): 48 of 100 receipts covered (48%); Total Exact Match 48 of 98 (49.0%). The run was not repeated.
- [x] Closed [ADR 6](adr/0006-currency-and-amount-normalisation.md) locally: it is now Accepted, and the ADR index, the README and the verification plan say so. Committed locally (e50daa7), except the verification plan. The committed files are part of PR 2, not PR 1. The verification plan is in neither, because Aviel owns it.
- [x] Fixed the rounding of negative halves in the Line Rule (VAL-10, details below). Seven regression cases were added first: 4 failed on the old code. After the fix all 128 Core tests pass, and strict pyright reports 0 errors. Committed locally (d762f34).
- [x] Implemented VAL-03 to VAL-06 in the Core, tests first: [receipt_checks.py](../services/core/src/receiptlens_core/receipt_checks.py). Every value that is not decided is a setting without a default. The currency and date decisions below are included. The test results are below. Committed locally (d762f34).
- [x] Wrote the matching changes to the OpenSpec change, ADR 4, ADR 6, the README, the glossary and the verification plan. The two rules the group agreed on are recorded as decided. Shay's other rules are marked as not confirmed by the group. The reviews by Tevel, Roni and Aviel are still open. ADR 4, ADR 6 and the README are committed locally (e50daa7), and so is the OpenSpec change (942276e). The glossary is committed locally (c990d21). The verification plan is not part of PR 2, because Aviel owns it.
- [x] Checked the recognised currency names against the official ISO 4217 list (details below).
- [x] Added a conservative check for damaged currency names such as `Eurc`, tests first (decision and experiment below). Committed locally (d762f34).
- [x] Checked whether the receipt date can block Auto-posted, and made the rule explicit in the specifications (findings and decision below). The date parsing did not change.
- [x] Prepared the Posting Policy without its logic: the types in [posting_policy.py](../services/core/src/receiptlens_core/posting_policy.py), all 17 Review Reasons in the code, and the tests in [test_posting_policy.py](../services/core/tests/test_posting_policy.py). Committed locally (d762f34).
- [x] Shay wrote `decide_posting`, after a question session with the agent, and corrected it with ChatGPT (details below). Committed unchanged before the agent ran its tests (5262f01). All 93 waiting tests give the right answer.
- [x] Corrected the file description and restored the lost comments of `posting_policy.py`, without a code change (174a820).
- [x] Drafted Shay's section of [m2-first-versions.md](m2-first-versions.md). Committed locally (ebe4f26, 2ab5d9f).
- [x] Updated the glossary entry [Dataset Split](glossary.md#dataset-split) to the group's train/dev decision of 2026-12-24, and marked that part Decided. Which sealed splits the precision gate uses stays open (ADR 7, Aviel). Committed locally (c990d21).
- [x] Drafted the datasheet, [eval/datasheet.md](../eval/datasheet.md), from the course template. Committed locally with the gold-label script and its run folder (f935fdc).
- [x] Found one exact duplicate photo among the 600 open receipts, while writing the datasheet: `dev_train/58` and `dev_train/109` have the same bytes but different labels. The item number is a separate field in one and part of the item name in the other. No label was changed. `dev_train/109` is one of the 20 check photos of the Baseline, and `dev_train/58` was not used.
- [x] Prepared the script for the gold-label run, [gold_label_run.py](analysis/gold_label_run.py). It was tried only on made-up receipts.
- [x] Made the gold-label run once on the 600 open receipts, after Shay approved it. No model and no sealed data were used. The result is above, and it is recorded in the [domain model §10](domain-model.md#10-evidence-from-cord-v2-dev-labels), the datasheet and the README. The run folder is committed locally (f935fdc).
- [x] Added the randomised tests of the verification plan (§4.3) for amounts, the arithmetic rules and `decide_posting`: [test_properties.py](../services/core/tests/test_properties.py). They use Python's `random` with fixed seeds instead of Hypothesis, which the plan names, so there is no new dependency. They catch 12 of 12 planted faults. Committed locally (40594d5).
- [x] Fixed a crash that these tests found: a number with more than 4,300 digits raised an error instead of becoming Unreadable ([improvement log, E5](improvement-log.md)). Committed locally (40594d5).
- [x] Closed F12 locally: removed the Merchant entity and its ID from the [domain model](domain-model.md#8-deliberately-left-out-of-the-model-m1) and the [glossary](glossary.md#merchant), and added the reason to the scope table of the [proposal](../openspec/changes/receiptlens-core-flow/proposal.md). The proposal is committed locally (942276e). The domain model and the glossary are committed locally (c990d21).
- [x] Wrote version 2 of the Baseline's label patterns, tests first (authorship and details below). Committed locally (f0c5cba).
- [x] Checked that the change of the amount parser does not affect version 1: scoring its saved outputs with the old and the new parser gives the same 100 results and the same amounts. The saved files were not changed.
- [x] Completed the prediction of version 2 with the failure groups and the cost, and committed it before the run (d853a0f).
- [x] Ran version 2 once on `dev_validation`: 50 of 100 receipts covered (50.0%); Total Exact Match 50 of 98 (51.0%). The run folder is committed locally as it is (ee62de3).
- [x] Compared the two versions receipt by receipt with a new script, [compare.py](../eval/compare.py), and listed the 48 failures that are left in the [Baseline README](../eval/baseline/README.md#failures-left-in-version-2). Both are committed locally (f78ee28, ebe4f26).
- [x] Added to the harness, tests first: the headline figure over all receipts, Auto-post Coverage and Precision with their intervals, and the Review Reasons. Auto-post Coverage is calculated only for an extractor that reads no Line Items. For the others it needs the settings, the categorizer and the Repair Loop. Committed locally (f78ee28).
- [x] Updated the [glossary](glossary.md#reviewer), the [domain model](domain-model.md) and the README for the decisions of ADR 5 that the group approved, and proposed the term [Rejection Reason](glossary.md#rejection-reason). ADR 5 stays Proposed, and REV-06 is not changed. The glossary and the domain model are committed locally (c990d21). On 2026-12-26 the ADR 5 row of the README went back to the committed ADR text, because the new text of ADR 5 is not committed.
- [x] Added the five breakdowns of POL-09 and [§6.2 of the verification plan](verifiability.md) to the harness, tests first: Auto-post Coverage, Auto-post Precision and Total Exact Match by Tax Treatment, Repair Source, Repair Classification, Review Reason and Expense Category, and the F1 of every Expense Category. The first version had only three of them. Shay asked for all five to be checked, and the last two were added before the commit. Precision now also checks the Expense Category where it is labelled, as the [glossary](glossary.md#auto-post-precision) defines it. The Baseline's saved Auto-post figures stay the same (`ce7bed4`).
- [x] The harness now also saves the hash of every input image, and what a model was sent, with its sampling parameters. For the second part `Provenance` has a new optional field, `context`. The Baseline sends nothing to a model, so it leaves the field empty. The saved runs are not changed. Committed locally (3861955).
- [x] Documented the default currency in [ADR 6](adr/0006-currency-and-amount-normalisation.md#default-currency) and its summaries, and proposed the term [Default Currency](glossary.md#default-currency). ADR 6 is committed locally (e50daa7), and so is the glossary term (c990d21).
- [x] Documented that ambiguous markers have no configured meaning ([ADR 6](adr/0006-currency-and-amount-normalisation.md#meanings-of-ambiguous-markers)), and fixed one case where the code did not follow this, tests first ([improvement log, E8](improvement-log.md)). The fix is committed locally (f17d5bf), and so is the text of ADR 6 (e50daa7).
- [x] Measured the labelled totals of the 600 open receipts, and documented the Plausible Ranges in [ADR 6](adr/0006-currency-and-amount-normalisation.md#plausible-range-bounds). Committed locally (e50daa7).
- [x] Documented the day and month order in [ADR 4](adr/0004-missing-or-invalid-dates.md#day-and-month-order). The Core and VAL-06 already work this way, so neither is changed. Committed locally (e50daa7).
- [x] Compared a maximum receipt age of 364 and 365 days with the date function of the Core, and documented the decision and its limitation in [ADR 4](adr/0004-missing-or-invalid-dates.md#maximum-receipt-age). Committed locally (e50daa7).
- [x] Implemented the five settings together, tests first, as `INITIAL_SETTINGS` in [receipt_checks.py](../services/core/src/receiptlens_core/receipt_checks.py). The harness now uses them instead of made-up values, and the Baseline's saved Auto-post figures stay the same. Committed locally (6433bc3).
- [x] Added two entries to the [improvement log](improvement-log.md) (E6 and E7), and a section on who wrote the Baseline's patterns to [m2-first-versions.md](m2-first-versions.md). Committed locally (ebe4f26).
- [x] Implemented field-level F1 as the verification plan (§6.2) defines it, tests first and on made-up receipts only: [field_f1.py](../eval/field_f1.py). Proposed a [glossary entry](glossary.md#field-level-f1). Aviel's review is open. The code is committed locally (f78ee28). The glossary entry is committed locally (2ab5d9f).
- [x] Calculated field-level F1 once for both Baseline versions from the saved outputs, after committing Claude's and Shay's predictions (09b5530): 9.6% and 10.0%. It is reported beside Donut's published 84.1% (F8) in the [Baseline README](../eval/baseline/README.md#field-level-f1). Committed locally (ebe4f26).
- [x] Searched the saved OCR text of both Baseline runs for personal data, before any push. No name, address, email or card number was found. One Merchant's phone number and one voucher number are in the text, and both can be seen in the public CORD photos. Details are in the [datasheet](../eval/datasheet.md#2-composition).
- [ ] First version of the Baseline regex written by Shay without an agent, as [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17) asks — met only in part. Shay formulated the rules of version 1 with ChatGPT's help, and the coding agent wrote its patterns and tests. Shay later reviewed the failures with the agent and wrote the new label pattern of version 2 ([m2-first-versions.md](m2-first-versions.md)).
- [x] Corrected the "8 tax-inclusive" claim in the [improvement log](improvement-log.md) (E9, and a note in E1) and in [m1-decisions.md](adr/m1-shared-context.md#evidence-and-its-limits). Tax-inclusive line prices explain 2 receipts, not 8. The numbers come from the saved gold-label run and the labels. The M1 script was not run again, because Shay did not approve that. Committed locally (f935fdc).
- [x] Corrected the explanation of the two receipts that miss by 1 rupiah in ADR 2, the [domain model](domain-model.md#10-evidence-from-cord-v2-dev-labels) and E9. Only one of them has a tax-inclusive line price. Committed locally (8032a61).
- [x] Shay found three wrong attributions while reviewing the ADR texts: one in ADR 4, one in ADR 6 and one in the draft of ADR 5. All three were corrected, those in ADR 4 and ADR 6 before their commit ([improvement log, E10](improvement-log.md)).
- [x] Removed the `policy` marks from the [Posting Policy tests](../services/core/tests/test_posting_policy.py). All 93 marked tests pass as normal tests, and no test case was removed. Committed locally (e740893).
- [x] Added the missing tests for VAL-10, VAL-11 and VAL-13: a failing line beside an uncheckable one, a receipt that prints a subtotal and no Line Items, and the Tax Treatment that is recorded without a subtotal. The code did not change. Each planted fault is caught (6 of 6). Committed locally (e740893).
- [x] The harness can build the Decision Records for an extractor that reads Line Items, tests first, when it gets the Expense Category and the repair of every Receipt. Without them it still reports no Auto-post figures. The Baseline's saved figures are the same. Passing real categories and repairs waits for the categorizer and the Repair Loop. Committed locally (7ef1ace).
- [x] Updated REV-07 for the decisions of ADR 5 that the group approved: these actions are only in the GUI, with an individual user account. Shay owns this change ([#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)). `openspec validate receiptlens-core-flow --strict` passes. Committed locally (942276e).
- [x] Updated the [README](../README.md) for Milestone 2: the status, ADR 16, the layout, which scripts need the core package, how to run the harness, and the areas of the members. Committed locally (abf2640), without the example command for the harness, because the integration of PR 1 changes it.
- [x] Implemented Shay's decision on the Total Rule for a receipt that prints neither a subtotal nor Line Items, tests first (decision below; [improvement log, E11](improvement-log.md)). It changes VAL-12, POL-04, ADR 2, `design.md`, `proposal.md`, the glossary and the domain model. There are now 18 Review Reasons. The OpenSpec change (942276e) and the code (dfbac54) are committed locally. So are the glossary and the domain model (c990d21) and E11 (6529c5d). The new text of ADR 2 is not committed.
- [x] Narrowed the changes in Roni's and Tevel's files to what #17 needs. The proposed exception for a lost date is no longer in ADR 3 and REP-08, and stays only in this entry. The new text of [ADR 5](adr/0005-reviewer-authorization.md) is now in the ADR file, and the separate draft was removed. ADR 5 and ADR 16 stay Proposed. Both owners' reviews are open. The OpenSpec part is committed locally (942276e). The ADR part is not committed: on 2026-12-26 Shay left the changes to ADR 2, ADR 5 and the ADR index out of the commits, for Tevel.
- [x] Opened [PR #21](https://github.com/tevel-schlez/ReceiptLens/pull/21) (PR 1) from commit d976560, where it was frozen at first, after Shay approved its description and the review requests to Roni, Tevel and Aviel.
- [x] Added the shared evaluation harness to PR 1, after Shay approved its scope and the reviewed diff (ee364fd). The commit contains `eval/harness.py`, `eval/test_harness.py`, the guide `eval/README.md`, the glossary entry Held-out Set and the test settings in `pyproject.toml`. An extractor is added as its own module, without a change in `harness.py`. Verified at this commit: 199 tests pass and strict pyright is clean in a fresh clone, and `openspec validate receiptlens-core-flow --strict` passes. PR 1's version of the harness was tested only on made-up receipts. The Baseline runs on real receipts in this entry used the separate version of `eval/harness.py` in PR 2.
- [x] Pushed PR 1 and updated the title and description of PR #21. The published HEAD is `ee364fd7e98da770a1884c73a7a038980f1180b7`. The PR is open and not merged. No new reviews were requested, and nobody has reviewed it yet. At the end of this session PR 2 was at `dfbac545b520fdcc5bb052676ae7289d8b0cc929`, not pushed.
- [x] Prepared the questions of the [M2 reflection](reflections/m2-shay.md). Shay writes the answers. Not committed yet.
- [x] Wrote [ADR 16 (stack)](adr/0016-technology-stack.md) and linked it from the ADR index and the M1 register. It stays Proposed, because the group has not explicitly approved it. The web front end stays open. The ADR is committed locally (abf2640). The two links are not, because they are in Tevel's files.
- [x] Exported this session to [history/2026-12-25-shay-m2-core-00-index.md](../history/2026-12-25-shay-m2-core-00-index.md) and its three parts. A script generated them from the local session log, because `/export` returned only the end of the session. All messages from Shay and all texts from Claude are there. Two of Shay's messages have one redaction each: the path of a private file in U001 and the name of an unrelated project in U022. The same path is redacted in the 24 tool calls that read the file, and the file's text is omitted from their results. Long tool input and output is shortened. Every redaction and omission is marked, including the others in tool calls. Most of Claude's internal reasoning is missing, because the log does not record it. These files replace an earlier partial export.

#### Blockers / Decisions

**Group decisions of 2026-12-24.** Decisions from 2026-12-24, prepared in an earlier planning session (log not attached) and reviewed here. Shay prepared the work split and the task lists with an agent, and the group agreed to them on 2026-12-24.

| Decision | Choice | Options and reasons |
| --- | --- | --- |
| Work split | One GitHub issue per member in the milestone "Milestone 2", each with an "M1 feedback fixes" section and an "M2" section. Shay: deterministic core, Baseline and harness ([#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)). Tevel: AI component and the ADR file split ([#18](https://github.com/tevel-schlez/ReceiptLens/issues/18)). Aviel: evaluation contract, runs and report ([#19](https://github.com/tevel-schlez/ReceiptLens/issues/19)). Roni: specification, glossary and judge ([#20](https://github.com/tevel-schlez/ReceiptLens/issues/20)). | Each member owns whole documents, each with one reviewer, so members do not have to rework their parts after each other's changes. |
| Build order | Tevel's ADR file split first, then the project setup, the Extractor interface, the deterministic core and the harness, merged in small PRs. | The AI component and the evaluation build on merged code instead of on drafts. |
| M1 feedback | Every feedback note F1–F15 has an owner. `docs/m2-index.md` gets a table with the fixing commit of each note. | |
| ADRs | Every pending ADR has an owner, and none stays Proposed at the `m2` tag. Each ends Accepted or Rejected, with *Alternatives considered* and the condition for switching. | This was Tamar's main comment on M1. |
| Stack (ADR 16) | A uv workspace with `services/core/` (deterministic, no LLM library) and `services/ai/` (DSPy, depends on `core`). | Shay's own decision: the group did not explicitly approve it, and nobody objected. The agent gave options without a recommendation, and Shay chose, because it seemed like the most reasonable option. It separates the AI part from the deterministic part. The second-best option, one project, would win if M3 never needs `core` without the AI code. |
| Train/dev mapping | Dev is `dev_validation` (100). The optimizer trains on a fixed slice of `dev_train`. The other ~400 stay in reserve, to be added by a recorded amendment if a result is inconclusive. | The agent recommended this option, and the group chose it. The second-best option (dev of about 500) would win if 100 receipts cannot separate the VLM from the Baseline (overlapping confidence intervals). |
| Scope | F3 and F11, user stories included, are done in M2. The starred items 19–21 of the M2 spec (gating policy and CI, regression set, red-team set) are left for M3, and section 8 of the report says so. | Tamar told the team that some items may be left out, and the team reads the star as optional. See the overrule below. |
| Rotation | The glossary and domain model move from Shay to Roni after Shay's F12, F13 and Dataset Split fixes. | Both use *Questions for a teammate*, and Roni explains Shay's part back before the handover is complete. |
| ADR 5 | Moved from Tevel to Shay. | Its main open point is the same question as F13, so one answer closes both and nobody waits for a hand-off. |
| Datasheet | Moved from Aviel to Shay. | To balance the load. |
| `test_extended` | Aviel decides which sealed test set the precision gate uses. ADR 7 ends Accepted. | Course approval is not needed: the "if approved" wording was the team's own. |
| Labellers | Roni and Tevel label at least 100 items, or 10 if the lecturer confirms it in writing (cited in `agreement.md`). | |
| Provider and API key | Tevel arranges them with the team. | Shay's part needs no model. |
| M1 correction | Shay corrects the "8 tax-inclusive" claim in the improvement log and the ADR text, after re-running the script. | An error found in our own M1 analysis. |
| Measuring the M1 commitment | Count the alignment-only PRs in M2 against M1's. | Shay's prediction is above. |

**Overrule (F3 and F11).** The agent proposed moving F3 and the F11 user stories to M3. Shay kept them in M2. His reason:

> I kept F3 and the F11 user stories in M2 because they are important parts that we should finish now. Postponing them could cost us more work in the next milestone. They also define the software itself and how it will work. The user stories can help us work out the different situations in which a user uses our software, and show us whether there are problems with what we decided.

**Decision of 2026-12-25: Baseline scope** (Shay). The agent gave two options without a recommendation: only the total and the receipt date, or also the subtotal, tax and service charge. Shay chose:

> Baseline scope: only the total and the receipt date. My reason: it matches the decisions we already made in M1. If it doesn't work out, we will update the documents accordingly.

This keeps the Declared Fields in the [glossary](glossary.md#baseline) and the [Shared Extractor Interface ADR](adr/0017-shared-extractor-interface.md) as they are. CORD has no date labels, so only the total can be scored on it. Left open by Shay: which result would lead to adding the subtotal, tax and service charge.

**Decisions of 2026-12-25: how the Baseline is built** (Shay).

| Question | Decision |
| --- | --- |
| Data for development | "Use dev_train images for developing and tuning the OCR configuration and Regex patterns. Keep dev_validation untouched until the evaluation." The photos used are recorded, and the result is also reported without them. |
| Which total label counts | Specific labels such as `GRAND TOTAL` are stronger than a plain `TOTAL`. The rule must not "simply select the first or largest number". |
| Amount not on the label's line | Only the line immediately below is tried. |
| Unclear day/month order | "Do not silently guess the day/month order. Preserve the raw value and make the ambiguity clear." |
| Core amount parser | Used only in the scoring layer. The Baseline calls no Core Rule. |
| Tesseract settings | Chosen from evidence on real receipt photos, with no new dependency unless it is necessary. None was needed. |

The agent added three weak labels that are not in Shay's list, `TL`, `DUE` and `JML RUPIAH`, because they are printed on the development photos. They count only when no other label has an amount. Shay approved committing this version and froze it: no further change based on the 20-photo check. `dev_validation/0` was opened earlier for the Tesseract smoke test, so it is not untouched, and the harness also reports the result without it.

**The Baseline run did not have to wait for the `m2-contract` tag.** The M2 spec asks for the tag before the first full `dev` run of the program we will submit, which is the VLM program, and it names the baseline as one source for the thresholds. Issue [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17) asks only for a prediction before the Baseline run.

**Decision of 2026-12-25: how the Baseline result is presented** (Shay). The primary figure is overall coverage, 48 of 100, so that it has the same format as M1's 90 of 100. The two receipts without a labelled total count as not covered. Total Exact Match, 48 of 98, stays as a separate secondary metric with its definition unchanged.

**Decision of 2026-12-25: setup and data fetch** (Shay). Shay approved the uv workspace setup and the `data/fetch_cord.py` fix on this branch:

> This is our part of the project, so we will handle and review these changes ourselves. We will update the others on the progress at our next meeting.

**Decision of 2026-12-25: four PRs** (Shay). The working branch for all of Shay's M2 work is `17-m2-build-the-deterministic-core-baseline-and-harness`. Shay first asked for one PR if possible. The agent pointed out that Tevel, Aviel and Roni would then wait for parts of it, and Shay chose a middle way: a small PR for each part that unblocks someone, and one closing PR for the rest. The agent proposed the four PRs, and Shay approved them:

1. Foundation: workspace, data fetch, Extractor interface, amount parsing and arithmetic rules (unblocks Tevel, and Roni's categorizer).
2. Decisions and glossary: ADRs 5, 6 and 16 and the M1 fixes (unblocks Roni, and Tevel's agent tools). It waits for Tevel's ADR file split.
3. Measurement: Posting Policy, harness, Baseline and the runs (unblocks Aviel).
4. Closing: everything else.

**Decision of 2026-12-25: exactly two PRs, final** (Shay). It replaces the four PRs above. "Exactly two PRs for my M2 work, unlike the previous milestone, which was split across more PRs." There is no third PR for small fixes or documentation. The teammates' own work stays in their own PRs.

1. PR 1, Foundation and Core: the workspace, the data fetch, the Extractor interface, amount parsing, the arithmetic rules and the shared evaluation harness. It is [PR #21](https://github.com/tevel-schlez/ReceiptLens/pull/21), published at ee364fd. It was first frozen at d976560, without the harness.
2. PR 2: all remaining M2 work that Shay owns. It is not pushed or opened yet.

**Decision of 2026-12-25: rounding, temporary** (Shay). IDR has 0 decimal places, and a fractional amount is rounded to the nearest whole rupiah, half up: `Rp 5272.73` becomes 5273. The rounding rule is a temporary working default, and ADR 6 remains open until Shay reviews the measurement results and makes the final decision.

**Decision of 2026-12-25: 0 decimal places for IDR, final** (Shay, after the measurement). It replaces the temporary rule above; the rounding stays the same. Reason: only 5 of 600 receipts contained meaningful fractional amounts, and 2 decimal places produced no improvement in the validation results. The number of decimal places stays a per-currency setting (VAL-02). The agent gave both options without a recommendation. Recorded in [ADR 6](adr/0006-currency-and-amount-normalisation.md), whose other open points (default currency, symbol meanings, Plausible Range) remain.

**Decisions of 2026-12-25: arithmetic rules and amounts** (Shay).

| Question | Decision | Reason and effect |
| --- | --- | --- |
| A receipt prints a subtotal but no Line Items | The Subtotal Rule gives `uncheckable`, so the Receipt Needs Review with `arithmetic_uncheckable` (VAL-11). | It should not be eligible for Auto-posted based only on a matching subtotal and total. All 600 `dev` receipts have Line Items. |
| `1071.000`: more than three digits before a single thousands separator | It stays Unreadable, and the Receipt Needs Review instead of failing. ADR 6 and VAL-02 now say so. | It affects only one of the 600 `dev` receipts (`dev_train/558`), so Shay prefers not to broaden the parsing rule for now. |
| Weighed items, such as 0,335 x 10.050 = 3366.75 | Quantity x unit price - line discount is rounded half up to the decimal places of the currency, then compared exactly, with no added Tolerance (VAL-10). | It uses the 0 decimal places already decided for IDR. In `dev` it changes one Line Rule result (`dev_train/670`) and makes no further receipt pass. |
| Cancelled lines | No change: the Line Rule still checks a Voided Line Item. | This follows VAL-10, and there is currently no labelled evidence to justify an exception. |

The randomised tests of the verification plan and the later changes of ADR 6 are in PR 2. The rounding and the result for a subtotal without Line Items change rules of ADR 2, which the group adopted on 2026-12-05. The ADR 2 text was first left unchanged, because Tevel splits that file. A new text is prepared in `m1-decisions.md`: both points, and Shay's later decision on the Total Rule, are under "Additions of 2026-12-25", marked as Shay's individual decisions. It is not committed, and Tevel has not reviewed it.

**Group agreement of 2026-12-25: ADR 6 is Accepted.** The group agreed on the ADR 6 decisions in the group chat on this date. This replaces the earlier statements in this entry that ADR 6 stays open.

| Topic | Decision |
| --- | --- |
| IDR precision | 0 decimal places, as decided above. |
| Rounding | A fractional amount is rounded half up to the nearest whole rupiah, with integer arithmetic. Half up applies to the size of the amount: `-5272.50` becomes -5273. |
| Validation | The zero-Tolerance policy of M1 is unchanged. Moving to 2 decimal places would keep validation exact. It would not introduce a Tolerance. |
| Condition for reconsidering IDR precision | Reconsider 2 decimal places if at least 25% of correctly read IDR Receipts fail validation solely because meaningful fractional amounts were rounded to whole rupiah. The share must come from measured evidence. OCR and extraction errors do not count as precision failures. |
| Deferred configuration values | The default currency, the meanings of ambiguous currency symbols and the Plausible Range bounds. No values and no deadlines are set. |

**Separate VAL-10 issue: negative halves in the Line Rule.** Found while closing ADR 6, and not part of it. A printed `-2512.50` became -2513, but the Line Rule rounded a calculated -2512.5 to -2512. Shay's requirement is that calculated line amounts and printed amounts use the same half-up rounding, including negative values. The Line Rule now does this. It is a fix that follows the existing rounding policy, not a new decision. In a scan of the `dev` labels, no line has a negative calculated amount, so no `dev` receipt is affected. The fix is in PR 2 (d762f34). PR 1 intentionally stays the shared foundation without this change, so it still has the old rounding. The VAL-10 specification is not changed: Roni owns it.

**Decisions of 2026-12-25: currency markers and two-digit years** (Shay). Shay asked the group about the first and the last row below, and the group agreed later the same day (see the group agreement below). The group has not confirmed the two rows between them.

| Question | Shay's decision | Review or approval still needed |
| --- | --- | --- |
| A recognised marker of a currency that is not supported, such as `€` | Needs Review with a new reason, `unsupported_currency`. "Use an explicit, extensible list of recognized currency markers to distinguish real unsupported currencies from OCR noise." No currency becomes supported, and no decimal places change. | Tevel (ADR 6), Roni (VAL-03, POL-05), Aviel (verification plan). |
| A marker that cannot be read, or text that is not a recognised marker, such as `xyz` | It is Unreadable, and the Receipt Needs Review. "Never fall back to the configured default in this case." No new Review Reason. | Group, Tevel (ADR 6), Roni (VAL-03), Aviel. |
| The currency marker is Not Extracted, as with the Baseline | "Not Extracted must not automatically be treated as proof that no currency marker was printed, and must not silently trigger the configured default." The Baseline is unchanged. | Group, Tevel (ADR 6), Roni (VAL-03), Aviel. |
| A two-digit year, such as `25/04/27` | The century is not inferred. The date is Unreadable and gives `missing_date`. | Tevel (ADR 4), Roni (VAL-06), Aviel. |

The existing rules can represent an Unreadable marker. Without a currency no amount can be normalised, so the Total Rule is `uncheckable` and the Receipt Needs Review with `arithmetic_uncheckable`. The gap is that no reason names the currency as the cause. The Reviewer sees it only in the currency marker Field. A missing or Unreadable total is still reported separately.

The first local version of this check gave the default currency to a receipt that prints `€` only beside an amount. This was found before any commit and is fixed.

**Follow-up decisions of 2026-12-25: recognised currencies, text beside amounts and `missing_total`** (Shay). The group has not confirmed them.

| Question | Shay's decision | Approval needed |
| --- | --- | --- |
| Which currencies are recognised | "Recognize standard currency codes and symbols, including EUR (€), GBP (£) and USD (USD)." Only IDR and ILS stay supported, with their precision unchanged. A recognised currency that is not supported gives `unsupported_currency`. Symbols such as `$` keep their configured meaning: "Do not guess their currency." | Group, Tevel (ADR 6), Roni (VAL-03), Aviel. |
| Unknown letters beside an amount | "Do not treat every unknown word or letter sequence beside an amount as a currency marker." Labels and tax codes do not block the currency. Text in the currency-marker position that cannot be recognised does: the default is not used and the Receipt Needs Review. | The same. |
| A clear total whose currency is unknown | It does not get `missing_total`. "Reserve missing_total for a Total that is actually missing or unreadable." | Group (glossary: `missing_total` and Unreadable), Roni (VAL-03), Aviel. |

The coding agent wrote the exact rule for the marker position, and Shay approved it with the extension below: a word of two or three letters directly beside the number, except a short list of labels, tax codes and units. It was checked against the printed amounts in the `dev_train` labels, without running any rule: 53 of 2,999 have letters or symbols, 50 of them `Rp`, 2 `x` and 1 the tax label `Pb1`.

**Last two currency decisions of 2026-12-25** (Shay). The group has not confirmed them, and they need the same reviews.

| Question | Shay's decision |
| --- | --- |
| A currency name beside an amount, such as `Euro 5.000`, was read as ordinary text, so the default was used | "Extend recognition to include known currency names, such as Euro, in addition to ISO codes and symbols." Ambiguous markers keep their configured meaning. "Do not silently use the default currency when a currency marker is present but cannot be recognized." |
| Does an Unreadable marker need its own Review Reason? | No. "Reuse the existing arithmetic_uncheckable reason when the currency cannot be read or normalized." `unsupported_currency` stays only for a currency that is recognised but not supported. |

To follow the same decision, the coding agent also made one letter directly before a number, such as `R 5.000`, count as a marker. A letter after the number is still a tax code.

**Group agreement of 2026-12-25: unsupported currencies and two-digit years.** The group agreed to both decisions in the group chat on this date:

> If a receipt contains a clearly recognized currency marker or currency name that the system does not support, the receipt must go to Needs Review. Do not fall back to the configured default currency.

> A date containing a two-digit year (for example, 25/5/23) is considered unreadable. Do not infer the century; return missing_date.

They are recorded in [ADR 6](adr/0006-currency-and-amount-normalisation.md) and [ADR 4](adr/0004-missing-or-invalid-dates.md). ADR 4 stays Proposed, because its rule for Undated postings is not decided. The reason name `unsupported_currency` is Shay's. It is the 17th Review Reason.

**Check of the recognised currency names** (coding agent, asked for by Shay). The names were compared with the official ISO 4217 list of 2026-09-17: 155 currencies, without funds, metals and test codes.

- Before the check, many official names were not recognised. `Swiss Franc` was Unreadable, not unsupported. Beside a unit price the default was still used for the names of 9 currencies printed before the number, such as `Pa'anga 5.000`, and of 28 printed after it. Now the code reads the names from the official list.
- 151 of the 155 give `unsupported_currency`, and IDR and ILS are supported. The other two, VED and VES, share the name `Bolívar Soberano`, so that name is Unreadable without a configured meaning.
- `Gold`, `Mark` and `Sum` alone are ordinary words. Only `Zimbabwe Gold`, `Convertible Mark` and `Uzbekistan Sum` are official names.
- Two names in a row, such as `Euro Rupiah`, are two markers and give a `currency_conflict`.
- Open after this check: a misread name of four letters or more, such as `Eurc 5.000`. Beside a unit price or a line discount it was ordinary text, so the default was used and the Receipt could be Auto-posted. The next decision answers this.

**Decision of 2026-12-25: damaged currency names** (Shay). This is Shay's decision, not a group decision.

> When text in a currency-marker position appears to be an unreadable or OCR-corrupted currency name (for example, Eurc instead of Euro), the receipt must go to Needs Review.

The system must not guess or correct the currency, and must not use the default. The default is only for a marker that is really Not Printed. Ordinary words, item descriptions and tax labels must not count as currency markers.

**Experiment behind the check** (coding agent). No labelled receipt shows a damaged currency name, so the test text is synthetic: every currency name was drawn beside a price, blurred, and read with Tesseract. Only lines with a correctly read price count.

| Rule | Default still used (225 damaged names) | Distinct `dev_train` words it would stop (of 1,059) |
| --- | --- | --- |
| Before | 56% | 0 |
| One letter off, all names of 4 letters or more | 11% | 19, such as `ROTI` and `KING` |
| One letter off, names of 5 letters or more and `Euro` | 20% | 4 |
| One letter off, names of 6 letters or more | 31% | 0, but it misses `Eurc` |

- The agent chose the third rule and made it narrower: the word must stand where a currency name stands. Two words are exceptions, `ROUND` and `ROYAL`, because `dev_train` receipts print them.
- On 289 new damaged names, drawn afterwards in other fonts, the default was used for 57 (20%) instead of 156 (54%). The default was used for none of the 10,368 names that were read correctly.
- False positives: none in 1,196 `dev_train` item names and 112 common labels, each placed before and after a price, and none in the 2,999 printed amounts. The labels were chosen by the agent. In Tesseract's English and Indonesian word lists, 170 of about 101,500 words (0.17%) are close enough, such as `diner` (Dinar).
- False negatives: short names (`Bamt`), two wrong letters, damaged Hebrew names, and a damaged name that became `ROUND` or `ROYAL`.
- Limits: synthetic text read by Tesseract. In the product a VLM reads the unit price, and its mistakes can be different.

**Decision of 2026-12-25: the user is told about an unsupported currency** (Shay). This is Shay's decision, not a group decision. The group agreed only that the Receipt goes to Needs Review and never gets the default currency. `unsupported_currency` is a Review Reason that the user sees, and the user is told explicitly that the printed currency is not supported. Written into REV-02, POL-05, ADR 6 and the glossary. The verification plan is not part of PR 2 (see *Still open* below). No screen or API exists yet, so nothing shows it today.

**Check: can the date block Auto-posted?** Asked for by Shay.

- The rule is clear: the date never affects eligibility (POL-03), and `missing_date` is only added to a Receipt that Needs Review for another reason (POL-07). A Receipt without a valid date is Auto-posted as Undated and never enters the Review Queue.
- No Posting Policy code exists yet, so nothing blocks it today. With 10 kinds of dates, every other check of the Core gave the same result.
- One conflict in the specifications: REP-08 classifies a repair that changes any Field to Not Printed as `risky`. If a repair call loses the date, the Receipt gets `risky_repair` and Needs Review because of the date.
- One risk for the implementation: `missing_date` is in the same list of reasons in the code. A policy that sends every Receipt with a reason to Needs Review would break POL-03. No specification or document has such a rule: POL-02 lists only the conditions of POL-04 to POL-06.

**Decision of 2026-12-25: receipt dates** (given by Shay).

> Our decision is to keep the current date-format behavior. Do not add new accepted formats or change the existing parsing rules.

> A missing or unreadable date must NOT independently block Auto-post. If no other blocking issue exists, the receipt remains eligible for Auto-post as Undated. If another blocking issue sends it to Needs Review, missing_date can be included as an additional reason.

The second part follows the list of conditions that the group adopted on 2026-12-05. POL-07 now says it explicitly, with a scenario. POL-03, ADR 4 and `design.md` said that `missing_date` is stored in every decision record. They now say that the record states whether a valid date was found, so that nobody reads it as a Review Reason of an eligible Receipt.

**Proposal, not approved: a date that a repair loses.** Shay proposes that a receipt date that becomes Not Printed during a repair does not make the repair `risky` by itself. The other changes of the repair would decide its classification. Proposed scenario for REP-08: WHEN a repair changes only the subtotal, the Subtotal Rule and the Total Rule then give `pass`, and the receipt date becomes Not Printed, THEN the repair is classified `two_rules`. A changed total, a removed line, or any other Field that becomes Not Printed would still be `risky`. The proposal is for Roni and Tevel to review, and it is not part of PR 2. The rule in REP-08 is unchanged.

**Preparation of the Posting Policy** (coding agent, asked for by Shay). Shay writes the first version of the decision logic. The agent wrote only the types, the inputs from the existing checks, the Decision Record and the tests. `decide_posting` was still empty at this point.

- Test results: 292 tests of the currency, separator, total and date checks pass. All Core tests: 508 pass and 93 wait for `decide_posting` (`xfailed`). All tests: 632 pass and 93 wait. Strict pyright reports 0 errors, and the OpenSpec change is valid.
- Planted faults: 71 of 71 in the currency, separator, total and date checks, and 18 of 18 in the new input and record code, were caught.
- The 93 waiting tests were checked without writing a policy: the expected answers were looked up in the tests' own tables. All 93 then pass, and each of 35 planted wrong answers makes at least one fail. One of them is a missing date that blocks.
- The expected reasons follow POL-07 literally: every reason that applies. For example, a missing total gives `missing_total` and also `arithmetic_uncheckable`, because the Total Rule is then `uncheckable`.

Questions about the policy that were open after the preparation. The next decisions answer them:

1. After a failed Extraction, does the Receipt also carry `missing_total`, `no_category` and `missing_date`, or only `extraction_failed` or `schema_invalid`?
2. When the Line Items as a whole are Not Extracted or Unreadable, does the Receipt also carry `unreadable_line_amount`? The Shared Extractor Interface ADR names only `arithmetic_uncheckable` for the Baseline.
3. Does an Unreadable line amount on a Voided Line Item count? The Subtotal Rule leaves that line out, but POL-04 names no exception.
4. What is recorded when a repair was tried and the rules still do not pass? REP-08 classifies only repairs that make them pass.

**Decisions of 2026-12-25: the open Posting Policy questions** (Shay).

| # | Shay's decision | Confirmed by the group? |
| --- | --- | --- |
| 1 | "If Extraction fails, include only extraction_failed or schema_invalid. Do not add missing_total, no_category, or missing_date." | No, Shay's decision only |
| 2 | "If all line items are Not Extracted or Unreadable, include unreadable_line_amount as well. If arithmetic checks themselves cannot be performed, also include arithmetic_uncheckable." | No, Shay's decision only |
| 2, Baseline | "The Baseline case uses only arithmetic_uncheckable, not unreadable_line_amount." | No, Shay's decision only |
| 3 | "An unreadable amount on a Voided line item is ignored." | No, Shay's decision only |
| 4 | "If a repair does not solve the problem, include only the review reasons that remain in the final result. Do not add a special reason for the unsuccessful repair." | No, Shay's decision only |
| 5 | "missing_date alone does not block Auto-post." | Yes: "This was my decision and was also approved in the group discussion." |
| 6 | "The policy version remains v1." | No, Shay's decision only |
| 7 | "An unreadable amount on a single line does not automatically mean arithmetic_uncheckable. Add that reason only when the Subtotal or Total check itself is uncheckable. If those checks pass, keep only unreadable_line_amount for that issue." | No, Shay's decision only |

They are written into POL-04, POL-07, the glossary and the tests, and marked there as not confirmed by the group, except number 5. The group's approval covers `missing_date`. Whether it also covers keeping the date formats is not recorded.

What the check of these decisions showed (coding agent):

- **Number 7 has no effect with today's rules.** An Unreadable amount on a normal Line Item made the Subtotal or the Total Rule `uncheckable` in all 180 combinations tried, because VAL-11 and VAL-12 need the sum of the lines. Such a Receipt therefore carries both reasons. The test for the other case uses Rule Results put in by hand.
- **Number 3 fits the rules.** An Unreadable amount on a Voided Line Item changed neither rule in the same combinations. The Line Rule still checks a Voided Line Item, as decided before.
- **Number 2 and the Baseline.** For the Baseline the Line Items have the state Not Extracted, with no items. That is not an empty list and not a list of Unreadable lines, and the policy receives it as that state. In a list, a single line amount cannot be Not Extracted, because only `complete()` sets that state, for a whole Field. So for Not Extracted, number 2 can only apply to an extractor that does not declare Line Items, such as the Baseline. There it would have added `unreadable_line_amount` to every Receipt. The Shared Extractor Interface ADR names only `arithmetic_uncheckable` for this case, and it and `design.md` rejected another option because it would "inflate `unreadable_line_amount`". After seeing this, Shay decided that the Baseline case gives only `arithmetic_uncheckable`. The outcome is Needs Review either way, and the Baseline run is not affected, because the harness did not use the Posting Policy at that time.

**Decisions of 2026-12-25: Reviewer actions only in the GUI** (Shay, for ADR 5 and F13; not confirmed by the group).

Confirming a Receipt:

> I choose C because confirmation only comes  through the GUI. The main reason is that an Agent must never be able to confirm a Receipt. Allowing confirmation through the CLI with a typed secret still creates a risk that an Agent could obtain that secret. The GUI should require an authenticated Reviewer, while CLI and MCP should not have a confirmation path.

- The agent gave three options without a recommendation: a secret typed at each confirmation (the current text of ADR 5), a saved Reviewer token, and confirmation only in the GUI (C).
- The course brief fits this choice. It gives the CLI `ingest`, `review list` and `ledger export`, and names review and correction as the centre of the GUI.
- Not removed: an Agent that learns a Reviewer's login could still use the GUI or the API behind it. The application layer must therefore still check the Reviewer on every request (REV-07).

Rejecting a Receipt and applying a Correction:

> I choose option 1. Confirming, rejecting and applying corrections should all be available only through the GUI. The reason is consistency and security: all actions that require Reviewer authority should go through the authenticated GUI. Agents can still propose corrections, but only a Reviewer can apply them.

- The agent gave two options without a recommendation: all three actions only in the GUI (option 1), or only confirming.

**ADR 5 waits for the group** (Shay, 2026-12-25). Shay asked to check first whether the requirements assume one Reviewer or several. The course brief and the M2 spec do not say. The domain model (§8) has one role and no accounts. LED-16 and the Ledger ADR describe two Reviewers who correct the same Receipt. The group has not decided this before. ADR 5, REV-07, the glossary and the domain model stay unchanged until the group agrees on three points:

1. Whether one person or several people can act as Reviewer.
2. If several, whether the history must show which person acted: separate logins or a shared one.
3. Shay's two decisions above.

**ADR 5: who decided what** (reported by Shay, 2026-12-25). Points 1 and 2 above are answered. Point 3 has no group decision. ADR 5 stays Proposed.

| Decision | Whose decision |
| --- | --- |
| Several Reviewers are supported, each with an individual user account and Reviewer permission. There is no shared account. | **Group decision.** Shay proposed it, and the group agreed. The date and who took part are not recorded yet. |
| A Reviewer can apply their own Corrections through the GUI. | **Shay's decision.** Tevel and Roni explicitly agreed. |
| An Agent can only propose Corrections. It cannot apply or approve them. | **Shay's decision.** Tevel and Roni explicitly agreed. |
| Authorization is checked in the application layer, not only by the GUI. | **Shay's decision.** Tevel and Roni explicitly agreed. |
| Confirming, rejecting and applying Corrections are possible only in the GUI, and need Reviewer permission. | **Shay's decision.** |
| A Receipt that needs human review has the status `needs_review`. After a confirmation it is recorded as the existing requirements say (REV-05, LED-03). | **Shay's decision.** It keeps what the requirements already say. |
| A rejected Receipt has the status `rejected`, and the reason for the rejection is kept in its history. | **Shay's decision.** The status is already in REV-06. Keeping the reason is new. |

- Shay on the decisions that are not the group's: "The other decisions are my decisions based on our discussion."
- The agreement of Tevel and Roni is not a formal group decision. Aviel's position is not recorded.
- The agent compared the decisions with ADR 5, the requirements and the code. The code has no conflict, because no review action, account or interface exists yet. ADR 5 conflicts: it allows confirming from the CLI with a typed secret, and it lists "Confirm only in the GUI" as an alternative that is not preferred. The domain model has no accounts, and no requirement keeps the reason for a rejection.
- ADR 5, the requirements, the verification plan, the glossary and the domain model were not changed. The agent proposed the updates to Shay. The new text of ADR 5 was first a separate draft, because the ADR folder belongs to Tevel. It is now in the local copy of `m1-decisions.md`, which is not committed.
- This table shows the state before the group approval of the same day. What still blocks ADR 5 is listed with that approval, below.

**Switching condition for ADR 5** (Shay, 2026-12-25). Shay asked the agent to suggest a condition and accepted it as written. The decision is Shay's and is not confirmed by the group.

> **Condition for switching:** allow Reviewer actions in the CLI as well only when both are true:
>
> 1. **Need:** Reviewers have to work somewhere the GUI can't be used, such as a server without browser access, and Receipts stay in the Review Queue because of it.
> 2. **Safety:** each action needs an approval that an Agent on the same machine can't give or read, such as a hardware key or an approval on another device. A typed password is not enough. The REV-07 tests must show that an Agent is refused even when it has the Reviewer's password.

**Further decisions for ADR 5** (Shay, 2026-12-25, not confirmed by the group): a rejection reason is required; all human users currently have Reviewer permission; an authenticated Reviewer session is sufficient, without entering the password again for each action; an Agent resolves a mismatch by proposing a Correction, and only a Reviewer can apply it.

**Group approval of 2026-12-25: the decisions of ADR 5** (reported by Shay). The group approved all six decisions that Shay had asked it about. This replaces the statements above in this entry that these decisions are not confirmed by the group.

| # | Decision the group approved | Before the approval |
| --- | --- | --- |
| 1 | Confirming, rejecting and applying a Correction are possible only in the GUI. The CLI and MCP do not offer them. | Shay's decision |
| 2 | An authenticated Reviewer session is sufficient, without entering the password again for each action. All human users currently have Reviewer permission. | Shay's decision |
| 3 | The application layer checks authorization on every request. | Shay's decision, with the explicit agreement of Tevel and Roni |
| 4 | A Reviewer can apply their own Corrections. An Agent can only propose them, and this is how it resolves a mismatch. | Shay's decision, with the explicit agreement of Tevel and Roni on who applies and who only proposes |
| 5 | Rejecting a Receipt requires a reason, which is kept in its history. | Shay's decision |
| 6 | The condition for switching to Reviewer actions in the CLI as well. | Suggested by the agent at Shay's request, and accepted by Shay |

- **Separate, earlier group decision:** several Reviewers, each with an individual user account. Shay proposed it, and the group agreed. Its date is not recorded.
- **Not new decisions:** the statuses `needs_review` and `rejected`, and how a confirmed Receipt is recorded, were already in the requirements (REV-05, REV-06, LED-03).
- The group approved the decisions, not the wording of the draft. Who took part is not recorded.

**ADR 5 stays Proposed.** Before it can be marked Accepted:

1. Tevel reviews the new text of [ADR 5](adr/0005-reviewer-authorization.md). It is prepared in `m1-decisions.md` but not committed. How it reaches Tevel is still open.
2. After the review, its status is changed in `m1-decisions.md` and in the ADR index.

The updates of the requirements, the verification plan, the Event-Sourced Ledger ADR, the glossary, the domain model and the README follow from ADR 5. They do not block its status.

**Decision of 2026-12-25: Merchant matching is out of scope** (Shay, for F12; not confirmed by the group).

> It's out of scope.
>
> Merchant matching and grouping expenses by shop are not part of our project requirements. We are not evaluating or handling shops as a separate concept, and CORD does not provide merchant labels either.
>
> Keep the extracted Merchant name as a regular receipt field for extraction and CSV export, but remove the Merchant ID concept from the domain model and glossary.

- The agent gave three options without a recommendation: out of scope, an exact match of names, and an approximate match or merging by the Reviewer.
- The domain model had a Merchant entity with an ID, to group expenses by shop, but no requirement created, matched or reported Merchants.
- The course brief lists Merchant among the concepts of the M1 domain model. It does not ask for matching or grouping, and it calls its project descriptions a starting suggestion. Merchant stays a glossary term, for the name on the Receipt.
- The code did not change: it never had a Merchant ID.

**Decision of 2026-12-25: Shay writes the regex patterns of Baseline version 2** (Shay). The agent gave two options without a recommendation: Shay writes the patterns, or Shay gives the rules and the agent writes the patterns, as in version 1. Shay chose to write them.

- The agent showed Shay the 50 failures of version 1 from the saved run, grouped by cause. Nothing was run again, and version 1 stays frozen.
- These are failures on `dev_validation`. Shay had decided to keep it untouched until the evaluation, and version 1 followed that. Version 2 will be written after seeing them, so its result on `dev_validation` will be optimistic. The next decision says how the two versions are compared.
- **What Shay wrote:** the label pattern `T?[O0]TA(?![A-Z])`, for labels that lost their final `L`, such as `Tota` and `OTA`. Shay placed it after all other labels and left the main pattern unchanged: "Don’t broaden the middle letters to match Tama or Tome, because that could accidentally match product names."
- **What the agent suggested and Shay approved:** `\b` in front of the pattern, because it also matched the end of words such as `Nota`, and a wider exclusion, so that `Tota Item: 600` does not give a total. The agent had explained before which part of the version 1 pattern refused each damaged label.
- **Tests first:** 9 tests failed on version 1. After the label pattern, the item-count tests still failed, and after the exclusion they passed. The tests catch 7 of 7 planted faults.
- Details and known limits: [Baseline README](../eval/baseline/README.md#version-2-labels-that-lost-their-last-letter). Version 1 stays in Git (c580676), and its saved results are unchanged. When this was decided, version 2 had not been run on receipts.

**Decision of 2026-12-25: how Baseline version 2 is compared with version 1** (Shay). The agent gave three options without a recommendation: only `dev_validation`, only unseen `dev_train` photos, or both. Shay chose both, in this order:

1. **`dev_validation` first:** one run of version 2, compared with the saved result of version 1. Shay writes a prediction and approves the run before it starts. **This is not an independent evaluation**, because version 1's 50 failures on these receipts were inspected before version 2 was written.
2. **`dev_train` only if the group approves:** both versions on the same unseen photos. Most of `dev_train` is in reserve by the group's decision of 2026-12-24. Nothing was run. Shay later decided not to run the Baseline on `dev_train` (*closing the Baseline work* below), so the group is not asked.

Found while preparing this:

- **438 unseen `dev_train` photos, not 439.** `dev_train/58` is the same photo as `dev_train/109`, which was in the check of 20. Of the 438, 421 have a labelled total.
- **All 100 `dev_validation` receipts are now listed as seen, not only the 50 failures** (the agent's choice). With only the 50 listed, the harness would report a second result on just the receipts that version 1 already read correctly, which would be misleading.

**Decision of 2026-12-25: closing the Baseline work** (Shay). Shay asked the agent to complete the prediction of version 2, run it once on `dev_validation` and finish the metrics and documents that do not depend on others. The limits Shay set:

- Field F1: Shay first said that it was Aviel's responsibility, and corrected this the same day. It is Shay's ([#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)). It follows the verification plan (§6.2), uses only the saved outputs of both versions, and is calculated after a prediction. Aviel reviews the implementation.
- The headline result uses all 100 receipts, with its interval. The two receipts without a labelled total stay in the denominator and do not count as correct. Total Exact Match (48 and 50 of 98) is supplementary, and its definition is unchanged.
- "Do not run the Baseline on dev_train." The comparison on unseen photos (step 2 above) was therefore not made.
- `test` stays sealed, and the prediction and the saved run of version 1 are not changed.
- All reviews by teammates come at the end, after the work that Shay can do alone. Open reviews do not block implementation, documentation or tests. They stay in the Next table.

**Decision of 2026-12-25: the default currency** (Shay). This is Shay's decision, not a group decision. It replaces "no values are set" in the table on ADR 6 above, for this value only.

- Shay chose IDR. It is the configurable default for receipts without a currency marker, "not a guarantee that every unmarked receipt is denominated in IDR".
- Shay asked the agent for a recommendation. It recommended IDR, because the M2 evaluation receipts are Indonesian and most print no marker beside their amounts: in the `dev_train` labels, 50 of 2,999 printed amounts have `Rp`. It said that ILS would be the better choice if Israeli receipts became the main input.
- The value went into the code together with the other four settings, after the last decision below.
- My reason, given later the same day: I chose IDR because ReceiptLens targets Indonesia and its primary receipt dataset is Indonesian. I genuinely considered ILS as the alternative: if the application primarily targeted Israeli stores and receipts, I would choose ILS. My condition for switching is a change in the application's target market and primary receipt dataset to Israel.

**Decision of 2026-12-25: ambiguous currency markers** (Shay). This is Shay's individual settings decision, not a group decision.

- Ambiguous markers have no configured meaning. "An ambiguous marker such as $, Dollar, or Peso must not be silently mapped to a specific currency. It should be treated as Unreadable and require review."
- This stays separate from a recognised currency that is not supported, which gives `unsupported_currency`.
- Shay asked the agent for a recommendation. It gave three options and recommended this one: no label of the 600 open receipts has `$`, but Tesseract's saved text has it for 10 of the 100 `dev_validation` receipts, so in our data it looks like a reading error. It said that `$` as USD would be better if real dollar receipts were expected, because the Reviewer would see `unsupported_currency` instead of `arithmetic_uncheckable`.
- My reason, given later the same day: I consider `$` ambiguous because it can represent multiple currencies. It should not be relied on by itself to identify a currency for ReceiptLens's Indonesian target market. My intended dataset focuses on Indonesian receipts using IDR, so this is not a central case.

**Decision of 2026-12-25: the Plausible Ranges** (Shay). This is Shay's individual settings decision, not a group decision.

- IDR: Rp 1,000 to 5,000,000. ILS: ₪1 to ₪10,000. Both are initial settings that can be configured.
- The IDR range was selected with the open labelled data. The ILS range is a provisional judgement, because we have no ILS evaluation data.
- Shay asked the agent for a recommendation. It compared three ranges for IDR and recommended this one: no correct total is outside it, and it catches 574 of 576 totals read 1,000 times too large. It said that a highest total of Rp 10,000,000 would be better if totals above Rp 5,000,000 were expected. The numbers are in [ADR 6](adr/0006-currency-and-amount-normalisation.md#plausible-range-bounds).
- My reason, given later the same day: My initial choice was an estimate of a plausible upper bound, not a claim that this is a universally correct limit. The bound may be revised if future evidence, especially independent valid Indonesian receipts with higher totals, shows that it is too restrictive.
- All 576 readable totals of the open receipts are within the range. This is an observation from the existing labelled data, not proof of the correct upper bound for all Indonesian receipts. The agent measured these totals before I chose the range, and counted them again later the same day with the same result. A run of the VLM with the rules does not exist yet. It may help evaluate how the range behaves on the available receipts, such as which misread totals it catches, but it cannot establish the highest valid total for the entire target market.

**Decision of 2026-12-25: day first for ambiguous dates** (Shay). This is Shay's individual configurable setting, not a group decision.

- An ambiguous numeric date is read as DD/MM/YYYY. ADR 4 and VAL-06 stay as they are: both already use a configured order.
- The regional assumption is that Indonesian and Israeli receipts normally print the day first. US-style receipts may be interpreted incorrectly, and the available CORD data does not validate this choice.
- Shay asked the agent for a recommendation. It gave three options and recommended this one from general knowledge of date formats, not from our data. It said that month first would be better if most receipts came from the United States. The third option, no date at all for an ambiguous one, would leave about 36% of the days of a year Undated and would change ADR 4 and VAL-06.

**Decision of 2026-12-25: a maximum receipt age of 365 days** (Shay). This is Shay's individual configurable decision, not a group decision.

- Dates older than the limit become Undated, as before, and do not cause Needs Review by themselves.
- Known limitation: a same-day upload whose year is misread as exactly one year earlier may pass the age check. Shay accepts this "in exchange for allowing receipts exactly 365 days old to retain their dates".
- The agent proposed 364 days, because it always catches that misreading; Shay chose 365 because a Receipt that is exactly 365 days old should keep its date. Shay asked for a comparison of both limits, with leap years, before the final decision.

**REP-08 points for Roni and Tevel** (from decisions 4 and 5; nothing in REP-08 or ADR 3 was changed):

1. REP-08 classifies only a repair that makes the needed rules pass. An unsuccessful repair therefore reaches the policy without a classification. If it got one, such as `risky`, the policy would add `risky_repair`, against decision 4.
2. The Decision Record (POL-08) then looks the same for "no repair was needed" and "repair was tried and failed". The attempts are stored (REP-10), but the record does not point to them.
3. No requirement says which values are the final result after an unsuccessful repair: those of the first Extraction or of the last attempt. The remaining reasons depend on it.
4. The group has confirmed that a missing date alone does not block. REP-08 as written still blocks a Receipt whose repair loses the date. The proposed exception is not approved.

**How the first version of `decide_posting` is handled** (Shay). Shay writes it. It is committed unchanged before the tests run. Failures are reported and explained, and nothing is fixed until Shay approves.

**How `decide_posting` was developed.** It was not written without help. The steps are listed in [m2-first-versions.md](m2-first-versions.md).

1. **Question session, before any code.** The agent asked Shay eight short questions, one at a time. Shay's purpose was to verify that Shay knew the decisions before writing the code. Shay answered in words, and the agent wrote no code and no pseudocode.
   - One answer was wrong: Shay said that a `two_rules` repair adds `repaired_amount`. The agent pointed to POL-03, POL-06 and AP-8, and Shay corrected it: "That was my mistake. TWO_RULES should add no review reason, just like NON_POSTED_FIELD."
   - The agent also gave hints, such as the missing case of a Line Rule that is `uncheckable`, and a list of details that are easy to miss.
2. **Writing and correcting.** Shay wrote the function, and used ChatGPT to review it and help correct it before giving it to the agent for the audit. That is the only assistance Shay used for the code. Shay pasted the corrected function into the file and kept no earlier draft, so the corrections cannot be shown.
3. **Audit** (coding agent). The version was committed unchanged as 5262f01 and then tested. All 93 waiting tests give the right answer, the other 632 tests pass, and strict pyright reports 0 errors. The requirements held on 253,440 combinations of recorded results, each with and without a date.
4. **Findings.** No error in the function. The outdated file description and the lost comments are corrected (174a820). One point is open: POL-04 sends a Receipt to Needs Review whenever the Total Rule does not give `pass`, but the function would return eligible for a Total Rule that is `not_applicable`. The Total Rule never gave that result at that point. Shay decided this later (next decision).

**Commit order of code and requirements.** [AGENTS.md](../AGENTS.md) asks for an OpenSpec change before a behaviour change. The commits of the currency and date checks and of the Posting Policy do not follow this order. Their code was committed at 13:28 (d762f34) and 13:58 (5262f01), and the changed requirements only at 22:21 (942276e). Until then the code had behaviour that the committed requirements did not describe, such as `unsupported_currency`, the rule for two-digit years, and the exception for a Voided Line Item. The requirements of the Total Rule decision below were committed before its code (942276e, then dfbac54), although the agent had written that code first. These commits were not reordered afterwards. Roni has not reviewed the requirements yet.

**Decision of 2026-12-25: the Total Rule when a receipt prints neither a subtotal nor Line Items** (Shay). This is Shay's decision, not a group decision, and Roni and Tevel have not reviewed it.

- The Total Rule gives `not_applicable`, "following the general wording of VAL-07". The Receipt Needs Review (POL-04) with the new Review Reason `arithmetic_not_applicable`, "so the receipt cannot become Eligible without a successful Total Rule".
- *The agent proposed `uncheckable`; I chose `not_applicable` because, when neither a subtotal nor Line Items are printed, the Total Rule has no applicable comparison to perform.*
- Unchanged: with a printed subtotal but no Line Items, the Subtotal Rule stays `uncheckable` (VAL-11). The Total Rule stays `uncheckable` when the total is missing, or when a value it needs is Unreadable or Not Extracted.
- Effect on repair: such a Receipt no longer starts a repair, because REP-01 says that `not_applicable` does not start one. With `uncheckable` it could have.
- All 600 open receipts have Line Items, so no saved result changes. The code of PR 1 still gives `uncheckable`.

The tests kept their `policy` mark at first, because Shay asked to leave them unchanged. The marks were removed later.

Left open: whether repair runs for a Receipt without a currency (REP-01, ADR 3).

**Still open: the verification plan does not match the Core.** The Core and the glossary have 18 Review Reasons. The committed [verification plan](verifiability.md) counts 16: `unsupported_currency` and `arithmetic_not_applicable` are missing. Its rows for VAL-02, VAL-03, VAL-05, VAL-06, VAL-10 to VAL-12, POL-04, POL-05, POL-07, REV-02, REV-07, AP-3 and AP-6 do not cover the new behaviour either. Aviel owns that file, so PR 2 does not change it, although the description of PR 1 announced an update. This is pending Aviel's review, and it is a known documentation limitation of PR 2.

**Still open:** the pinned `manifest_sha256` matches only a checkout with Windows line endings (first noted in the 2026-12-07 README entry). `splits_sha256` does not depend on line endings.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Send Roni the proposed VAL-10 wording for negative amounts | Shay Hahiashvili | Not set |
| Propose a VAL-03 scenario to Roni: when the currency marker is read as `Rp $` and `$` has no configured meaning, the marker is Unreadable, the Receipt has no currency, and the default is not used | Shay Hahiashvili | Not set |
| Ask Roni and Tevel to review the REP-08 points above and the proposed exception for a lost date | Shay Hahiashvili | Not set |
| Send Aviel the proposed changes to the VAL-12, POL-04, POL-05, POL-07, REV-02, AP-3 and AP-6 rows of the verification plan, and the new number of Review Reasons (18) | Shay Hahiashvili | Not set |
| Tell Aviel that the default currency, the ambiguous markers and the Plausible Range bounds are set. The verification plan (VAL-03, VAL-05 and the ADR 6 row in §9.2) still calls values deferred | Shay Hahiashvili | Not set |
| Get the owners' reviews: Tevel (ADR 2, ADR 4, ADR 5, ADR 6, ADR 16), Roni (VAL-03, VAL-06, VAL-12, POL-03, POL-04, POL-05, POL-07, REV-02, REV-07, `design.md`, `proposal.md`), Aviel (verification plan) | Shay Hahiashvili | Not set |
| Ask Roni and Tevel whether repair should run for a Receipt without a currency | Shay Hahiashvili | Not set |
| Agree with Tevel on the ADR file split. PR 2 changes ADR 4 and 6 in `m1-decisions.md`, and new texts of ADR 2 and 5 are prepared but not committed, so the split has to keep these texts | Shay Hahiashvili | 2026-12-26 |
| Send Aviel the proposed corrections to the VAL-02 and VAL-09 to VAL-11 rows of the verification plan | Shay Hahiashvili | 2026-12-26 |
| Write "What I believed that was wrong" for Baseline version 2 and for field-level F1 | Shay Hahiashvili | Not set |
| Ask Aviel to review `eval/field_f1.py` and the three details that §6.2 leaves open | Shay Hahiashvili | Not set |
| Ask Tevel to review the new field `context` in `Provenance`, and to add it to the Shared Extractor Interface ADR | Shay Hahiashvili | Not set |
| Send Aviel the places that still say dev is 600 receipts: `eval/contract.yaml`, `data/README.md` and ADR 7. Ask which receipts of `dev_train` form the optimizer's slice | Shay Hahiashvili | Not set |
| Ask Aviel to review the datasheet, and whether the duplicate photo needs an entry in the errata file | Shay Hahiashvili | Not set |
| After Tevel's review of ADR 5, change its status in `m1-decisions.md` and in the ADR index | Shay Hahiashvili | Not set |
| Send Tevel, Roni and Aviel the updates that follow from ADR 5: questions 3 and 6 of the Event-Sourced Ledger ADR (Tevel), REV-06, LED-05, LED-08 and `tasks.md` (Roni), and the matching rows of the verification plan (Aviel) | Shay Hahiashvili | Not set |
| Review the updates for ADR 5 in the glossary, the domain model and the README | Shay Hahiashvili | Not set |
| Ask Roni to review the scope text about Merchants in the proposal | Shay Hahiashvili | Not set |
| Tell Aviel about two points in §4.3 of the verification plan: the tests do not use Hypothesis, and a total that is off by 1 can still pass when the tax or service charge is 1 | Shay Hahiashvili | Not set |
| Ask the group to approve ADR 16, and Tevel to review the file. Decide who settles the web front end | Shay Hahiashvili | Not set |
| Tell Aviel that the 90% ceiling in the verification plan (§6.2) and in ADR 7 holds only for `dev_validation`; it is 83.0% on all 600 open receipts | Shay Hahiashvili | Not set |
| Give Aviel the Baseline numbers for the contract (both versions) | Shay Hahiashvili | 2026-12-26 |
| Update the team on the setup and the `data/fetch_cord.py` fix | Shay Hahiashvili | Next team meeting |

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
