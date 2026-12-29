# Retry & Fallback Policy

## Status

Draft — Milestone 2, Issue #18.

##  1. Purpose

This policy contract determines the workflow of the Retry and Fallback mechanism of the AI extraction component and the constraints imposed on it.

- Retry = performing extraction again following a technical failure or schema validation failure.
- Fallback = switching to a configured backup LM following repeated failures or unavailability of the primary LM.

This mechanism is intended to improve the reliability of the extraction process and prevent unnecessary review cases that can be avoided by recovering from extraction failures.

Sometimes, an LM is temporarily unavailable, or a temporary failure can occur. Once the failure is resolved, there is a chance that we can successfully extract the receipt by performing a retry, which can prevent the receipt from being sent to the Review Queue.

We decided to limit the number of retries with the main LM and with the backup LM in order to prevent time and cost going to waste. 

## 2. Configuration

| Parameter | Description | Constraints |
| --- | --- | --- |
| `max_attempts` | total and maximal number of retry+repair attempts with the main and backup LMs | positive integer|
| `primary_max_attempts` | total and maximal number of retry+repair attempts with the main LM| positive integer, cannot be bigger than max_attempts|
| `timeout_seconds` | maximal amount of time given for one LM call| positive |
| `max_elapsed_seconds` | maximal amount of time given for the whole extraction process | positive|
| `initial_backoff_seconds` | amount of waiting time before the initial retry| unnegative|
| `max_backoff_seconds` | maximal amount of time that can be waited between retry attempts| cannot be smaller than  initial_backoff_seconds|
| `primary_model` | the main LM identity| mandatory|
| `fallback_model` | the backup LM identity| optional|


## 3. Failure Classification

| Failure | Retry allowed? | Rationale |
| --- | --- | --- |
| Timeout | yes| the LM did not respond in the given amount of time|
| Schema invalid | yes| the LM returned an output that does not fit with the schema|
| Transient error | yes| temporary failure|
| Permanent error | no| permanent error|
| Arithmetic failure | no| extration results that does not fit with the arithmetic rules|


## 4. Retry Policy

<!-- When should another attempt be made?
How are attempts counted?
When must the system stop retrying? -->


## 5. Backoff Policy

<!-- When should the system wait between attempts?
How does the waiting time increase?
What limits apply? -->


## 6. Fallback Policy

<!-- When should the system switch to the fallback?
How is the attempt budget shared?
What happens if no fallback is configured? -->


## 7. Repair Calls

<!-- Who manages repair calls?
Are automatic retries allowed?
How do failed calls affect the Repair Limit? -->


## 8. Final Failure Handling

<!-- What happens when all attempts fail?
Which failure is returned?
What happens to invalid model outputs? -->


## 9. Telemetry and Provenance

<!-- What information must be recorded for each model call?
How should failed attempts be documented? -->


## 10. DSPy Execution Constraints

<!-- How should internal retries be handled?
What about automatic adapter fallback and caching?
Who controls the number of actual model calls? -->


## 11. Invariants

<!-- List the conditions that must always hold,
regardless of the configured model or provider. -->

- 
- 
- 


## 12. Alternatives Considered

| Alternative | Rationale for rejection |
| --- | --- |
| | | |


## 13. Open Decisions

<!-- Which decisions remain pending under ADR 9,
ADR 10 and ADR 17? -->


## References

- [ADR 3 — Repairing a failed receipt](adr/0003-repairing-a-failed-receipt.md)
- [ADR 9 — Provider and model](adr/0009-provider-and-model.md)
- [ADR 10 — Repair Limit](adr/0010-repair-limit.md)
- [ADR 17 — Shared Extractor Interface](adr/0017-shared-extractor-interface.md)
- EXT-04 — Output is validated at the model boundary
- REP-12 — Every repair call counts