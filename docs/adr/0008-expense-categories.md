# ADR 8: Expense Categories

*From the M1 decision register, dated 2026-12-02 (proposed by Roni; deciders: whole team). Terms follow [glossary.md](../glossary.md). Status words and the numbered conflicts are explained in [m1-shared-context.md](m1-shared-context.md).*

**Status:** **Decided**: one Expense Category per Receipt (group decision 2026-12-05, conflict 3); the list and the rule for mixed Receipts were fixed by Roni on 2026-12-06.

## Context

A Receipt gets exactly one Expense Category and a posting is never split (ADR 1 not adopted). The list therefore describes what a whole Receipt was spent on, and a mixed Receipt needs a fixed rule so that the categorizer and two human labellers agree. CORD covers shops and restaurants, so food may dominate, which can make kappa unstable and flatter a baseline that always guesses the top category. The assumed user is a household or small team. This answers Q6 in the domain model.

## Decision

| Category | Examples |
| --- | --- |
| `meals` | Restaurant, café and takeaway: dishes and drinks |
| `groceries` | Packaged food and drinks, produce |
| `household` | Cleaning and kitchen supplies |
| `health_personal` | Medicine, toiletries |
| `office` | Stationery, printing |
| `electronics` | Cables, devices |
| `clothing` | Clothes, shoes |
| `transport` | Fuel, parking, tickets |
| `other` | A clear purchase that fits none of the above |

There is no system category: a Receipt without a valid category Needs Review (AP-5).

- **Mixed Receipt:** the category whose items have the highest sum of line amounts. On a tie, the category that comes first in the list. Human labellers use the same rule. A Receipt with no Line Items is categorised from its Merchant. If the Merchant name is not known either, and there is no item description, no model is called and the Receipt has no category (CAT-03).
- **Input:** item descriptions with their line amounts, plus Merchant if known, as untrusted data. The categorizer's only output is the category, so it cannot change any Amount.
- **Output:** exactly one category from the list. Code checks it.
- **Failure:** if no try gives a valid category, the Receipt has no category and Needs Review with `no_category`. The tries can end before the configured number, and a call that could not start is a technical error (CAT-05).
- The model's stated confidence does not affect posting.
- The list is versioned. Old postings keep their category unless corrected.

## Evaluation

- **Baselines:** always guess the top category, and a keyword lookup.
- **Metrics:** Receipt accuracy and macro-F1.
- **Category labels:** two members, at least 100 Receipts from many Merchants, with kappa and per-category counts.
- **Review-decision labels:** two members, at least 100 Receipts, without seeing the Posting Policy's decision. The rubric asks whether a careful person would need to check the Receipt.
- **Before labelling:** pilot on about 50 Receipts. A category that is rare or causes disagreement may still be merged, as a new list version.

## Alternatives

| Option | Why not preferred |
| --- | --- |
| Company categories, such as travel or client meals | A product list cannot show the purpose of a purchase |
| One food category | Most labels may be the same |
| User-made categories | Cannot be labelled and evaluated consistently |
| A category per Line Item with Category Allocations (ADR 1) | Not adopted 2026-12-05: see ADR 1 |
| Keep `drinks` for coffee, juice and bottled drinks (earlier draft) | Overlaps with `meals` and `groceries`; with one category per Receipt a café Receipt is `meals` |
| For a mixed Receipt, the main purpose or the Merchant's type | A judgement two labellers may answer differently; the highest sum of line amounts is a rule on printed amounts |

## Consequences

- A wrong category passes every arithmetic rule.
- A mixed Receipt is posted entirely under one category.
- The categorizer sees line amounts. A misread line amount can change the category, but never a posted number.
- If the data is mostly food, SROIE or our own photos are needed, reported separately.

## Open points

