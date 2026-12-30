# M2 first versions

How the first version of each part was written, what the agent criticised, and what changed. Each member adds their own section.

## Baseline: the regular expressions (Shay, [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17))

**#17 asks Shay to write the first version of the regex without an agent. This was met only in part:** Shay gave the rules, but a coding agent wrote the patterns. The M2 spec asks for first versions of the main signatures and the retry/fallback policy, not of the Baseline. This section records what happened.

| Step | Who | What | Commit |
| --- | --- | --- | --- |
| 1. Rules of version 1 | Shay, with ChatGPT's help | The extraction rules in words: which labels count, which is stronger, what is excluded, where the amount may stand, and how dates are read. The help is stated by Shay. That conversation is not in the repository. | None |
| 2. Patterns and tests of version 1 | Coding agent (Claude Code) | Wrote all patterns and tests from these rules. It added three weak labels that were not in the rules: `TL`, `DUE` and `JML RUPIAH`. | `c580676` |
| 3. Approval of version 1 | Shay | The agent named the three added labels in its report. Shay then approved the commit and froze version 1. | `c580676` |
| 4. Review of the failures | Shay and the agent | The agent grouped the 50 failures of version 1 and explained which part of the pattern refused each label. Shay chose the group to fix. | None |
| 5. Label pattern of version 2 | Shay | Wrote `T?[O0]TA(?![A-Z])` and chose its place after all other labels. Shay decided not to accept `Tama` and `Tome`. | `f0c5cba` |
| 6. Rest of version 2 | Coding agent | Suggested `\b` in front of the pattern and, at Shay's request, proposed the wider item-count exclusion. Shay approved both. The agent put the changes into the code and wrote the tests. | `f0c5cba` |

Version 2 improves version 1. It does not replace the first version that #17 asks for. The results are in the [Baseline README](../eval/baseline/README.md#result-of-version-2-on-dev_validation).

## Posting Policy: `decide_posting` (Shay, [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17))

**This version was not written without help.** The help is listed here, before and after Shay wrote the code.

| Step | Who | What | Commit |
| --- | --- | --- | --- |
| 1. Preparation | Coding agent (Claude Code) | The input and output types, and the tests with their expected answers. `decide_posting` was empty. | `d762f34` |
| 2. Question session | Shay and the agent | Eight short questions, one at a time, before any code. Shay's purpose was to verify that Shay knew the decisions before writing the code. | None |
| 3. Writing the code | Shay | The first draft of the function. No copy of it was kept. | None |
| 4. Correcting the code | Shay, with ChatGPT | ChatGPT reviewed the function that Shay had written and helped to correct it. Shay pasted the corrected function into the file. This is the only assistance Shay used for the code. | None |
| 5. Handover | Shay | The version given to the agent, committed unchanged. The agent ran its tests only after the commit. | `5262f01` |
| 6. Audit | Coding agent | The critique below. | None |
| 7. Corrections | Coding agent, approved by Shay | The file description and the lost comments. The function did not change. | `174a820` |
| 8. Case for a Total Rule that is `not_applicable` | Coding agent, decided by Shay | Point 3 of the critique. The agent added the Review Reason `arithmetic_not_applicable` and its case to the function, tests first. This part of `decide_posting` is not Shay's code. | `dfbac54` |

The message of `5262f01` calls it the first version. It is the version after step 4. Because no earlier draft was kept, the corrections made with ChatGPT cannot be shown.

### The question session

Shay answered in words, from the requirements POL-01 to POL-07 and the decisions in the [journal](journal.md). The agent wrote no code and no pseudocode for the function.

- **Right from the start:** the reasons after a failed Extraction, the seven cases of line amounts, currency, separators, total, category, four of the five repair classifications, the repair source, and the missing date.
- **Corrected:** Shay first said that a `two_rules` repair adds `repaired_amount`. The agent pointed to POL-03, POL-06 and AP-8, which say that it adds no reason. Shay confirmed that it was a mistake and kept the rule.
- **Added after a hint:** Shay's first answer about the three rules did not mention a Line Rule that is `uncheckable`. The agent asked about it, and Shay answered that it adds no reason by itself.
- **Pointed out by the agent:** both rules can lead to the same reason, which must appear only once. A single line amount that is Not Extracted differs from Line Items that are Not Extracted as a whole. The outcome in the code is called `ELIGIBLE`. Before Shay started writing, the agent also listed the details that are easy to miss.

### The agent's critique of `5262f01`

All 93 Posting Policy tests that were waiting for the function gave the right answer. The requirements also held on 253,440 combinations of recorded results, each with and without a date. The agent found no error in the function, and noted three points:

1. The file description still said that `decide_posting` is empty.
2. Comments outside the function were lost, among them the one that explains when `repair` is `None`.
3. POL-04 sends a Receipt to Needs Review whenever the Total Rule does not give `pass`. The function has no case for a Total Rule that is `not_applicable`, so it would return eligible. The Total Rule never gives this result today.

### What Shay changed or rejected

