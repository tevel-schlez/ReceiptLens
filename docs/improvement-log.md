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
- **What happened**: The first domain model draft (commit 192c4c9) took the P1 brief's rules as given: Σ lines = subtotal; subtotal + tax + service = total. Missing Amounts counted as a violation. A self-review asked whether every receipt has a subtotal. Measuring the 100 CORD dev labels showed that only 53/100 *correctly labelled* receipts pass these rules: 33 have no subtotal, 8 have tax-inclusive line prices, 6 have a discount. Even perfect extraction could never auto-post more than about half the receipts.
- **Class**: `context` — the agent had no view of the dataset when it wrote the rules. Once given the data, it found the problem immediately.
- **Evidence**: commits 192c4c9 (before) and ab69b8b (after); `docs/analysis/cord_contract_check.py`; domain-model.md §10
- **What we did about it**: proposed refinements (Q1, Q2, Q7). A missing subtotal falls back to the line sum, discounts are subtracted, tax-inclusive prices are accepted, and a tolerance of 1 rupiah is allowed. Re-measured: 90/100 pass. The final decision goes to the OpenSpec requirements (#1).
- **Did it work?**: yes for the domain model. The upper bound rose from 53 to 90. Whether the looser rules let wrong extractions through is still to be measured (#4). Lesson: check every rule taken from the brief against the dataset before it goes into a spec.
