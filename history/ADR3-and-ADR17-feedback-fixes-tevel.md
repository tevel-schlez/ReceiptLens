
❯ We are working on ReceiptLens Milestone 2, Issue #18, addressing feedback F6.

  The ADR restructuring has already been completed, reviewed and merged in PR
  #22.

  The team has now approved four architectural decisions concerning ADR 17 and
  ADR 3. Your task is to document these approved decisions and align the
  existing specifications accordingly.

  ## 1. Session documentation

  Before starting any repository changes:

  - Create a new session entry in `docs/journal.md`.
  - Record the actual date, start time, participants, session goals and planned
  verification.
  - Record the decisions below as team-approved decisions communicated by
  Tevel.
  - Do not invent participants, meeting times, individual arguments, dissent or
  personal reflections. Leave missing factual information for Tevel to
  complete.
  - Do not modify previous journal entries.

  ## 2. Approved architectural decisions

  ### Q2 – Outcome of a failed repair call

  - Preserve the last schema-valid extraction result.
  - Discard all fields from the failed repair call.
  - Count the failed call against the shared Repair Limit.
  - Allow further repair calls according to the remaining budget and applicable
  repair policy.
  - A failed repair call alone does not introduce a Review Reason.
  - A failed repair call alone does not fail the Delivery Attempt.
  - Confirm that the extraction failure outcomes described in EXT-04 apply to
  the First Extraction rather than to repair calls.

  ### Q3 – Deterministic repair trigger selection

  Use bottom-up priority:

  1. Line Rule.
  2. Subtotal Rule.
  3. Total Rule.

  When multiple lines fail the Line Rule, process them in receipt order, from
  the lowest line index to the highest.

  Revalidate after an accepted repair before selecting another trigger.

  Do not independently introduce additional priorities or resolve unspecified
  cases involving multiple Unreadable Fields. Report ambiguities for Tevel's
  decision.

  ### Q4 – Earlier values in Repair Requests

  - Do not include previously extracted values in Repair Requests.
  - Preserve the prohibition against revealing the expected target value or the
  difference required to satisfy an arithmetic rule.
  - The existing RepairRequest implementation already follows this structural
  constraint.

  ### Q5 – Blind Extraction for the Baseline

  - Do not perform Blind Extraction using the deterministic Tesseract + regex
  Baseline.
  - Repeating the same deterministic extraction with the same input and
  configuration does not justify consuming additional Repair Limit budget.

  ## 3. Repository updates

  Inspect the following files and any directly related requirements:

  - `docs/adr/0003-repairing-a-failed-receipt.md`
  - `docs/adr/0017-shared-extractor-interface.md`
  - `docs/adr/0010-repair-limit.md`
  - `docs/adr/0009-provider-and-model.md`
  - `docs/adr/README.md`
  - `openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md`
  - `openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md`
  - Relevant glossary, domain model, design and verifiability references.

  Before modifying files, present a proposed change plan indicating each
  affected file, requirement ID and reason for the modification. Wait for
  Tevel's approval of the plan.

  Once approved:

  - Document the approved decisions in ADR 3 and ADR 17.
  - Mark questions 2–5 in ADR 17 as decided, preserving their numbering.
  - Update the related OpenSpec requirements and scenarios where necessary.
  - Remove Open decision markers only when the corresponding decision has
  actually been resolved.
  - Check that ADR 3 remains consistent with REP-07 and REP-08, including
  comparison against the First Extraction and classification precedence. Refer
  to existing requirements rather than introducing new decisions.
  - Verify whether question 8 of ADR 17 is fully resolved by ADR 2. Report the
  supporting evidence before changing its status.
  - Preserve existing ADR statuses, alternatives, rationale and historical
  decisions.

  ## 4. Strict scope restrictions

  Do not decide or modify:

  - Provider or model selection.
  - Fallback policy.
  - The numerical Repair Limit.
  - Blind Extraction to Repair Attempt switching conditions.
  - Candidate Value limits or agreement thresholds.
  - Evaluation thresholds.
  - Posting classification rules.
  - Other unresolved architectural decisions.

  ADRs 9 and 10 must remain Pending.

  This is a documentation and specification task only. Do not change Python
  implementation, dependencies or evaluation data.

  If an approved decision conflicts with an existing requirement or
  implementation, report the conflict rather than silently resolving it.

  ## 5. Verification

  After completing the approved changes:

  - Review the full diff for unintended modifications.
  - Verify affected Markdown links and anchors.
  - Run `openspec validate receiptlens-core-flow --strict`.
  - Run `uv run pytest`.
  - Run `uv run pyright`.
  - Report all modified files, resolved Open decision markers and remaining
  open questions.

  ## 6. Journal and final report

  Update the new journal entry with:

  - Work completed.
  - Decisions documented.
  - Verification results.
  - Remaining blockers and next steps.
  - Any errors, deviations or ambiguities encountered.
  - Actual session end time.

  Leave Tevel's personal reflection and session export reference for her to
  complete.

  Do not commit, push, create a pull request or merge anything without Tevel's
  explicit approval.