The specs do not settle these points. The third column is **Roni's opinion of 2026-12-30. It is provisional: Roni, Tevel and Shay agree, and Aviel's confirmation is missing**. The categorizer in `services/ai/` follows it, except where the table says otherwise, and changes if the team decides differently. Shay ([review](https://github.com/tevel-schlez/ReceiptLens/pull/29#issuecomment-8219831135), [point 5](https://github.com/tevel-schlez/ReceiptLens/pull/29#issuecomment-8222417085)) and Tevel ([review](https://github.com/tevel-schlez/ReceiptLens/pull/29#pullrequestreview-6565276263)) have approved all ten. Aviel has not answered. [PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29#issuecomment-8234645520) was merged without that answer, because the available members agreed to go on (reported by Tevel).

The text of the requirements follows these points since 2026-12-30: CAT-03 and CAT-06 with their rows in `docs/verifiability.md` (points 1 to 3, as Shay asked and with Aviel's consent), and, as Tevel asked, a scenario of CAT-03 (point 2), CAT-05 (points 4 and 7), the new CAT-08 (point 9) and the [Retry and Fallback Policy](../retry-fallback-policy.md) §1 (point 5). Shay and Tevel have approved these changes, and Aviel's confirmation is missing here too.

| # | Question | Roni's opinion |
| --- | --- | --- |
| 1 | Who applies the rule for a mixed Receipt (CAT-06)? `docs/verifiability.md` expected a deterministic tie-breaker, but the model's only output is the category (CAT-04). | The model. The prompt states the rule and the order of the list. Tests with a stub model cannot show that a real model adds up correctly. |
| 2 | What if neither the Merchant name nor any item description is known (CAT-03)? This is always so with the Baseline. | No model call and no category, so the Receipt Needs Review with `no_category`. A category would be a guess. |
| 3 | Which Line Items are sent, and in what form (CAT-04)? | All except Voided Line Items. Line amounts are normalised to the smallest unit, without the currency, because all lines of a Receipt have the same one. A missing value is sent as its state, never as 0. |
| 4 | Which failures lead to another try (CAT-05)? | Those that permit a Retry in the [Retry and Fallback Policy](../retry-fallback-policy.md) §3 (Proposed). Any other error, such as a rejected API key, ends the tries at once, as in EXT-04 and REP-13. There is no fallback model. |
| 5 | Is there a wait before another try? | Yes, after a timeout or a rate limit. Not decided: how long it is, whether it grows, and whether a waiting time that the provider asks for is followed. **In the code since PR #27 was merged:** the waits of the [Retry and Fallback Policy](../retry-fallback-policy.md) §5 (Proposed). They also follow a server or connection error, double up to a configured limit, and follow the time that the provider asks for. If that time is above the limit, the tries end. |
| 6 | Which temperature is used? | The one in `eval/contract.yaml`, 0.0. Changes are tested later. |
| 7 | What if no model call can be made, for example because the API key is missing? | A technical error is raised, as in the extractor. It is not a try and not a missing category. |
| 8 | What is the value of the list version, and where is it defined (CAT-07)? | `CATEGORY_LIST_VERSION = "v1"` in `services/core/src/receiptlens_core/expense_category.py`, next to the list, so that both change together and the Ledger can use it. **In the code since Shay asked for it on 2026-12-30**, with a test that ties the list and its order to `v1`. |
| 9 | What does the categorizer return besides the category and the list version? | A record of every call, also a failed one: failure, model, prompt version, what was sent (as in `Provenance.context`), raw output, tokens, cost and latency. Unknown values stay unknown, never 0 (EXT-10). **In the code since Shay asked for it on 2026-12-30:** an evaluation run saves this for every Receipt, and its cost counts in the cost of the Receipt. |
| 10 | When does it get an OpenTelemetry span ([#20](https://github.com/tevel-schlez/ReceiptLens/issues/20))? | After [PR #27](https://github.com/tevel-schlez/ReceiptLens/pull/27) is merged, with its telemetry module. **In the code since then:** a span `receiptlens.categorization` for every try, with the span of the model call inside it. |

## If the team decides differently

Changing the list affects the labelling rubric and evaluation only, as long as it happens before labelling starts.
