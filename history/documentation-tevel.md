  ⎿  Referenced file ../../../.claude/projects/-home-tevel-projects-software-eng
     ineering-with-llms-llms-project/6fc8693f-e50f-4ca3-a7ed-1d36c9bf67d2/tool-r
     esults/b2o7m3jsg.txt
  ⎿  Referenced file ../../../.claude/projects/-home-tevel-projects-software-eng
     ineering-with-llms-llms-project/6fc8693f-e50f-4ca3-a7ed-1d36c9bf67d2/tool-r
     esults/bz3xy5w88.txt
  ⎿  Referenced file ../../../.claude/projects/-home-tevel-projects-software-eng
     ineering-with-llms-llms-project/6fc8693f-e50f-4ca3-a7ed-1d36c9bf67d2/tool-r
     esults/b0jxhy3h8.txt
  ⎿  Referenced file ../../../.claude/projects/-home-tevel-projects-software-eng
     ineering-with-llms-llms-project/6fc8693f-e50f-4ca3-a7ed-1d36c9bf67d2/tool-r
     esults/b9qesshlm.txt
  ⎿  Referenced file ../../../.claude/projects/-home-tevel-projects-software-eng
     ineering-with-llms-llms-project/6fc8693f-e50f-4ca3-a7ed-1d36c9bf67d2/tool-r
     esults/bkfntc3ep.txt

● The setup-error test is confirmed, and all four clarifications are in the
  plan. I'll write the five files, run the checks and show the full diff once
  the team accepts ADR 18. · summary

