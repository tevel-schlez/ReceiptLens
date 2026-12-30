# M2 reflection: Shay Hahiashvili

> The seven parts follow §4.7 of the [M2 spec](https://github.com/melhadad/llm-se-2027/blob/main/M2/milestone_2.md). I gave the answers in Hebrew. Claude translated and edited them, and added links and figures from our records.

## 1. What I owned

- What did you own in M2? Give links.
- What did you review for others?

I own [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17): the deterministic core, the Tesseract + regex Baseline and the evaluation harness. The first part is in [PR #21](https://github.com/tevel-schlez/ReceiptLens/pull/21), and the rest is in [PR #26](https://github.com/tevel-schlez/ReceiptLens/pull/26) (PR 2).

**Reviews for others**, as of 30 December:

- Tevel's [PR #22](https://github.com/tevel-schlez/ReceiptLens/pull/22), one file per ADR: I [approved it](https://github.com/tevel-schlez/ReceiptLens/pull/22#pullrequestreview-6531032297).
- Roni's [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23), with the CLI and GUI specs: I [asked for two fixes](https://github.com/tevel-schlez/ReceiptLens/pull/23#pullrequestreview-6535797580), and [approved it](https://github.com/tevel-schlez/ReceiptLens/pull/23#pullrequestreview-6536264784) after they were made.
- My assigned review, Tevel's AI component, in [PR #24](https://github.com/tevel-schlez/ReceiptLens/pull/24): I [asked for changes](https://github.com/tevel-schlez/ReceiptLens/pull/24#pullrequestreview-6547766521), and [approved it](https://github.com/tevel-schlez/ReceiptLens/pull/24#pullrequestreview-6550189557) after the fixes. The review found no problem with the interface, but it asked for fixes in how the extractor handles failures. While checking it, Claude found that the docstring of `RawExtraction` in our own code reached the model and contradicted Tevel's prompt, and we fixed it in PR 2.
- Aviel's [PR #25](https://github.com/tevel-schlez/ReceiptLens/pull/25), with ADR 7, ADR 13 and the thresholds of the evaluation contract: I [asked for changes](https://github.com/tevel-schlez/ReceiptLens/pull/25#pullrequestreview-6548659733), and [approved it](https://github.com/tevel-schlez/ReceiptLens/pull/25#pullrequestreview-6550566571) after the fixes.
- Tevel's [PR #27](https://github.com/tevel-schlez/ReceiptLens/pull/27), with the Repair Loop and the evaluation pipeline: I [asked for changes](https://github.com/tevel-schlez/ReceiptLens/pull/27#pullrequestreview-6552506828), and I have not approved it yet. The error text of the provider was saved in files that we commit, and it could contain an API key. Tevel fixed this. The review also showed that correct repairs could be rejected, and Tevel and I [agreed](https://github.com/tevel-schlez/ReceiptLens/pull/23#issuecomment-8216178881) on a change to the rules for classifying a repair (REP-08). While checking it, Claude found that our own `decide_posting` let a `risky` repair with Tevel's type pass, and we fixed it in PR 2.

**What I learned from them.** Decisions that I think are trivial are not always understood the same way by others. The CLI surprised me: I thought it was trivial that a Reviewer can use it too, but Roni thought differently. Claude helped to find this conflict, and Roni and I settled it before I posted the review. Roni's commit [5a42e3f](https://github.com/tevel-schlez/ReceiptLens/commit/5a42e3f00f0106d3874053fc955243c8ef863e41) records the result: a Reviewer can use the CLI in their own name.

I felt that my review of Roni's part was good, because we found a small conflict. It was good that we handled it between us in time, before it reached M3.

From the review of Tevel's AI component, I learned that our agents managed to make our two parts fit together, and that Tevel's agent built on the base that I created. I expected many problems with the fit between what I did and what she would build. That base is the code of the shared Extractor interface from [PR #21](https://github.com/tevel-schlez/ReceiptLens/pull/21), which follows Tevel's [ADR 17](../adr/0017-shared-extractor-interface.md). The agents did not talk to each other. They worked against the same interface.

From the review of PR #27, I learned that even if all my tests pass, it does not mean that my code works with someone else's code.

## 2. Self-placement

For each topic: which is the highest Bloom level you can show without documents, and what is one piece of evidence? Name one level that you could not reach at the start of M2.

| Topic | Highest level | Evidence |
| --- | --- | --- |
| AI component: contracts, decomposition, failure behaviour | 2, Understand | I can explain that a Receipt that fails our arithmetic rules is not posted directly, and goes to Needs Review if it cannot be repaired ([self-check](../journal.md#self-check-on-the-m2-topics)). I drafted [`decide_posting`](../m2-first-versions.md). |
| Prompt program: signatures, modules, metric, optimization | 1, Remember | I know that a signature defines typed inputs and outputs. I was not sure what an optimizer needs ([self-check](../journal.md#self-check-on-the-m2-topics)). |
| Evaluation: claims, thresholds, statistics, CI gating | 2, Understand | I can explain why 50 against 48 correct totals does not show that [Baseline version 2](../../eval/baseline/README.md) is better, and that both versions must be compared on new receipts ([self-check](../journal.md#self-check-on-the-m2-topics)). |
| Judge and agreement: rubric, κ, calibration | 2, Understand | I can explain why 90% agreement can mislead when almost all receipts have the same category, and why κ can then be much lower ([self-check](../journal.md#self-check-on-the-m2-topics)). |

**A level I could not reach at the start of M2:** level 2 (Understand) in Evaluation. I used to think that a higher score on the same receipts was enough to show an improvement, and I still answered that way at first in the self-check of 26 December.

## 3. One decision I made

- What were the options, and which was the second-best one?
- Under which condition of this project would the second-best option have won?
- Did an agent recommend an option, and did you follow it?

I split the code into two folders, `services/core/` and `services/ai/` ([ADR 16](../adr/0016-technology-stack.md)). I wanted a clear separation between the deterministic part and the AI part of our project.

The second-best option was one folder for both parts. It would have been better if `core` could never run without `ai`. Then we would always need both parts together, and two folders would only add setup files. In our project `core` runs and is tested without any model, so the separation is useful.

No agent recommended an option. The agent listed the options, and I chose.

## 4. One expectation failure

| Part | Answer |
| --- | --- |
| The prediction | 450 of the 500 `dev_train` receipts would pass the arithmetic rules ([journal, 2026-12-25](../journal.md#2026-12-25--m2-start-decisions-predictions-and-project-setup-17)). This is the 90% of `dev_validation`, applied to 500 receipts. |
| The observation | 408 of 500 passed (81.6%), 42 fewer than I predicted ([run](../../eval/runs/gold-dev-2026-12-25/run.json)). |
| The belief I revised | I expected a similar pass rate on `dev_train` as on `dev_validation`. I didn't account enough for the fact that the rules had been refined on `dev_validation`, so its 90% was likely optimistic. That is not the only reason: 7% of the `dev_train` receipts could not be checked, against 2% in `dev_validation`. |
| The artifact I changed | The [datasheet](../../eval/datasheet.md) now warns that the 90% can be too optimistic for other receipts, and gives the 81.6% of `dev_train` next to it. |

## 5. AI-use assessment

- Which tasks did you delegate, and why?
- How did you verify the output, and at which level of verification?
- Which failures occurred, and how did you triage them?
- What was measured before and after each iteration?

**What I delegated, and why.** I let Claude Code write the code and the tests of the deterministic part. It was the heaviest part, and agents make it cheaper to produce. Two pieces were mine: the draft of `decide_posting`, which I corrected with ChatGPT's help, and the new label pattern of Baseline version 2 ([who wrote what](../m2-first-versions.md)).

**How I verified it.** I read the diffs before commits. I also required all tests and type checks to pass, for example before the Field F1 commit. In our [verification plan](../verifiability.md), type checks are level L0 and tests are level L1.

Passing tests show that the code does what the tests expect. They do not show that the results on real receipts are right. For that we used labelled receipts: with the correct labels as input, 408 of 500 passed the rules, and the Baseline read 48 and then 50 of 100 totals correctly.

**Failures and triage** ([improvement log](../improvement-log.md)):

- E10, `context`: the agent wrote that the group had agreed on decisions that were mine. I found it while reading the diffs, and the ADRs were corrected before the commit.
- E5, `bug`: the agent's amount parser crashed on a very long number. We added tests with random texts, and such a number is now marked Unreadable instead of causing a crash.

**Before and after.** From [Baseline version 1](../../eval/runs/baseline-dev-2026-12-25/run.json) to [version 2](../../eval/runs/baseline-v2-dev-2026-12-25/run.json), correct totals went from 48 to 50 of 100, and Field F1 from 9.6% to 10.0%. Two receipts are too few to show that version 2 is better on other receipts.

## 6. My M1 commitment

You committed to splitting the work so that members don't have to rework their parts after each other's changes. Did you do it? Give the evidence, or explain why not.

I measure it by the PRs that only align documents with someone else's change. In M1 they were about 6 of 12. I predicted fewer in M2, because each member now has specific tasks ([journal](../journal.md#2026-12-25--m2-start-decisions-predictions-and-project-setup-17)).

I think I kept my commitment. There were not many conflicts like last time, and there are almost no PRs that only fix documents, compared with 6 in M1.

It helped that each member has their own issue with clear tasks. The base was built before the others worked on the parts that depend on it, so the parts worked well together.

**The final count, on 30 December:** 0 of 7 M2 PRs are alignment-only ([#21](https://github.com/tevel-schlez/ReceiptLens/pull/21), [#22](https://github.com/tevel-schlez/ReceiptLens/pull/22), [#23](https://github.com/tevel-schlez/ReceiptLens/pull/23), [#24](https://github.com/tevel-schlez/ReceiptLens/pull/24), [#25](https://github.com/tevel-schlez/ReceiptLens/pull/25), [#26](https://github.com/tevel-schlez/ReceiptLens/pull/26) and [#27](https://github.com/tevel-schlez/ReceiptLens/pull/27)), next to about 6 of 12 in M1. #22, #23 and #25 also change almost only documents, but to fix M1 feedback and not to align with someone else's change.

The alignment work did not disappear, it moved into the merges: PR 1 and Roni's branch conflicted in 7 files ([journal](../journal.md#2026-12-26--pr-2-documentation-commits-and-the-shared-harness-17)), and #23 and #24 conflict in two spec files ([journal](../journal.md#2026-12-29--reviews-of-pr-23-and-pr-24-and-preparing-pr-2-17)).

## 7. My M3 commitment

Which one concrete practice will you use in M3? Choose it from the [learning prompts](https://github.com/melhadad/llm-se-2027/blob/main/project/ai-learning-prompts.md) or from your own experience.

**Predict before you run.** Before each experiment in M3, I will write a reasoned prediction, with a number where possible, and I will write it before I see any counts. Then I will compare it with the result.
