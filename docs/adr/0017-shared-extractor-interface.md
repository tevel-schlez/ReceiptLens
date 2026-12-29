# ADR 17: Shared Extractor Interface

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-12-05 |
| Author | Tevel Schlezinger ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)) |
| Deciders | Whole team |
| Approval | Approved by the group on 2026-12-26. The [open questions](#open-questions) that are not marked as decided stay open. Questions 2 to 5 follow positions that Tevel formulated on 2026-12-28 with Roni's support; they are not part of that approval. |
| Depends on | [Asynchronous receipt processing ADR](0011-asynchronous-receipt-processing.md) (Accepted): the worker, Delivery Attempts, the shared Repair Limit and its reservation rows |
| Related | OpenSpec change [receiptlens-core-flow](../../openspec/changes/receiptlens-core-flow/): EXT-01 to EXT-07, VAL-07, VAL-08, VAL-12, POL-04, REP-01 to REP-03, REP-06, REP-10 to REP-12, ING-06. [ADR 2](0002-arithmetic-rules-and-posting-outcomes.md), [ADR 3](0003-repairing-a-failed-receipt.md), [ADR 4](0004-missing-or-invalid-dates.md), [ADR 9](0009-provider-and-model.md) and [ADR 10](0010-repair-limit.md). |

Terms follow [glossary.md](../glossary.md).

## Context

### What the course brief specifies

- **AI module (§1.1):** model inputs and outputs are typed and validated at the model boundary, with defined retry, fallback and degradation behaviour. Switching provider or model is a configuration change.
- **Baseline (§1.1, P1):** every project defines a Baseline. For ReceiptLens it is "Tesseract OCR + regex for total and date".
- **Architecture (P1):** "The baseline is a second implementation of the same extractor interface."
- **Domain core (§1.3):** no import dependency on any LLM SDK.

The brief does not say what the shared interface contains, how a partial result differs from a failure, or how the Baseline reports Fields it never reads.

### What the team documents say

- **Specs (PR #6, merged into this branch):**
  - EXT-02: values are copied as printed; normalisation is deterministic and happens later (VAL-02).
  - EXT-03: an absent value is Not Printed, Unreadable or Not Extracted, and deterministic code sets Not Extracted from each extractor's declared Fields.
  - EXT-04: output is validated against a typed schema; failures give `schema_invalid` or `extraction_failed`.
  - EXT-06: the VLM extractor and the Baseline take the same input and return the same output schema.
  - VAL-07 and VAL-08: Unreadable and Not Extracted make a rule `uncheckable`. VAL-08 lists the Fields that count as 0 when Not Printed; the total never does.
  - REP-06: a Repair Attempt gives the model the image and the violated rule, or the Unreadable Field, and never the number that would make the rule pass.
- **`design.md`:** a Blind Extraction reuses the normal extraction request; a Repair Attempt uses a separate request type with no field for a target value.
- **Async ADR (Accepted):**
  - The worker runs Extraction, schema validation, normalisation, Arithmetic Validation, the Repair Loop and categorization in its own process. The application layer runs the Posting Policy and persists the decision.
  - Each Receipt has one shared Repair Limit. The first Extraction is outside it. Every Repair Attempt consumes one call, and so does every Blind Extraction. Each repair call is reserved as a row before it is made, so job redelivery does not reset the count.
- **ADR 3 (Accepted, 2026-12-26):** Blind Extraction is adopted as an additional step that can be switched off. How a Repair Classification affects posting is decided (AP-8, group decision 2026-12-05).

### Forces

- The two extractors read different Fields. The Baseline must not look like a VLM that found nothing.
- A Field the extractor never inspected must never count as 0 in arithmetic, or a Receipt could pass a rule it was never checked against.
- Model output is untrusted. Text printed on a receipt is data.
- The worker must tell "the extractor read little" apart from "the extractor failed".
- The hook measures repair, so every repair call must be countable against the Repair Limit, and comparable across extractors.

## Decision

### 1. One basic operation

Every extractor implements one basic operation, `extract`. The worker calls it the same way for the VLM extractor and for the Baseline. The types below live in a contract module that imports no LLM SDK; the adapters that implement them live in the worker only.

```python
class Extractor(Protocol):
    descriptor: ExtractorDescriptor
    def extract(self, request: ExtractionRequest) -> ExtractorOutput: ...

class ExtractorDescriptor(BaseModel):
    extractor_id: str                   # e.g. "vlm:<provider>/<model>", "baseline:tesseract-regex"
    version: str                        # prompt version, or Tesseract build and regex-set version
    declared_fields: frozenset[FieldName]
    supports_repair_attempts: bool      # see §6

class ExtractionRequest(BaseModel):
    image: bytes                        # the original bytes from the object store, unchanged
    media_type: Literal["image/jpeg", "image/png"]
```

`FieldName` is one of the top-level Fields of EXT-01: `merchant_name`, `receipt_date`, `currency_marker`, `line_items`, `subtotal`, `discount`, `tax`, `service_charge`, `other_charge`, `printed_rounding`, `total`. Line Items are declared as one group: an extractor that declares `line_items` reads every Field of each Line Item.

The request carries **only the image**. It has no field for earlier values, Rule Results, review reasons or other Receipt data, so a call to `extract` cannot pass them to the model.

### 2. Two schemas: raw output and completed result

The extractor's output and the result that validation uses are two different schemas, checked at two different points.

**Raw output: what the extractor returns.** It holds only the extractor's declared Fields, and its states exclude Not Extracted:

```python
class RawState(StrEnum):
    READ = "read"
    NOT_PRINTED = "not_printed"
    UNREADABLE = "unreadable"

class RawValue(BaseModel):
    state: RawState
    text: str | None                    # as printed (EXT-02); present, and not blank, if and only if state == READ

class RawLineItem(BaseModel):           # description, quantity, unit_price, line_discount, line_amount: RawValue
    ...                                 # is_sub_item, is_voided: bool

class RawLineItems(BaseModel):
    state: RawState
    items: list[RawLineItem]            # at least one item if and only if state == READ

class RawExtraction(BaseModel, extra="forbid"):
    merchant_name: RawValue | None = None   # None: the Field is absent from the raw output
    receipt_date: RawValue | None = None
    ...                                     # one optional slot per FieldName
    line_items: RawLineItems | None = None
    total: RawValue | None = None
```

**Completed result: what validation, repair and posting use.** It has a slot for every Field, whichever extractor produced it, and its states include Not Extracted:

```python
class FieldState(StrEnum):
    READ = "read"
    NOT_PRINTED = "not_printed"
    UNREADABLE = "unreadable"
    NOT_EXTRACTED = "not_extracted"

class FieldValue(BaseModel):
    state: FieldState
    text: str | None                    # present if and only if state == READ

class LineItems(BaseModel):
    state: FieldState
    items: list[LineItem]               # at least one item if and only if state == READ

class ExtractionResult(BaseModel):      # every FieldName is required
    merchant_name: FieldValue
    receipt_date: FieldValue
    ...
    line_items: LineItems
    total: FieldValue
```

`line_items` has a state of its own, so "this extractor did not read Line Items" is never written as an empty list.

**Step 1: boundary validation, in the adapter.** Every adapter passes its raw model or OCR output to one shared, deterministic function, `validate_raw(raw, descriptor)`. It succeeds only if:

- the output parses as `RawExtraction`, with no unknown keys;
- the set of Fields present is exactly `declared_fields`: no declared Field is missing, and no undeclared Field is present;
- no state is `not_extracted` (the raw state type has no such value);
- `text` is present and not blank for `read`, and absent for every other state, and `items` is non-empty for `read` and only for `read`.

If any check fails, the adapter returns `ExtractorFailure(kind="schema_invalid")` (§3). This is the model boundary of EXT-04.

**Step 2: deterministic completion, in the worker.** `complete(raw, descriptor)` builds the `ExtractionResult`. It copies every declared Field unchanged and sets every undeclared Field to Not Extracted, with no `text` and, for `line_items`, no items. Only this function ever writes `not_extracted`.

**Step 3: validation of the completed result, in the worker.** The `ExtractionResult` is validated against its schema, and against one invariant: a Field is Not Extracted if and only if it is not in `declared_fields`. Steps 1 and 2 guarantee this, so a failure here is a defect in our code, not in model output. It is raised as a technical error, which fails the Delivery Attempt (Async ADR §5, eventually `processing_failed`). It is never reported as `schema_invalid`.

Only a completed result that passes step 3 reaches normalisation.

### 3. Result or failure

```python
ExtractorOutput = Extracted | ExtractorFailure

class Extracted(BaseModel):
    raw: RawExtraction                  # passed step 1
    provenance: Provenance

class ExtractorFailure(BaseModel):
    kind: Literal["error", "timeout", "schema_invalid"]
    detail: str
    provenance: Provenance
```

`Provenance` holds the extractor id and version, model, prompt version, raw output, token counts, cost and latency (EXT-07). Raw output is kept for failures too. For the Baseline, tokens and cost are 0.

| Output of one call | Meaning |
| --- | --- |
| `Extracted`, any mix of states | **Usable result**, even if most Fields are Not Printed or Unreadable. It is completed (§2) and continues. It is never turned into a failure. |
| `ExtractorFailure("schema_invalid")` | The raw output failed step 1. No Field from it is used. |
| `ExtractorFailure("error")` or `("timeout")` | The extractor ran and reported an error, or did not answer in time. |
| No output: the worker stops, or storage fails | Not an extractor outcome. A failed Delivery Attempt, handled by the Async ADR (ING-06, `processing_failed`). |

What the worker does after a failure depends on whether the call was part of the first Extraction or a repair call (§7).

### 4. What happens outside the extractor

The extractor returns what it reads, as printed. It never sees the Ledger, a Receipt Status or another extractor's output (EXT-05). Everything after it is outside the `Extractor` interface:

| Step | Where | Kind |
| --- | --- | --- |
| Completion with Not Extracted (§2) | Worker | Deterministic |
| Normalisation (VAL-02 to VAL-06) and Arithmetic Validation (VAL-07 to VAL-13) | Worker, calling pure domain functions | Deterministic, no model call |
| Repair control: when repair starts (REP-01), which trigger a Repair Attempt names (REP-06), the Repair Limit, change detection (REP-07) and classification (REP-08) | Worker | Deterministic. The repair calls it makes go through the extractor (§6). |
| Categorization: assigning Expense Categories | Worker, behind its own categorizer interface | **AI (LLM)**, a separate model call. Its output is untrusted and validated at its own boundary. Not part of the extractor. |
| Posting Policy and the Ledger write | Application layer | Deterministic, no model call |

### 5. Field states

| State | Meaning | Set by | In validation |
| --- | --- | --- | --- |
| Read | A value was read; `text` holds it as printed | Extractor | Normalised (VAL-02). An Amount that cannot be normalised becomes Unreadable. |
| Not Printed | The Field is not on the receipt | Extractor | Counts as 0 **only** for the Fields VAL-08 lists: discount, tax, service charge, other charge, printed rounding and line amount. Every other Field follows its own rule: a Not Printed subtotal makes the Total Rule use the sum of line amounts (VAL-12); a Not Printed date makes the posting Undated (ADR 4); a Not Printed total is never 0 and gives `missing_total` (VAL-08). |
| Unreadable | The Field is on the receipt, the extractor tried, and could not read it. Also a declared Field the Baseline does not find (below). | Extractor | A rule that needs it is `uncheckable` |
| Not Extracted | The extractor does not declare this Field, so it never tries to read it | **Deterministic code** (§2, step 2) | Like Unreadable: a rule that needs it is `uncheckable`. Never 0. Field-level F1 counts it as a miss. |

| Extractor | `declared_fields` |
| --- | --- |
| VLM extractor | Every Field in EXT-01 |
| Baseline (Tesseract + regex) | `total`, `receipt_date` (the brief: "regex for total and date") |

**A declared Field the Baseline does not find.** A regular expression cannot tell "not printed" from "printed but could not be read". The Baseline reports a declared Field it does not find as **Unreadable**, never Not Printed (group decision 2026-12-05; EXT-03 "Baseline does not find a declared Field"). The glossary entry for Unreadable states this case.

#### Example: one Baseline result

The receipt prints two Line Items, a subtotal of 45.000, tax of 4.500 and a total of `Rp 49.500`. The Baseline finds the total and the date.

**Step 1: boundary validation.** The Baseline's raw output:

```json
{
  "total":        {"state": "read", "text": "Rp 49.500"},
  "receipt_date": {"state": "read", "text": "03/04/2026"}
}
```

The Fields present are exactly `{total, receipt_date}`, no state is `not_extracted`, and both `read` values have text. Step 1 passes, and the adapter returns `Extracted`.

Counter-examples that fail step 1 and give `ExtractorFailure("schema_invalid")`:

- the output also contains `"subtotal": {"state": "read", "text": "45.000"}`: an undeclared Field;
- the output contains only `total`: the declared Field `receipt_date` is missing;
- the output contains `"line_items": {"state": "not_extracted", "items": []}`: an undeclared Field, and a state that raw output cannot hold.

**Step 2: completion.**

| Field | Raw output | Completed result |
| --- | --- | --- |
| `total` | Read, `Rp 49.500` | Read, `Rp 49.500` |
| `receipt_date` | Read, `03/04/2026` | Read, `03/04/2026` |
| `line_items` | absent | **Not Extracted**, no items. Not an empty list. |
| `subtotal`, `discount`, `tax`, `service_charge`, `other_charge`, `printed_rounding` | absent | Not Extracted |
| `merchant_name`, `currency_marker` | absent | Not Extracted |

**Step 3** passes: exactly the undeclared Fields are Not Extracted.

**Arithmetic Validation of this result:**

- **Line Rule:** `uncheckable`. No Line Item is known.
- **Subtotal Rule:** `uncheckable`. The line amounts are Not Extracted and never count as 0 (VAL-08 "Line Items Not Extracted").
- **Total Rule:** `uncheckable`. It needs the subtotal or the line sum, and neither is known. Tax is Not Extracted, not 0.

For **this result**, the Receipt Needs Review with reason `arithmetic_uncheckable` (POL-04). Other Baseline results get the reason that applies to them. For example:

- If no total is found, the total is Unreadable and the reason is `missing_total` (VAL-08 "Missing total").
- If the raw output fails step 1, the reason is `schema_invalid`.
- If Tesseract fails or times out on every try, the reason is `extraction_failed` (EXT-04).

### 6. Repair is a separate capability

**Feedback-guided Repair Attempts** use a second operation. An extractor offers it only if it sets `supports_repair_attempts`:

```python
class RepairCapableExtractor(Extractor, Protocol):
    def repair(self, request: RepairRequest) -> ExtractorOutput: ...

class ViolatedRule(BaseModel):
    kind: Literal["violated_rule"]
    rule: Literal["line_rule", "subtotal_rule", "total_rule"]
    line_index: int | None              # 0 or more; required for the Line Rule, absent for the other rules
    fields_involved: list[FieldPath]    # at least one; paths only, e.g. "subtotal", "line_items[2].line_amount"
                                        # for the Line Rule, only Fields of the line that line_index names

class UnreadableField(BaseModel):
    kind: Literal["unreadable_field"]
    field: FieldPath                    # an Unreadable Field that a needed rule depends on

RepairTrigger = Annotated[ViolatedRule | UnreadableField, Discriminator("kind")]

class RepairRequest(BaseModel):
    image: bytes
    media_type: Literal["image/jpeg", "image/png"]
    trigger: RepairTrigger
```

- **Both triggers of REP-06 are explicit.** A Repair Attempt names either a violated rule or an Unreadable Field.
- **No numbers.** `RepairRequest` holds Field paths, never Field values. It cannot hold the number that would make the rule pass, or the difference (REP-06). It does not hold the earlier extracted values either, because for the Subtotal Rule the sum of the earlier line amounts is the target (Tevel's position with Roni's support, 2026-12-28; whole-team approval is not documented, [Open Questions](#open-questions), item 4).
- **Which violated rule is named** (Tevel's position with Roni's support, 2026-12-28; whole-team approval is not documented, [Open Questions](#open-questions), item 3). The order is bottom-up: Line Rule, then Subtotal Rule, then Total Rule. When several lines fail the Line Rule, the one with the lowest `line_index` is named first, which is receipt order. After an accepted repair, Arithmetic Validation runs again before another trigger is selected. The cases this order does not cover are open and listed in item 3.
- **A Not Extracted Field is never a trigger.** The extractor did not declare it, so asking again cannot change it.
- `repair` returns the same `ExtractorOutput`. Its raw output goes through the same steps 1 to 3 (§2) and the same Arithmetic Validation as the output of `extract`.
- **The Baseline does not support Repair Attempts**, and does not need to: regular expressions cannot act on feedback. When the configured extractor does not support them, the worker makes no Repair Attempt. The Receipt reaches the Posting Policy with its current Rule Results, as if Repair Attempts were switched off.

**Blind Extraction (ADR 3) needs no new operation.** A Blind Extraction calls `extract` with the same `ExtractionRequest` as the first Extraction: the image only, with no earlier values and no rule feedback, because the request type has no field for them (REP-03). The worker records it as a Blind Extraction in its provenance and in its repair row; the extractor cannot tell it apart from a first Extraction.

**The Baseline makes no Blind Extraction** (Tevel's position with Roni's support, 2026-12-28; whole-team approval is not documented, [Open Questions](#open-questions), item 5). It is deterministic: the same image and configuration give the same output, so repeating it does not justify using the Repair Limit. Because it does not support Repair Attempts either, no repair call is made with the Baseline.

### 7. Counting calls against the Repair Limit

The Repair Limit is the shared per-Receipt limit approved in the Async ADR §6. This ADR does not change it. It states which extractor calls count.

**The first Extraction is outside the Repair Limit, including its tries.** The first Extraction may call `extract` up to the configured number of tries after an error, a timeout or a schema failure, plus any configured fallback (EXT-04). These tries are bounded by that configuration, not by the Repair Limit. If they are all used up:

- after a schema failure: review reason `schema_invalid`;
- after an error or timeout: review reason `extraction_failed`.

**Proposed addition, pending team approval** ([Retry and Fallback Policy](../retry-fallback-policy.md)): the first Extraction ends early when a failure permits neither a further try nor the fallback. If it ends without valid output after at least one model call has failed, the last actual failure decides the review reason, by the same two cases.

**Every repair call counts, whatever its outcome (REP-12).** This follows from the approved shared Repair Limit. Every model call made for a Repair Attempt, or for a Blind Extraction, consumes one call from the Repair Limit. This includes a call that times out, returns an error or fails schema validation. Repeating such a call is another Repair Attempt (or Blind Extraction) and consumes another call. Repair calls have no separate try count: the Repair Limit is their only bound.

| Call | Operation | Consumes the Repair Limit? |
| --- | --- | --- |
| First Extraction, first try | `extract` | No |
| First Extraction, a further try after an error, timeout or schema failure | `extract` | No |
| Blind Extraction, whatever its outcome | `extract` | Yes, one call each |
| Repair Attempt, whatever its outcome | `repair` | Yes, one call each |
| Repeat of a Blind Extraction or Repair Attempt after a timeout or schema failure | `extract` or `repair` | Yes, one more call |

A failed repair call is stored with its failure and provenance (REP-10), and no Field from its output is used.

**Outcome of a failed repair call** (Tevel's position with Roni's support, 2026-12-28; whole-team approval is not documented, [Open Questions](#open-questions), item 2):

- The Receipt's current extraction result and its Rule Results stay unchanged. That result is schema-valid. A schema-valid Extraction that was stored but not applied, such as a Blind Extraction that led to no change, does not replace it.
- Further repair calls may follow, within the remaining Repair Limit and the applicable repair policy. If the Repair Limit is used up, the Posting Policy decides on the current Rule Results.
- A failed repair call does not by itself give a review reason, and does not fail the Delivery Attempt.

**A failed call and a failed Receipt are different things.** A repair call can still return `ExtractorFailure(kind="schema_invalid")`, `"error"` or `"timeout"` (§3), and that typed failure is stored. The review reasons `schema_invalid` and `extraction_failed` are outcomes of the whole Receipt, and only the first Extraction can give them (EXT-04).

**Redelivery does not reset the count.** Each repair call, including each repeat, is reserved as its own row before the call is made (Async ADR §6). A row left `started` by a crash still counts. On redelivery the worker reuses the stored first Extraction and makes only the repair calls that the Repair Limit still allows. An interrupted first Extraction is made again, and it is still outside the Repair Limit.

## Alternatives Considered

All alternatives in this section were documented before 2026-12-29. The agent added none.

| Option | Why not chosen |
| --- | --- |
| **One schema for raw output and completed result, with every Field required** | The Baseline would have to emit slots for Fields it never reads, and then choose a state for them, which is exactly what deterministic code should decide. |
| **Raw output may include undeclared Fields, which completion overwrites** | A model could return values we silently discard. Rejecting them makes the declaration a checked contract. |
| **Nullable values instead of Field states** | `null` merges Not Printed, Unreadable and Not Extracted, which lead to different Rule Results. |
| **Baseline returns an empty Line Item list** | An empty list reads as "no Line Items printed", so the line sum would be 0 and a rule could pass on Fields that were never read. |
| **Baseline marks undeclared Fields Unreadable** | Describes the image wrongly ("printed but could not be read") and inflates `unreadable_line_amount`. |
| **The extractor sets Not Extracted itself** | A model could hide Fields it should have read. |
| **Baseline reports a missed match as Not Printed** | A missed tax or discount would count as 0. |
| **One operation with optional feedback fields** | A Blind Extraction could carry Rule Results by mistake, and the Baseline would have to accept feedback it cannot use. |
| **`RepairRequest` with only a violated rule** | REP-06 also allows an Unreadable Field as the trigger. |
| **Every extractor must support Repair Attempts** | The Baseline cannot use feedback, so it would fake support or fail. |
| **Failed repair calls do not count, or get their own try count** | A Receipt whose repair calls keep timing out would make more model calls than the Repair Limit allows. |
| **Normalise amounts inside the extractor** | Moves deterministic work to the untrusted side and makes the two extractors disagree on parsing (EXT-02, AGENTS.md). |
| **Treat a mostly empty result as `extraction_failed`** | Hides what was read. A partial result is still evidence. |

## Switching Conditions

**Approval:** drafted by the agent and approved by Tevel on 2026-12-29. Not a group decision. A condition below is a reason to reconsider the decision. It does not change it: a change needs its own decision and, where behaviour changes, an OpenSpec change.

- **Request and result types:** reconsider them when an approved requirement needs data that they cannot hold. An `ExtractionRequest` still carries no feedback, and a `RepairRequest` still has no place for the target value or the arithmetic difference (REP-03, REP-06).
- **Output schema and recovery strategy:** reconsider the schema, or the tries and fallback of the first Extraction, when `dev` runs show that `schema_invalid` is a leading cause of Needs Review. Complete validation at the deterministic boundary stays (EXT-04): output that fails it is never used, not even in part.

## Consequences

### Positive

- The worker, validation, posting and review code are the same for both extractors; switching is configuration (EXT-06).
- A Field that was never inspected can never make a rule pass.
- `schema_invalid` (model output), a technical error in completion (our code) and a partial but usable result are separate, countable outcomes.
- Neither a Blind Extraction nor a Repair Attempt can carry a target value, because their request types have no place for it.
- The total number of repair model calls per Receipt never exceeds the Repair Limit, whatever the calls return and however often the job is redelivered.

### Negative

- Under the current POL-04, no Baseline result is eligible for Auto-posted: the Subtotal Rule needs Line Items, which the Baseline never reads. The Baseline is compared with the VLM on field-level F1 and total exact match, not on Auto-post Coverage.
- The Baseline's Unreadable count is not comparable with the VLM's, because it includes Fields that may not be printed.
- Two schemas and two operations instead of one, and a capability flag the worker must check.
- A repair call that times out consumes one call from the Repair Limit and adds its wait to the Receipt's processing latency. Its tokens and cost are recorded as the provider reports them for that call (EXT-07). If the provider reports no usage for a timed-out call, they are recorded as unknown, not as 0.

## Open Questions

1. **Baseline misses and the Unreadable definition. Decided** (group decision 2026-12-05): the Baseline reports a declared Field it does not find as Unreadable (§5, EXT-03), and the glossary entry for Unreadable states this case. The item stays in the list so that items 2 to 8 keep their numbers.
2. **Outcome of a failed repair call. Pending team approval** (Tevel's position with Roni's support, 2026-12-28; whole-team approval is not documented): this follows the proposal of this ADR (§7, REP-12). The call counts against the Repair Limit, its Fields are discarded, and the current extraction result and Rule Results stay unchanged. It gives no review reason of its own and does not fail the Delivery Attempt. The review reasons `schema_invalid` and `extraction_failed` of EXT-04 apply to the first Extraction only.
3. **Which trigger when several apply. Pending team approval** (Tevel's position with Roni's support, 2026-12-28; whole-team approval is not documented): among violated rules, the order is Line Rule, Subtotal Rule, Total Rule, and failing lines are taken in receipt order, from the lowest line index. Arithmetic Validation runs again after an accepted repair, before another trigger is selected (§6, REP-06). Still open:
   - when a repair counts as accepted, including one that is only partially successful;
   - what happens when the same trigger fails repeatedly;
   - the priority among Unreadable Fields, and between Unreadable Fields and violated rules;
   - what happens when no valid trigger exists, for example when a subtotal is printed without Line Items (VAL-11), so that a rule is `uncheckable` but no rule is violated and no Field is Unreadable.

   **Tevel's proposals of 2026-12-29 for these four cases, pending team approval.** They change no requirement until the team approves them.

   - **Accepting a repair.** A Repair Attempt is accepted only when its output passes schema validation, the targeted failure is resolved, no arithmetic rule that passed before regresses, no Field that was read before becomes missing or Unreadable, and the existing restrictions on changes are respected. A result that is not accepted does not replace the current extraction result, and its call still counts against the Repair Limit. Rules that pass do not prove that the values are correct, so the Repair Classification (REP-08) and the Posting Policy still apply.
   - **Repeated failure of the same trigger.** After an attempt that does not resolve its trigger, the next eligible trigger is named, so that one failure does not use up the whole Repair Limit. When a round over the triggers is complete, unresolved triggers may be named again if the Repair Limit permits. Each round keeps the bottom-up order. After every accepted repair, Arithmetic Validation runs again, and only triggers that are still relevant are considered. This decides neither the Repair Limit value nor the switching rule (ADR 10).
   - **Priority of Unreadable Fields.** One bottom-up order covers both kinds of trigger: the Line Rule by line index, then the Subtotal Rule, then the Total Rule. A rule that passes is skipped. A violated rule gives a `ViolatedRule` trigger. When an Unreadable Field prevents the check of a rule and is a valid trigger, it gives an `UnreadableField` trigger. Several such Fields are taken in a deterministic order. Fields that no arithmetic rule uses, such as the Merchant name or the receipt date, are not triggers.
   - **No valid trigger.** No trigger or missing value is made up, no Repair Attempt is made, and nothing is consumed from the Repair Limit. The current extraction result and Rule Results stay, and the Posting Policy decides when repair ends. Whether a further Blind Extraction is made follows ADR 10.

   **To settle together with these proposals:**

   - **Conflict with REP-06.** REP-06 always names the *first* violated rule. After an attempt that does not resolve it, that is the same rule again. Moving on to the next trigger therefore needs a change of REP-06.
   - **Overlap with `risky`.** REP-08 and ADR 3 classify a repair that removes a line or changes a Field to Not Printed as `risky`. Under the first proposal, a Repair Attempt that changes a read Field to Not Printed is not accepted, so it is never classified. Whether a removed line also counts as missing information is not stated.
   - **"Resolved" and "regress".** For an Unreadable Field, is the trigger resolved when the Field is read, or only when the rule passes? Does a rule that changes from `pass` to `uncheckable` or `not_applicable` regress?
   - **"Before".** Acceptance would compare with the current extraction result, while REP-07 compares with the First Extraction for the classification.
   - **Order of several Unreadable Fields** that prevent the same rule. The order itself is not proposed. One candidate is the order of the Fields in EXT-01.
   - **Unreadable quantity or unit price.** By itself it does not start repair (REP-01). When repair started for another reason, does it still become a trigger?
   - **Rounds.** Does an accepted repair start a new round, or does the current one continue?
   - **Asking again.** A repeated `RepairRequest` is identical, because it holds no earlier values. With the temperature of 0 in the draft [contract](../../eval/contract.yaml), the answer may be the same.
4. **Earlier values in a Repair Attempt. Pending team approval** (Tevel's position with Roni's support, 2026-12-28; whole-team approval is not documented): a `RepairRequest` does not include the model's own earlier values for the Fields involved, because they can reveal the target. The target value and the difference stay withheld (§6, REP-06); withholding the target value was already accepted with ADR 3 on 2026-12-26. The glossary example of a Repair Attempt has been changed to match REP-06.
5. **Blind Extraction with a deterministic extractor. Pending team approval** (Tevel's position with Roni's support, 2026-12-28; whole-team approval is not documented): no Blind Extraction is made with the Baseline (§6, REP-03). It would return the same output every time and still consume the Repair Limit.
6. **The Baseline as fallback, and fallback during repair.** EXT-04 allows a configured fallback after errors, timeouts and schema failures. Should the Baseline be allowed as the fallback of the first Extraction, and is any fallback used for repair calls? A Receipt would then mix extractors with different declared Fields (ADR 9).
7. **Unchanged open decisions.** The rule for switching from Blind Extractions to Repair Attempts, and the Repair Limit value (ADR 10). Provider, model and fallback choice (ADR 9). Adopting Blind Extraction is decided (ADR 3, accepted 2026-12-26).
8. **A receipt that prints no Line Items** (ADR 2). **Decided** in [ADR 2, additions 2 and 3](0002-arithmetic-rules-and-posting-outcomes.md#additions-of-2026-12-25) (Shay, 2026-12-25; approved by the group on 2026-12-26). This ADR represents it as `line_items` Not Printed with no items.
   - With a printed subtotal, the Subtotal Rule gives `uncheckable` (addition 2, VAL-11). Test: `test_val_11_no_line_items_printed`.
   - Without a printed subtotal, the Total Rule gives `not_applicable` (addition 3, VAL-12), unless VAL-08 makes it `uncheckable`. Tests: `test_val_12_neither_a_subtotal_nor_line_items_printed`, `test_val_12_an_unknown_value_is_uncheckable_also_without_a_subtotal_and_line_items` and `test_val_08_a_total_that_is_not_printed_is_uncheckable_also_without_a_subtotal_and_line_items`.
   - In both cases the Receipt Needs Review (POL-04). The tests, in [test_arithmetic.py](../../services/core/tests/test_arithmetic.py), cover the Rule Results. The Posting Policy is not implemented yet, so no test covers its review reasons.

   (Category Allocations, ADR 1, were not adopted: group decision 2026-12-05.)

## References

- [P1 ReceiptLens project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)
- [Asynchronous receipt processing ADR](0011-asynchronous-receipt-processing.md) (Accepted): [§1](0011-asynchronous-receipt-processing.md#1-units-and-responsibilities), [§5](0011-asynchronous-receipt-processing.md#5-failed-delivery-attempts), [§6](0011-asynchronous-receipt-processing.md#6-repair-limit-across-delivery-attempts)
- [ADR index](README.md): [ADR 2](0002-arithmetic-rules-and-posting-outcomes.md), [ADR 3](0003-repairing-a-failed-receipt.md), [ADR 4](0004-missing-or-invalid-dates.md), [ADR 9](0009-provider-and-model.md), [ADR 10](0010-repair-limit.md)
- OpenSpec: [receipt-extraction](../../openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md), [receipt-validation](../../openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md), [extraction-repair](../../openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md), [posting-policy](../../openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md), [receipt-ingestion](../../openspec/changes/receiptlens-core-flow/specs/receipt-ingestion/spec.md), [design.md](../../openspec/changes/receiptlens-core-flow/design.md)
- [domain-model.md](../domain-model.md) §6 and §7; [glossary.md](../glossary.md): Extraction, Field, Not Printed, Unreadable, Not Extracted, Baseline, Blind Extraction, Repair Attempt, Repair Limit
