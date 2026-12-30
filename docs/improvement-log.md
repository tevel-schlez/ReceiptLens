# ReceiptLens Improvement Log

Every time an AI agent gets something wrong during the project, it goes here. Record the *failure* and its class, not only the fix. Write entries on the day they happen. The log is evidence for the milestone reflections and for M4.

## Taxonomy

Classify every entry as exactly one of these (taxonomy from the course W3 lab):

| Class | Meaning | Where the fix usually belongs |
| --- | --- | --- |
| `capability` | the model could not do this | change the task, or the model |
| `context` | it could have, but did not know something | what the agent is given to read |
| `tool` | it lacked a way to act or to check | tooling |
| `spec` | the request was ambiguous and it guessed | the specification |
| `concept` | it used the wrong idea or the wrong name | the domain model |
| `bug` | ordinary defect, nothing AI-specific | the code |

## Entry template

```markdown
### E<n> — <short title>

- **Date**: YYYY-MM-DD
- **Author**: <name>
- **What happened**: ...
- **Class**: `<class>` — why this class
- **Evidence**: <commit / session file / journal entry>
- **What we did about it**: ...
- **Did it work?**: ...
```

---

## Entries

### E36 — A test count that was too high

- **Date**: 2026-12-30
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: The agent split the test suite into parallel parts and added up their results. Its script also counted the "4 passed" of the OpenSpec validation, and left out the one test in `data/`. It reported 1825 passed tests for PR #30, in a comment and in the journal. The right number is 1822.
- **Class**: `bug` — an error in a throwaway script.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-30 on the submission of M2.
- **How it was found**: the total for `main` was 1779, but earlier sessions had 1776. The agent then compared it with one full collection by pytest.
- **What we did about it**: the script counts only pytest, includes `data/`, and compares the sum with the number of collected tests. All checks ran again, and both texts are corrected.
- **Did it work?**: yes. 1776 and 2 skipped are the 1778 collected tests of `main`, and 1822 and 2 the 1824 of PR #30.

### E35 — A spec draft that did not match the texts it cites

- **Date**: 2026-12-30
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: The first version of the `agent-tools` change had five errors. AGT-12 forbade free text by a Reviewer, but its own scenario returns the value of a Reviewer's Correction. AGT-05 named only a part of the CLI shell. `ReceiptResult` required Fields, although a Duplicate is never extracted (ING-05). `ReviewQueueResult` could not show a total without a known currency (CLI-10). The design also said that the agent drafted every condition for switching, although Tevel had given the one for HTTP.
- **Class**: `bug` — ordinary inconsistencies between a draft and the documents that it cites.
- **Evidence**: commit a621ea9, [spec](../openspec/changes/agent-tools/specs/agent-tools/spec.md) and [design](../openspec/changes/agent-tools/design.md) of the `agent-tools` change.
- **How it was found**: the agent compared each contract with the full text of the cited requirements in a later session. The strict validation and the check of requirement IDs had passed.
- **What we did about it**: corrected all five. The question that the Duplicate case raises, S4, is open.
- **Did it work?**: yes for these five. No check finds this automatically. Lesson: read a cited requirement in full, and try each contract on a Duplicate and on a Receipt whose Extraction failed.

### E34 — "The terms do not say" was written for a page that was not read