● Approved Claude's plan
  ⎿  Plan saved to: ~/.claude/plans/goofy-stargazing-starlight-of-6fc8693f-e50f-
     4ca3-a7ed-1d36c9bf67d2.md · /plan to edit
     Plan: AI Decomposition deliverables (M2, #18)

     Context

     M2 requires docs/m2-decomposition.md (deliverables 6 and 7) and a
     decomposition ADR (deliverable 3). Neither exists on any branch. The local
     course folders do not hold the brief or the lab, but both are in the public
     course repository, and I read them there:
     M2 brief
     (https://github.com/melhadad/llm-se-2027/blob/main/M2/milestone_2.md)
     (§3.1, §3.2, §4.1) and W5 lab, Part 1
     (https://github.com/melhadad/llm-se-2027/blob/main/W5/lab.md), with the
     lecture note it cites (§3.2, §6, §7). No structure was invented.

     The drafts describe the code at 2a3cf68. Checked today: 684 tests pass,
     pyright 0 errors.

     Approved scope (your message of 2026-12-30)

     ┌───────────────────────────────────┬─────────────────────────────────┐
     │               File                │             Change              │
     ├───────────────────────────────────┼─────────────────────────────────┤
     │ docs/m2-decomposition.md          │ New, Draft 1 with your          │
     │                                   │ corrections                     │
     ├───────────────────────────────────┼─────────────────────────────────┤
     │ docs/adr/0018-ai-decomposition.md │ New, Draft 2 with your          │
     │                                   │ corrections                     │
     ├───────────────────────────────────┼─────────────────────────────────┤
     │ docs/adr/README.md (A)            │ ADR 18 row; "9 to 17" becomes   │
     │                                   │ "9 to 18" in the Owners line    │
     ├───────────────────────────────────┼─────────────────────────────────┤
     │                                   │ Remove only the last item of    │
     │ docs/retry-fallback-policy.md (C) │ §10 (harness integration and    │
     │                                   │ usage aggregation)              │
     ├───────────────────────────────────┼─────────────────────────────────┤
     │                                   │ One new entry at the end of the │
     │ docs/journal.md (D)               │  session. Existing entries stay │
     │                                   │  untouched; Reflection is left  │
     │                                   │ for you                         │
     └───────────────────────────────────┴─────────────────────────────────┘

     Nothing else is changed, staged, committed or pushed.

     ADR index row:

     ▎ | ADR 18 | Decomposition of the AI component (0018-ai-decomposition.md) |
     ▎ Proposed (2026-12-30) | Tevel Schlezinger | Three LLM/VLM steps
     ▎ (Extraction, Repair Attempt, categorization); every other step is
     ▎ deterministic. Tevel's positions, pending whole-team approval. |

     Not applied (B): glossary proposal for Roni. Issue #20 assigns the glossary
     to Roni; .github/CODEOWNERS still names Shay.

     ▎ Degraded Mode
     ▎
     ▎ Status: Proposed, pending team decision.
     ▎ Definition: A defined way in which the AI component ends when the First
     ▎ Extraction with the primary model does not by itself give a complete
     ▎ result that passes the needed rules. It is either recovered (a Retry, a
     ▎ Fallback or a repair gave a usable result) or unsuccessful (no usable
     ▎ result, or one that still does not pass).
     ▎ Not to be confused with: Review Reason: says why a Receipt Needs Review.
     ▎ A recovered Degraded Mode can still end in Auto-posted.
     ▎ processing_failed: a technical failure outside the AI component.
     ▎ Avoid: error state, partial failure
     ▎ Code name: TBD (today spread over ExtractorOutput, ExtractionTry and
     ▎ RepairLoopResult)
     ▎ Example: Recovered: the primary model times out and the Fallback answers.
     ▎ Unsuccessful: every permitted call times out, so the Receipt Needs
     ▎ Review with extraction_failed.
     ▎ Related: [[Fallback]], [[Retry]], [[Repair Loop]], [[Review Reason]]

     Checked for your corrections

     - Categorizer: no implementation on any pushed branch, including Roni's
       (m1_feedback_fixes, f062d3f). Only the closed list exists, in core.
       Unpushed work cannot be seen.
     - Contract: 0.1-draft on main, and no m2-contract tag. Not frozen.

     ---

     Draft 1: docs/m2-decomposition.md

     # AI Component: Decomposition and Contracts (M2)

     Issue [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18).
     Structure: [M2
     brief](https://github.com/melhadad/llm-se-2027/blob/main/M2/milestone_2.md)
     §4.1 and [W5
     lab](https://github.com/melhadad/llm-se-2027/blob/main/W5/lab.md), Part 1.
     Terms follow [glossary.md](glossary.md). The decision and its alternatives
     are in [ADR 18](adr/0018-ai-decomposition.md).

     **Status labels**, as of 2026-12-30, code at `2a3cf68`:

     | Label | Meaning |
     | --- | --- |
     | **Implemented** | In `services/`, with offline tests that use a stub
     model or a local fake server |
     | **Approved, not merged** | Approved by the whole team, but the text is
     only on an open PR branch |
     | **Proposed** | Waiting for team approval, even if code for it exists |
     | **Not connected** | Built by another member on an open PR, and not
     integrated here |
     | **Not built** | No implementation on any pushed branch |

     No live model has been called. No provider or model is selected ([ADR
     9](adr/0009-provider-and-model.md)), and the Repair Limit is not decided
     ([ADR 10](adr/0010-repair-limit.md)).

     ## 1. Steps

     **(D)** is deterministic and **(L)** calls an LLM or VLM. Dashed arrows are
     not integrated yet.

     ```mermaid
     flowchart TD
       IMG["Receipt image"] --> E1
       subgraph FE["First Extraction, controlled by Retry and Fallback (D)"]
         E1["(L1) Extraction"] --> V1["(D) Boundary validation"]
         V1 -->|"failed: Retry or Fallback permitted"| E1
       end
       V1 -->|"failed: no further call"| FAIL["ExtractorFailure"]
       V1 -->|"valid"| AV["(D) Completion, normalisation,<br/>Arithmetic
     Validation"]
       AV -->|"nothing to repair"| CLS
       AV -->|"repair needed"| CFG{"(D) Which repair steps<br/>are switched
     on?"}
       CFG -->|"1. none, or Repair Limit 0"| CLS
       CFG -->|"2. Blind Extractions only"| BE
       CFG -->|"3. Repair Attempts only"| TR
       CFG -->|"4. both"| BE
       subgraph RL["Repair Loop, one shared Repair Limit (D)"]
         BE["(L1) Blind Extraction"] --> SEL["(D) Validation and choice
     of<br/>one unique Candidate Value"]
         SEL -->|"none found, calls left"| BE
         SEL -->|"4. both: switching rule reached"| TR["(D) Choice of trigger"]
         TR --> RA["(L2) Repair Attempt"]
         RA --> ACC{"(D) Validation: is this<br/>trigger resolved
     and<br/>nothing made worse?"}
         ACC -->|"yes: becomes the current result"| MORE{"(D) Does the current
     result<br/>still need repair?"}
         ACC -->|"no: current result stays"| MORE
         MORE -->|"yes, calls left"| TR
       end
       SEL -->|"applied, or stopped"| CLS["(D) Change detection and<br/>Repair
     Classification"]
       TR -->|"no trigger"| CLS
       MORE -->|"no, or stopped"| CLS
       CLS --> OK["Extracted"]
       OK -.-> CAT["(L3) Categorization"]
       CAT -.-> PP["(D) Receipt checks and<br/>Posting Policy"]
       FAIL -.-> PP
       E1 -->|"no model call could start"| TECH["Technical error, no
     result:<br/>CallNotStarted, or the setup<br/>error of a repair call"]
       BE -->|"setup failure"| TECH
       RA -->|"setup failure"| TECH
     ```

     The numbers 1 to 4 are the four repair configurations. "Stopped" means that
     the Repair Limit is used up, or that a call failed with an error that
     permits no Retry.

     - **One trigger is not the whole Receipt.** A Repair Attempt is accepted
     for its own trigger, while other rules can still fail. Repair ends only
     when no failure needs repair, or when it is stopped.
     - **`ExtractorFailure` is not a technical error.** An `ExtractorFailure`
     means that a model call was made and failed. A technical error means that a
     call could not start, so there is no result. If the First Extraction
     already has a failed call when a later one cannot start, it returns that
     last failure as `ExtractorFailure`.

     | Step | Kind | Code | Status |
     | --- | --- | --- | --- |
     | Extraction | L1 |
     [signatures.py](../services/ai/src/receiptlens_ai/signatures.py),
     [vlm_extractor.py](../services/ai/src/receiptlens_ai/vlm_extractor.py) |
     Implemented |
     | Retry and Fallback | D |
     [retry_fallback.py](../services/ai/src/receiptlens_ai/retry_fallback.py) |
     Implemented. The [policy](retry-fallback-policy.md) is Proposed, except its
     early end and last-failure rule (EXT-04): Approved, not merged |
     | Boundary validation, completion | D |
     [extraction.py](../services/core/src/receiptlens_core/extraction.py) |
     Implemented (core: Shay, #17) |
     | Normalisation, Arithmetic Validation | D |
     [arithmetic.py](../services/core/src/receiptlens_core/arithmetic.py) |
     Implemented (core: Shay, #17) |
     | Repair Loop | D, calls L1 and L2 |
     [repair.py](../services/ai/src/receiptlens_ai/repair.py) | Implemented;
     some rules are Proposed (§6) |
     | Repair Attempt | L2 |
     [signatures.py](../services/ai/src/receiptlens_ai/signatures.py) |
     Implemented |
     | Categorization | L3 | Only the closed list, [expense_category.py](../serv
     ices/core/src/receiptlens_core/expense_category.py) | Not built, so there
     is also nothing to integrate yet. Owner: Roni,
     [#20](https://github.com/tevel-schlez/ReceiptLens/issues/20) |
     | Receipt checks, Posting Policy | D | [PR
     #26](https://github.com/tevel-schlez/ReceiptLens/pull/26), open | Not
     connected. Owner: Shay,
     [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17) |
     | Worker, persistence, Ledger | D | None | Not built ([ADR
     11](adr/0011-asynchronous-receipt-processing.md), [ADR
     12](adr/0012-event-sourced-ledger.md)) |

     ## 2. Why the split falls here

     A step is separate where its **evidence** or its **verification** changes.

     - **Extraction is one call.** All Fields come from the same evidence, the
     image, and pass the same validation. Splitting it would add calls, and the
     parts could disagree because they came from different calls.
     - **A Repair Attempt is separate from Extraction.** Its evidence changes:
     it also gets a trigger. Its own request type has no place for an earlier
     value, the target or the difference (REP-06).
     - **A Blind Extraction is not a new step.** It is L1 again with the same
     request, so it cannot carry a hint (REP-03).
     - **Categorization is separate.** It needs knowledge of what shops sell,
     not the image, and it is verified against a closed list and human labels,
     not by arithmetic.
     - **Everything that can be computed is deterministic.** A check must not
     come from the system that it checks ([domain-model.md
     §7](domain-model.md#7-where-ai-is-and-is-not-used-domain-view)).

     ## 3. Contracts of the L steps

     ### L1: Extraction (First Extraction and Blind Extraction)

     | | |
     | --- | --- |
     | **Signature** | `ExtractionSignature`: `image -> raw_extraction:
     RawExtraction` |
     | **Input** | The image only. No label, earlier value or Rule Result |
     | **Output** | Every Field of EXT-01, each `read` with its printed text,
     `not_printed` or `unreadable` |
     | **On failure** | First Extraction: Retry, then Fallback, within the
     limits of the [policy](retry-fallback-policy.md). Blind Extraction: no
     Retry of its own; the call counts against the Repair Limit |

     ### L2: Repair Attempt

     | | |
     | --- | --- |
     | **Signature** | `RepairSignature`: `image, trigger: RepairTrigger ->
     raw_extraction: RawExtraction` |
     | **Input** | The image, and one trigger: a violated rule with the paths of
     its Fields, or one Unreadable Field |
     | **Output** | A complete new extraction, under the same extraction rules
     as L1 |
     | **On failure** | The current result stays, and the call counts (REP-12).
     An error that permits no Retry ends the Repair Loop (REP-13). There is no
     Fallback during repair ([ADR
     17](adr/0017-shared-extractor-interface.md#open-questions), question 6,
     open) |

     ### Postconditions of L1 and L2

     | Postcondition | How it is checked | Status |
     | --- | --- | --- |
     | **Vocabulary:** Field names and states come from closed lists. The model
     cannot return `not_extracted` or an unknown key | `validate_raw` |
     Implemented |
     | **Completeness:** exactly the Declared Fields | `validate_raw` |
     Implemented |
     | **Consistency:** text if and only if `read`, and never blank; Line Items
     if and only if `read` | `validate_raw` | Implemented |
     | **Complete answer:** a cut-off answer is invalid, even if its JSON can be
     completed | Finish reason | Implemented |
     | **Grounding:** every text with state `read` is printed on the image |
     **Not checked at run time** (below) | Known limitation |
     | **Provenance:** extractor, model, prompt version, raw output, usage and
     latency | `Provenance` | Implemented; sampling parameters are not recorded
     |

     **Known limitation: no grounding check at run time.** The W5 lab asks for
     grounding of quoted evidence. Here the evidence is an image, so there is no
     source text to compare a value with. The Signatures tell the model to copy
     and never to calculate or guess, but an instruction is not a check.
     Nothing below proves grounding:

     - **Arithmetic Validation** shows only that amounts agree with each other.
     Invented amounts that agree would pass, and it never looks at the Merchant
     name, date or descriptions.
     - **Candidate Values** must have been returned by a configured number of
     Extractions and are never calculated (REP-04). Several Extractions can
     still make the same mistake.
     - **Labels** measure correctness offline, with Total Exact Match and
     Field-level F1, but not for a new Receipt.

     ### L3: Categorization (not built, owner: Roni)

     There is no Signature yet, and this document does not define one. The
     requirements are CAT-01 to CAT-07 in [expense-categorization](../openspec/c
     hanges/receiptlens-core-flow/specs/expense-categorization/spec.md):

     - **Input:** item descriptions with line amounts, and the Merchant name if
     known (CAT-04).
     - **Vocabulary:** exactly one category from the closed list (CAT-01,
     CAT-02).
     - **Grounding:** no requirement asks for quoted evidence. This is for the
     owner to decide.
     - **On failure:** asked again within the configured tries, then no
     category, and the Receipt Needs Review with `no_category` (CAT-05).

     ### What changes between calls

     | Call | What is different |
     | --- | --- |
     | Retry | Nothing in the request. It waits first after a timeout or a
     transient error |
     | Fallback | The model |
     | Blind Extraction | Nothing in the request |
     | Repair Attempt | The trigger is added |

     **Does a Retry change something, as the brief requires?** The answer
     depends on why the call is made:

     - **Transport Retry** (timeout, connection, rate limit or server error):
     there is no usable answer to improve on. Sending the same request again is
     intended; the wait gives the provider time to recover.
     - **Retry after a schema failure:** the model did answer, and the request
     is the same again, without the validation error. Only the later switch to a
     Fallback changes the model. **This does not clearly meet the
     requirement.**
     - **Repair Attempt:** not a Retry. The answer was valid but its values fail
     a rule, and the request changes: it names the trigger.

     **Open point.** The cache is off, which guarantees a new model invocation,
     not a different response. The code sets no sampling parameters, and the
     draft [contract](../eval/contract.yaml) has temperature 0, where the same
     response is more likely. This affects the Retry after a schema failure and
     Blind Extractions. The team has to settle it before live runs.

     ## 4. Validation at every boundary

     | Boundary | What is validated | If it fails |
     | --- | --- | --- |
     | Configuration → component | Limits, model names, repair settings |
     Rejected before any call |
     | Image → L1 | Request type and media type | Technical error; no call |
     | Model answer → typed output | JSON structure, finish reason |
     `schema_invalid`; nothing from the answer is used |
     | Typed output → core | `validate_raw`: the postconditions of §3 |
     `schema_invalid`; nothing from the answer is used |
     | Raw → completed result | Exactly the undeclared Fields are Not Extracted
     | A defect in our code: technical error, never `schema_invalid` |
     | Printed text → Amount | Supported number format | The Field becomes
     Unreadable |
     | Amounts → Rule Results | Line Rule, Subtotal Rule, Total Rule, compared
     exactly | Repair starts if it can help (REP-01) |
     | Repair Loop → L2 | Triggers hold valid Field paths and no values | Cannot
     be built, so no call |
     | L1 or L2 → Repair Loop | The same schema and arithmetic checks, then the
     conditions for applying a repair | The repair is not applied; the current
     result stays |
     | Component → caller | `validate_raw` again on the final result | A defect
     in our code: technical error |
     | Result → L3 → Posting Policy | Closed category list; receipt checks | L3
     is not built; the checks and the Posting Policy are not connected |

     The core imports no LLM library, and a test enforces it. Arithmetic
     Validation never calls a model.

     ## 5. Degradation table

     The type `ExtractorOutput = Extracted | ExtractorFailure` makes every
     caller handle both cases. *Which* path led to an `Extracted` is not in that
     type: it is in `PipelineResult` and in the audit file.

     A Retry that succeeds gives the same result as *Full*; only the tries show
     it. The last column is what the requirements say. **The Posting Policy is
     not connected, so no part of it is tested end to end.**

     | Mode | Trigger | What is produced | Consequence for the Receipt |
     | --- | --- | --- | --- |
     | **Full** | The primary model gives valid output that needs no repair |
     `Extracted` | The Posting Policy decides |
     | **Fallback used** | The primary model fails, and the failure permits
     Fallback | `Extracted` with the Fallback's model name; the try has role
     `fallback` | Same rules. Repair calls use the model that answered |
     | **Partly Unreadable** | Valid output with Unreadable Fields |
     `Extracted`; rules that need them are `uncheckable` | Repair may start. If
     a needed rule stays `uncheckable`: Needs Review |
     | **Nothing to compare** | Neither a subtotal nor Line Items are printed |
     `Extracted`; Total Rule `not_applicable`; no repair call | Needs Review,
     `arithmetic_not_applicable` |
     | **Repaired** | A repair is applied and the needed rules pass |
     `Extracted`, with Repair Classification and Repair Source | `two_rules`,
     `non_posted_field`: can be Auto-posted. `one_rule`, `several_fields`:
     `repaired_amount`. `risky`: `risky_repair` |
     | **Not repaired** | Repair Limit used up, no trigger, or an error without
     Retry | `Extracted` with the current result, no classification | Needs
     Review with the remaining arithmetic reasons only (POL-07) |
     | **Repair call failed** | Error, timeout or schema failure in a repair
     call | The typed failure, stored with the call; the result is unchanged |
     No Review Reason of its own (REP-12) |
     | **Invalid output** | The last failure of the First Extraction is a schema
     failure | `ExtractorFailure("schema_invalid")` | Needs Review,
     `schema_invalid` |
     | **Extraction failed** | The last failure is an error or a timeout |
     `ExtractorFailure("error")` or `("timeout")` | Needs Review,
     `extraction_failed` |
     | **Call not started** | No call of the First Extraction could start (setup
     failure, no free worker), or a repair call has a setup failure | A
     technical error, not a result: `CallNotStarted`, or the setup error itself
     for a repair call | The evaluation run stops. Not built: a failed Delivery
     Attempt, then `processing_failed` |
     | **No category** (not built) | No valid category after the configured
     tries | No Expense Category | Needs Review, `no_category` |

     ## 6. Repair Loop: what is decided

     | Rule | Status |
     | --- | --- |
     | Shared Repair Limit; Blind Extractions before Repair Attempts; each can
     be switched off | Accepted ([ADR
     3](adr/0003-repairing-a-failed-receipt.md), [ADR
     11](adr/0011-asynchronous-receipt-processing.md)) |
     | Outcome of a failed repair call, order of violated rules, no earlier
     values, no Blind Extraction with the Baseline, early stop (REP-13) |
     Approved, not merged ([PR
     #23](https://github.com/tevel-schlez/ReceiptLens/pull/23)). Implemented.
     ADR 17 is not updated yet |
     | When a repair is accepted, moving to the next trigger, order of
     Unreadable Fields, no valid trigger | Proposed ([ADR
     17](adr/0017-shared-extractor-interface.md#open-questions), question 3). A
     version is implemented for testing |
     | Comparing amounts by value instead of printed text (REP-08) | Proposed in
     PR #23, not implemented. Today a correct repair can be rejected or
     classified too strictly because of a different spelling |
     | Repair Limit value and switching rule | Open ([ADR
     10](adr/0010-repair-limit.md)) |

     ## 7. Telemetry and evaluation

     - **Spans** (Implemented): one span per model call, with model, tokens,
     cost and latency, inside a span for the extraction call with its type,
     index and outcome. Unknown usage is left out, never 0. Spans hold no
     receipt text, image, prompt or error message. **Not built:** exporting
     them, and the attribute names of [verifiability.md
     §7.3](verifiability.md#73-token-cost--latency-telemetry-ext-07-rep-10).
     - **Evaluation Harness** (Implemented):
     [pipeline.py](../services/ai/src/receiptlens_ai/pipeline.py) runs through
     the unchanged [harness](../eval/README.md) in four configurations: no
     repair, Blind Extractions only, Repair Attempts only, both. An audit file
     keeps every call, Rule Result and applied change. A test confirms that no
     gold label reaches the model. No configuration has been run with a live
     model.

     ## 8. Before this is complete

     | Item | Owner |
     | --- | --- |
     | Provider and model (ADR 9), then the first live `dev` run | Whole team |
     | Sampling parameters: set them, record them, and decide what a Retry
     changes | Not assigned |
     | Approval of the Proposed rules in §6 and of the Retry and Fallback Policy
     | Whole team |
     | Connect the Posting Policy: pass on the Repair Classification and Repair
     Source, use one shared `RepairClassification`, and use the currency found
     on the Receipt. The component uses a configured currency (IDR) today | Shay
     and Tevel |
     | Freeze the evaluation contract: it is `0.1-draft`, and the tag
     `m2-contract` does not exist | Aviel (#19) |
     | Build the categorizer, then integrate it | Roni builds it; integration is
     not assigned |
     | Hard deadline for repair calls | Not assigned |
     | Stored results, and a Repair Limit that survives a restart (REP-11) | Not
     assigned |

     ## 9. Tests

     All tests run offline. The modes of §5 are covered in [test_vlm_extractor_s
     erver.py](../services/ai/tests/test_vlm_extractor_server.py) (whole
     component),
     [test_vlm_extractor.py](../services/ai/tests/test_vlm_extractor.py)
     (repair) and
     [test_retry_fallback.py](../services/ai/tests/test_retry_fallback.py)
     (First Extraction). The deterministic core has its own tests in
     [services/core/tests](../services/core/tests). *No category* and the
     consequences in the last column of §5 are not covered here.

     ---

     Draft 2: docs/adr/0018-ai-decomposition.md

     # ADR 18: Decomposition of the AI Component

     | Field | Value |
     | --- | --- |
     | Status | Proposed |
     | Date | 2026-12-30 |
     | Author | Tevel Schlezinger
     ([#18](https://github.com/tevel-schlez/ReceiptLens/issues/18)); drafted by
     the agent |
     | Deciders | Whole team |
     | Approval | Tevel's positions. Stays Proposed until the whole team
     approves it. The parts under [Already accepted](#already-accepted) were
     approved with their own ADRs. |
     | Related | [ADR 2](0002-arithmetic-rules-and-posting-outcomes.md), [ADR
     3](0003-repairing-a-failed-receipt.md), [ADR
     8](0008-expense-categories.md), [ADR 9](0009-provider-and-model.md), [ADR
     10](0010-repair-limit.md), [ADR 17](0017-shared-extractor-interface.md) |

     Terms follow [glossary.md](../glossary.md). The steps, contracts and
     degradation table are in [m2-decomposition.md](../m2-decomposition.md).

     ## Context

     The M2 brief asks for an explicit decomposition of the AI component, split
     where the evidence or the verification changes. Several accepted ADRs
     already fix parts of it, but no ADR states the whole split or why
     Extraction is a single call.

     - A Receipt has related values: Line Items, a subtotal, charges and a
     total. The arithmetic rules check them against each other.
     - Model output is untrusted, and a check must not come from the model that
     it checks.
     - Every further model call adds cost and latency.

     ## Decision

     ### Already accepted

     - Extraction and categorization are separate model calls behind separate
     interfaces (ADR 17 §4).
     - A Repair Attempt is its own operation. A Blind Extraction is a normal
     Extraction (ADR 17 §6, ADR 3).
     - Normalisation, Arithmetic Validation, repair control and the Posting
     Policy never call a model (ADR 2, ADR 17 §4).

     ### Proposed here: Tevel's positions, pending team approval

     1. The AI component has exactly three L steps: **Extraction**, **Repair
     Attempt** and **categorization**. Every other step is deterministic.
     2. **Extraction is one call** that returns every Field. It is not split by
     Field or by region of the image.
     3. **The VLM reads the image directly.** There is no mandatory OCR step
     before it.
     4. A new L step is added only where the evidence or the verification
     changes, and only with its own contract, failure policy and tests.

     Extraction and Repair Attempts are implemented this way and tested offline.
     Categorization is not built yet
     ([#20](https://github.com/tevel-schlez/ReceiptLens/issues/20)). No live
     model has been called, so nothing measured supports this decision yet.

     ## Alternatives Considered

     **Documented earlier**, with the reasons in the linked records:

     | Option | Recorded in |
     | --- | --- |
     | Extraction and repair as one operation with optional feedback | [ADR
     17](0017-shared-extractor-interface.md#alternatives-considered) |
     | Normalising amounts inside the extractor | [ADR
     17](0017-shared-extractor-interface.md#alternatives-considered) |
     | Repair that shows the model the numbers | [ADR
     3](0003-repairing-a-failed-receipt.md#alternatives-considered) |
     | Retries inside the extractor | [Retry and Fallback Policy
     §9](../retry-fallback-policy.md#9-alternatives-considered) (Proposed) |

     **Proposed by the agent on 2026-12-30, and rejected by Tevel on the same
     day.** There is no record that the team considered them. None has been
     measured.

     | Option | Advantage | Why not preferred |
     | --- | --- | --- |
     | One call returns the Fields and the Expense Category | One call fewer |
     They are different tasks and need different validation |
     | Several Extraction calls, for example Line Items and totals separately |
     Each part can be measured and improved alone | Unnecessary calls, and
     results that can be inconsistent with each other |
     | OCR first, then an LLM that structures the text | The text can be checked
     against the OCR output, which gives a grounding check | An additional
     source of errors, and more complexity |

     ## Rationale

     - **One direct Extraction call:** all Fields share the same evidence and
     the same validation, so a split adds cost without a new check.
     - **Separate Repair Attempt:** only this step gets a trigger. Its own
     request type makes it impossible to pass the target value.
     - **Separate categorization:** its answer comes from world knowledge and is
     checked against a closed list, so it can use another model and be
     evaluated alone.

     ## Consequences

     **Positive**

     - A failure can be traced to one step, and each step can be tested and
     measured alone.
     - The deterministic steps are tested without a model.
     - A category error cannot change an Amount.

     **Negative**

     - One schema failure discards every Field of that call.
     - A successfully processed Receipt that needs both VLM Extraction and LLM
     categorization takes at least two model calls. Retry, Fallback and repair
     add more. A Receipt whose Extraction fails, or an exact Duplicate, does not
     follow this minimum.
     - Categorization sees only extracted text, so an Extraction error can lead
     to a wrong category.
     - Grounding is not checked at run time, and Arithmetic Validation does not
     replace that check ([m2-decomposition.md
     §3](../m2-decomposition.md#postconditions-of-l1-and-l2)).

     ## Switching Conditions

     Each condition is a reason to reconsider, not a decision. They are to be
     measured on `dev` against the [evaluation
     contract](../../eval/contract.yaml), which is still a draft. None of these
     comparisons has been made.

     | Reconsider | When | Measured with |
     | --- | --- | --- |
     | One Extraction call → several calls | Total Exact Match or Field-level F1
     misses its Must threshold, and the errors are concentrated in one group of
     Fields, such as Line Items | F1 per Field, and the failure analysis |
     | No OCR step → an OCR step | Values that are not printed on the image are
     a leading cause of wrong totals | Failure analysis of wrong totals |
     | Separate categorization → one combined call | Cost or latency per Receipt
     exceeds its budget because of categorization, and a paired comparison
     shows no loss beyond the contract's non-regression limits | Cost and
     latency per step, paired `dev` runs |

     The conditions for the repair steps are in [ADR
     3](0003-repairing-a-failed-receipt.md#switching-conditions), and those for
     schema failures in [ADR
     17](0017-shared-extractor-interface.md#switching-conditions).

     "Concentrated" and "leading cause" have no agreed number. The team has to
     write one down before it sees the results.

     ## Open points

     - Whole-team approval of this ADR.
     - The numbers for the switching conditions.
     - Whether the missing grounding check is acceptable for M2.

     ---

     Verification after writing

     1. Check that every relative link and heading anchor in both files
        resolves.
     2. Check that the Mermaid diagram renders on GitHub or in the VS Code
        preview.
     3. Search both files for words listed under Avoid in the glossary.
     4. Check every requirement ID against the specs (REP-13 exists only on the
        PR #23 branch).
     5. git status --short shows only the five approved files, and existing
        journal entries are byte-identical.
     6. Parse the diagram with the Mermaid parser, installed only in the
        scratchpad.
     7. Show the complete diff, including new files, and report the remaining
        limitations.
  ⎿  Plan file referenced (~/.claude/plans/goofy-stargazing-starlight-of-6fc8693
     f-e50f-4ca3-a7ed-1d36c9bf67d2.md)

● Applying the approved files. I'm copying both drafts directly from the
  approved plan so the text stays identical.

  Ran 2 shell commands (ctrl+o to expand)

● Both drafts are written. Next are the two small edits, then the checks. The
  journal entry comes last, so it only records what was actually verified.

  Read 1 file, ran 3 shell commands (ctrl+o to expand)

● The diagram parses and renders, and all four configurations are visible. The
  screenshot cut off the bottom, so I'll render it again taller. I'm also
  writing the journal entry now.

  Read 1 file, ran 3 shell commands (ctrl+o to expand)

● Written for: the ReceiptLens team and the M2 course graders.

  All five approved files are changed, and nothing is staged, committed or
  pushed. The checks passed, but some M2 points are still open (listed below).

  Final diff

  The complete diff, including both new files, is in
  /tmp/claude-1000/s/531684961129/scratchpad/final.diff.

  ┌───────────────────────────────────┬──────────────────────────────────────┐
  │               File                │                Change                │
  ├───────────────────────────────────┼──────────────────────────────────────┤
  │                                   │ New, 216 lines, identical to the     │
  │ docs/m2-decomposition.md          │ draft you approved, including your   │
  │                                   │ four final clarifications            │
  ├───────────────────────────────────┼──────────────────────────────────────┤
  │ docs/adr/0018-ai-decomposition.md │ New, 97 lines, identical to the      │
  │                                   │ approved draft; status Proposed      │
  ├───────────────────────────────────┼──────────────────────────────────────┤
  │ docs/adr/README.md                │ ADR 18 row added; "9 to 17" is now   │
  │                                   │ "9 to 18"                            │
  ├───────────────────────────────────┼──────────────────────────────────────┤
  │ docs/retry-fallback-policy.md     │ Last item of §10 removed             │
  ├───────────────────────────────────┼──────────────────────────────────────┤
  │ docs/journal.md                   │ One new entry on top                 │
  └───────────────────────────────────┴──────────────────────────────────────┘

  The diff also contains your earlier uncommitted journal edits. They remove the
  commit and session export links from the Evaluation Harness entry, and
  replace those in the OpenTelemetry entry with TODO. I left them alone, but
  they would go into a commit of this file.

  Checks

  - Links: all relative links and heading anchors in the new and edited
    documents resolve. Both course links open, and the linked issues and PRs
    exist.
  - Requirement IDs: all exist in the specs, except REP-13, which is only on the
    PR #23 branch. The document says so.
  - Mermaid: the diagram parses and renders fully in Chrome with Mermaid 13.0.0.
    I haven't seen it on GitHub, which may use another version.
  - M2 brief §4.1 and lab Part 1: every required part is present, but two
    requirements are not fully met (see below).
  - Glossary: I found no misuse of the words to avoid; the matches were ordinary
    uses.
  - Journal: all existing entries are byte-identical to how they were before my
    edit.
  - Code: unchanged. The 684 passing tests and 0 Pyright errors are from earlier
    in this session.

  Still open

  - Not fully met: there is no grounding check at run time, and a Retry after a
    schema failure sends the same request again.
  - Diagram simplification: call errors and timeouts are drawn through "Boundary
    validation", although those calls return no answer to validate. The
    degradation table lists them separately.
  - Not finished: the categorizer, the Posting Policy connection, the provider
    choice and any live run.
  - ADR 18: the whole team still has to approve it, and its switching conditions
    have no numbers yet.
  - Glossary: the "Degraded Mode" definition is only in the plan file until Roni
    and Shay settle who owns the glossary.

  For you to fill in

  - Start and end times, the Reflection and the target dates in the journal
    entry.
  - The session export to history/ that AGENTS.md asks for; it was outside the
    five files.

  Do you approve these five file changes as they stand?

❯ I approve the five documentation changes.

  Before committing:
  - Restore the accidentally removed commit references and session export links
  in the previous journal entries from HEAD.
  - Preserve the new journal entry and all approved documentation changes.
  - Keep ADR 18 Proposed and leave all unresolved decisions documented.
  - Leave the glossary unchanged.
  - Run git diff --check and verify the final scope.

  Do not commit or push yet. I will complete the personal reflection and
  session export first.

● Restoring those lines from HEAD while keeping the new entry exactly as it is
  in the file now.

  Ran 1 shell command (ctrl+o to expand)

● The commit and session export links are back in both older journal entries.
  The journal now matches HEAD plus your new entry: 64 lines added, none
  removed. Nothing is staged, committed or pushed.

  Restored
  - Evaluation Harness entry: commit 38e308d and evaluation-harness-tevel.md
    (history/evaluation-harness-tevel.md)
  - OpenTelemetry entry: commit 7ce7236 and opentelemetry-tracing-tevel.md
    (history/opentelemetry-tracing-tevel.md)

  Both commits and both export files exist.

  Final scope

  ┌───────────────────────────────────┬────────────────┐
  │               File                │ Lines vs HEAD  │
  ├───────────────────────────────────┼────────────────┤
  │ docs/m2-decomposition.md          │ New, 216 lines │
  ├───────────────────────────────────┼────────────────┤
  │ docs/adr/0018-ai-decomposition.md │ New, 97 lines  │
  ├───────────────────────────────────┼────────────────┤
  │ docs/adr/README.md                │ +2, −1         │
  ├───────────────────────────────────┼────────────────┤
  │ docs/retry-fallback-policy.md     │ −1             │
  ├───────────────────────────────────┼────────────────┤
  │ docs/journal.md                   │ +64            │
  └───────────────────────────────────┴────────────────┘

  - Whitespace: git diff --check is clean, and so are the two new files, which I
    checked separately.
  - Approved text: both new documents are still identical to the approved
    drafts, so the unresolved decisions stay documented. ADR 18 is Proposed in
    its file and in the index.
  - Unchanged: the glossary, code, tests, specs and evaluation files.
  - Links: all relative links resolve except two in older journal entries. Those
    start with /history/, which my checker doesn't treat as the repository
    root. They were already in HEAD, so I left them.

  Left for you in the new journal entry
  - Start and end times
  - Reflection
  - Target dates in the Next table
  - Commit and session export links, once they exist. The entry has no lines for
    them yet; the older entries put them after the Next table.

  Tell me when these are done, and I'll check the scope again before you commit.