# ReceiptLens Project Glossary

## Team task

Add a glossary entry for each domain concept introduced or used in your part of the project. Copy the entry template below for each concept and replace the placeholders. Keep the completed entries in alphabetical order by preferred term.

## Writing guidelines

- Use one entry per concept. Choose one preferred term and list alternative names under **Avoid**.
- Define what the concept means in ReceiptLens in one or two sentences. For a status or decision, describe the observable conditions that determine when it applies.
- Use **Not to be confused with** when readers might mix up two distinct concepts. Omit it when there is no likely confusion.
- Under **Code name**, record the corresponding class, table, field, or endpoint. Use `TBD` if the name has not been decided yet.
- Give a concrete example and list any relevant glossary entries under **Related**.
- Under **Source / decision**, link to the relevant project requirement, OpenSpec section, ADR, or GitHub issue. If the team discussed an ambiguous term, link to where the decision was recorded.
- Use the preferred terms consistently in the PRD, specs, code, tests, and UI. Update the glossary in the same pull request that introduces or changes a term in the spec or code.

Make sure `AGENTS.md` or `CLAUDE.md` references this file so coding agents can use the same terminology.

## Glossary entries structure

<!-- Copy the template below for each new term. Replace all placeholders in the copied entry. -->

**Definition:** <Explain what this concept means in ReceiptLens.>

**Not to be confused with:** <Name a related concept that could be confused with this one and explain the difference.>

**Avoid:** <List alternative names the team should avoid for this concept.>

**Code name:** <Enter the class, table, field, or endpoint name.>

**Example:** <Give one concrete example from ReceiptLens.>

**Related:** [[Related Term A]], [[Related Term B]]

**Source / decision:** <Link to the relevant requirement, OpenSpec section, ADR, or GitHub issue.>


## Example Entry — Line Item

**Definition:** A product or service listed on a receipt. A line item can include a description, quantity, unit price, and line amount.

**Not to be confused with:** *Ledger Entry* — a line item represents one purchase line on a receipt. A ledger entry records the expense in the ledger.

**Avoid:** receipt row, product row

**Code name:** `LineItem` (proposed)

**Example:** A receipt lists two coffees at ₪12.00 each as one line item with a quantity of 2 and a line amount of ₪24.00.

**Related:** [[Receipt]], [[Ledger Entry]]

**Source / decision:** [ReceiptLens project description](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)


## Official Glossary