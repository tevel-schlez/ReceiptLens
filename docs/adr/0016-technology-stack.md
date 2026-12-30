# ADR 16: Technology stack

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-12-24, extended on 2026-12-28 with the CLI and the web front end |
| Author | Shay Hahiashvili ([#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)) |
| Deciders | See [Who decided what](#who-decided-what) |
| Approval | Approved by the group: the core and the AI component on 2026-12-26, the CLI and the web front end on 2026-12-29. The [open points](#open-points) stay open. |
| Related | [Shared Extractor Interface ADR](0017-shared-extractor-interface.md), [asynchronous receipt processing ADR](0011-asynchronous-receipt-processing.md), the OpenSpec changes `cli` and `web-gui` (in PR #23) |

Terms follow [glossary.md](../glossary.md).

## Context

- Arithmetic validation, currency normalisation, duplicate detection and Ledger posting are deterministic and never call a model ([AGENTS.md](../../AGENTS.md)).
- The course brief asks for a domain core with no import dependency on any LLM SDK (§1.3).
- The AI component uses DSPy.
- The brief also asks for a CLI and a GUI (§1.4). It suggests a Python backend and a Next.js front end, and a deviation needs an ADR (§1.3).

## Decision

The Python code is one [uv](https://docs.astral.sh/uv/) workspace. The web front end is a separate Next.js application.

| Folder | Contents | May depend on |
| --- | --- | --- |
| `services/core/` | The deterministic rules, the Posting Policy and the types of the Extractor interface | No LLM library, and not `services/ai/` |
| `services/ai/` | The extractors that call a model, built with DSPy | `services/core/` |
| `services/cli/` | The CLI, in Python | No other package of the repository, and no LLM library. It calls the application API (CLI-12 in the `cli` change) |
| `apps/web/` | The web front end, in Next.js | It calls the application API (GUI-16 in the `web-gui` change) |

`services/cli/` and `apps/web/` do not exist yet.

A test fails if `core` imports or depends on an LLM library ([test_no_llm_imports.py](../../services/core/tests/test_no_llm_imports.py)).

**Reasons** (Shay)

- **Separate `core` and `ai`:** it separates the AI part from the deterministic part, and it seemed like the most reasonable option.
- **Python for the CLI:** we all know Python, and it is convenient for backend logic and for a CLI.
- **Next.js:** it follows the course's suggested stack.

**Folders:** the coding agent recommended `services/cli/` and `apps/web/`, and Shay accepted them. They follow the course's suggested layout, which has `apps/web/` for Next.js and `services/` for Python. The layout names no folder for a CLI.

## Who decided what

| Point | Who decided | Approval by the group |
| --- | --- | --- |
| `services/core/` and `services/ai/` | Shay, 2026-12-24 | Approved on 2026-12-26 |
| Next.js for the web front end | The group. The date of this choice is not recorded | Approved on 2026-12-29 |
| Python for the CLI, in `services/cli/` | Shay, 2026-12-28 | Approved on 2026-12-29 |
| The folder `apps/web/` | Recommended by the coding agent, accepted by Shay on 2026-12-28 | Approved on 2026-12-29 |

## Alternatives considered

| Alternative | From | Why not | When it would win |
| --- | --- | --- | --- |
| One project for `core` and `ai` | The coding agent gave the options without a recommendation, and Shay chose | The AI part and the deterministic part would not be separate packages. | If M3 never needs `core` without the AI code. |
| A GUI in Python with FastAPI, so that the whole application uses one language | Shay | The group chose Next.js. | If the review screen in Next.js does not work with our API. See [When to switch](#when-to-switch). |
| A CLI in TypeScript, the language of the web front end | The coding agent only. Shay did not consider it | We all know Python (Shay's reason for Python). | If the CLI and the web front end had to share code. |

## Consequences

- `core` can be installed and tested without DSPy.
- `ai` may import `core`, and `core` may never import `ai`. Shared types therefore live in `core`.
- Each Python package has its own `pyproject.toml`, and the workspace has one lock file.
- The application uses two languages. The web front end has its own dependencies, type check and tests.

## When to switch

- **`core` and `ai`:** merge the two packages into one project if M3 never needs `core` without the AI code.
- **Web front end:** move to a GUI in Python if the review screen in Next.js does not work with our API by the middle of M3. The idea is Shay's: the risk is poor integration between the two parts. The coding agent suggested this wording, and Shay accepted it.

## Open points

- The event store and the object store (ADR 11). The queue is decided: PostgreSQL.
