# ADR 1: Ledger Entries and Category Allocations

*From the M1 decision register, dated 2026-12-02 (proposed by Roni; deciders: whole team). Terms follow [glossary.md](../glossary.md). Status words and the numbered conflicts are explained in [m1-shared-context.md](m1-shared-context.md).*

**Status:** **Not adopted** (group decision 2026-12-05, conflict 3)

> The group chose one Expense Category per Receipt (ADR 8), so a posting is never split and Category Allocations do not exist. The parts that do not depend on the split stay in force through the domain model: one Ledger, at most one active posting per Receipt (INV-7), and Line Items kept as evidence. The proposal is kept below as the record of what was considered.

## Context

A Receipt may contain purchases from several categories. We need to decide what one Ledger Entry represents and which numbers count as posted.

## Decision

- The project has **one Ledger**.
- A Receipt has **at most one active `posting` Ledger Entry** (INV-7). Its Line Items are kept as evidence.
- A posting has one or more **Category Allocations**, which must add up exactly to its total.
- AI assigns an Expense Category to each Line Item. Deterministic code computes the Amounts:

  ```
  allocation(category) = total x (category's line amounts / all line amounts)
  ```

- **Posted numbers** are the total and the allocation Amounts. Primary Auto-post Precision requires the total and every line amount used in the split to match their labels.

Example: line items are food 60 and office 40, and 10 tax is added. The total of 110 is split into food 66 and office 44.

## Alternatives

| Option | Why not preferred |
| --- | --- |
| One entry per Line Item | Harder to reverse; shared tax and discounts have no natural entry |
| One category per Receipt (current domain model) | Cannot represent mixed purchases |
| Several ledgers (for example, personal and business) | Needs access rules and linked reversals; the brief does not ask for it |

## Consequences

- The split is the same whether tax is included in prices or added to them.
- The split is approximate when items are taxed at different rates or some are exempt.
- Categories must be labelled per Line Item, which is more work.
- Arithmetic Validation cannot detect a wrong category.

## Open points

- Who receives the leftover rounding unit? Suggestion: largest remainder, with ties broken by category order.
- A Receipt that prints no Line Items: suggestion is one category for the whole Receipt.
- The brief says "an expense category". Confirm with course staff that per-item categories are acceptable.

## Outcome

The group chose the alternative "one category per Receipt". This removes Category Allocations and simplifies ADRs 2 and 8. Auto-post Precision compares the total and the Expense Category with their labels. The reasons are in [domain-model.md §8](../domain-model.md): splitting a total means sharing out tax, service charge and discounts, which is extra deterministic code and a source of rounding errors, and the team labels one category per Receipt.
