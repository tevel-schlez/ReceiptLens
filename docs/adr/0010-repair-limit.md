# ADR 10: Repair Limit

| Field | Value |
| --- | --- |
| Status | **Proposed. Not decided.** The [hook experiment](../m2-hook-experiment.md) has to run first |
| Date | Question 2026-12-02 (proposed by Roni). Proposal prepared 2026-12-30 with Claude Code |
| Owner | Tevel Schlezinger ([#18](https://github.com/tevel-schlez/ReceiptLens/issues/18)) |
| Deciders | Whole team |

Terms follow [glossary.md](../glossary.md).

## Question

What is the Repair Limit, and when does the Repair Loop switch from Blind Extractions to Repair Attempts?

## Already approved

One Repair Limit is shared by both steps, Blind Extractions come first, and each step can be switched off ([ADR 3](0003-repairing-a-failed-receipt.md), [ADR 11 §6](0011-asynchronous-receipt-processing.md#6-repair-limit-across-delivery-attempts)).

## Proposal

- **Measure with a limit of 4,** the value in the evaluation contract, and a switch after 2 Blind Extractions.
- **Sweep the limits 0 to 4** from that one run with [repair_sweep.py](../../eval/repair_sweep.py). It runs the real Repair Loop again on the saved answers, without a model call. This is valid because a smaller limit only cuts off later calls: the order of the triggers and the switch depend only on the calls so far. In offline tests it equals separate runs that get the same answers.
- **What the sweep cannot show:** how a new live run would differ, because a model can answer differently even at temperature 0, and the effect of another switching threshold. With both steps on, the limits 1 and 2 are below or at the switch, so there they show Blind Extractions only.
- **Then choose the smallest limit** after which no later call rescued a Receipt, and only the steps that rescue more Receipts than they break.

**Cost:** at about 0.0085 USD per call, a mean of 0.02 USD allows about one Receipt in three to use all 4 repair calls. The experiment shows how many do.

## Alternatives considered

| Alternative | Why not | It would win if |
| --- | --- | --- |
| Limit 0, no repair | It gives up the hook of the project without a measurement. | No arm rescues more Receipts than it breaks. |
| Limit 1 or 2 | Blind Extractions need at least 2 calls to find a repeated value, so both steps cannot be compared. | Later calls rescue nothing, or cost or latency is over budget. |
| Limit above 4 | More than five calls for one Receipt, at five times the cost and latency. | Calls 3 and 4 still rescue many Receipts, and the budget allows it. |
| A separate run for every limit from 0 to 4 | Up to four times the cost. The sweep compares all limits on the same answers, so chance differences between runs do not blur the comparison. `experiment.py --repair-limit` makes a separate run possible. | The choice depends on one or two Receipts. Then repeat the run at the chosen limit. |

## When to switch

Measure again if the model, the prompt or the repair rules change, or if a full run exceeds the budget.

## Decision

*Empty until the team decides after the experiment.*

## Related records

- [verifiability.md §7.4](../verifiability.md#74-repair-limit-sensitivity-sweep-adr-10--decision-rule): the measurement. It asks for a sweep over the limits 0 to 4; this proposal calculates it from one run.
- [ADR 3, open points](0003-repairing-a-failed-receipt.md#open-points)
