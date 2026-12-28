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
