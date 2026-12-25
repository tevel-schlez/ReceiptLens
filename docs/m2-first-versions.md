# M2 first versions

How the first version of each part was written, what the agent criticised, and what changed. Each member adds their own section.

## Baseline: the regular expressions (Shay, [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17))

**#17 asks Shay to write the first version of the regex without an agent. This was met only in part, because version 1 was developed with AI help.**

- **Version 1:** Shay used ChatGPT's help when developing it, and gave the extraction rules in words. Claude Code turned the rules into the patterns and tests.
- **After that:** Shay reviewed version 1 and its failures, chose what to correct, and wrote the new label pattern of version 2. Claude Code helped with the analysis, two suggestions and the tests.

The M2 spec asks for first versions of the main signatures and the retry/fallback policy, not of the Baseline. This section records what happened.

| Version | Who | What | Commit |
| --- | --- | --- | --- |
| 1 | Shay, with ChatGPT's help | The rules in words: which labels count, which is stronger, what is excluded and where the amount may stand. The ChatGPT help is stated by Shay. The conversation is not in the repository, so its extent cannot be shown. | None |
| 1 | Coding agent (Claude Code) | The patterns and the tests. It also added the labels `TL`, `DUE` and `JML RUPIAH`. Shay approved them. | `c580676` |
| 2 | Coding agent | Grouped the 50 failures of version 1 and explained which part of the pattern refused each label, before Shay wrote anything | None |
| 2 | Shay | The label pattern `T?[O0]TA(?![A-Z])` and its place after all other labels. Shay decided not to accept `Tama` and `Tome`. | `f0c5cba` |
| 2 | Coding agent | Suggested `\b` in front of the pattern and the wider item-count exclusion, and wrote the tests. Shay approved both. | `f0c5cba` |

Version 2 contains a pattern that Shay wrote. It improves version 1 and does not replace the first version that #17 asks for. The results are in the [Baseline README](../eval/baseline/README.md#result-of-version-2-on-dev_validation).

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
- Not decided: point 3.
- Kept for now: the tests and their `policy` marks.

Session log: to be linked after the export.