- Changed: points 1 and 2 (`174a820`).
- Changed: point 3. It matters only for a receipt that prints neither a subtotal nor Line Items. The code gave `uncheckable`, but the general wording of VAL-07 gives `not_applicable`. *The agent proposed `uncheckable`; I chose `not_applicable` because, when neither a subtotal nor Line Items are printed, the Total Rule has no applicable comparison to perform.* I also asked for an explicit Review Reason, so that a Receipt cannot be eligible without a Total Rule that gives `pass`.
- Removed later by the agent, at Shay's request: the `policy` marks of the tests, because every marked test passes. No test case was removed.

Session log: [history/2026-12-25-shay-m2-core-00-index.md](../history/2026-12-25-shay-m2-core-00-index.md) (index of the three parts).

## Signatures and Retry & Fallback Policy (Tevel, [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18))

Tevel wrote the first versions, with some AI assistance. Claude Code gave the critiques and wrote the revised text, following Tevel's decisions.

| Item | First version | Critique delivered | Revised version |
| --- | --- | --- | --- |
| Extraction Signature | [`5f87223`](https://github.com/tevel-schlez/ReceiptLens/commit/5f8722396b782ec3f05d7d8506bf4de9c4587911), 13:12:00 | 13:10:49 | [`c4f9aaa`](https://github.com/tevel-schlez/ReceiptLens/commit/c4f9aaa714ea7a77319e5901b94627ded7e7b9af), 13:18:19 |
| Repair Signature | [`5325255`](https://github.com/tevel-schlez/ReceiptLens/commit/53252554f0c45f5fe1d7885892df314abb954acf), 13:46:13 | 13:45:54 | [`ef99634`](https://github.com/tevel-schlez/ReceiptLens/commit/ef9963444060d5a9aaed263e89aea979e753224f), 13:51:37 |
| Retry & Fallback Policy | [`66415be`](https://github.com/tevel-schlez/ReceiptLens/commit/66415be9bc8bd33134b143590302315f575a45da), 14:47:18 | 14:56:13 (first report) | [`18b7b97`](https://github.com/tevel-schlez/ReceiptLens/commit/18b7b97dace86c11d23198b6e1e53efa6b85088b), 17:10:23 |

All times are on 2026-12-29 (+02:00).

**Signatures:** The commit messages say "before review", but both commits were created after the reviews were delivered. Their contents match the versions submitted for review.

**Policy:** the partial draft was committed before Claude Code worked on it.

**Session log:** [VLM-extractor-signitures-modules-tevel.md](../history/VLM-extractor-signitures-modules-tevel.md) covers the work on the policy from 16:48. The two Signature reviews were given in an earlier session, from 13:06 to 15:38. Its part up to 13:52, with both reviews, is in [2026-12-29-tevel-signature-critiques.md](../history/2026-12-29-tevel-signature-critiques.md). The later part, with the first report on the policy (14:56:13), is not exported.

### Extraction Signature

**First version:** takes only the image and returns `RawExtraction`. It says to copy the text as printed, and not to infer, guess or convert.

**Critique:** the structure is right, but the instructions are too thin.

- Major: they do not require every Field, forbid calculating a value, define the three states, cover Line Items, explain ambiguous Fields, or treat receipt text as untrusted.
- Major: pyright gives 4 errors.
- Minor: the currency marker rule is incomplete, and there are typos.

**Decision:** Tevel asked for a suggested fix and approved it as written. No finding was rejected.

**Changes:** the instructions now cover every point above, and the file passes pyright.

### Repair Signature

**First version:** takes the image and the `RepairTrigger`. It asks for a complete extraction, uses the trigger only to guide attention, and says not to force arithmetic consistency.

**Critique:**

- Blocking: `raw_extraction` is an `InputField`, so the call returns nothing and could carry earlier values (REP-06).
- Major: calculating a value is not forbidden, and "Repair the faulty field" assumes that a Field is wrong.
- Major: the copying, state, Line Item and Field rules are missing, and the trigger is not explained.
- Major: the two Signatures can drift apart.
- Minor: some wording assumes earlier values, and there are typos and repetition.
- Suggestion: add offline tests.

**Decision:** Tevel approved all findings, and chose one shared constant for the common rules, as the agent recommended.

**Changes:** `raw_extraction` is an `OutputField` (changed by Tevel). The instructions were rewritten, both Signatures use the shared rules, and offline tests were added.

### Retry & Fallback Policy

**First version:** a partial draft with the purpose, the configuration table and the failure classification. The other sections hold only headings and guiding questions.

**Critique:** there was no separate review. Tevel asked Claude Code to complete the draft from Tevel's decisions, and its reports raised the points below.

| Point raised | Tevel's decision |
| --- | --- |
| The attempt limits also count repair calls, against Tevel's own decision | Repair calls are excluded |
| `max_attempts` is already used in ADR 11 for Delivery Attempts | Renamed to `max_extraction_attempts` and `max_primary_attempts`; after Shay's review, to `max_extraction_tries` and `max_primary_tries` |
| Where the policy runs is open | A separate component around a single-call Extractor, as the agent recommended |
| The handling of permanent errors, unclassified errors and a wrong API key is open | Classified per failure. The last two give neither Retry nor Fallback |
| The handling of a wait longer than allowed is open | No retry; consider an eligible fallback |
| Backoff growth and jitter are open | Growth factor of 2, no jitter |
| EXT-04 does not cover early termination | EXT-04 changed, pending team approval and Roni's review |

**Changes:** the [policy](retry-fallback-policy.md) was completed according to these decisions. It is proposed, pending team approval.