● I'll start with the journal template and the files in scope. The session entry
  comes before any other change.

  Read 7 files, ran 1 shell command (ctrl+o to expand)

● The session entry comes next, before any other repository change. I'm also
  searching for every related reference.

  Searched for 2 patterns, read 3 files, ran 5 shell commands (ctrl+o to expand)

● A few sources are still unread: the verifiability repair section, ADR 11 §6,
  the remaining domain-model and glossary mentions, and issue #18. I'll also run
  the checks now to get a baseline.

  Ran 4 shell commands (ctrl+o to expand)

● I've finished inspecting the files, so I'm adding this to the session log. The
  plan follows.

  Ran 1 shell command (ctrl+o to expand)

● The change plan is ready for your approval. So far I've only changed
  docs/journal.md, where I added the new session entry (started 23:23).

  I found no direct conflict between the four decisions and the current
  requirements or code. RepairRequest already has no place for values (Q4).
  However, Q3 leaves some cases open (see "Your decisions").

  Checks before any change: OpenSpec valid, 322 tests passed, pyright 0 errors.

  Proposed changes

  File: ADR 17 (docs/adr/0017-shared-extractor-interface.md)
  Where: §4, §6, §7, Open Questions 2–5
  Change and reason: Mark 2–5 as decided and keep their numbers. Replace
    "Proposed, pending team decision" in §7. Add the trigger order and "no
    Blind Extraction with the Baseline" to §6.
  ────────────────────────────────────────
  File: ADR 3 (docs/adr/0003-repairing-a-failed-receipt.md)
  Where: Decision, Open points
  Change and reason: Add the four decisions. Refer to REP-07 (comparison with
    the First Extraction) and REP-08 (strictest classification wins), which
    ADR 3 doesn't mention today.
  ────────────────────────────────────────
  File: ADR index (docs/adr/README.md)
  Where: Notes for ADRs 3 and 17
  Change and reason: Say which questions are decided. Statuses stay the same.
  ────────────────────────────────────────
  File: extraction-repair spec
    (openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md)
  Where: REP-03
  Change and reason: No Blind Extraction with the Baseline, plus a scenario
    (Q5).
  ────────────────────────────────────────
  File:
  Where: REP-06
  Change and reason: No earlier values and no difference (Q4). Trigger order
    and revalidation, plus scenarios (Q3).
  ────────────────────────────────────────
  File:
  Where: REP-12
  Change and reason: Outcome of a failed repair call, plus a scenario (Q2).
    Remove the Open decision marker.
  ────────────────────────────────────────
  File: receipt-extraction spec
    (openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md)
  Where: EXT-04
  Change and reason: schema_invalid and extraction_failed apply to the First
    Extraction only (Q2).
  ────────────────────────────────────────
  File: proposal.md (openspec/changes/receiptlens-core-flow/proposal.md)
  Where: Open decisions table
  Change and reason: Remove the REP-12 row.
  ────────────────────────────────────────
  File: design.md (openspec/changes/receiptlens-core-flow/design.md), tasks.md
    (openspec/changes/receiptlens-core-flow/tasks.md)
  Where: "Repair order and evidence", task 7.2
  Change and reason: Match the four decisions.
  ────────────────────────────────────────
  File: glossary.md (docs/glossary.md) (Shay's)
  Where: Baseline, Blind Extraction, Repair Attempt
  Change and reason: Match Q3–Q5. Remove the outdated "If REP-06 is adopted".
  ────────────────────────────────────────
  File: verifiability.md (docs/verifiability.md) (Aviel's)
  Where: EXT-04, REP-03, REP-06, REP-12, §5.2, §9.2
  Change and reason: Match the claims, tests and scenario counts. Clear the
    Q2–Q5 markers and keep Q6 open.

  - No change: ADRs 9 and 10 (both stay Pending), ADR 11, the domain model and
    all Python code.
  - Q3 goes into REP-06: a new requirement ID would change the "82 requirements"
    count in several files.

  ADR 17 question 8: fully resolved

  ADR 2 covers a receipt that prints no Line Items, and the group approved both
  cases on 2026-12-26:
  - Subtotal printed: the Subtotal Rule is uncheckable, so the Receipt Needs
    Review (addition 2, VAL-11).
  - No subtotal printed: the Total Rule is not_applicable, so the Receipt Needs
    Review (addition 3, VAL-12, POL-04).

  arithmetic.py (services/core/src/receiptlens_core/arithmetic.py#L134) and its
  tests already do this. I recommend marking question 8 as decided.

  Your decisions

  1. When did the team approve Q2–Q5? The ADRs record a date for each decision.
  2. May I mark question 8 as decided?
  3. What is an "accepted repair" (Q3)? It could mean any schema-valid Repair
     Attempt, or only one that fixes the named rule. This also decides whether a
     valid but worse result replaces the current one.
  4. What happens if the same rule still fails after a repair call? Read
     literally, Q3 names the same line again, so one stubborn line could use the
     whole Repair Limit before the subtotal is tried.
  5. Which trigger comes first when Unreadable Fields are involved? Q3 doesn't
     cover several Unreadable Fields, or one alongside a failing rule.
  6. What if there is nothing to name? For example, a subtotal is printed
     without Line Items, or the total is Not Printed. REP-01 lets repair start,
     but a Repair Attempt has no valid trigger.

  If you leave 3–6 open, I'll list them in ADR 17 question 3 and put one Open
  decision marker on REP-06, with a matching row in the proposal.

  For Q2, I'd write that a failed call "leaves the Receipt's current result and
  Rule Results unchanged". "Last schema-valid result" could otherwise mean a
  Blind Extraction whose values were never applied.

  Also worth knowing

  - Several repaired lines always Need Review: REP-07 compares with the First
    Extraction, so correcting two line amounts one after the other is classified
    several_fields. This follows from the existing rules, and I'd note it in
    ADR 3.
  - Markers I'd leave alone: POL-07's covers unsuccessful repair, which is
    broader than Q2. verifiability.md also still calls ADRs 3 and 17 "Proposed"
    in several places, which needs a separate cleanup by Aviel.

  Do you approve the plan, including the edits to Shay's and Aviel's files?
  Please answer 1 and 2 as well; 3–6 can stay open.

❯ I approve the proposed documentation changes, with the following
  clarifications:

  1. The team approved Q2–Q5 on 2026-12-28.
  2. You may mark ADR 17 question 8 as decided, documenting the original
  decision date and referencing the exact ADR 2 additions, requirements, and
  existing tests that support it.
  3. I agree with the Q2 clarification: a failed repair call leaves the current
  extraction result and Rule Results unchanged. It must not replace the
  current result with an unapplied schema-valid extraction. Preserve
  schema_invalid as a possible typed failure of a repair call; distinguish it
  from the final receipt-level failure outcome.
  4. Mark Q3 as partially decided. The bottom-up trigger order and
  receipt-order line selection are approved, but the following cases remain
  open:
     - Acceptance criteria for a successful or partially successful repair.
     - Repeated failures of the same trigger.
     - Priority among Unreadable Fields and violated rules.
     - Handling cases where no valid repair trigger exists.

     Keep an Open decision marker in REP-06 and a corresponding proposal row
  for these unresolved cases. Do not choose policies for them independently.
  5. You may update the affected glossary and verifiability references, but
  only as required by the approved decisions. Flag these changes for Shay's and
  Aviel's review. Do not modify unrelated content, evaluation thresholds or
  existing historical evidence.
  6. Do not mark implementation tasks as completed merely because the
  corresponding documentation has been updated.
  7. Preserve the existing repair classification rules. You may clarify the
  consequences of comparison against the First Extraction and classification
  precedence by referencing REP-07 and REP-08.
  8. Keep ADRs 9 and 10 Pending, preserve all unrelated open decisions, and do
  not modify any Python implementation.

  Proceed with the approved changes, run all verification checks, update the
  session journal, and present the complete final report and diff for my
  review.

  Do not commit or push the changes without my final approval.

● Plan approved. Before citing the tests for question 8, I'm checking what each
  one asserts.

  Ran 2 shell commands (ctrl+o to expand)

● Edits applied. Next are the checks and a line-by-line look at the diff.

  Ran 2 shell commands (ctrl+o to expand)

● The OpenSpec strict check fails because my additions pushed REP-06, REP-12 and
  EXT-04 over the 500-character limit, so I'm shortening those three. The one
  link-check hit is in an earlier journal entry, a repo-root link that my script
  resolves wrongly. · summary

  Ran 1 shell command (ctrl+o to expand)

● The 500-character limit also counts the marker line. I'll shorten the REP-06
  marker to a pointer. The four open cases stay listed in full in the proposal
  row and in ADR 17, question 3.

  Ran 2 shell commands (ctrl+o to expand)

● REP-06 is valid now, but the shorter version lost the explicit "SHALL NOT" on
  revealing values. I'm restoring that, then completing the journal.

  Ran 1 shell command (ctrl+o to expand)

● The approved changes are done and all checks pass. Nothing is committed or
  pushed.

  Written for: the ReceiptLens team and future readers of the ADRs and specs.

  Verification

  ┌───────────────────────────────┬─────────────────────────────────────────┐
  │             Check             │                 Result                  │
  ├───────────────────────────────┼─────────────────────────────────────────┤
  │ openspec validate             │                                         │
  │ receiptlens-core-flow         │ Valid                                   │
  │ --strict                      │                                         │
  ├───────────────────────────────┼─────────────────────────────────────────┤
  │ uv run pytest                 │ 322 passed                              │
  ├───────────────────────────────┼─────────────────────────────────────────┤
  │ uv run pyright                │ 0 errors                                │
  ├───────────────────────────────┼─────────────────────────────────────────┤
  │                               │ None broken; my script reports one      │
  │ Links and anchors             │ false positive in an older journal      │
  │                               │ entry, whose target exists              │
  ├───────────────────────────────┼─────────────────────────────────────────┤
  │                               │ 11 documentation files; no Python,      │
  │ Diff review                   │ dependency or evaluation files; no      │
  │                               │ earlier journal lines changed           │
  └───────────────────────────────┴─────────────────────────────────────────┘

  The first strict validation failed because REP-06, REP-12 and EXT-04 went over
  OpenSpec's 500-character limit. I shortened them without changing the
  meaning. The REP-06 marker is now just "four trigger cases (ADR 17, Q3)"; ADR
  17 and the proposal list the cases in full.

  Modified files

  - ADRs: ADR 3 (docs/adr/0003-repairing-a-failed-receipt.md), ADR 17
    (docs/adr/0017-shared-extractor-interface.md) and the index
    (docs/adr/README.md). Statuses are unchanged, and ADRs 9 and 10 are
    untouched and still Pending.
  - OpenSpec (Roni's area):
    - extraction-repair
      (openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md):
      REP-03, REP-06 and REP-12
    - receipt-extraction
      (openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md):
      EXT-04
    - proposal (openspec/changes/receiptlens-core-flow/proposal.md), design
      (openspec/changes/receiptlens-core-flow/design.md) and tasks
      (openspec/changes/receiptlens-core-flow/tasks.md): no task is marked
      completed
  - For Shay's review: glossary.md (docs/glossary.md): Baseline, Blind
    Extraction and Repair Attempt.
  - For Aviel's review: verifiability.md (docs/verifiability.md): EXT-04,
    REP-03, REP-06, REP-12, §5.2 and §9.2.
  - Journal: docs/journal.md

  Decision status

  - Decided: ADR 17 questions 2, 4, 5 and 8. The open-decision markers for Q2
    (REP-12, EXT-04) and Q4 (REP-06) are gone.
  - Partially decided: question 3. These four cases are still open:
    - when a repair counts as accepted
    - repeated failures of the same trigger
    - priority among Unreadable Fields and violated rules
    - no valid trigger
  - Still open and unchanged: ADR 17 questions 6 and 7, and the markers in
    VAL-03, POL-04, POL-05, POL-07 and REV-02.

  ADR 3 against REP-07 and REP-08: I found no contradiction, and ADR 3 now
  refers to both.

  Question 8 evidence: the existing tests cover the Rule Results, but not the
  review reasons, because the Posting Policy isn't implemented yet. ADR 17 says
  so.

  For you to complete

  - In the journal: who approved the decisions, any other attendees or absences,
    target dates, your reflection and the session export. The end time is
    23:32, so change it if your review counts as part of the session.
  - verifiability.md still calls ADRs 3 and 17 "Proposed" in places. I left that
    alone as out of scope and listed it as a next step for Aviel.

  The complete diff is in /tmp/claude-1000/s/850818835433/scratchpad/final.diff,
  or run git diff. Do you approve it for commit, or do you want changes first?

❯ An independent review of the full diff found that the approved architectural
  decisions were preserved correctly. Before committing, please address the
  following minor consistency issues.

  1. REP-02 / REP-03 consistency: Review the existing REP-02 scenarios that
  expect Blind Extractions or Repair Attempts when enabled. Make the
  appropriate extractor capability or VLM preconditions explicit so they do not
  conflict with the newly approved prohibition of Blind Extraction for the
  deterministic Baseline.
  2. Verification coverage: In docs/verifiability.md, align the verification
  methods and success criteria for REP-12 and EXT-04 with their updated claims.
  Explicitly cover:
     - preservation of the current extraction result;
     - preservation of Rule Results;
     - no Review Reason caused solely by a failed repair call;
     - no failed Delivery Attempt caused solely by a failed repair call;
     - distinction between a typed extractor failure and a receipt-level review
  reason.

     Keep the scenarios for an unapplied Blind Extraction and for two failed
  repair calls separate where their budget configurations differ. Do not claim
  that these tests already exist if they are only planned.
  3. EXT-04 wording: Clarify that schema_invalid and extraction_failed are
  receipt-level review reasons reserved for the applicable failures of the
  First Extraction after the configured attempts. A failed repair call alone
  must not produce these reasons. Preserve the existing typed failure outputs
  and fallback behavior.
  4. Improvement log: Record the initial OpenSpec validation failure caused by
  exceeding the 500-character requirement limit, including how it was corrected
  and how the correction was verified. Check existing entry numbering and
  avoid collisions with parallel branches.

  Keep all architectural decisions, open questions, ADR statuses, evaluation
  thresholds and implementation unchanged.

  Run the verification checks again, update the current journal session and
  present the incremental diff for final approval.

  Do not commit or push yet.

  Ran 2 shell commands (ctrl+o to expand)

● Highest entry on any branch is E15, so E16 is free. Applying the four fixes.

  Ran 1 shell command (ctrl+o to expand)

● EXT-04 is over the limit again, so I'm trimming it. PR #23 also edits several
  of these files, so I'm checking for merge conflicts as well.

  Ran 1 shell command · 1 failed (ctrl+o to expand)

● PR #23 adds a 21-character Priority line to every requirement, so I'm making
  EXT-04 refer to REP-12's Repair Limit sentence instead of restating it.
  · summary

  Ran 1 shell command (ctrl+o to expand)

● Two things to confirm before I report: exactly where PR #23 conflicts, since
  my journal names only REP-12, and that E16 mentions EXT-04 hitting the limit a
  second time.

  Ran 1 shell command (ctrl+o to expand)

● The conflicts are in both REP-06 and REP-12, so I'm correcting the journal
  line and rebuilding the diffs.

  Ran 1 shell command (ctrl+o to expand)

● All four review points are fixed, and the checks pass again. Nothing is
  staged, committed or pushed. Decisions, open questions, ADR statuses,
  thresholds and Python code are unchanged.

  What changed in this round

  1. REP-02 and REP-03: four REP-02 scenarios now say which extractor they need:
     - "Limit reached" and "Repair Attempts only" need an extractor that
       supports Repair Attempts.
     - "Shared limit" needs a VLM extractor that supports them.
     - "Blind Extractions only" needs the VLM extractor, not the Baseline.
  2. Verification coverage in verifiability.md (docs/verifiability.md): the
     methods and criteria for REP-12 and EXT-04 now cover all five points you
     listed.
     - REP-12 has three separate cases: two failed calls, a further call after a
       failure, and an unapplied Blind Extraction.
     - These tests are marked as planned, because none exist yet.
     - I also added the budget and extractor to the matching REP-12 scenario in
       the spec.
  3. EXT-04: the requirement now reads: "Only failure of those tries and any
     fallback SHALL give the Receipt the review reason schema_invalid or
     extraction_failed; a failed repair call alone SHALL NOT (REP-12)."
     - A scenario adds that the typed failure is stored with the repair call.
     - To stay under 500 characters, I removed the sentence saying repair calls
       use the Repair Limit. REP-12 already states that.
  4. Improvement log: the validation failure is now E16
     (docs/improvement-log.md). E15 was the highest number on every local and
     remote branch. The entry also says that EXT-04 went over the limit again
     during this round and was fixed.

  Verification

  ┌────────────────────────────────────┬────────────────────────────────────┐
  │               Check                │               Result               │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │ openspec validate                  │ Valid                              │
  │ receiptlens-core-flow --strict     │                                    │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │ uv run pytest                      │ 322 passed                         │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │ uv run pyright                     │ 0 errors                           │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │ Links and anchors                  │ None broken; same false positive   │
  │                                    │ as before                          │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │ Scope                              │ 12 Markdown files in total, 5 of   │
  │                                    │ them changed in this round         │
  └────────────────────────────────────┴────────────────────────────────────┘

  Overlap with PR #23

  Roni's open PR #23 edits several of the same files. In a trial merge:
  - Conflicts: the journal, and the marker lines of REP-06 and REP-12. PR #23
    still lists question 2 as open in REP-12, so that marker must be dropped
    when merging.
  - Length limit: PR #23 adds a Priority line to every requirement. That would
    push REP-06 and REP-12 over 500 characters again, so they'll need a small
    trim then.

  I added this to the journal's next steps, and it's worth telling Roni now.

  Diffs

  - This round only: /tmp/claude-1000/s/850818835433/scratchpad/incremental.diff
  - Everything since the last commit:
    /tmp/claude-1000/s/850818835433/scratchpad/final.diff

  The journal still needs your details: who approved the decisions, any other
  attendees or absences, target dates, your reflection and the session export.
  Do you approve the commit, and should it wait until you've filled those in?

❯ git diff HEAD > ~/repair-decisions-final.patch\

  Did not run 1 call (ctrl+o to expand)
  ⎿  $ ls -l ~/repair-decisions-final.patch 2>/dev/null && echo EXISTS || { git diff HEAD > ~/repair-decisions-final.patch; ls -l ~/repair-decisions-final.patch; git apply --check -R ~/repair-decisions-final.patch && echo "patch matches working tree"; grep -c '^diff --git' ~/repair-decisions-final.patch…
  ⎿  Interrupted · What should Claude do instead?