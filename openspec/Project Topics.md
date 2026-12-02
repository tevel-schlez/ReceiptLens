# Project Topics — Software Engineering with AI 2027

Project topics. Each team of **4 students** picks one at the end of W3 and carries it
through the four milestones (M1 W5, M2 W8, M3 W11, M4 finals). The project is an
instrument for exercising the course's practices: every milestone is graded against what was most recently taught, not against feature count.

| # | Project | AI | Annotated data | Primary metric | Architectural hook |
|---|---|---|---|---|---|
| P1 | **ReceiptLens** — receipts to ledger | VLM | CORD v2 | field F1, total exact match | Arithmetic invariants as runtime contracts driving a bounded repair loop |

### 1.1 AI module
- All projects include an AI module together with deterministic modules (GUI, Business Logic, Backend, DB).
- The AI module consumes an LLM or VLM through an API (OpenRouter, Anthropic, OpenAI,
  Gemini, or a local model via Ollama). Switching provider or model can be achieved as a configuration change; selection must be recorded in an ADR.
- Inputs and outputs are typed and validated at the model boundary (Pydantic / Zod), with
  defined retry, fallback and degradation behaviour. A DSPy (or equivalent) prompt program is expected by M2.
- The M1 scope decision says explicitly where AI is **not** used. Every project below lists deterministic parts that must stay deterministic.
- Each project must define a **baseline**: the simplest credible approach, non-LLM where one exists. The AI module has to beat the baseline on the metric, or the team must argue why it should still ship.
- All dataset content (text, images, logs, cell values) is untrusted input.

### 1.2 Annotated data and evaluation

- Each project is built on a public annotated dataset. This dataset can be snapshot into the repo, or fetched with a checksummed script, together with a fixed `dev` / `test` split. As in the W1 lab, `test` stays sealed until W6 and is scored once.
- Acceptance thresholds (quality, cost per item, latency) are stated in M1 and fixed in M2 **before** the implementation is finished.
- Every project has at least one quality dimension that the dataset does **not** label (listed per project as *Team-labelled dimension*). The team can use an LLM as a Judge and write a rubric. Two team members independently label ≥ 100 items, and the team reports Cohen's κ, then finetune the LLM judge and calibrates it against those labels (W7).
- Every project adds a small **red-team set**: items with injected instructions or adversarial content, scored separately.
- The eval suite runs in CI as a regression gate on a small slice, with statistical acceptance, not single-run pass/fail. The full suite runs on demand.

### 1.3 Architecture

- `docker compose up` brings up the whole system locally. At minimum it has separate deployable units for the domain/application service (API with an OpenAPI contract), the AI component or worker, persistence, and the GUI. The domain core has no import dependency on any LLM SDK.
- OpenTelemetry traces cover every model call, with tokens, cost, latency and model ID as span attributes.
- Monorepo layout as in [Monorepo Workflow](Monorepo%20Workflow.md). The suggested stack is a Python backend and a Next.js / React frontend. Deviations need an ADR.
- Each project has an *architectural hook*: a design question the team must answer with measurements, not opinion.

### 1.4 Three interfaces over one domain model

When designing the project, consider the system will be used through three different interfaces: CLI (command-line interface through a shell command), GUI (graphical user interface on a Web app) and Agentic (an interface - MCP server or CLI used by an AI agent).

All three interfaces call the same application-service layer and contain no business logic. A conformance test checks that the same operation gives the same result through CLI and agent interface.

| Interface | Audience | Required properties |
|---|---|---|
| **CLI** | humans and scripts | porcelain output for humans; `--json` plumbing output with a versioned schema; semantic exit codes; `--dry-run` on every mutation; idempotent where possible |
| **GUI** | humans | web UI centred on **review and correction** of AI output; corrections are stored and feed the improvement log |
| **Agentic** | AI agents | tool server (MCP) exposing small orthogonal primitives; side-effect-free queries; dry-run and reversibility for mutations; structured errors; plus an `AGENTS.md` / skill that teaches an external coding agent to use the system |

M3 requires an **agent task suite** of ≥ 20 realistic tasks per project (examples are listed below). The team measures the success rate of an external agent such as Claude Code on the suite and reports the change attributable to the interface and workflow design.

