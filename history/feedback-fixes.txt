
❯ # ReceiptLens – Milestone 2
  ## Issue #18 – Task 1: ADR Restructuring and F5 Correction

  I am Tevel Schlezinger, responsible for AI Extraction and Architecture in
  Milestone 2.

  The current task is to resolve the ADR restructuring portion of feedback F5
  from the M1 grader.

  My current working branch is:

  `18-m2-build-the-ai-extraction-component-and-decide-the-open-adrs`

  Shay's PR #21 has been reviewed, approved, merged into `main`, and its
  changes have been pulled into my working branch.

  Use the updated repository as the source of truth.

  This task is strictly a documentation restructuring task. It does not
  authorize making or changing architectural decisions.

  ## Phase 0 – Journal session initialization

  Before making any task-related changes, read the existing journal format and
  create a new session entry at the top of `docs/journal.md`.

  Record:

  - Actual current date.
  - Actual session start time, using the Asia/Jerusalem timezone.
  - Team member: Tevel Schlezinger.
  - Related issue: #18.
  - Related feedback: F5 and F1.
  - Session title: ADR Restructuring and Reference Alignment.
  - Session objectives:
    - Split the combined ADR document into individual standalone ADRs.
    - Resolve duplicate ADR numbering.
    - Update the ADR index.
    - Repair affected repository references.
    - Preserve all existing decisions, statuses, alternatives, open questions
  and evidence.
    - Preserve the architectural updates introduced by PR #21.
  - Initial repository state, including the current branch and Git commit SHA.
  - Constraints supplied in this prompt.
  - Initial verification plan.

  Record the objectives and constraints before performing the work. Do not
  retroactively rewrite them based on the final outcome.

  Do not invent personal observations, decisions or learning reflections on my
  behalf.

  ## Phase 1 – Read and understand the repository

  Before restructuring the ADRs, read:

  - `AGENTS.md`
  - `CLAUDE.md`
  - `README.md`
  - `docs/glossary.md`
  - `docs/domain-model.md`
  - `docs/verifiability.md`
  - `docs/adr/README.md`
  - Every existing file under `docs/adr/`
  - Relevant OpenSpec documents.
  - Issue #18 and the relevant changes from PR #21, if accessible.

  Check the current Git status and verify that the merged changes from PR #21
  are present in the working branch.

  PR #21 introduced or updated:

  - Accepted ADR statuses.
  - The Shared Extractor Interface.
  - Arithmetic rules and amount normalization decisions.
  - The Python workspace and technical stack.
  - The adoption of Blind Extractio
  ──── (269 lines hidden) ─────────────────────────────────────────────────────
  ete the same journal entry with:

  - Actual session end time, using the Asia/Jerusalem timezone.
  - Summary of completed work.
  - Files created, renamed or modified.
  - References repaired.
  - Verification commands and actual results.
  - Problems discovered and how they were handled.
  - Remaining tasks and unresolved questions.
  - Commit reference, once available.
  - Reference to the raw session export, once available.

  Mark any sections that require my personal reflections, observations or
  confirmation as TODOs for me to complete.

  Do not generate personal learning reflections on my behalf.

  Do not modify previous journal entries.

  I will personally review and correct the journal entry before committing, in
  accordance with feedback F1.

  I will also export the original agent session and save it under `history/`.
  Do not generate a reconstructed session transcript.

  ## Phase 10 – Final report

  Provide a final report containing:

  ### A. ADR restructuring

  - Original-to-new file mapping.
  - List of all final ADR documents and their statuses.
  - Explanation of how the duplicate ADR 9 was resolved.

  ### B. Content verification

  - Confirmation that decisions remain unchanged.
  - Confirmation that statuses remain unchanged.
  - Confirmation that PR #21 updates were preserved.
  - Explanation of where shared and historical content was retained.

  ### C. References

  - Files containing updated links.
  - Number of references repaired.
  - Remaining unresolved or pre-existing broken links.

  ### D. Verification

  - Commands executed.
  - Actual outcomes.
  - Any failures or limitations.

  ### E. Integration risks

  - Potential conflicts with Shay's second PR.
  - Recommended integration steps.

  ### F. Scope confirmation

  Explicitly confirm whether any architectural decisions, requirements,
  thresholds or implementation files were changed.

  If any such change was necessary, list it and explain why. Do not make those
  changes without my explicit approval.

  ## Approval and Git restrictions

  Do not commit, push, open a pull request or merge anything without my
  explicit approval.

  Do not change branches without asking me.

  Start by:

  1. Creating the initial journal session entry.
  2. Reading the repository and verifying the merged PR #21 changes.
  3. Presenting the restructuring plan.
  4. Waiting for my approval before applying the ADR restructuring.

  The goal is to resolve the structural portion of feedback F5 while preserving
  the team's architectural decisions and producing verifiable evidence of the
  work.

