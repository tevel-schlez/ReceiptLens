# ADR 3: Repairing a failed receipt

*From the M1 decision register, dated 2026-12-02 (proposed by Roni; deciders: whole team). Terms follow [glossary.md](../glossary.md). Status words and the numbered conflicts are explained in [m1-shared-context.md](m1-shared-context.md).*

**Status:** **Accepted** (2026-12-26; conflict 6). The group approved this ADR, so Blind Extractions are adopted as an additional step that can be switched off. How a Repair Classification affects posting was already decided (group decision 2026-12-05): only `non_posted_field` and `two_rules` can be Auto-posted (AP-8).

## Context

The brief asks for a bounded Repair Loop and a measurement of its value and cost. A model told which rule failed may invent a number that satisfies it.

## Decision

The brief's Repair Loop is the **Repair Attempt** (step 3). Blind Extractions (steps 1 and 2) are an additional step, measured as a separate experiment. Blind Extractions and Repair Attempts consume one shared Repair Limit per Receipt; the first Extraction is outside it, and redelivery does not reset it (decided in the [asynchronous receipt processing ADR](0011-asynchronous-receipt-processing.md#6-repair-limit-across-delivery-attempts)). Either step can be switched off.

1. If configured, run **Blind Extractions**: extract the image again **without** telling the model what failed.
2. Deterministic code looks for exactly one single-Field change, using Candidate Values seen in enough Extractions, that makes all rules needed for posting pass.
3. If none is found, make a **Repair Attempt**: re-prompt with the violated rule, or the Unreadable Field. The prompt does not state the number that would make the rule pass. The request types, and which calls count against the Repair Limit, are in the [Shared Extractor Interface ADR](0017-shared-extractor-interface.md) (Accepted).
4. If it is still unresolved at the Repair Limit, ADR 2 outcomes apply.

**Added later, approved by the whole team on 2026-12-30** in [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23) and the group chat. Tevel formulated the first version on 2026-12-28 with Roni's support. The requirements hold the exact rules, and [ADR 17](0017-shared-extractor-interface.md#open-questions), questions 2 to 5, holds the history:

- **Failed repair call:** a Blind Extraction or Repair Attempt that fails counts against the Repair Limit, and its Fields are discarded. The current extraction result and Rule Results stay unchanged. The failure alone gives no review reason and does not fail the Delivery Attempt (REP-12). An error that permits no Retry ends the Repair Loop (REP-13).
- **Repair trigger:** a round names each trigger once, in the order Line Rule by line index, Subtotal Rule, Total Rule (REP-06). An Unreadable Field takes the place of the rule that it blocks (REP-14). A trigger that stays unresolved is named again only in a new round. Without a trigger, no Repair Attempt is made.
- **Accepting a Repair Attempt:** its trigger is resolved, every rule that gave `pass` still does, every read Field is still read, and no Line Item is added or removed (REP-15). Arithmetic Validation then runs again, and a new round starts.
- **What a repair may change:** Fields used by Arithmetic Validation are compared by normalised value. An equal value keeps the text of the First Extraction, and so do all other Fields. Nothing is applied from a repair call that finds another currency (REP-16).
- **Earlier values:** a Repair Attempt contains no previously extracted value, and neither the target value nor the difference (REP-06). Withholding the target value is already part of step 3, which the group approved.
- **Baseline:** no Blind Extraction is made with the deterministic Baseline (REP-03).

A repair is classified by the **evidence** for what it changed, whichever step produced the new value. The step is recorded as the **repair source** (`blind_extraction` or `repair_attempt`) and does not change the outcome. This keeps the hook measurable: a Repair Attempt can lead to an Auto-posted Receipt, and its precision is reported per source.

| Classification | What the repair changed | Outcome if the needed rules pass |
| --- | --- | --- |
| `non_posted_field` | Only quantity or unit price; B and C unchanged | Auto-posted |
| `two_rules` | One Amount, satisfying two independent rules | Auto-posted |
| `one_rule` | One Amount, satisfying one rule | Needs Review (`repaired_amount`) |
| `several_fields` | More than one Amount, or an Amount (also a unit price) together with a quantity | Needs Review (`repaired_amount`) |
| `risky` | The total, a voided status, an Unreadable Field that became Not Printed, Line Items that were Unreadable as a whole, or anything that fits no other row | Needs Review (`risky_repair`) |

The last two rows were extended on 2026-12-30 (REP-08, approved by the whole team). A repair that removes a line, or changes a read Field to Not Printed, is no longer classified, because it is not accepted (REP-15).

Several possible single-Field changes from Blind Extractions are never applied; repair continues with a Repair Attempt.

