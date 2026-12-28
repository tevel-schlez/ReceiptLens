# ADR 16: Stack for the Core and the AI Component

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-12-24 |
| Author | Shay Hahiashvili ([#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)) |
| Deciders | Shay Hahiashvili chose it, and the group approved it |
| Approval | Approved by the group on 2026-12-26, for the Python part only. The [open points](#open-points) stay open. |
| Related | [Shared Extractor Interface ADR](0017-shared-extractor-interface.md), [asynchronous receipt processing ADR](0011-asynchronous-receipt-processing.md) |

Terms follow [glossary.md](../glossary.md).

## Context

- Arithmetic validation, currency normalisation, duplicate detection and Ledger posting are deterministic and never call a model ([AGENTS.md](../../AGENTS.md)).
- The course brief asks for a domain core with no import dependency on any LLM SDK (§1.3).
- The AI component uses DSPy.

## Decision

The repository is one Python [uv](https://docs.astral.sh/uv/) workspace with two packages:

| Package | Contents | May depend on |
| --- | --- | --- |
| `services/core/` | The deterministic rules, the Posting Policy and the types of the Extractor interface | No LLM library, and not `services/ai/` |
| `services/ai/` | The extractors that call a model, built with DSPy | `services/core/` |

A test fails if `core` imports or depends on an LLM library ([test_no_llm_imports.py](../../services/core/tests/test_no_llm_imports.py)).

**Reason** (Shay): it separates the AI part from the deterministic part, and it seemed like the most reasonable option.

## Alternatives considered

| Alternative | Why not | When it would win |
| --- | --- | --- |
| One project for both parts | The AI part and the deterministic part would not be separate packages. | If M3 never needs `core` without the AI code. |

The coding agent gave the options without a recommendation, and Shay chose.

## Consequences

- `core` can be installed and tested without DSPy.
- `ai` may import `core`, and `core` may never import `ai`. Shared types therefore live in `core`.
- There are three `pyproject.toml` files, in the workspace root, `services/core/` and `services/ai/`, with one lock file for the workspace.

## When to switch

Merge the two packages into one project if M3 never needs `core` without the AI code.

## Open points

- The web front end, including whether it uses Next.js.
- The event store and the object store (ADR 11). The queue is decided: PostgreSQL.
