# AI Component: Decomposition and Contracts (M2)

Issue [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18). Structure: [M2 brief](https://github.com/melhadad/llm-se-2027/blob/main/M2/milestone_2.md) §4.1 and [W5 lab](https://github.com/melhadad/llm-se-2027/blob/main/W5/lab.md), Part 1. Terms follow [glossary.md](glossary.md). The decision and its alternatives are in [ADR 18](adr/0018-ai-decomposition.md).

**Status labels**, as of 2026-12-30, code at `2a3cf68`:

| Label | Meaning |
| --- | --- |
| **Implemented** | In `services/`, with offline tests that use a stub model or a local fake server |
| **Approved, not merged** | Approved by the whole team, but the text is only on an open PR branch |
| **Proposed** | Waiting for team approval, even if code for it exists |
| **Not connected** | Built by another member on an open PR, and not integrated here |
| **Not built** | No implementation on any pushed branch |

No live model has been called. No provider or model is selected ([ADR 9](adr/0009-provider-and-model.md)), and the Repair Limit is not decided ([ADR 10](adr/0010-repair-limit.md)).

## 1. Steps

**(D)** is deterministic and **(L)** calls an LLM or VLM. Dashed arrows are not integrated yet.

```mermaid
flowchart TD
  IMG["Receipt image"] --> E1
  subgraph FE["First Extraction, controlled by Retry and Fallback (D)"]
    E1["(L1) Extraction"] --> V1["(D) Boundary validation"]
    V1 -->|"failed: Retry or Fallback permitted"| E1
  end
  V1 -->|"failed: no further call"| FAIL["ExtractorFailure"]
  V1 -->|"valid"| AV["(D) Completion, normalisation,<br/>Arithmetic Validation"]
  AV -->|"nothing to repair"| CLS
  AV -->|"repair needed"| CFG{"(D) Which repair steps<br/>are switched on?"}
  CFG -->|"1. none, or Repair Limit 0"| CLS
  CFG -->|"2. Blind Extractions only"| BE
  CFG -->|"3. Repair Attempts only"| TR
  CFG -->|"4. both"| BE
  subgraph RL["Repair Loop, one shared Repair Limit (D)"]
    BE["(L1) Blind Extraction"] --> SEL["(D) Validation and choice of<br/>one unique Candidate Value"]
    SEL -->|"none found, calls left"| BE
    SEL -->|"4. both: switching rule reached"| TR["(D) Choice of trigger"]
    TR --> RA["(L2) Repair Attempt"]
    RA --> ACC{"(D) Validation: is this<br/>trigger resolved and<br/>nothing made worse?"}
    ACC -->|"yes: becomes the current result"| MORE{"(D) Does the current result<br/>still need repair?"}
    ACC -->|"no: current result stays"| MORE
    MORE -->|"yes, calls left"| TR
  end
  SEL -->|"applied, or stopped"| CLS["(D) Change detection and<br/>Repair Classification"]
  TR -->|"no trigger"| CLS
  MORE -->|"no, or stopped"| CLS
  CLS --> OK["Extracted"]
  OK -.-> CAT["(L3) Categorization"]
  CAT -.-> PP["(D) Receipt checks and<br/>Posting Policy"]
  FAIL -.-> PP
  E1 -->|"no model call could start"| TECH["Technical error, no result:<br/>CallNotStarted, or the setup<br/>error of a repair call"]
  BE -->|"setup failure"| TECH
  RA -->|"setup failure"| TECH
```

The numbers 1 to 4 are the four repair configurations. "Stopped" means that the Repair Limit is used up, or that a call failed with an error that permits no Retry.

- **One trigger is not the whole Receipt.** A Repair Attempt is accepted for its own trigger, while other rules can still fail. Repair ends only when no failure needs repair, or when it is stopped.
- **`ExtractorFailure` is not a technical error.** An `ExtractorFailure` means that a model call was made and failed. A technical error means that a call could not start, so there is no result. If the First Extraction already has a failed call when a later one cannot start, it returns that last failure as `ExtractorFailure`.

| Step | Kind | Code | Status |
| --- | --- | --- | --- |
| Extraction | L1 | [signatures.py](../services/ai/src/receiptlens_ai/signatures.py), [vlm_extractor.py](../services/ai/src/receiptlens_ai/vlm_extractor.py) | Implemented |
| Retry and Fallback | D | [retry_fallback.py](../services/ai/src/receiptlens_ai/retry_fallback.py) | Implemented. The [policy](retry-fallback-policy.md) is Proposed, except its early end and last-failure rule (EXT-04): Approved, not merged |
| Boundary validation, completion | D | [extraction.py](../services/core/src/receiptlens_core/extraction.py) | Implemented (core: Shay, #17) |
| Normalisation, Arithmetic Validation | D | [arithmetic.py](../services/core/src/receiptlens_core/arithmetic.py) | Implemented (core: Shay, #17) |
| Repair Loop | D, calls L1 and L2 | [repair.py](../services/ai/src/receiptlens_ai/repair.py) | Implemented; some rules are Proposed (§6) |
| Repair Attempt | L2 | [signatures.py](../services/ai/src/receiptlens_ai/signatures.py) | Implemented |
| Categorization | L3 | Only the closed list, [expense_category.py](../services/core/src/receiptlens_core/expense_category.py) | Not built, so there is also nothing to integrate yet. Owner: Roni, [#20](https://github.com/tevel-schlez/ReceiptLens/issues/20) |
| Receipt checks, Posting Policy | D | [PR #26](https://github.com/tevel-schlez/ReceiptLens/pull/26), open | Not connected. Owner: Shay, [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17) |
| Worker, persistence, Ledger | D | None | Not built ([ADR 11](adr/0011-asynchronous-receipt-processing.md), [ADR 12](adr/0012-event-sourced-ledger.md)) |

## 2. Why the split falls here

A step is separate where its **evidence** or its **verification** changes.

- **Extraction is one call.** All Fields come from the same evidence, the image, and pass the same validation. Splitting it would add calls, and the parts could disagree because they came from different calls.
- **A Repair Attempt is separate from Extraction.** Its evidence changes: it also gets a trigger. Its own request type has no place for an earlier value, the target or the difference (REP-06).
- **A Blind Extraction is not a new step.** It is L1 again with the same request, so it cannot carry a hint (REP-03).
- **Categorization is separate.** It needs knowledge of what shops sell, not the image, and it is verified against a closed list and human labels, not by arithmetic.
- **Everything that can be computed is deterministic.** A check must not come from the system that it checks ([domain-model.md §7](domain-model.md#7-where-ai-is-and-is-not-used-domain-view)).

## 3. Contracts of the L steps

### L1: Extraction (First Extraction and Blind Extraction)

| | |
| --- | --- |
| **Signature** | `ExtractionSignature`: `image -> raw_extraction: RawExtraction` |
| **Input** | The image only. No label, earlier value or Rule Result |
| **Output** | Every Field of EXT-01, each `read` with its printed text, `not_printed` or `unreadable` |
| **On failure** | First Extraction: Retry, then Fallback, within the limits of the [policy](retry-fallback-policy.md). Blind Extraction: no Retry of its own; the call counts against the Repair Limit |

### L2: Repair Attempt

| | |
| --- | --- |
| **Signature** | `RepairSignature`: `image, trigger: RepairTrigger -> raw_extraction: RawExtraction` |
| **Input** | The image, and one trigger: a violated rule with the paths of its Fields, or one Unreadable Field |
| **Output** | A complete new extraction, under the same extraction rules as L1 |
| **On failure** | The current result stays, and the call counts (REP-12). An error that permits no Retry ends the Repair Loop (REP-13). There is no Fallback during repair ([ADR 17](adr/0017-shared-extractor-interface.md#open-questions), question 6, open) |

### Postconditions of L1 and L2

| Postcondition | How it is checked | Status |
| --- | --- | --- |
| **Vocabulary:** Field names and states come from closed lists. The model cannot return `not_extracted` or an unknown key | `validate_raw` | Implemented |
| **Completeness:** exactly the Declared Fields | `validate_raw` | Implemented |
| **Consistency:** text if and only if `read`, and never blank; Line Items if and only if `read` | `validate_raw` | Implemented |
| **Complete answer:** a cut-off answer is invalid, even if its JSON can be completed | Finish reason | Implemented |
| **Grounding:** every text with state `read` is printed on the image | **Not checked at run time** (below) | Known limitation |
| **Provenance:** extractor, model, prompt version, raw output, usage and latency | `Provenance` | Implemented; sampling parameters are not recorded |

**Known limitation: no grounding check at run time.** The W5 lab asks for grounding of quoted evidence. Here the evidence is an image, so there is no source text to compare a value with. The Signatures tell the model to copy and never to calculate or guess, but an instruction is not a check. Nothing below proves grounding:

- **Arithmetic Validation** shows only that amounts agree with each other. Invented amounts that agree would pass, and it never looks at the Merchant name, date or descriptions.
- **Candidate Values** must have been returned by a configured number of Extractions and are never calculated (REP-04). Several Extractions can still make the same mistake.
- **Labels** measure correctness offline, with Total Exact Match and Field-level F1, but not for a new Receipt.

### L3: Categorization (not built, owner: Roni)

There is no Signature yet, and this document does not define one. The requirements are CAT-01 to CAT-07 in [expense-categorization](../openspec/changes/receiptlens-core-flow/specs/expense-categorization/spec.md):

- **Input:** item descriptions with line amounts, and the Merchant name if known (CAT-04).
- **Vocabulary:** exactly one category from the closed list (CAT-01, CAT-02).
- **Grounding:** no requirement asks for quoted evidence. This is for the owner to decide.
- **On failure:** asked again within the configured tries, then no category, and the Receipt Needs Review with `no_category` (CAT-05).

### What changes between calls

| Call | What is different |
| --- | --- |
| Retry | Nothing in the request. It waits first after a timeout or a transient error |
| Fallback | The model |
| Blind Extraction | Nothing in the request |
| Repair Attempt | The trigger is added |

**Does a Retry change something, as the brief requires?** The answer depends on why the call is made:

- **Transport Retry** (timeout, connection, rate limit or server error): there is no usable answer to improve on. Sending the same request again is intended; the wait gives the provider time to recover.
- **Retry after a schema failure:** the model did answer, and the request is the same again, without the validation error. Only the later switch to a Fallback changes the model. **This does not clearly meet the requirement.**
- **Repair Attempt:** not a Retry. The answer was valid but its values fail a rule, and the request changes: it names the trigger.

**Open point.** The cache is off, which guarantees a new model invocation, not a different response. The code sets no sampling parameters, and the draft [contract](../eval/contract.yaml) has temperature 0, where the same response is more likely. This affects the Retry after a schema failure and Blind Extractions. The team has to settle it before live runs.

## 4. Validation at every boundary

| Boundary | What is validated | If it fails |
| --- | --- | --- |
| Configuration → component | Limits, model names, repair settings | Rejected before any call |
| Image → L1 | Request type and media type | Technical error; no call |
| Model answer → typed output | JSON structure, finish reason | `schema_invalid`; nothing from the answer is used |
| Typed output → core | `validate_raw`: the postconditions of §3 | `schema_invalid`; nothing from the answer is used |
| Raw → completed result | Exactly the undeclared Fields are Not Extracted | A defect in our code: technical error, never `schema_invalid` |
| Printed text → Amount | Supported number format | The Field becomes Unreadable |
| Amounts → Rule Results | Line Rule, Subtotal Rule, Total Rule, compared exactly | Repair starts if it can help (REP-01) |
| Repair Loop → L2 | Triggers hold valid Field paths and no values | Cannot be built, so no call |
| L1 or L2 → Repair Loop | The same schema and arithmetic checks, then the conditions for applying a repair | The repair is not applied; the current result stays |
| Component → caller | `validate_raw` again on the final result | A defect in our code: technical error |
| Result → L3 → Posting Policy | Closed category list; receipt checks | L3 is not built; the checks and the Posting Policy are not connected |

The core imports no LLM library, and a test enforces it. Arithmetic Validation never calls a model.

## 5. Degradation table

The type `ExtractorOutput = Extracted | ExtractorFailure` makes every caller handle both cases. *Which* path led to an `Extracted` is not in that type: it is in `PipelineResult` and in the audit file.

A Retry that succeeds gives the same result as *Full*; only the tries show it. The last column is what the requirements say. **The Posting Policy is not connected, so no part of it is tested end to end.**

| Mode | Trigger | What is produced | Consequence for the Receipt |
| --- | --- | --- | --- |
| **Full** | The primary model gives valid output that needs no repair | `Extracted` | The Posting Policy decides |
| **Fallback used** | The primary model fails, and the failure permits Fallback | `Extracted` with the Fallback's model name; the try has role `fallback` | Same rules. Repair calls use the model that answered |
| **Partly Unreadable** | Valid output with Unreadable Fields | `Extracted`; rules that need them are `uncheckable` | Repair may start. If a needed rule stays `uncheckable`: Needs Review |
| **Nothing to compare** | Neither a subtotal nor Line Items are printed | `Extracted`; Total Rule `not_applicable`; no repair call | Needs Review, `arithmetic_not_applicable` |
| **Repaired** | A repair is applied and the needed rules pass | `Extracted`, with Repair Classification and Repair Source | `two_rules`, `non_posted_field`: can be Auto-posted. `one_rule`, `several_fields`: `repaired_amount`. `risky`: `risky_repair` |
| **Not repaired** | Repair Limit used up, no trigger, or an error without Retry | `Extracted` with the current result, no classification | Needs Review with the remaining arithmetic reasons only (POL-07) |
| **Repair call failed** | Error, timeout or schema failure in a repair call | The typed failure, stored with the call; the result is unchanged | No Review Reason of its own (REP-12) |
| **Invalid output** | The last failure of the First Extraction is a schema failure | `ExtractorFailure("schema_invalid")` | Needs Review, `schema_invalid` |
| **Extraction failed** | The last failure is an error or a timeout | `ExtractorFailure("error")` or `("timeout")` | Needs Review, `extraction_failed` |
| **Call not started** | No call of the First Extraction could start (setup failure, no free worker), or a repair call has a setup failure | A technical error, not a result: `CallNotStarted`, or the setup error itself for a repair call | The evaluation run stops. Not built: a failed Delivery Attempt, then `processing_failed` |
| **No category** (not built) | No valid category after the configured tries | No Expense Category | Needs Review, `no_category` |

## 6. Repair Loop: what is decided

| Rule | Status |
| --- | --- |
| Shared Repair Limit; Blind Extractions before Repair Attempts; each can be switched off | Accepted ([ADR 3](adr/0003-repairing-a-failed-receipt.md), [ADR 11](adr/0011-asynchronous-receipt-processing.md)) |
| Outcome of a failed repair call, order of violated rules, no earlier values, no Blind Extraction with the Baseline, early stop (REP-13) | Approved, not merged ([PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23)). Implemented. ADR 17 is not updated yet |
| When a repair is accepted, moving to the next trigger, order of Unreadable Fields, no valid trigger | Proposed ([ADR 17](adr/0017-shared-extractor-interface.md#open-questions), question 3). A version is implemented for testing |
| Comparing amounts by value instead of printed text (REP-08) | Proposed in PR #23, not implemented. Today a correct repair can be rejected or classified too strictly because of a different spelling |
| Repair Limit value and switching rule | Open ([ADR 10](adr/0010-repair-limit.md)) |

## 7. Telemetry and evaluation

- **Spans** (Implemented): one span per model call, with model, tokens, cost and latency, inside a span for the extraction call with its type, index and outcome. Unknown usage is left out, never 0. Spans hold no receipt text, image, prompt or error message. **Not built:** exporting them, and the attribute names of [verifiability.md §7.3](verifiability.md#73-token-cost--latency-telemetry-ext-07-rep-10).
- **Evaluation Harness** (Implemented): [pipeline.py](../services/ai/src/receiptlens_ai/pipeline.py) runs through the unchanged [harness](../eval/README.md) in four configurations: no repair, Blind Extractions only, Repair Attempts only, both. An audit file keeps every call, Rule Result and applied change. A test confirms that no gold label reaches the model. No configuration has been run with a live model.

## 8. Before this is complete

| Item | Owner |
| --- | --- |
| Provider and model (ADR 9), then the first live `dev` run | Whole team |
| Sampling parameters: set them, record them, and decide what a Retry changes | Not assigned |
| Approval of the Proposed rules in §6 and of the Retry and Fallback Policy | Whole team |
| Connect the Posting Policy: pass on the Repair Classification and Repair Source, use one shared `RepairClassification`, and use the currency found on the Receipt. The component uses a configured currency (IDR) today | Shay and Tevel |
| Freeze the evaluation contract: it is `0.1-draft`, and the tag `m2-contract` does not exist | Aviel (#19) |
| Build the categorizer, then integrate it | Roni builds it; integration is not assigned |
| Hard deadline for repair calls | Not assigned |
| Stored results, and a Repair Limit that survives a restart (REP-11) | Not assigned |

## 9. Tests

All tests run offline. The modes of §5 are covered in [test_vlm_extractor_server.py](../services/ai/tests/test_vlm_extractor_server.py) (whole component), [test_vlm_extractor.py](../services/ai/tests/test_vlm_extractor.py) (repair) and [test_retry_fallback.py](../services/ai/tests/test_retry_fallback.py) (First Extraction). The deterministic core has its own tests in [services/core/tests](../services/core/tests). *No category* and the consequences in the last column of §5 are not covered here.
