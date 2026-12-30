# Retry and Fallback Policy

**Status:** Proposed — Milestone 2, Issue [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18), pending team approval.

Two parts are already approved: the whole team approved EXT-04 on 2026-12-30 ([PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23)). They are the early end of the First Extraction when a failure permits neither a further try nor the fallback (§4), and the last actual failure as the result (§7). The classification in §3, the waiting rules in §5 and the rest are still Proposed.

Terms follow [glossary.md](glossary.md). Related requirements: [EXT-04](../openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md), [CAT-05](../openspec/changes/receiptlens-core-flow/specs/expense-categorization/spec.md) and [REP-12](../openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md).

## 1. Purpose and Scope

This policy recovers from failed model calls in the **First Extraction** while controlling cost and execution time. A part of it also applies to **categorization** (below).

- **Retry:** repeating the extraction or the categorization with the same model.
- **Fallback:** switching to a configured alternative model.
- **Try:** one actual model call of the First Extraction, as in EXT-04, or of categorization, as in CAT-05.

Fallback applies only to the First Extraction, and Retry to the First Extraction and to categorization. Their tries do not consume the Repair Limit. Arithmetic failures are handled separately by the Repair Loop ([ADR 3](adr/0003-repairing-a-failed-receipt.md)).

**Categorization** (CAT-05, CAT-08) uses only these parts of the policy:

- **Classification:** the Retry column of §3. There is no Fallback.
- **Waits:** the backoff of §5, with the waiting time that the provider asks for. If a required wait is above `max_backoff_seconds`, the tries end.
- **Settings:** its own `max_tries`, `timeout_seconds`, `initial_backoff_seconds` and `max_backoff_seconds`. Its tries are separate from those of the First Extraction.
- **No total time limit:** `max_elapsed_seconds` does not apply. Only the number of tries, the time limit of each call and the limit of each wait bound its duration.
- **Result:** if no try gives a valid category, the Receipt has no Expense Category and Needs Review with `no_category`. §7 does not apply. A call that could not start is a technical error, as in the First Extraction.

**Known limitation:** for categorization, `timeout_seconds` is not a hard deadline. It limits the wait for the next part of an answer, not the whole call, so an answer that arrives slowly can take longer. In Tevel's test of 2026-12-30, with `timeout_seconds` of 1, such an answer took 8.5 seconds. We reconsider this if the evaluation shows a problem.

## 2. Configuration

| Parameter | Description | Constraints |
| --- | --- | --- |
| `max_extraction_tries` | Maximum total number of model calls | Positive integer |
| `max_primary_tries` | Maximum number of primary model calls | Positive integer, not greater than `max_extraction_tries` |
| `timeout_seconds` | Maximum waiting time per call | Positive and finite |
| `max_elapsed_seconds` | Maximum duration of the entire First Extraction | Positive and finite |
| `initial_backoff_seconds` | Initial retry delay | Non-negative and finite |
| `max_backoff_seconds` | Maximum retry delay | Finite, not smaller than `initial_backoff_seconds` |
| `primary_model` | Primary model identity | Required |
| `fallback_model` | Alternative model identity | Optional |

- When `fallback_model` is set, `max_primary_tries` must be smaller than `max_extraction_tries`.
- `fallback_model` must differ from `primary_model`.
- An invalid configuration is rejected before execution.
- The number of outstanding model call workers is limited per process and must be configured. A worker counts until it ends, also after a local timeout.
- Numerical values will be determined through Dev experiments.

## 3. Failure Classification

Classification uses the existing DSPy exception hierarchy. Every "Yes" is subject to the budgets in §2.

| Failure | Retry | Fallback |
| --- | --- | --- |
| `LMTimeoutError` | Yes | Yes |
| `LMTransportError` | Yes | Yes |
| `LMRateLimitError` | Yes | Only if known to be model-specific |
| `LMServerError` | Yes | Yes |
| `AdapterParseError` | Yes | Yes |
| Schema validation failure | Yes | Yes |
| `LMUnsupportedModelError` | No | Yes |
| `LMAuthError` | No | No |
| `LMBillingError` | No | No |
| `LMInvalidRequestError` | No | Only if model-specific |
| Unclassified error | No | No |

- `LMUnsupportedModelError` is a subclass of `LMInvalidRequestError`, so it must be matched first.
- An unknown restriction does not permit Fallback, even with a different provider. Provider-specific classification is deferred to [ADR 9](adr/0009-provider-and-model.md).
- `ContextWindowExceededError` is model-specific.
- `AdapterParseError` is treated as a schema validation failure (`schema_invalid`).
- Arithmetic failures never trigger Retry or Fallback.
- The public failure types of the shared Extractor interface (`error`, `timeout`, `schema_invalid`) stay unchanged ([ADR 17](adr/0017-shared-extractor-interface.md)).