Independent rules available per Field:

| Field | Rules |
| --- | --- |
| Line amount | A (if it applies) and B, or C if no subtotal |
| Subtotal | B and C |
| Tax, service charge, discount, other charge | C (tax and service charge also take part in B for some treatments, which is not counted as independent) |
| Total | C |

- A Candidate Value must have been read from the image. A value that was only calculated may be shown to a Reviewer but is never applied.
- The number of Candidate Values is capped.
- Deterministic code finds what changed; the model is not asked. The comparison is with the First Extraction, not with the previous repair call (REP-07).
- If several classifications apply, the strictest is used, in the order given in REP-08.
- Every Extraction is stored with model, prompt version, tokens and cost.
- Repair can be switched off for measurement.

Starting value to tune on `dev`: a Candidate Value must appear in at least 2 Extractions. The Repair Limit value and the rule for switching from Blind Extractions to Repair Attempts are open (ADR 10).

## Alternatives Considered

**Documented alternatives:**

| Option | Why not preferred |
| --- | --- |
| Re-prompt only, showing the numbers (team documents) | The model can fit its answer to the rule |
| Never post a repaired Receipt automatically | More review, even for well-supported repairs |
| Every Repair Attempt value is Provisionally Posted (earlier draft) | No repaired Receipt can be Auto-posted in the "Repair Attempts only" arm, so the hook cannot be answered (PR #6 review) |
| Treat every repaired Receipt as normal | Numbers may be fitted to the rule |
| Use model confidence of 0.7 or higher | A second choice cannot exceed 0.5 if scores sum to 1; self-reported scores are unreliable and not available from every provider |

**Agent-proposed on 2026-12-29.** Added for completeness. There is no record that the team considered these when it decided.

They concern the points added on 2026-12-28:

| Option | Why not preferred |
| --- | --- |
| Name the Total Rule first (top-down) | A wrong line amount can also break the rules above it, so the cause would be named last |
| Send the model its own earlier values | They can reveal the target: for the Subtotal Rule, the earlier line amounts give the sum |

## Switching Conditions

**Approval:** drafted by the agent and approved by Tevel on 2026-12-29. Not a group decision. A condition below is a reason to reconsider the decision. It does not change it: a change needs its own decision and, where behaviour changes, an OpenSpec change.

- **Keeping a repair step switched on** (Blind Extractions or Repair Attempts): reconsider it when the four-arm experiment shows no net gain from the step, when the Auto-post Precision of its repair source misses the slice floor in [eval/contract.yaml](../../eval/contract.yaml), or when the step does not fit the cost and latency budgets there. A slice that the contract reports as `insufficient_evidence` does not meet this condition. The decision rule for the whole Repair Loop is in [verifiability.md §7.4](../verifiability.md#74-repair-limit-sensitivity-sweep-adr-10--decision-rule). A margin for a single step is not documented.
- **Auto-posting `two_rules` repairs:** reconsider it when the Auto-post Precision reported for this classification is too low. The contract has no floor per classification, so one has to be written down before the results are seen (see [Consequences](#consequences)).
- **What a Repair Attempt tells the model:** reconsider giving it more context when Repair Attempts rarely resolve their trigger. Any added context must not state or reveal the target value or the arithmetic difference. That prohibition (REP-06) is not up for reconsideration here.
- **Overrule:** *The agent proposed a condition for revealing the target value to the model; Tevel rejected it because withholding the target is an accepted requirement (REP-06).* ([improvement log, E19](../improvement-log.md#e19--drafted-switching-conditions-that-weakened-accepted-rules))

## Consequences

- Extra model calls, but only for receipts that fail a rule.
- Blind Extractions can share the same mistake, so agreement alone never approves a fix.
- Compare four arms: no repair, Repair Attempts only (the brief's Repair Loop), Blind Extractions only, and both steps.
- A Repair Attempt may fit its answer to the named rule. The withheld target and the two-rule requirement limit this, and precision per repair source measures it.
- Because changes are compared with the First Extraction (REP-07), Amounts corrected one after another add up. For example, two line amounts corrected by two Repair Attempts are more than one changed Amount, so the repair is at least `several_fields` and the Receipt Needs Review (REP-08).
- Report precision per row. A row may move between Auto-posted and Needs Review only against a threshold written before seeing the results.

## Open points

- The Repair Limit value and the rule for switching from Blind Extractions to Repair Attempts (ADR 10). The shared limit itself is decided.

## If the team decides differently

A loop that only re-prompts switches Blind Extractions off. It is already measured as the "Repair Attempts only" arm, so no requirement changes.
