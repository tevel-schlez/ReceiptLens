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

- **Mixed Receipt:** the category whose items have the highest sum of line amounts. On a tie, the category that comes first in the list. Human labellers use the same rule. A Receipt with no Line Items is categorised from its Merchant (CAT-03).
- **Input:** item descriptions with their line amounts, plus Merchant if known, as untrusted data. The categorizer's only output is the category, so it cannot change any Amount.
- **Output:** exactly one category from the list. Code checks it.
- **Failure:** after the configured tries, the Receipt has no category and Needs Review with `no_category`.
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

## If the team decides differently

Changing the list affects the labelling rubric and evaluation only, as long as it happens before labelling starts.