### 1.5 Team of four

Suggested ownership areas: (a) AI component and evaluation, (b) domain model and persistence, (c) CLI and GUI, (d) agent interface, workflow and CI. Owners lead; they do not work alone.

Every member authors and reviews across areas, and ownership rotates at least once between milestones. Individual contribution is assessed from the repository, the session logs and the reflections.

### 1.6 Milestone deliverables (generic)

| Milestone | Every project delivers |
|---|---|
| **M1 (W5)** | Requirements, each classified and assessed for verifiability; domain model and glossary; system spec; verification placement per major requirement; AI scope decision; dataset snapshot and split; draft thresholds |
| **M2 (W8)** | Typed AI component; baseline; eval harness with thresholds written before implementation completed; `dev` and one-shot `test` numbers; team-labelled dimension with κ and calibrated judge |
| **M3 (W11)** | CLI `--json` and MCP interface with documented stability contract; agent workflow artifacts (instruction file, skills, gates); agent task suite with measured delta |
| **M4 (finals)** | Deployed system; quality-attribute and trustworthiness analysis (Thread T and Thread C); improvement log with failure taxonomy and eval deltas; postmortem; live demo with every claim backed by the eval suite |

---

## 2. Projects

In all the presented projects, the listed information is a starting suggestion to be reviewed and completed in the spec and design stage.  The suggestions indicate the expected scope of the system to be developed.

### P1 — ReceiptLens: receipts to an auditable expense ledger (VLM)

**Pitch.** Photograph receipts; get a clean, auditable ledger. Every posted number either satisfies the receipt's own arithmetic or has been confirmed by a human.

**AI module.** A VLM extracts a structured receipt (merchant, date, line items with quantity / unit price / price, subtotal, tax, service, total) directly from the image. An LLM assigns an expense category. *Not AI:* arithmetic validation, currency normalisation,
duplicate detection (content hash), ledger posting.

**Annotated data.** [CORD v2](https://github.com/clovaai/cord): 1,000 annotated receipts
(800 / 100 / 100), CC BY 4.0, hierarchical field labels including line items.
Metrics: field-level F1, tree-edit-distance accuracy (as used by Donut), total exact match. 
Optional out-of-distribution test on [SROIE](https://www.kaggle.com/datasets/urbikn/sroie-datasetv2) (English receipts, 4 fields). Evaluation needs to take into account anonymized fields in CORD v2 and the difference in fields between the two datasets.

*Team-labelled dimension:* expense category and an "auto-post vs. needs review" decision.

*Baseline:* Tesseract OCR + regex for total and date.

**Architecture.** Async pipeline: upload → object store → job queue → VLM extraction worker → validator → auto-post or human review queue. The ledger is event-sourced (corrections are events), so every posting can be reversed and audited. The baseline is a second implementation of the same extractor interface.

*Hook:* receipt arithmetic (Σ line items = subtotal; subtotal + tax + service = total) is a runtime contract. When it fails, the worker re-prompts with the violated constraint, within a bounded budget. Measure what the repair loop buys in exact match against what it costs in tokens, and what precision auto-posted receipts actually reach.

**Interfaces.**
- CLI: `receipts ingest ./photos/*.jpg --json`, `receipts review list`, `ledger export --month 2027-01 --format csv`
- GUI: image with extracted fields highlighted side by side, review queue, monthly dashboard
- Agent: `ingest_receipt`, `get_receipt`, `list_review_queue`, `propose_correction` (dry-run), `post_to_ledger`, `query_ledger`
- Agent task example: *"Find March receipts whose line items do not add up to the total and resolve them."*

**Milestone focus.** M1: domain model (Receipt, LineItem, Merchant, LedgerEntry, Correction); define "auto-posted" as a measurable requirement. M4: prompt injection printed *on the receipt image*; throughput and cost for 1,000 receipts.

## 3. Selection

By the end of W4 each team submits a ranked list of three projects with a one-paragraph rationale. Before M1, every team must have downloaded its dataset, confirmed its licence and reproduced one published baseline number on a small `dev` slice.