● I'll start with the journal format and the repository state, before changing
  anything.

  Read 1 file, ran 1 shell command (ctrl+o to expand)

● Format understood. Next is the session entry, written before I read any ADRs
  so the objectives and constraints are recorded up front.

● Update(docs/journal.md)
  ⎿  Added 46 lines
       52 
       53  ## Official Journal
       54 
       55 +### 2026-12-28 — ADR Restructuring and Reference Alignment (#1
          +8)                                                            
       56 +                                                              
       57 +| Field | Value |                                             
       58 +| --- | --- |                                                 
       59 +| Date | 2026-12-28 |                                         
       60 +| Start | 14:18 (Asia/Jerusalem) |                            
       61 +| End | (session in progress) |                               
       62 +| Members | Tevel Schlezinger (absent: Roni Ostrovsky, Shay Ha
          +hiashvili, Aviel Pertsovsky — individual session with Claude C
          +ode) |                                                        
       63 +| Type | individual work session with Claude Code |           
       64 +| Related | Issue #18; M1 grader feedback F5 (ADR structure) a
          +nd F1 (journal) |                                             
       65 +                                                              
       66 +#### Planned                                                  
       67 +                                                              
       68 +Objectives, recorded before the work started:                 
       69 +                                                              
       70 +- Split the combined ADR document into individual standalone A
          +DRs.                                                          
       71 +- Resolve duplicate ADR numbering.                            
       72 +- Update the ADR index.                                       
       73 +- Repair affected repository references.                      
       74 +- Preserve all existing decisions, statuses, alternatives, ope
          +n questions and evidence.                                     
       75 +- Preserve the architectural updates introduced by PR #21.    
       76 +                                                              
       77 +Initial repository state:                                     
       78 +                                                              
       79 +- Branch `18-m2-build-the-ai-extraction-component-and-decide-t
          +he-open-adrs`, commit `7c3cf33de380cd0ac08d20f029fa4e194555785
          +7` (the merge of PR #21), clean working tree.                 
       80 +                                                              
       81 +Constraints given by Tevel in the task prompt:                
       82 +                                                              
       83 +- Documentation restructuring only. No new or changed architec
          +tural decisions, statuses, thresholds, requirements or impleme
          +ntation; no provider, model, Repair Limit or switching-policy 
          +choice.                                                       
       84 +- The only authorised identifier change is ADR 17 for the Shar
          +ed Extractor Interface, which resolves its collision with ADR 
          +9.                                                            
       85 +- Contradictions, unclear owners or statuses, and ambiguous li
          +nks are reported to Tevel, not resolved by the agent.         
       86 +- No invented dates, authors, agreements, evidence or personal
          + reflections.                                                 
       87 +- Previous journal entries, raw session exports and committed 
          +evaluation evidence stay unchanged.                           
       88 +- The restructuring plan needs Tevel's approval before any fil
          +e is moved. No commit, push, pull request, merge or branch cha
          +nge without explicit approval.                                
       89 +                                                              
       90 +Initial verification plan:                                    
       91 +                                                              
       92 +- Structure: one file per ADR, unique numbers, `NNNN-kebab-tit
          +le.md` names, and an index that matches the files.            
       93 +- Content: compare the original ADR text with the restructured
          + files, including statuses, alternatives, open questions and m
          +easurements.                                                  
       94 +- References: check relative Markdown links and heading anchor
          +s, and search for the old filenames and the old ADR 9 referenc
          +es.                                                           
       95 +- Commands: `git status`, `git diff --check`, `git diff --stat
          +`, `openspec validate receiptlens-core-flow --strict`, and, wh
          +ere practical, `uv run pytest` and `uv run pyright`.          
       96 +                                                              
       97 +#### Session log                                              
       98 +                                                              
       99 +- 14:18 — Session started. This entry was created before the A
          +DR files were read or changed.                                
      100 +                                                              
      101  ### 2026-12-25 — M2 start: decisions, predictions and project
           setup (#17)
      102 
      103  | Field | Value |

  Read 1 file, ran 2 shell commands (ctrl+o to expand)

● PR #21's merge is confirmed as HEAD. Several outputs were truncated, and two
  remote branches look relevant to conflicts, so I'll read those in full.

  Read 4 files, ran 2 shell commands (ctrl+o to expand)

● The split manifest has an ADR path whose hash is pinned elsewhere, and two
  teammates' branches hold unmerged work, so I'm checking both before I read the
  remaining docs and take a baseline of links and checks. · summary

  Read 2 files, ran 8 shell commands (ctrl+o to expand)

● Nearly everything is settled. Last checks: documented ADR owners in the
  sibling issues, the manifest hash, and which section anchors the live links
  depend on.

  Ran 2 shell commands (ctrl+o to expand)

● Restructuring plan: waiting for your approval

  I've only edited docs/journal.md: your session entry, started at 14:18. No ADR
  has been touched. PR #21 is confirmed, since HEAD (7c3cf33) is its merge
  commit. Before any changes, no relative Markdown links outside history/ are
  broken, the OpenSpec change validates, 322 tests pass and pyright reports 0
  errors.

  1. File mapping

  ADR: 1
  Source: m1-decisions.md
  Action: Extract
  Status (unchanged): Not adopted (2026-12-05)
  ────────────────────────────────────────
  ADR: 2
  Source: m1-decisions.md
  Action: Extract
  Status (unchanged): Accepted (2026-12-26)
  ────────────────────────────────────────
  ADR: 3
  Source: m1-decisions.md
  Action: Extract
  Status (unchanged): Accepted (2026-12-26)
  ────────────────────────────────────────
  ADR: 4
  Source: m1-decisions.md
  Action: Extract
  Status (unchanged): Accepted (2026-12-26), individual settings still marked
    as Shay's
  ────────────────────────────────────────
  ADR: 5
  Source: m1-decisions.md
  Action: Extract
  Status (unchanged): Accepted (2026-12-26)
  ────────────────────────────────────────
  ADR: 6
  Source: m1-decisions.md
  Action: Extract
  Status (unchanged): Accepted (2026-12-25), group decisions only
  ────────────────────────────────────────
  ADR: 7
  Source: dataset-split-and-thresholds.md
  Action: git mv
  Status (unchanged): Accepted (2026-12-26), thresholds still drafts
  ────────────────────────────────────────
  ADR: 8
  Source: m1-decisions.md
  Action: Extract
  Status (unchanged): Decided (2026-12-05, list fixed 2026-12-06)
  ────────────────────────────────────────
  ADR: 9, 10, 13, 14, 15
  Source: One table row each
  Action: Short Pending file: question, starting suggestion, links
  Status (unchanged): Pending
  ────────────────────────────────────────
  ADR: 11
  Source: asynchronous-receipt-processing.md
  Action: git mv
  Status (unchanged): Accepted (2026-12-04) for the queue and upload only;
    event store and object store Pending
  ────────────────────────────────────────
  ADR: 12
  Source: event-sourced-ledger.md
  Action: git mv
  Status (unchanged): Accepted (2026-12-26)
  ────────────────────────────────────────
  ADR: 16
  Source: stack.md
  Action: git mv
  Status (unchanged): Accepted (2026-12-26), Python part only
  ────────────────────────────────────────
  ADR: 17
  Source: shared-extractor-interface.md
  Action: git mv, number assigned
  Status (unchanged): Accepted (2026-12-26)

  - Filenames: they follow your table exactly.
  - Text: extracted text moves verbatim; only heading levels and links change.
  - Titles: all become # ADR N: <existing title>. For example, ADR 5 stays "Who
    can confirm a receipt", although its filename says reviewer-authorization.
  - ADR 9 and 17: the index label "ADR 9 / Interface" becomes ADR 17. ADR 9 then
    means only provider and model.

  Shared content moves to a new docs/adr/m1-shared-context.md, which is not an
  ADR. It would hold:
  - the status definitions, ownership note and "likely to change" column
  - the posting outcomes, conflicts table, evidence and its limits, and
    questions for course staff
  - the superseded ADR 7 draft notes and the "ADR 12 position" notes

  m1-decisions.md is deleted only after a check that every line of it has a new
  home.

  2. References

  Links labelled with one ADR go to that ADR's file, keeping subsection anchors.
  I'd also update CODEOWNERS (otherwise Aviel loses ownership of ADR 7), the
  adr: path in eval/contract.yaml, and two docstrings. history/ and eval/runs/
  stay untouched.

  These references have more than one possible target:

  Source: README.md:81
  Original link or text: docs/adr/m1-decisions.md
  Problem: The sentence says preliminary decisions are tracked there, which
    stops being true
  Options (my pick first): Reword and link the index / shared context
  ────────────────────────────────────────
  Source: docs/verifiability.md:9, :603
  Original link or text: adr/m1-decisions.md
  Problem: Means the whole register ("ADRs 1–16")
  Options (my pick first): Index / shared context
  ────────────────────────────────────────
  Source: design.md:9, proposal.md:7
  Original link or text: ../../../docs/adr/m1-decisions.md
  Problem: "Follow m1-decisions" covers several ADRs
  Options (my pick first): Index / list each ADR
  ────────────────────────────────────────
  Source: docs/verifiability.md:499
  Original link or text: …#adr-7-dataset-split-and-thresholds
  Problem: Cites the draft thresholds
  Options (my pick first): Draft notes in shared context / ADR 7
  ────────────────────────────────────────
  Source: 0007, lines 10, 22, 122; 0012, lines 10 and 278
  Original link or text: …#adr-7-…, …#adr-12-position
  Problem: Would become links to themselves
  Options (my pick first): Notes in shared context / remove the link
  ────────────────────────────────────────
  Source: tasks.md:8
  Original link or text: docs/adr/m1-decisions.md
  Problem: Task 1.2 checks ADR statuses there
  Options (my pick first): docs/adr/ / index
  ────────────────────────────────────────
  Source: tasks.md:11
  Original link or text: m1-decisions.md
  Problem: Task 1.5 records staff answers there
  Options (my pick first): Shared context / ADRs 5, 6 and 7
  ────────────────────────────────────────
  Source: tasks.md:13
  Original link or text: m1-decisions.md
  Problem: Task 1.7 describes this very move
  Options (my pick first): Leave the text and checkbox for Roni / update

  design.md, proposal.md and tasks.md are in
  openspec/changes/receiptlens-core-flow/.

  3. Contradictions I would leave alone

  - docs/verifiability.md still calls ADRs 3–7, 12 and the Extractor interface
    Proposed or Pending. PR #21 left this for Aviel.
  - design.md says no stack is chosen, and ADR 11 says ADR 16 must still decide
    the rest of the stack. ADR 16 is accepted for Python.
  - "dev" means 100 receipts in the glossary (group decision of 2026-12-24), but
    600 in ADR 7.
  - ADRs 14 and 15 are Pending here, but Roni records positions on both in the
    unmerged m1_feedback_fixes. They stay Pending.

  4. Integration risks

  - Shay's second PR: it doesn't edit docs/adr/, and a trial merge with HEAD is
    clean. It does add links to the old names in the journal,
    improvement-log.md, m2-shay.md, eval/datasheet.md and gold_label_run.py. Git
    won't report these as conflicts; they would just break. Expect a real
    conflict at the top of the journal, where both entries should be kept.
  - Roni's branch: it also adds old links, and Roni is waiting for this split to
    write ADRs 14 and 15. It already conflicts with main in four spec files,
    unrelated to this task.
  - Handling: merge this first. Shay and Roni then merge main, apply an
    old-to-new link table that I'll include in the final report, and rerun a
    link check.

  5. Questions for you

  1. Do you approve the plan above, including the shared-context file, the title
     format and my picks in section 2?
  2. May I change only the link targets in earlier journal entries? They hold 27
     links to files that will move, and you told me not to modify those
     entries. I recommend yes, with no wording changes; otherwise those links
     break.
  3. Should the split manifest keep its old ADR 7 path? eval/contract.yaml pins
     the hash of cord_v2_splits.json, so editing the path would invalidate it. I
     recommend leaving it and telling Aviel.
  4. Who owns ADRs 1, 2 and 8? No owner is documented for them individually. For
     the rest I'd use the M2 issues:
     - You: 3, 4, 9, 10, 11, 12, 17
     - Shay: 5, 6, 16
     - Aviel: 7, 13
     - Roni: 14, 15

     For 1, 2 and 8, I can list you, based on the 2026-12-04 note that you own
     the final ADR files, or write "Not documented".

❯ I approve the proposed restructuring plan, with the following clarifications.

  1. File structure and shared context

  Approved:

  - The proposed mapping of all 17 ADR files.
  - The consistent title format.
  - Assigning ADR 17 to the Shared Extractor Interface.
  - Creating docs/adr/m1-shared-context.md to preserve shared and historical
  information.

  Ensure that the shared-context file is clearly identified as a supporting
  document rather than an additional ADR.

  2. Reference mapping

  I approve your proposed reference mappings:

  - General references to the ADR register should point to docs/adr/README.md.
  - References to specific architectural decisions should point to the
  corresponding standalone ADR.
  - References to superseded draft notes and historical context should point to
  the relevant sections in m1-shared-context.md.
  - Preserve subsection anchors wherever applicable.

  For tasks.md, preserve the existing task semantics and checkbox states.
  Update affected references, but leave task completion decisions to Roni.

  Update CODEOWNERS paths to preserve existing ownership and review rules. Do
  not introduce new ownership assignments without approval.

  3. Previous journal entries

  You may update link destinations in previous journal entries, but only when
  necessary to repair references affected by this restructuring.

  Do not change:

  - The wording of previous entries.
  - Dates or timestamps.
  - Historical decisions.
  - Predictions or observations.
  - Recorded session outcomes.

  Document that these link-only changes were performed as part of this
  migration.

  Raw session exports and committed evaluation artifacts must remain untouched.

  4. Dataset manifest and contract

  Do not modify cord_v2_splits.json or its pinned hash as part of this task.

  Leave the old ADR reference inside the manifest for now, and explicitly
  document this as a known migration exception requiring Aviel's attention.

  The manifest reference and corresponding pinned hash should be updated
  together under the evaluation owner's review.

  You may update the ADR path reference in eval/contract.yaml if necessary,
  provided that no threshold, measurement rule, budget, dataset hash or other
  evaluation semantics are changed. Document the change for Aviel's review.

  5. ADR ownership

  For ADRs 1, 2 and 8, use Not documented until the team explicitly confirms
  their individual ownership.

  For the remaining ADRs, use the ownership documented in the M2 issues.

  Do not infer ownership from responsibility for maintaining the ADR directory.

  6. Existing contradictions

  Leave the identified contradictions unresolved.

  Document them separately in the final report, including their locations and
  the relevant team member who should review them.

  Do not change statuses, requirements or architectural decisions to resolve
  these contradictions.

  7. Integration with other team members

  Include a complete old-to-new filename and reference mapping in the final
  report so that Shay and Roni can update references in their branches after
  the restructuring is merged.

  8. Proceed with implementation

  You are now authorized to execute the approved documentation restructuring
  plan.

  Continue updating the existing journal session entry throughout the work.

  After completing the changes, perform the previously agreed verification
  checks and present the final report, including any remaining exceptions,
  unresolved links or integration risks.

  Do not commit, push or merge until I review the final changes.

● Approved, with these limits: link targets only in earlier journal entries, no
  edits to the manifest, no ticked tasks, and no commit. Before writing the
  migration script I'll look at the references that need individual handling.

  Ran 1 shell command (ctrl+o to expand)

● References are mapped, and main hasn't moved. I'll do the migration with a
  script so extracted text moves verbatim and each link change is rule-based and
  checkable.

  Ran 2 shell commands (ctrl+o to expand)

● The extraction looks right. Next: the index, two small notes in the
  shared-context file, and a check that every register line has a new home
  before I remove m1-decisions.md.

  Ran 1 shell command (ctrl+o to expand)

● All 566 register lines are accounted for, with nine rows non-verbatim, and
  since that meets the condition I'm deleting m1-decisions.md and running full
  verification. · summary

  Ran 2 shell commands (ctrl+o to expand)

● The checks caught my mistake: in the renamed files, in-page links like [open
  points](#open-points) were redirected to ADR 1's section, and the link checker
  missed it because that target exists. I'm fixing those links and adding a
  check for this error. · summary

  Ran 1 shell command (ctrl+o to expand)

● All in-page links in the renamed ADRs match the original again and the diff
  check is clean. I'm testing integration with both teammates' branches in a
  throwaway clone next. · summary

  Ran 2 shell commands (ctrl+o to expand)

● Roni's branch shows more conflicts than I reported in the plan, and that
  earlier list came from truncated output. I'll get the true baseline before
  recording it.

  Ran 1 shell command (ctrl+o to expand)

● Final report: ADR restructuring (#18, F5)

  The restructuring is finished and ready for your review. Every ADR has its own
  numbered file, and no relative Markdown link outside history/ is broken.
  Nothing is committed. The five git mv renames and the m1-decisions.md removal
  are already staged.

  A. ADR restructuring

  ADR: 1
  File in docs/adr/: 0001-ledger-entries-and-category-allocations.md
  From: register
  Status: Not adopted
  ────────────────────────────────────────
  ADR: 2
  File in docs/adr/: 0002-arithmetic-rules-and-posting-outcomes.md
  From: register
  Status: Accepted
  ────────────────────────────────────────
  ADR: 3
  File in docs/adr/: 0003-repairing-a-failed-receipt.md
  From: register
  Status: Accepted
  ────────────────────────────────────────
  ADR: 4
  File in docs/adr/: 0004-missing-or-invalid-dates.md
  From: register
  Status: Accepted
  ────────────────────────────────────────
  ADR: 5
  File in docs/adr/: 0005-reviewer-authorization.md
  From: register
  Status: Accepted
  ────────────────────────────────────────
  ADR: 6
  File in docs/adr/: 0006-currency-and-amount-normalisation.md
  From: register
  Status: Accepted
  ────────────────────────────────────────
  ADR: 7
  File in docs/adr/: 0007-dataset-split-and-thresholds.md
  From: dataset-split-and-thresholds.md
  Status: Accepted, thresholds still drafts
  ────────────────────────────────────────
  ADR: 8
  File in docs/adr/: 0008-expense-categories.md
  From: register
  Status: Decided
  ────────────────────────────────────────
  ADR: 9
  File in docs/adr/: 0009-provider-and-model.md
  From: register row
  Status: Pending
  ────────────────────────────────────────
  ADR: 10
  File in docs/adr/: 0010-repair-limit.md
  From: register row
  Status: Pending
  ────────────────────────────────────────
  ADR: 11
  File in docs/adr/: 0011-asynchronous-receipt-processing.md
  From: asynchronous-receipt-processing.md
  Status: Accepted for queue and upload; event and object store Pending
  ────────────────────────────────────────
  ADR: 12
  File in docs/adr/: 0012-event-sourced-ledger.md
  From: event-sourced-ledger.md
  Status: Accepted
  ────────────────────────────────────────
  ADR: 13
  File in docs/adr/: 0013-reprocessing.md
  From: register row
  Status: Pending
  ────────────────────────────────────────
  ADR: 14
  File in docs/adr/: 0014-image-retention-and-privacy.md
  From: register row
  Status: Pending
  ────────────────────────────────────────
  ADR: 15
  File in docs/adr/: 0015-duplicate-receipts.md
  From: register row
  Status: Pending
  ────────────────────────────────────────
  ADR: 16
  File in docs/adr/: 0016-technology-stack.md
  From: stack.md
  Status: Accepted, Python part only
  ────────────────────────────────────────
  ADR: 17
  File in docs/adr/: 0017-shared-extractor-interface.md
  From: shared-extractor-interface.md
  Status: Accepted

  "Register" means m1-decisions.md. Duplicate ADR 9: the Extractor interface is
  now ADR 17, and ADR 9 covers only provider and model.

  B. Content verification

  - Decisions and statuses: unchanged. All 566 non-empty lines of
    m1-decisions.md are accounted for. Nine were restructured: four headings,
    and the five pending rows now in their own files.
  - PR #21 updates: preserved. The five renamed files differ only in titles,
    links and the wording around links.
  - Shared and historical content: kept in m1-shared-context.md, which is marked
    as a supporting document, not an ADR.

  My mistake, now fixed: my script pointed five in-page links in ADRs 7, 11 and
  16 at ADR 1. The link checker missed it, but the diff review caught it. All
  in-page links in the renamed files now match the originals.

  C. References

  - Repaired: 178 links and 8 plain-text paths in 21 files, not counting the
    index and the extracted text.
  - Earlier journal entries: 27 link targets changed; the rest of the text is
    identical.
  - For Aviel's review: one path line changed in eval/contract.yaml.
  - Old names left on purpose:
    - the adr field in cord_v2_splits.json, for Aviel to change together with
      its pinned hash
    - task 1.7 in tasks.md, left for Roni
    - a historical quote in ADR 12, link text in old journal entries, history/
      and eval/runs/

  D. Verification

  ┌─────────────────────────────────┬───────────────────────────────────────┐
  │              Check              │                Result                 │
  ├─────────────────────────────────┼───────────────────────────────────────┤
  │ Relative links and anchors      │ 576 checked, none broken              │
  │ outside history/                │                                       │
  ├─────────────────────────────────┼───────────────────────────────────────┤
  │ openspec validate               │ Valid                                 │
  │ receiptlens-core-flow --strict  │                                       │
  ├─────────────────────────────────┼───────────────────────────────────────┤
  │ uv run pytest                   │ 322 passed                            │
  ├─────────────────────────────────┼───────────────────────────────────────┤
  │ uv run pyright                  │ 0 errors                              │
  ├─────────────────────────────────┼───────────────────────────────────────┤
  │ --verify-manifest               │ OK, file unchanged                    │
  ├─────────────────────────────────┼───────────────────────────────────────┤
  │                                 │ Clean for tracked files; the 13 new   │
  │ git diff --check                │ files are untracked, so it doesn't    │
  │                                 │ cover them                            │
  └─────────────────────────────────┴───────────────────────────────────────┘

  External URLs were not checked.

  E. Integration risks

  I trial-merged both branches in a throwaway clone.

  - Shay's second PR: one conflict, in docs/journal.md; keep both entries.
    Another 30 links break without a conflict, in the journal,
    improvement-log.md, m2-shay.md and eval/datasheet.md. gold_label_run.py also
    mentions the old name.
  - Roni's m1_feedback_fixes: my plan said four existing conflicts, but that was
    wrong: there are seven without this work. This work adds one, in
    receipt-ingestion/spec.md, and breaks 4 links.
  - Recommended order: merge this first. Shay and Roni then merge main, apply
    the table below and recheck their links. Roni should fill in the existing
    0014 and 0015 files instead of creating new ones.

  Old target: The five renamed files
  New target: Same #anchor, new filename from section A
  ────────────────────────────────────────
  Old target: m1-decisions.md with label "ADR N"
  New target: The file for ADR N
  ────────────────────────────────────────
  Old target: m1-decisions.md, general
  New target: README.md
  ────────────────────────────────────────
  Old target: #adr-1-… to #adr-6-…, #adr-8-…
  New target: The file for that ADR, no anchor
  ────────────────────────────────────────
  Old target: #additions-of-2026-12-25
  New target: 0002-…#additions-of-2026-12-25
  ────────────────────────────────────────
  Old target: #day-and-month-order, #maximum-receipt-age
  New target: 0004-…, same anchor
  ────────────────────────────────────────
  Old target: #default-currency, #meanings-of-ambiguous-markers,
    #plausible-range-bounds, #markers-without-a-supported-currency,
    #condition-for-reconsidering-idr-precision
  New target: 0006-…, same anchor
  ────────────────────────────────────────
  Old target: #adr-7-dataset-split-and-thresholds
  New target: 0007-…, or m1-shared-context.md#adr-7-draft-notes-superseded for
    the old drafts
  ────────────────────────────────────────
  Old target: #adr-12-position, #evidence-and-its-limits,
    #conflicts-with-the-team-documents, #questions-for-course-staff,
    #posting-outcomes
  New target: m1-shared-context.md, same anchor
  ────────────────────────────────────────
  Old target: #adrs-9-16-pending
  New target: The file for that ADR (Roni's two links: 0015-…)

  Contradictions left unresolved

  Location: docs/verifiability.md:11, 124, 224, 499, 584–591, 605–607
  Contradiction: Calls accepted ADRs Proposed, Pending or still open
  Reviewer: Aviel
  ────────────────────────────────────────
  Location: openspec/changes/receiptlens-core-flow/design.md:5
  Contradiction: Says no stack is chosen; ADR 16 is accepted for Python
  Reviewer: Roni
  ────────────────────────────────────────
  Location: 0011-…:361
  Contradiction: Says ADR 16 must still decide the rest of the stack
  Reviewer: You
  ────────────────────────────────────────
  Location: docs/glossary.md:328 and 0007-…:49
  Contradiction: "dev" is 100 receipts in one, 600 in the other
  Reviewer: Aviel, Roni
  ────────────────────────────────────────
  Location: ADRs 14 and 15
  Contradiction: Pending here; Roni's branch records positions
  Reviewer: Roni

  F. Scope confirmation

  No architectural decision, requirement, threshold, budget or dataset hash
  changed. The only edits to code files are one docstring path each in
  extraction.py and fetch_cord.py.

  Left for you

  1. Review the diff and the journal entry. The end time, target dates, commit,
     session export and personal reflections are marked TODO. I also proposed
     the "Next" owners, so check those.
  2. Tell me when to commit. The 13 new files are still untracked and must go
     into the same commit.

❯ The restructuring report looks good.

  Before committing, please complete the following final checks:

  1. Review git status --short and ensure all changed files belong to the
  approved restructuring task.
  2. Stage all intended task changes, including the 13 new files.
  3. Run git diff --cached --check to verify the complete staged change,
  including newly created files.
  4. Review the staged diff and confirm that no unintended changes or unrelated
  files are included.
  5. Record the incorrect in-page link mappings and their correction in
  docs/improvement-log.md. Document why the link checker missed the semantic
  error and how the diff review detected it.
  6. Complete the factual parts of the current journal entry, including the
  actual session end time, actions performed, verification results and
  unresolved migration exceptions.
  7. Leave personal reflections and decisions requiring my confirmation for me
  to complete.
  8. Provide the final staged diff summary and list any remaining TODOs.
  9. Suggest a descriptive commit message.

  Do not commit yet. Wait for my final approval.

  Ran 2 shell commands (ctrl+o to expand)

● All 36 changed files are in scope. For the improvement log, I'll number this
  entry E15, since Shay's unmerged branch already uses E5–E14. · summary

  Ran 3 shell commands (ctrl+o to expand)

● All final checks pass, and the 37 changed files are staged and ready for your
  approval. Nothing is committed: HEAD is still 7c3cf33.

  Final checks

  ┌──────────────────────────────────────────┬──────────────────────────────┐
  │                  Check                   │            Result            │
  ├──────────────────────────────────────────┼──────────────────────────────┤
  │ All changed files belong to the task     │ Yes; nothing is left         │
  │                                          │ unstaged or untracked        │
  ├──────────────────────────────────────────┼──────────────────────────────┤
  │ git diff --cached --check, including the │ Clean                        │
  │  13 new files                            │                              │
  ├──────────────────────────────────────────┼──────────────────────────────┤
  │ history/, eval/runs/ and data/manifests/ │ Untouched                    │
  ├──────────────────────────────────────────┼──────────────────────────────┤
  │ Relative links and anchors outside       │ 579 checked, none broken     │
  │ history/                                 │                              │
  ├──────────────────────────────────────────┼──────────────────────────────┤
  │ Earlier journal entries                  │ Identical apart from the 27  │
  │                                          │ link targets                 │
  ├──────────────────────────────────────────┼──────────────────────────────┤
  │ openspec validate receiptlens-core-flow  │ Valid                        │
  │ --strict                                 │                              │
  ├──────────────────────────────────────────┼──────────────────────────────┤
  │ uv run pytest / uv run pyright           │ 322 passed / 0 errors        │
  └──────────────────────────────────────────┴──────────────────────────────┘

  I reviewed the staged diff and found no unintended changes. Both Python files
  change only a path in a docstring, and eval/contract.yaml changes only its
  adr: line.

  Staged diff

  There are 37 files, with 1,220 lines added and 1,004 removed:
  - 13 added: 12 ADR files and m1-shared-context.md
  - 5 renamed: ADRs 7, 11, 12, 16 and 17
  - 1 deleted: m1-decisions.md
  - 18 modified: the index, references, journal and improvement log

  Log updates

  - Improvement log: the wrong links are recorded as E15, including why the link
    checker missed them and how the diff review found them. I skipped E5–E14
    because Shay's unmerged branch already uses them. I classed it as bug;
    please confirm that.
  - Merge note: the improvement log will now also conflict with Shay's branch,
    because both add entries at the top. Keep both sets.
  - Journal: the factual parts are complete, with an end time of 14:40. If you
    count your final review as part of the session, update that time.

  Remaining TODOs

  For you, in the journal:
  1. Your personal observations and reflections.
  2. Target dates for the five "Next" tasks. I proposed their owners, so please
     confirm those too.
  3. The commit reference. A commit can't contain its own hash, so add it in a
     follow-up commit or link the PR instead.
  4. The session export in history/, and its link.

  For the team:
  - Aviel: update the manifest's ADR path together with its pinned hash, and
    review the eval/contract.yaml path change.
  - Shay and Roni: update old ADR links in their branches, using the table in my
    previous report.
  - Everyone: confirm owners for ADRs 1, 2 and 8. The contradictions I reported
    are still open.

  Suggested commit message

  docs(#18): split the M1 decision register into one file per ADR (F5)

  - Give each of ADRs 1 to 17 its own NNNN-kebab-title.md file.
  - Assign ADR 17 to the Shared Extractor Interface, which shared
    number 9 with the provider and model decision.
  - Keep shared and historical content in m1-shared-context.md, a
    supporting document, and remove m1-decisions.md.
  - Rebuild the ADR index and update references across the repository.
    In earlier journal entries only link targets changed.
  - Record the wrong in-page links found in review as E15.

  No decision, status, requirement or threshold changed. The split
  manifest keeps the old ADR 7 path, because eval/contract.yaml pins
  its hash. Both need to change together under Aviel's review.

  Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

  If you edit the journal before approving, tell me and I'll restage it and
  rerun the checks.

❯ The final verification results are approved.

  I confirm that bug is an appropriate classification for E15.

  Before committing:

  - Allow me to complete my personal journal reflections and confirm the next
  tasks and their target dates.
  - Ensure the original session export is saved under history/ and linked from
  the journal.
  - Stage the final documentation updates.
  - Rerun git diff --cached --check and confirm the working tree contains no
  unintended changes.

  After these steps are complete, you are authorized to commit using the
  proposed commit message.

  Do not push or open a pull request until I confirm.

● I'll check whether the export or any of your journal edits are already in
  place.

  Ran 1 shell command (ctrl+o to expand)
● I haven't committed yet. The session export and your journal sections aren't
  in the repo, and both have to come from you. Everything else is still staged
  and unchanged, and E15 already says bug, so it needs no edit.

  What I need from you

  1. Journal, in the 2026-12-28 entry of docs/journal.md. Edit the file, or send
  me the text and I'll insert it word for word.
  - Reflections: replace Personal observations and reflections: TODO (Tevel).
  - Next tasks: confirm or change the owners, and give me the dates:

  ┌─────────────────────────────────────────────┬──────────────┬───────────┐
  │                    Task                     │  Proposed    │  Target   │
  │                                             │    owner     │   date    │
  ├─────────────────────────────────────────────┼──────────────┼───────────┤
  │ Approve the staged changes, then commit     │ You          │ ?         │
  ├─────────────────────────────────────────────┼──────────────┼───────────┤
  │ Export the session and link it              │ You          │ ?         │
  ├─────────────────────────────────────────────┼──────────────┼───────────┤
  │ Update old ADR links in the second PR's     │ Shay         │ ?         │
  │ branch                                      │              │           │
  ├─────────────────────────────────────────────┼──────────────┼───────────┤
  │ Update old ADR links in m1_feedback_fixes   │ Roni         │ ?         │
  ├─────────────────────────────────────────────┼──────────────┼───────────┤
  │ Update the manifest's ADR path with its     │ Aviel        │ ?         │
  │ pinned hash                                 │              │           │
  └─────────────────────────────────────────────┴──────────────┴───────────┘

  - End time: it says 14:40, but it's now 14:46 and the session is still going.
    Shall I set it to the actual time just before the commit?

  2. Session export. Your earlier exports look like the output of /export, so I
  suggest running this once your journal text is done:

  /export history/2026-12-28-tevel-adr-restructuring.md

  If the command isn't available in the VS Code extension, run claude --resume
  in a terminal from the repo folder, pick this session, and export from there.
  Check the file for anything private before it goes into git. An export can't
  include what happens after it, so the last checks and the commit itself won't
  be in it.

  Then I will

  1. Link the export and mark the finished "Next" tasks as done.
  2. Leave Commit: pointing to a later follow-up, since a commit can't contain
     its own hash.
  3. Stage the journal and the export, and check that nothing else changed.
  4. Rerun git diff --cached --check and the link check. If the raw export has
     trailing whitespace, the first one will complain. I'd report that and leave
     the export as it is.
  5. Commit with the approved message, without pushing or opening a pull
     request.

  Send me the journal details and tell me when the export is saved.