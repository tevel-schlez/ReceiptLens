# M2 index

Entry point of the M2 submission. State of 2026-12-30.

**The submission is incomplete.** Tevel reports that the course staff told the team to give priority to the most urgent deliverables. The team finishes the rest after the submission. **No live model has been called, so nothing about the AI component is measured.**

**Status:** ✅ available · 🟡 available, with a gap · ❌ missing

Owners and reviewers follow issues [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17) to [#20](https://github.com/tevel-schlez/ReceiptLens/issues/20). The reviewer is the one assigned there. It does not mean that the review of the final text took place.

## Deliverables

The numbers are those of the [M2 brief](https://github.com/melhadad/llm-se-2027/blob/main/M2/milestone_2.md), §3.

| # | Deliverable | Owner | Reviewer | Status | What is missing |
| ---: | --- | --- | --- | --- | --- |
| 1 | [openspec/changes/](../openspec/changes/): `receiptlens-core-flow`, `cli`, `web-gui`, `agent-tools` | Roni (`agent-tools`: Tevel) | Shay, Tevel (`agent-tools`: Roni) | 🟡 | Changes from live results. Aviel's confirmation of W1 to W4 |
| 2 | [Glossary](glossary.md) | Roni | Aviel | 🟡 | Rubric labels and failure categories. They need the labelling and a run |
| 3 | [ADRs](adr/README.md) | Tevel, Shay, Roni, Aviel | Aviel (Tevel's ADRs) | 🟡 | Provider and model (ADR 9) and Repair Limit (ADR 10) are not decided. The decomposition ([ADR 19](adr/0019-ai-decomposition.md)) is Proposed. There is no judge ADR. The threshold ADR is [ADR 18](adr/0018-threshold-derivation.md) |
| 4 | [Verifiability](verifiability.md) | Aviel | Roni | 🟡 | Every requirement of `receiptlens-core-flow` and `agent-tools` has a row ([PR #33](https://github.com/tevel-schlez/ReceiptLens/pull/33), merged without a review). The `cli` and `web-gui` changes have none. Some rows do not say that a check is only planned (most database and API checks) or that a result is not measured, and AGT-04, AGT-12 and AGT-13 do not show that W1 to W4 are provisional |
| 5 | [services/ai/](../services/ai/) and [services/core/](../services/core/) | Tevel (categorizer: Roni, core: Shay) | Shay (categorizer and core: Tevel) | 🟡 | A run with a live model |
| 6 | [Decomposition](m2-decomposition.md) | Tevel | Shay | ✅ | |
| 7 | [Degradation table](m2-decomposition.md) | Tevel | Shay | 🟡 | A Retry after a schema failure sends the same request. The brief asks that a Retry changes something |
| 8 | [First versions](m2-first-versions.md) | Tevel, Shay | Shay, Tevel | ✅ | |
| 9 | Compiled program, `artifacts/` | Aviel | Tevel | ❌ | Everything. The tool is [optimize.py](../eval/optimize.py) |
| 10 | [Tests of the AI component](../services/ai/tests/) | Tevel (categorizer: Roni) | Shay (categorizer: Tevel) | ✅ | |
| 11 | [Telemetry](../services/ai/src/receiptlens_ai/telemetry.py) | Tevel | Shay | ✅ | |
| 12 | [Baseline](../eval/baseline/README.md) | Shay | Aviel | ✅ | |
| 13 | [Baseline runs](../eval/runs/): [version 1](../eval/runs/baseline-dev-2026-12-25/run.json), [version 2](../eval/runs/baseline-v2-dev-2026-12-25/run.json) | Shay | Aviel | ✅ | |
| 14 | [Datasheet](../eval/datasheet.md) | Shay | Aviel | ✅ | |
| 15 | [Claims](../eval/claims.md) | Aviel | Roni | ✅ | |
| 16 | [Contract](../eval/contract.yaml), tag `m2-contract` | Aviel | Roni | 🟡 | The model ID is a placeholder until ADR 9 is decided |
| 17 | [Contract changes](../eval/contract-changes.md) | Aviel | Roni | ✅ | None were made |
| 18 | [Harness](../eval/harness.py) ([guide](../eval/README.md)) | Shay | Aviel | 🟡 | A command that opens `test_official` once |
| 19* | Gating policy and CI | | | ❌ | Left for M3 by the team |
| 20* | Regression set | | | ❌ | Left for M3 by the team |
| 21* | Red-team set | | | ❌ | Left for M3 by the team |
| 22 | [Runs](../eval/runs/) | Aviel | Tevel | ❌ | Every run of the AI component, compiled against uncompiled, and the single `test` run. Only the Baseline and the labels were run |
| 23 | Rubric, `eval/judge/rubric.md` | Roni | Tevel | ❌ | Everything |
| 24 | Human labels, `eval/judge/labels/` | Roni, Tevel | | ❌ | All labels. Instructions and **empty** label files are on the branch [20-m2-human-labelling-setup](https://github.com/tevel-schlez/ReceiptLens/tree/20-m2-human-labelling-setup) |
| 25 | Agreement report | Roni | Tevel | ❌ | Everything |
| 26 | Judge | Roni | Tevel | ❌ | Everything |
| 27 | Calibration report | Roni | Tevel | ❌ | Everything |
| 28 | [Evaluation report](m2-eval-report.md) | Aviel | Tevel. The draft comes from Tevel's session, so another member has to check it | 🟡 | Every result except the Baseline is "not measured" |
| 29 | [Journal](journal.md) | Everyone | | 🟡 | Predictions for the live runs, before they start |
| 30 | [Improvement log](improvement-log.md) | Everyone | | ✅ | |
| 31 | [Hook experiment](m2-hook-experiment.md) | Aviel, with Tevel | Tevel | 🟡 | Only the design exists. Hypothesis, prediction and result are missing. Not measured |
| 32 | [Session exports](../history/) | Everyone | | 🟡 | Tevel's sessions of 2026-12-30 from 21:42 on, except the parts that the journal links. Each member checks their own |
| 33 | [Ownership and handover](m2-ownership.md) | Roni, Shay | | ✅ | |
| 34 | Reflections: [Shay](reflections/m2-shay.md) | Each member | | 🟡 | Tevel, Roni and Aviel. Each member writes their own |

**Different path:** the improvement log is `docs/improvement-log.md`, and the Baseline is in `eval/baseline/`.

**For the runs after the submission:** the [run order](../eval/experiments/README.md), the [handover to Aviel](m2-aviel-handover.md) and the temporary [instructions](aviel-instructions.md).

## Decisions that are not final

| Decision | State |
| --- | --- |
| The ten questions of the categorizer ([ADR 8](adr/0008-expense-categories.md#open-points), [PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29)) | **Provisional.** Roni, Tevel and Shay agree. Aviel's confirmation is missing |
| W1 to W4 of the Agent Tools ([proposal](../openspec/changes/agent-tools/proposal.md), [PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28)) | **Provisional.** Roni, Tevel and Shay agree. Aviel's confirmation is missing |
| Provider, model and budget (ADR 9) | Not decided. No paid call is approved |
| Repair Limit (ADR 10) | Not decided. The contract uses 4 as a proposed default, which is not measured |
| Decomposition ([ADR 19](adr/0019-ai-decomposition.md)), and the [Retry and Fallback Policy](retry-fallback-policy.md) | Proposed. Roni, Shay and Aviel have not answered |
| What a Retry changes after a schema failure | Not decided |
| S3 of the Agent Tools | Open. It waits for ADR 12, question 3 |

The M1 feedback asked that no ADR stays Proposed. This is not met.

## M1 feedback

The commit is the main one that fixed the note.

| Note | Subject | Fixed in | Still open |
| --- | --- | --- | --- |
| F1 | Journal and session exports | Every session | The exports named in row 32 |
| F2 | Record of the group decisions | Shay `5594f75`, Aviel `af86123`, Tevel `af3528a` | Roni's part in [#20](https://github.com/tevel-schlez/ReceiptLens/issues/20) |
| F3 | CLI, GUI and Agent Tools as OpenSpec changes | `27291dd`, `a621ea9` | |
| F4 | What a model provider gets, and image retention | `cfaac25`, `27291dd` | The terms of the provider, after ADR 9 |
| F5 | One file per ADR, and the provider ADR | `4691ea0` | ADR 9 |
| F6 | ADRs decided | `86d4376`, `27291dd`, `af86123` | ADR 9, ADR 10 and the decomposition ADR |
| F7 | Use of the train and dev data | `af86123` | |
| F8 | Baseline beside a published number | `ebe4f26` | |
| F9 | A source for every threshold | `af86123` | |
| F10 | Decimal places of IDR | `86d4376`, `6938173` | |
| F11 | User stories and priorities | `cfaac25` | |
| F12 | Merchant matching out of scope | `dea7557` | |
| F13 | How a Reviewer is told apart from an Agent | `86d4376`, `5a42e3f` | |
| F14 | Requirement types, latency and cost | `cfaac25` | |
| F15 | Population, sample and verification ladder | `af86123` | |