## 4. Retry and Fallback Policy

Every actual model call counts as one try, including the initial call and failed calls. The primary model and the fallback share the total try and execution time budgets.

After a failed try:

1. If the try or execution time budget is exhausted, stop.
2. If §3 permits Retry and the current model has tries left, retry with the same model.
3. Otherwise, if the primary model is in use, switch to the fallback when all of these hold:
   - a fallback is configured;
   - §3 permits Fallback for this failure;
   - sufficient budget remains;
   - the same restriction does not apply to the fallback.
4. Otherwise, stop.

Constraints:

- Stop immediately when schema-valid output is obtained.
- The switch to the fallback is irreversible within the same First Extraction execution.
- Invalid model output is never used, not even partially.
- An incorrect API key triggers neither Retry nor Fallback.

## 5. Backoff and Time Limits

- Backoff is exponential with a fixed growth factor of 2, capped at `max_backoff_seconds`, without jitter.
- Backoff applies after timeouts and transient failures. Schema validation failures, including `AdapterParseError`, do not require waiting.
- Provider-requested waiting periods are respected.
- If a required wait exceeds `max_backoff_seconds` or the remaining total execution time, do not retry. Consider an eligible fallback.
- Switching to the fallback resets the backoff sequence but not the shared budgets. The first fallback call needs no backoff.
- Waiting counts toward `max_elapsed_seconds`, but not toward the try limit.
- Each call is bounded by `timeout_seconds` and by the remaining execution time.
- Waiting for a worker counts toward the call's time limit and `max_elapsed_seconds`. If none is free in time, no call is made or counted.
- A call may start only before its deadline. A call that starts just before it can reach the network just after it, and counts as a try.
- A local timeout does not guarantee cancellation at the provider. Late responses must not be used.

## 6. Execution Constraints

- Retry and Fallback are a separate component from the single-call Extractor. The public Extractor interface stays unchanged.
- Each invocation of `extract()` or `repair()` performs at most one actual model call.
- Hidden DSPy retries and automatic adapter fallback are prevented.
- Caching is disabled when a fresh model response is required.
- Every extraction output is validated with the existing `validate_raw()`.
- The Repair Loop manages repair calls independently.

## 7. Final Failure Handling

If the First Extraction ends without valid output after at least one actual model call has failed, it returns the last actual model failure.

| Failure kind | Review reason |
| --- | --- |
| `timeout` | `extraction_failed` |
| `error` | `extraction_failed` |
| `schema_invalid` | `schema_invalid` |

A failure before the first model call is a technical system error ([ADR 11](adr/0011-asynchronous-receipt-processing.md#5-failed-delivery-attempts)). A call that did not occur never produces a model failure and never consumes the try budget.

## 8. Telemetry and Provenance

Record for every actual model call, including failed calls:

- provider and model identity;
- try number;
- whether the primary model or the fallback was used;
- success or failure;
- latency;
- input and output tokens;
- cost.

Unknown usage and cost are never recorded as zero. Total extraction cost accounts for failed calls, and overall execution time includes waiting periods. The public `Provenance` interface stays unchanged. Its `context` holds the prompt and the sampling parameters that were sent, without the image. It is empty for a call that was abandoned at its time limit.

## 9. Alternatives Considered

| Alternative | Why rejected |
| --- | --- |
| Unlimited retries | Cost and execution time would have no bound. |
| Separate total budgets for the primary model and the fallback | Configuring a fallback would raise the maximum cost and duration. |
| Retrying permanent failures | Repeating the same request is not expected to succeed and spends budget. |
| Limiting only the number of tries | Slow calls and waiting periods could still add up to a long execution. |
| Limiting only execution time | Calls that fail quickly could be repeated many times. |
| Returning to the primary model after fallback | It would spend shared budget on a model that has already failed. |
| Retries inside the Extractor | One invocation could make several model calls, hidden from the budgets and telemetry. |
| Jitter in the initial implementation | Delays would be harder to test and reproduce. |

## 10. Deferred Decisions

- Provider, model and fallback selection ([ADR 9](adr/0009-provider-and-model.md), Pending).
- Numerical configuration values, based on Dev experiments.
- Whether the Baseline can be used as a fallback ([ADR 17](adr/0017-shared-extractor-interface.md#open-questions), question 6).
- Fallback during repair (ADR 17, question 6). The Repair Limit value is a separate open decision ([ADR 10](adr/0010-repair-limit.md), Pending).
- Preserving the extraction try budget across Delivery Attempts ([ADR 11](adr/0011-asynchronous-receipt-processing.md#6-repair-limit-across-delivery-attempts)).
