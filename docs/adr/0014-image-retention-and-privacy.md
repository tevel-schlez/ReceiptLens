# ADR 14: Image retention and third-party API privacy

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-12-26 (recorded 2026-12-28) |
| Author | Roni Ostrovsky ([#20](https://github.com/tevel-schlez/ReceiptLens/issues/20), M1 feedback F4) |
| Deciders | Roni Ostrovsky proposed it on 2026-12-26 in the core-flow [design.md](../../openspec/changes/receiptlens-core-flow/design.md#what-reaches-a-model-provider-and-image-retention-adr-14), and the group agreed |
| Approval | Approved by the whole team (Roni Ostrovsky, Tevel Schlezinger, Shay Hahiashvili, Aviel Pertsovsky) in the group chat on 2026-12-26. Roni recorded it on 2026-12-28 |
| Related | [ADR 9](0009-provider-and-model.md) (provider and model), [ADR 15](0015-duplicate-receipts.md), OpenSpec EXT-08, EXT-09, ING-10, REV-02 |

Terms follow [glossary.md](../glossary.md). *This ADR started in the M1 decision register, dated 2026-12-02 (proposed by Roni; deciders: whole team), with the question "Image retention and third-party API privacy" and no starting suggestion.*

## Context

- A receipt photo can show personal data, such as a customer name or the last digits of a card number, and a JPEG can carry metadata such as a GPS location.
- Extraction and categorization send data to an external model provider, which is a third party (ADR 9).
- The Ledger must stay auditable from its stored data, and a Reviewer needs the image to decide a Receipt that Needs Review.
- M1 feedback F4 asked for requirements on what is sent to the model provider, how long images are kept, and any redaction.

## Decision

1. **What a model request carries** (EXT-08). Only what the call needs: the receipt image re-encoded without its metadata, the versioned prompt, and the rule and Field names of a Repair Attempt (REP-06) or the categorizer input (CAT-04). Identifiers (`receipt_id`, content hash), Reviewer or Agent identities, Corrections, Ledger data and other Receipts never leave the system. Re-encoding happens only on the way out: the stored image keeps its uploaded bytes, so the content hash and Duplicate detection are unaffected.
2. **No redaction.** Printed content is sent as it is on the receipt. Only the metadata is removed.
3. **Recorded providers only** (EXT-09). Receipt data is sent only to a provider and model listed in the table below, with recorded terms that exclude training on the inputs and state how long the provider keeps them. A configuration that names any other provider or model is rejected at start-up.
4. **Image retention** (ING-10). The stored image is deleted 90 days after the Receipt first reaches `auto_posted`, `posted` or `rejected`. The period is a setting, and 90 days is its value. A Receipt in the Review Queue keeps its image. Every Receipt, including a Duplicate, has its own stored copy of the image, so deleting the image of an original never deletes the image of its Duplicate. The content hash, Fields, Extractions, Corrections and Ledger Entries stay, and the deletion is recorded with its time. A Reviewer who opens the Receipt sees that the image was deleted and when (REV-02).

### Recorded providers

| Provider | Model | Trains on inputs | How long the provider keeps inputs | Source of the terms | Recorded |
| --- | --- | --- | --- | --- | --- |
| None yet | — | — | — | Waits for ADR 9 | — |

A row is added when ADR 9 chooses a provider and model, with a link to the terms it cites. Until then EXT-09 lets no model provider be configured; the Baseline sends nothing to one.

## Alternatives considered

| Alternative | Why not |
| --- | --- |
| Keep every image as long as its Receipt | A receipt photo can show personal data, and the Ledger does not need the photo once the Receipt is decided. |
| Redact printed personal data before a model call | It needs an OCR pass before Extraction, it changes what the model reads, so a mask can hide a Field, and whether it found everything is hard to verify. |

## When to switch

- **Redaction** is reconsidered when ReceiptLens processes real users' receipts rather than CORD v2, or when a provider's recorded terms allow it to keep inputs.

## Consequences

- After 90 days a Reviewer cannot check a decided Receipt against its photo. Corrections remain possible from the stored Fields and Extractions.
- A re-upload of a deleted image is still a Duplicate, because the content hash stays (ING-05).
- Personal data printed on a receipt reaches the model provider. The provider's recorded terms must exclude training on inputs.
- No model provider can be used until ADR 9 adds a row to the table above.

## Open points

- ADR 11 (§2, step 3) still stores identical images once, under a key made from the content hash. It has to change to one stored copy per Receipt (Tevel).
- The provider and model, and so the rows of the table (ADR 9, Tevel, #18).
- **Risk not covered here:** what an Agent reads through the CLI or MCP goes to the Agent's own model provider, which EXT-08 and EXT-09 do not control. The `agent-tools` change is to state what an Agent may read (core-flow proposal, US-A1).