- **Date**: 2026-12-30
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: A draft of ADR 9 said that Google gives no retention period for the Gemini API. The agent had read the terms, but not the separate page on abuse monitoring. That page says 55 days.
- **Class**: `context` — the agent had not read the page that holds the answer, and wrote its absence as a fact.
- **Evidence**: [ADR 9](adr/0009-provider-and-model.md#gemini-as-a-zero-cost-option). The wrong draft was never committed. The [journal](journal.md) entry of 2026-12-30 names it.
- **What we did about it**: the agent read the page, corrected the period and added the source.
- **Did it work?**: yes for this statement. Lesson: "not stated" needs the list of pages that were checked.

### E33 — The Repair Limit sweep was called equal to real runs, on tests that could not show it

- **Date**: 2026-12-30
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: The agent wrote that the sweep from one run gives the same figures as a separate run at every limit. Its tests had only one trigger per Receipt, so the order of several triggers was never tested. The fake server also repeats its answers, which a live model may not do. Tevel asked for a check of the method before the commit, and the agent then found both.
- **Class**: `bug` — a gap in a test, as in E31. The text also claimed more than the test could show.
- **Evidence**: `test_the_sweep_equals_a_separate_run_that_gets_the_same_answers` in [test_experiment.py](../eval/test_experiment.py). The first version was never committed.
- **What we did about it**: added Receipts with several triggers and random answers, compared every value and not only the sums, and wrote in [ADR 10](adr/0010-repair-limit.md) what the sweep cannot show.
- **Did it work?**: yes. The code was right and did not change: all six cases pass. How much a live model varies is still not measured.

### E32 — A check script reported old failures as new

- **Date**: 2026-12-30
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: The agent wrote a script that runs the tests in parallel and then lists the failures from the log files. It read the files with a pattern that also matched two logs of an earlier run. The list showed five failed tests, although every part of the current run had passed.
- **Class**: `tool` — the check itself was wrong, not the code that it checked.
- **Evidence**: the script was a temporary file and is not in the repository. The session export of 2026-12-30 shows both runs.
- **What we did about it**: the agent compared the list with the result line of every part, found the old files, and limited the pattern to the parts of the current run.
- **Did it work?**: yes. The next full run lists no failure and agrees with the result line of every part.

### E31 — A test that did not prove what its name says

- **Date**: 2026-12-30
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: The agent wrote a test for "an accepted repair starts a new round" (REP-06). In its scenario, the same trigger would have been named next with or without a new round, so the test would also pass if the rule was broken. The agent found this when it read its own tests again.
- **Class**: `bug` — a gap in a test, as in E20.
- **Evidence**: `test_rep_06_an_accepted_repair_starts_a_new_round` in [test_repair_rules.py](../services/ai/tests/test_repair_rules.py). The first version was never committed.
- **What we did about it**: a new scenario, in which a trigger that failed in the first round has to be named again before a later one.
- **Did it work?**: yes. With the new round removed from a copy of the code, the test fails. The same check was done for three other rules (currency, amount with quantity, image metadata), and tests fail for each of them.

### E30 — Must requirements that depended on Should tools

- **Date**: 2026-12-30
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: In the first draft of the `agent-tools` spec, two Must requirements needed tools that are only Should. A scenario of AGT-01 expected "exactly the six Agent Tools", and AGT-05 required the CLI form of `propose_correction`. Leaving out a Should tool would have broken a Must.
- **Class**: `bug` — an ordinary inconsistency between two parts of one document.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-30 on the `agent-tools` change (#18). The text was never committed.
- **How it was found**: the agent noticed it when Tevel changed `query_ledger` from Must to Should. The strict validation does not compare priorities.
- **What we did about it**: AGT-01 now forbids tools outside the six, and AGT-05 and AGT-24 cover only the tools that are offered.
- **Did it work?**: yes for these three. No check finds this automatically. Lesson: after setting priorities, look in every Must for the Should items that it needs.

### E29 — Requirement texts over the OpenSpec limit again

- **Date**: 2026-12-30
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: AGT-07, AGT-08, AGT-11 and AGT-12 were longer than 500 characters in the first draft. Later in the session an addition to the marker of AGT-06 and the rewritten AGT-25 went over the limit too. This repeats E16, although the agent had read the limit before writing.
- **Class**: `capability` — the agent knew the limit this time, but does not count characters while it writes.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-30 on the `agent-tools` change (#18). The long texts were never committed.
- **How it was found**: by `openspec validate --strict`.
- **What we did about it**: shortened the six texts and left the details to scenarios and the design.
- **Did it work?**: partly. All texts are now within the limit, but the error came back twice after the first correction. The lesson of E16 did not prevent it. Only its check caught it each time: validate after each edit of a requirement.

### E28 — Reasons written as if a member had given them

- **Date**: 2026-12-30
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: Tevel gave decisions for the `agent-tools` change, mostly without reasons. The agent's draft of the design added reasons and worded several as Tevel's, such as "Tevel chose several changes, because …" and "Not chosen by Tevel: …". It also said that AGENTS.md rules out calculated values. That rule is in ADR 3, not in AGENTS.md.
- **Class**: `spec` — the request gave decisions without reasons, and the agent filled the gap by guessing.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-30 on the `agent-tools` change (#18). The text was never committed.
- **How it was found**: the agent found the false source and one of the sentences when it checked its own draft. The others were reworded in the next round, after Tevel asked not to mark unreviewed reasons as approved.
- **What we did about it**: the source is corrected. The design says that every reason, alternative and condition for switching is proposed, and task 1.6 asks Tevel to confirm or rewrite each.
- **Did it work?**: yes for this change, until the review of task 1.6. It is close to E17. Lesson: record a decision with the reason its owner gave, and mark every other reason as drafted by the agent.

### E27 — Five gaps found in the review of PR 2, and a `risky` repair that could pass

- **Date**: 2026-12-30 (the code is from 2026-12-25)
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: Tevel's review of PR #26 found five gaps in code that the agent wrote:
  1. A clear date with a weekday or a time beside it, such as `25/12/2026 14:30`, or with `Nop` for November, gave `missing_date`. The Receipt could still be posted, without its date, and nobody was asked.
  2. A configured meaning of an ambiguous marker sets the currency, but the amount parser does not know it.
  3. A short word beside an amount, such as `CUP` or `TTL`, can remove the currency of the whole Receipt.
  4. The Baseline can return a tax line as the total.
  5. `compare.py` can show a gain that comes only from a change of the amount parser.

  A sixth gap was found the night before, while Claude Code checked Tevel's PR #27 with our code. `decide_posting` compared the classification with `is RepairClassification.RISKY`. PR #27 has a type of its own with the same values, so its `risky` repair counted as eligible for Auto-posted. This line was already in Shay's first version (5262f01). The agent's critique of that version found no error in it, because its tests used only our own type.
- **Class**: `bug` — ordinary defects: inputs that the code and its tests did not cover.
- **Evidence**: [Tevel's review](https://github.com/tevel-schlez/ReceiptLens/pull/26#pullrequestreview-6557495462), and point 2 of [Shay's review of PR #27](https://github.com/tevel-schlez/ReceiptLens/pull/27#pullrequestreview-6552506828)
- **What we did about it**: all of them were reproduced first. The dates and the `risky` comparison are fixed, test first (fcc726a). Claude suggested letting only `non_posted_field` and `two_rules` pass, as AP-8 says, and Shay approved it. An unknown value now Needs Review too. Points 2 to 5 have no code change. They are recorded as known limitations in [ADR 6](adr/0006-currency-and-amount-normalisation.md), the [Baseline README](../eval/baseline/README.md#known-limits-1) and the [harness README](../eval/README.md#compare-two-runs) (ee69b36). The agent had told Shay about the `CUP` case on 2026-12-25, but it was not written in ADR 6 then.
- **Did it work?**: yes for the two fixes. Tevel's four example dates are read, two-digit years stay Unreadable, and a `risky` repair with the type of PR #27 gives `risky_repair`. No saved result changes: the saved Baseline runs contain no date text. Tevel has not checked the fixes yet.

### E26 — A note in our code reached the model and contradicted its prompt

- **Date**: 2026-12-29 (the note is from 2026-12-28)
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: The agent wrote in the docstring of `RawExtraction` that null is accepted for some Fields. DSPy sends this docstring to the model with the schema. The prompt in Tevel's PR #24 forbids null, so the model would have received two instructions that contradict each other.
- **Class**: `context` — when the agent wrote the note, it did not take into account that DSPy sends it to the model.
- **Evidence**: 34097a0, and the entry of 2026-12-29 on the reviews of PR #23 and PR #24 in the [journal](journal.md#2026-12-29--reviews-of-pr-23-and-pr-24-and-preparing-pr-2-17)
- **What we did about it**: the agent found it while checking PR #24 against a fake model server. The docstring is now one short sentence, and the explanation is a code comment (3cad533). A failing test came first.
- **Did it work?**: yes. The fake server confirmed that the note is no longer sent. It never reached a real model.

### E25 — Four gaps in the agent's code, found in the review of PR 1

- **Date**: 2026-12-29 (the review and the fixes are from 2026-12-28 and the code is from 2026-12-25, so this entry was written after the day of the review)
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: Tevel's review of PR #21 found four gaps in code that the agent wrote. A repair request accepted free text such as `total=45000` as a Field path, which REP-06 forbids. The harness sent every image as JPEG. A split with missing or repeated receipts was scored without a warning. Blank text in the state `read` was accepted.
- **Class**: `bug` — ordinary defects: checks that were missing in the code.
- **Evidence**: [Tevel's review](https://github.com/tevel-schlez/ReceiptLens/pull/21#pullrequestreview-6529760350), and the entry of 2026-12-28 on it in the [journal](journal.md#2026-12-28--tevels-review-of-pr-1-its-four-fixes-and-the-review-of-pr-22-17)
- **What we did about it**: all four were reproduced and then fixed, test first, with one commit per finding (57857d6, 4640e50, b1a6caa and 34097a0).
- **Did it work?**: yes. Tevel [confirmed](https://github.com/tevel-schlez/ReceiptLens/pull/21#issuecomment-8149863306) that all four are resolved. No reported number changes: all 600 open receipts are JPEG, both open splits are complete, and the saved Baseline runs hold no blank text.

### E24 — A private access instead of a question about scope

- **Date**: 2026-12-30
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: Tevel limited the corrections to `pipeline.py` and its tests, and asked the agent to stop and ask if another production file had to change. The wait for a free worker belongs to `vlm_extractor.py`, which owns the worker limit. The agent did not ask. It used the private `_WORKERS` from `pipeline.py` and suppressed the Pyright error that reports such an access.
- **Class**: `spec` — the agent read "must change" as "cannot work without a change", and guessed that a workaround was preferred to a question.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-30 on the Evaluation Harness integration (#18). The private access was never committed.
- **How it was found**: the agent named it in its report as a choice to check, and Tevel asked for a public function instead.
- **What we did about it**: `vlm_extractor.py` now has the public function `wait_for_worker()`. The private access and the suppression were removed.
- **Did it work?**: yes. The behaviour is the same, and a test shows that waiting keeps the worker limit. Lesson: if staying in scope needs a suppressed check or a private name, stop and ask.

### E23 — A review recommendation that could record an unconfirmed model

- **Date**: 2026-12-29
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: In its review of the telemetry code, the agent recommended recording the answering model from the `response_model` value in the DSPy history. It did not say that DSPy's OpenAI and Anthropic code fills in the requested model when the provider names none. Applied as written, the recommendation would have recorded a guess as the provider's answer.
- **Class**: `context` — the agent had tested only a response that names its model, and had not read how DSPy fills the value.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-29 on OpenTelemetry and Model Call Provenance (#18), finding m2. The defect was never in the code.
- **How it was found**: the agent read the DSPy provider code before applying the correction.
- **What we did about it**: a name equal to the requested one is recorded only if the provider's own data contains it. Otherwise the attribute is left out.
- **Did it work?**: yes. Tests cover a dated name, the same name and a missing name. Lesson: before recording a value from a library as a fact, check what the library puts there when the source gives nothing.

### E22 — A worker could be released twice

- **Date**: 2026-12-29
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: The agent added code that releases a worker when its thread fails to start. It caught every exception, including an interrupt that arrives after the thread has started. The thread also releases the worker when it ends, so the worker would be released twice, and more workers than the limit could run.
- **Class**: `bug` — an ordinary defect in the error handling.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-29 on the Retry and Fallback implementation (#18). The defect was never committed.
- **How it was found**: Tevel asked to handle thread-start failures and to release the worker. The agent then read how Python starts a thread and saw the case. It was not observed in a run.
- **What we did about it**: the code now releases the worker only for an exception that proves that the thread did not start.
- **Did it work?**: tests show that a thread that cannot start releases its worker once. No test covers the interrupt itself. Lesson: when two places can release the same resource, state which one owns it in each case.

### E21 — The shared worker limit could be raised while workers were active

- **Date**: 2026-12-29
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: Tevel asked for one worker limit shared by all executions. The agent's first version accepted a new limit at any time, so an execution could raise the limit while workers were active and start more. The agent also wrote a test that expected the limit to be changeable at that time.
- **Class**: `bug` — a defect in the code: the request said that the limit is shared, and the code left a way around it.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-29 on the Retry and Fallback implementation (#18). The defect was never committed.
- **How it was found**: Tevel asked to verify that the configuration cannot bypass the limit while workers are active.
- **What we did about it**: a different limit is now refused while any worker is outstanding, including one left after a timeout. The wrong test was replaced.
- **Did it work?**: yes. In a test with 8 threads that also try to raise the limit, no more than 2 workers were active. Lesson: for every limit, also test the ways to change it, not only the ways to use it.

### E20 — A moved test checked less than the original

- **Date**: 2026-12-29
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: While moving three extractor tests to a fake model server, the agent said that it would keep what they assert. The old repair test compared the whole trigger. The new one only searched the request for the word `unreadable_field`, so a wrong Field name in the trigger would have passed.
- **Class**: `bug` — an ordinary defect in a test: the assertion was too weak.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-29 on the review of PR #24 (#18). The weaker test was never committed.
- **How it was found**: Tevel asked to verify that moving the tests removed no coverage. The agent then compared the assertions of the old and new tests.
- **What we did about it**: the test now looks for the complete trigger, with its kind and Field, in the request of `repair()`, and checks that `extract()` does not send it.
- **Did it work?**: yes. The test passes, and no other assertion of the three tests was lost. Lesson: after moving a test, compare the assertions one by one. A passing suite does not show that a check became weaker.

### E19 — Drafted switching conditions that weakened accepted rules

- **Date**: 2026-12-29
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: The agent drafted switching conditions for ADRs 3, 4, 11, 12 and 17. Several were wrong:
  - ADR 3: a condition for revealing the target value to the model, which REP-06 forbids.
  - ADR 17: a condition for relaxing the all-or-nothing schema check, and one for merging `extract` and `repair` only because every extractor supports repair.
  - ADR 11: the claim that a content-addressed key would make deleting one Receipt's image delete another's. Reference tracking can prevent that.
  - ADR 3: a precision floor for `two_rules` repairs "in the contract". The contract has floors per repair source and per Tax Treatment, not per Repair Classification.
- **Class**: `spec` — the agent treated every part of a decision as open to switching, and did not separate the choices from the constraints.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-29 (#18). The drafts were never in the repository.
- **How it was found**: Tevel's independent review found all but the last. The agent found the last one while checking the references that the review asked it to verify.
- **What we did about it**: removed or rewrote these conditions before they went into the ADRs, and checked every reference to a threshold, budget or M4 workload against its source.
- **Did it work?**: yes for these ADRs. Lesson: before drafting a switching condition, list the accepted constraints that it must not touch, and open the source of every threshold.

### E18 — A journal section that the template does not have

- **Date**: 2026-12-29
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: The agent tried to add a "Session log" section to the journal entry of the session. The entry template has no such section.
- **Class**: `context` — the agent followed an older entry that has a session log, instead of the template.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-29 (#18). The text was never written to the file.
- **How it was found**: Tevel rejected the edit.
- **What we did about it**: the entry uses only the template sections and a personal reflection for Tevel. The agent saved this rule for later sessions.
- **Did it work?**: yes for this entry. Lesson: follow the template, not the shape of an older entry.

### E17 — Positions of two members recorded as group decisions

- **Date**: 2026-12-29 (the error was made on 2026-12-28)
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: On 2026-12-28 the agent recorded the answers to questions 2 to 5 of ADR 17 as "group decision 2026-12-28" in ADR 3, ADR 17 and the glossary, and as decided in the ADR index and `verifiability.md`. It also removed the open decision marker of REP-12. The journal entry of the same session names only Tevel and Roni as taking part in the approval.
- **Class**: `spec` — the request called the answers team-approved, and the agent did not ask who had approved them, although the names it recorded did not cover the whole team.
- **Evidence**: commit `1bc1e51`, and [journal.md](journal.md), first entry of 2026-12-28 (#18).
- **How it was found**: the review of ADR 17 on 2026-12-29 compared the attribution with the journal. Tevel confirmed that they are Tevel's positions, supported by Roni.
- **What we did about it**: corrected the attribution in every current document, marked the questions as pending team approval, and marked REP-03, REP-06 and REP-12 as open decisions. The positions themselves did not change. Restoring the marker made REP-12 longer than 500 characters, the same problem as E16. The strict validation caught it, and the text was shortened with the same meaning. The first correction missed EXT-04: its statement about failed repair calls comes from the same commit and also depends on question 2. Tevel's independent review of the diff found it, and EXT-04 now has a marker for that statement only.
- **Did it work?**: a search finds no other document that calls them group decisions, except the earlier journal entry, which stays as it was written, and the message of commit `1bc1e51`. Lesson: write "group decision" only when the approval of every member is recorded.

### E16 — Requirement texts longer than OpenSpec allows

- **Date**: 2026-12-28
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: While adding the approved repair decisions, the agent wrote REP-06, REP-12 and EXT-04 with more than 500 characters each. `openspec validate receiptlens-core-flow --strict` then failed, although it had passed before the change. The first correction fixed REP-12 and EXT-04 but not REP-06: the agent had counted only the requirement sentence, and the limit also covers the `**Type:**` and `**Open decision:**` lines below it.
- **Class**: `context` — the agent did not know the limit, or what it counts, until the validator reported it.
- **Evidence**: [journal.md](journal.md), second entry of 2026-12-28 (#18). The invalid texts were never committed.
- **How it was found**: by the planned strict validation after the edits.
- **What we did about it**: shortened the three requirements and left the details to their scenarios. The REP-06 marker now only points to ADR 17, question 3, where the open cases are listed. One short version of REP-06 had lost its "SHALL NOT" for revealing values, and it was put back.
- **Did it work?**: yes, but not at once: a later edit of EXT-04 in the same session went over the limit again, and the validator caught it. The strict validation now passes, and the shortened texts were compared with the approved decisions in the diff. Lesson: run the strict validation after each changed requirement, put details in scenarios, and check that shortening does not remove a "SHALL NOT".

### E15 — Five in-page links redirected to the wrong ADR

- **Date**: 2026-12-28
- **Author**: Tevel Schlezinger (Claude Code session, #18)
- **What happened**: While splitting `m1-decisions.md` into one file per ADR, the agent's migration script changed five in-page links in ADRs 7, 11 and 16. Four pointed to `#open-points` and one to `#alternatives`. The script had one table from old anchors to new files, built from the headings of the register. ADR 1 comes first there and has headings with the same names, so the script sent all five links to ADR 1. It also applied the table to the renamed standalone files, whose in-page links should not have changed.
- **Class**: `bug` — a defect in the script: it treated heading names as unique across files, and they are not.
- **Evidence**: [journal.md](journal.md), entry of 2026-12-28 (#18). The wrong links were never committed.
- **Why the link check missed it**: it only tests that the target file and heading exist. `0001-ledger-entries-and-category-allocations.md#open-points` exists, so the check reported no broken link although the meaning was wrong.
- **How it was found**: the agent read the diff of the renamed files. Lines such as the Approval row of ADR 7 had changed, although only titles and links to moved files should have.
- **What we did about it**: restored the five links, and compared every in-page link of the five renamed files with commit `7c3cf33`. Also checked where every in-page link of the extracted ADRs points now.
- **Did it work?**: yes. The in-page links of the renamed files are identical to the originals. Lesson: after moving text between files, compare the links with the original as well, because a link check cannot see a link that works but points to the wrong place.

### E14 — Shay predicted far more fractional amounts than the receipts have

- **Date**: 2026-12-26 (the prediction and the count are from 2026-12-25, so this entry was written after the day of the run)
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: This is a wrong prediction by Shay, not a mistake of the agent. Before the IDR decimal places were chosen (ADR 6), Shay predicted how many `dev` receipts have at least one amount with a meaningful fractional part.

| `dev`, 600 receipts | Predicted | Observed |
| --- | ---: | ---: |
| With a meaningful fractional amount | about 300 | 5 |

Another 28 receipts have only zero decimals, such as `42000.00`. They were counted separately and are not part of the prediction. What Shay believed, from the journal:

> My prediction was influenced by my experience with Israeli receipts, where it is not unusual to encounter amounts with decimal fractions. I assumed this would also be relatively common in Indonesian receipts. The measurement showed that this assumption was wrong: meaningful fractional amounts are much less common in the Indonesian receipts we examined.

- **Class**: `context` — the prediction came from experience with Israeli receipts, and the `dev` receipts are Indonesian.
- **Evidence**: prediction `dd3277c`, count `ccdaf15` ([idr_fraction_check.py](analysis/idr_fraction_check.py)), and the [journal entry](journal.md#2026-12-25--m2-start-decisions-predictions-and-project-setup-17) of 2026-12-25
- **What we did about it**: after the count, Shay chose 0 decimal places for IDR, rounded half up, and the group agreed on the same day ([ADR 6](adr/0006-currency-and-amount-normalisation.md)). VAL-02 now has a scenario for `Rp 5272.73`, which becomes 5273.
- **Did it work?**: yes on the open labels. With 0 and with 2 decimal places the results are the same: of the 5 receipts, 1 passes, 3 fail and 1 is not checkable, and `dev_validation` gives 90 pass, 8 fail and 2 not checkable. ADR 6 states when to [reconsider 2 decimal places](adr/0006-currency-and-amount-normalisation.md#condition-for-reconsidering-idr-precision).

### E13 — Shay predicted too many passing receipts in the gold-label run

- **Date**: 2026-12-26 (the prediction and the run are from 2026-12-25, so this entry was written after the day of the run)
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: This is a wrong prediction by Shay, not a mistake of the agent. Shay predicted how many receipts pass the ADR 2 rules when the CORD labels are the input, and used the 90% of `dev_validation` for `dev_train` as well. The prediction was 42 receipts too high.

| Receipts | Predicted to pass | Passed | Pass rate (95% interval) |
| --- | ---: | ---: | --- |
| `dev_train` (500) | 450 | 408 | 81.6% (78.0% to 84.8%) |
| All open receipts (600) | 540 | 498 | 83.0% (79.8% to 85.8%) |

What Shay believed, from the journal:

> I expected the rules to achieve a similar pass rate on dev_train as on dev_validation. I didn’t account enough for the fact that the rules had been refined using dev_validation, so its 90% result was likely an optimistic estimate of how well they would generalize to dev_train.

- **Class**: `context` — the prediction used only the pass rate of `dev_validation`, the 100 receipts on which the rules had been refined.
- **Evidence**: prediction `ccd6d8c`, the [gold-label run](../eval/runs/gold-dev-2026-12-25/run.json), and the [journal entry](journal.md#2026-12-25--m2-start-decisions-predictions-and-project-setup-17) of 2026-12-25
- **What we did about it**: the [datasheet](../eval/datasheet.md) lists the refinement on `dev_validation` as known leakage. It warns that the 90% can be too optimistic for other receipts, and gives the 81.6% of `dev_train` next to it. The [domain model](domain-model.md#10-evidence-from-cord-v2-dev-labels) and the [README](../README.md) now also give the 83% of all 600 open receipts.
- **Did it work?**: partly. These three documents no longer give the 90% alone, but the verification plan and ADR 7 still do. There is no second measurement, because the rules were applied once. The cause is only partly known. `dev_train` passes 8.4 percentage points less than `dev_validation`: 5.0 points are receipts that are not checkable (7.0% against 2.0%), and 3.4 points are receipts that fail (11.4% against 8.0%). The receipts that fail were not looked at one by one.

### E12 — The metrics of a saved run depended on the day they were calculated

- **Date**: 2026-12-26 (the error is from 2026-12-25)
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: The Posting Policy figures are calculated from the saved outputs of a run. The agent's code measured the age of a receipt from the day of the calculation, not from the day of the run. A date can be at most 365 days old, so the same saved run could later give more `missing_date` reasons.
- **Class**: `bug` — an ordinary defect. A function that reads saved data used today's date.
- **Evidence**: `date.today()` in f78ee28, and `test_a_saved_run_gives_the_same_dates_whenever_its_metrics_are_calculated` in [test_metrics.py](../eval/test_metrics.py)
- **What we did about it**: the agent found it while reviewing the diff of PR 2, and wrote a failing test first. [metrics.py](../eval/metrics.py) now uses the start date saved in `run.json`.
- **Did it work?**: yes. The test failed before the change and passes now. The Auto-post figures of both saved Baseline runs are the same as before, so no reported number changes. Lesson: a calculation on saved data takes its date from the saved data.

### E11 — A case that the requirements did not settle was decided in the code

- **Date**: 2026-12-25
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: No scenario says what the Total Rule gives for a receipt that prints neither a subtotal nor Line Items. The agent chose `uncheckable` in the code, with a test, and did not ask. Later it proposed a second test for this result. That test only repeated what the code does. The general wording of VAL-07 gives `not_applicable`.
- **Class**: `spec` — VAL-12 had no scenario for this case, and the agent guessed.
- **Evidence**: `test_no_line_items_and_no_subtotal_cannot_be_checked` in 0c26f88, and point 3 of the critique in [m2-first-versions.md](m2-first-versions.md)
- **What we did about it**: Shay asked for the exact wording of VAL-07 before deciding, and the agent withdrew its test. Shay chose `not_applicable` with the new Review Reason `arithmetic_not_applicable`. VAL-12 and POL-04 now have scenarios for it. The new tests take their expected results from the requirements.
- **Did it work?**: yes. Six new test cases failed before the change and pass now. In a comparison of the old and the new code on 1,125,000 combinations of values, only this case changed. Such a Receipt went to Needs Review before as well, so none was Auto-posted wrongly. Lesson: when a case has no scenario, quote the requirement and ask before a test fixes the answer.

### E10 — Decisions attributed to the wrong people

- **Date**: 2026-12-25
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: In the ADR texts prepared for a commit, the agent wrote that "the group agreed on the decisions of this ADR" about all of ADR 6. The group had agreed to only some of them. The default currency, the ambiguous markers and the Plausible Ranges were Shay's individual decisions. In ADR 4 the agent called keeping the accepted date formats Shay's individual decision, but the records do not say who decided it. In the draft of ADR 5 it gave the change of REV-07 to Roni, although #17 gives it to Shay.
- **Class**: `context` — the journal and #17 had the right information, but the agent did not check every attribution against them.
- **Evidence**: the final texts in e50daa7, and the group agreements of 2026-12-25 in the [journal](journal.md)
- **What we did about it**: Shay found the mistakes while reviewing the diffs. ADR 6 now lists the group decisions and Shay's individual decisions separately, ADR 4 names nobody for the date formats, and the draft of ADR 5 gives REV-07 to Shay.
- **Did it work?**: yes for these texts. The two ADR mistakes were corrected before the commit. Lesson: check each attribution against the journal before showing a diff.

### E9 — One cause reported for eight receipts without checking them

- **Date**: 2026-12-25 (the error is from 2026-12-02)
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: In M1 the agent counted the CORD receipts whose line amounts do not add up to the subtotal. It reported that 8 of 66 fail "because line prices already include tax". The session export shows no check of the individual receipts. The claim went into E1 and, in two places, into [m1-decisions.md](adr/m1-shared-context.md).
- **Class**: `context` — the labels that show the real causes were already downloaded, but the agent gave one plausible cause for all of them.
- **Evidence**: the claim in [history/2026-12-02-shay-issue3.md](../history/2026-12-02-shay-issue3.md); the saved results of the [gold-label run](../eval/runs/gold-dev-2026-12-25/results.jsonl), and the labels of the six receipts below
- **What we did about it**: corrected the texts from the saved results. The M1 script was not run again. With the ADR 2 rules, 67 of the 100 `dev_validation` receipts have a subtotal, and the line amounts of 6 differ from it:

  | Receipt number in `dev_validation` | Cause |
  | --- | --- |
  | 5 | Line prices include tax. It passes with the Tax Treatment `lines_include_tax` |
  | 2 | Line prices include tax, but subtotal and tax add up to 1 rupiah less |
  | 13 | The lines are 1 rupiah below the subtotal, because of rounding. They do not include tax |
  | 8 | A line discount is printed after the line amount |
  | 86 | A Sub-item repeats the price of its parent |
  | 96 | The only line has a unit price and no line amount |

- **Did it work?**: yes for the claim: tax-inclusive line prices explain 2 receipts, not 8. Not explained is how the 8 was counted, because the command was not saved in the export. No rule changes. The evidence for `lines_include_tax` is weaker than M1 said: 3 of the 600 open receipts pass with it, and none with `lines_include_tax_and_service`. Lesson: open every receipt before giving a cause for a count.

### E8 — A clear currency marker hid an ambiguous one beside it

- **Date**: 2026-12-25
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: The agent wrote `determine_currency` so that one recognised marker was enough for each printed text. A marker read as `Rp $` therefore gave IDR, and the `$` was ignored, so the Receipt could be Auto-posted. With `Rp` in one Field and `$` in another, the same Receipt already went to Needs Review.
- **Class**: `bug` — an ordinary defect. The tests had ambiguous markers only alone in a text, or beside a clear one with a configured meaning.
- **Evidence**: [test_receipt_checks.py](../services/core/tests/test_receipt_checks.py), `test_val_03_a_clear_marker_does_not_hide_an_ambiguous_one_beside_it`, whose five cases failed before the fix. It was found while checking the code against Shay's decision on ambiguous markers.
- **What we did about it**: an ambiguous marker without a configured meaning now makes the marker Unreadable wherever it stands.
- **Did it work?**: yes. The five cases pass. None of the 8,248 label texts of the 600 open receipts has an ambiguous marker, so no result on them changes. How often a VLM reads one is not measured.

### E7 — The Baseline ignored total labels that lost their last letter

- **Date**: 2026-12-25
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: On `dev_validation/26` and `/79`, OCR read the total correctly but lost the last letter of its label (`Tota Rp, 35.000`, `OTA 72.000`). The patterns of version 1 accepted a missing first letter, but not a missing last one, so both totals were not found.
- **Class**: `bug` — an ordinary gap in the patterns.
- **Evidence**: [version 1](../eval/runs/baseline-dev-2026-12-25/run.json), [version 2](../eval/runs/baseline-v2-dev-2026-12-25/run.json) and the [comparison](../eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json)
- **What we did about it**: version 2 (`f0c5cba`). Shay wrote a weaker label for `TOTAL` without its last letter. The agent suggested the word boundary and a wider exclusion of item counts, and Shay approved them. The prediction was committed before the run (`d853a0f`).

| `dev_validation` | Before (version 1) | After (version 2) |
| --- | --- | --- |
| **Receipts whose total was read correctly, out of all 100** (95% interval) | 48.0% (38.5% to 57.7%) | 50.0% (40.4% to 59.6%) |
| Total Exact Match, supplementary (95% interval) | 48 of 98, 49.0% (39.3% to 58.7%) | 50 of 98, 51.0% (41.3% to 60.7%) |
| Wrong / not found / failed | 13 / 37 / 0 | 13 / 35 / 0 |
| Field-level F1 (95% interval) | 9.6% (7.4% to 12.0%) | 10.0% (7.8% to 12.3%) |
| Time per receipt, 95th percentile | 4.15 s | 4.40 s |
| Cost | 0 | 0 |

- **Did it work?**: yes for these two receipts, and no correct receipt was lost. It is not evidence of a general improvement:
  - The pattern was written after seeing these two failures, so this is not an independent evaluation.
  - The difference is +2.0 percentage points (paired 95% interval 0.0 to 5.0), and the exact McNemar test gives p = 0.5.
  - Every number of the prediction was right. That proves little, because OCR gives the same text each time and the failures were known.
  - 48 failures are left ([listed by receipt](../eval/baseline/README.md#failures-left-in-version-2)). 25 have no total label in the OCR text, in 10 a label pattern matches but no usable amount stands beside it, 9 have misread or lost digits, and 4 are unclear. More label patterns can fix few of these. OCR is the limit.
  - Correction: the agent first wrote that in 6 receipts the rules "did not connect" the label and the right amount. Reading the lines again showed that this holds for only one of them (41). In 4 the amount beside the label is damaged, and in 1 the matched label is noise. The prediction of version 2 repeats the first description and is not edited.

### E6 — The Baseline missed more totals than predicted

- **Date**: 2026-12-25
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: The prediction for version 1 was close for correct totals and wrong about the kind of failure.

| `dev_validation`, 98 receipts with a labelled total | Predicted | Observed |
| --- | ---: | ---: |
| Correct | 49 | 48 |
| Wrong | 24 | 13 |
| Not found | 24 | 37 |
| Failed | 1 | 0 |

- **Class**: `context` — the only evidence before the run was a check of 20 photos, with 5 wrong and 5 not found.
- **Evidence**: prediction `f01e161`, run `4db13fe`, and the [journal entry](journal.md) of 2026-12-25 with what Shay believed that was wrong
- **What we did about it**: grouped the 50 failures by cause from the saved OCR text. Most of the missing totals have no total label in the text. Version 2 addresses the small group in which only the last letter of the label was lost (E7).
- **Did it work?**: partly. The totals not found went from 37 to 35. The main cause, OCR that does not read the label or the amount, is unchanged.

### E5 — The amount parser crashed on a very long number

- **Date**: 2026-12-25
- **Author**: Shay Hahiashvili (Claude Code session, #17)
- **What happened**: The agent wrote `parse_amount` and `parse_quantity` so that they convert every matched digit. Python refuses to convert more than 4,300 digits, so such a text raised an error instead of becoming Unreadable (VAL-02). A model that repeats one digit could return such a text, and the error would have stopped the processing of the Receipt.
- **Class**: `bug` — an ordinary defect. The hand-written tests used only texts that a receipt could print.
- **Evidence**: [test_properties.py](../services/core/tests/test_properties.py), `test_val_02_no_text_raises_an_error`, which failed before the fix
- **What we did about it**: added the randomised tests of the verification plan (§4.3) for the Core. A number that Python cannot convert is now Unreadable (`40594d5`).
- **Did it work?**: yes. The failing test passes, and all 1,326 amount and quantity texts in the open CORD labels are read as before.

### E4 — Requirement IDs and a group rationale written from memory

- **Date**: 2026-12-05
- **Author**: Shay Hahiashvili (Claude Code session, #3)
- **What happened**: While adding glossary entries, the agent cited OpenSpec IDs it had not looked up. `Currency Marker` cited VAL-06 (date normalisation; the right one is VAL-03), `Fallback` cited CAT-05 (the categorizer's fallback to `uncategorized`, a different concept) and `First Extraction` cited REP-01 (the right one is REP-02). It also wrote a reason for the group's "exact comparison" decision that nobody had given.
- **Class**: `context` — the IDs and the reasoning were in files the agent had not opened yet. It filled the gap with plausible text.
- **Evidence**: [history/](../history/) session export of 2026-12-05; corrected before commit 8c5f686 (glossary) and in the domain-model commit
- **What we did about it**: listed every `### Requirement:` heading of the cited specs and checked each citation; replaced the invented reason with the one ADR 2 states.
- **Did it work?**: yes. No wrong ID was committed. Lesson: look up every requirement ID and every "the group decided because…" before writing it.

### E3 — Untracked file silently not moved

- **Date**: 2026-12-02
- **Author**: Shay Hahiashvili (Claude Code session, #3)
- **What happened**: To move the session export into `history/`, the agent ran `git mv -k <file> history/ || mv <file> history/`. `git mv -k` skips untracked files and still exits 0, so the `mv` fallback never ran and the commit failed with "pathspec did not match".
- **Class**: `tool` — the agent's command did not check the result of the move before committing.
- **Evidence**: [history/2026-12-02-shay-issue3.md](../history/2026-12-02-shay-issue3.md), end of session; fixed in commit f539996
- **What we did about it**: used a plain `mv`, then checked `git status`.
- **Did it work?**: yes. The file is committed in `history/`.

### E2 — Wrong slide deck taken as the requirements lecture

- **Date**: 2026-12-02
- **Author**: Shay Hahiashvili (Claude Code session, #3)
- **What happened**: While reading the course material, the agent assumed `slides/2027-02.pdf` was the W2 requirements lecture, based on the file name. It was the foundation-models deck. The requirements content was in `2027-01.pdf`.
- **Class**: `context` — nothing told the agent which deck covered which week. It guessed from file names.
- **Evidence**: [history/2026-12-02-shay-issue3.md](../history/2026-12-02-shay-issue3.md) (course-material reading step)
- **What we did about it**: searched both decks' text for "requirement", "verifiab", "ADR" and read the matching sections.
- **Did it work?**: yes. No wrong content reached the deliverables. Lesson: check the content, not the file name.

### E1 — Arithmetic Contract copied from the brief without checking the data

- **Date**: 2026-12-02
- **Author**: Shay Hahiashvili (Claude Code session, #3)
- **What happened**: The first domain model draft (commit 192c4c9) took the P1 brief's rules as given: Σ lines = subtotal; subtotal + tax + service = total. Missing Amounts counted as a violation. A self-review asked whether every receipt has a subtotal. Measuring the 100 CORD dev labels showed that only 53/100 *correctly labelled* receipts pass these rules: 33 have no subtotal, 8 have tax-inclusive line prices *(wrong, corrected in E9)*, 6 have a discount. Even perfect extraction could never auto-post more than about half the receipts.
- **Class**: `context` — the agent had no view of the dataset when it wrote the rules. Once given the data, it found the problem immediately.
- **Evidence**: commits 192c4c9 (before) and ab69b8b (after); `docs/analysis/cord_contract_check.py`; domain-model.md §10
- **What we did about it**: proposed refinements (Q1, Q2, Q7). A missing subtotal falls back to the line sum, discounts are subtracted, tax-inclusive prices are accepted, and a tolerance of 1 rupiah is allowed. Re-measured: 90/100 pass. The final decision goes to the OpenSpec requirements (#1).
- **Did it work?**: yes for the domain model. The upper bound rose from 53 to 90. Whether the looser rules let wrong extractions through is still to be measured (#4). Lesson: check every rule taken from the brief against the dataset before it goes into a spec.
