# ADR 15: Same receipt photographed twice

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-12-26 (recorded 2026-12-28) |
| Author | Roni Ostrovsky ([#20](https://github.com/tevel-schlez/ReceiptLens/issues/20), M1 feedback F6) |
| Deciders | Roni Ostrovsky proposed it on 2026-12-26 in the core-flow [design.md](../../openspec/changes/receiptlens-core-flow/design.md#same-receipt-photographed-twice-adr-15), and the group agreed |
| Approval | Approved by the whole team (Roni Ostrovsky, Tevel Schlezinger, Shay Hahiashvili, Aviel Pertsovsky) in the group chat on 2026-12-26. Roni recorded it on 2026-12-28 |
| Related | [ADR 11](0011-asynchronous-receipt-processing.md#deferred), [ADR 14](0014-image-retention-and-privacy.md), [domain-model.md §9](../domain-model.md#9-open-questions) Q4, OpenSpec ING-05, ING-09 |

Terms follow [glossary.md](../glossary.md). *This ADR started in the M1 decision register, dated 2026-12-02 (proposed by Roni; deciders: whole team), with the starting suggestion "Known limitation; consider a match warning later".*

## Context

- The brief names duplicate detection by content hash, and the core detects a Duplicate by the SHA-256 of the image bytes (ING-05, domain-model §9 Q4).
- Two photos of one paper receipt have different bytes, so they are not Duplicates. If both are processed, the same expense can be posted twice.
- ADR 11 deferred matching different photos of the same paper receipt to this ADR.

## Decision

1. Only an exact match of the SHA-256 hash of the image bytes makes a Receipt a Duplicate (ING-05, ING-09).
2. Two photos of one paper receipt are two Receipts. The system gives no warning when their Fields match, and adds no review reason for it.
3. A Reviewer who notices it can reject one of them while that Receipt Needs Review (REV-06). A Receipt that is already posted cannot be rejected; what happens when both are posted stays open in [ADR 12](0012-event-sourced-ledger.md#open-questions), question 2. The [web-gui](../../openspec/changes/web-gui/proposal.md) change gives this case its own Rejection Reason, `same_receipt_twice`, so the rejections can be counted.

## Alternatives considered

| Alternative | Why not |
| --- | --- |
| A perceptual hash that matches similar-looking images | Two receipts from the same Merchant look alike, so a false match would hide a real expense, and the threshold would need its own labelled evaluation. |
| A warning when Merchant, total and date match an earlier Receipt | Repeated purchases from the same Merchant produce the same Fields, it would add a review reason without a measured need, and the date is often Not Printed or Unreadable (ADR 4). |

## When to switch

Reconsider matching when re-photographed receipts appear in the team's labelled receipts or in Reviewer rejections, counted by the Rejection Reason `same_receipt_twice`.

## Consequences

- The same paper receipt photographed twice can be posted twice. This is a documented limit.
- Only a Reviewer can catch it, and only while one of the two Receipts Needs Review. An Auto-posted second photo is not queued, and a Reviewer who opens it later cannot reject it.
- Duplicate detection stays deterministic and uses no AI.

## Open points

- Both Receipts are already posted: whether a Reviewer may reject one of them is [ADR 12](0012-event-sourced-ledger.md#open-questions), question 2.
