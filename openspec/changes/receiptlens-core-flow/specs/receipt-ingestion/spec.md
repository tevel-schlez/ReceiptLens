# Spec Delta

## Purpose

Accepts receipt images, stores them unchanged, detects Duplicates and starts processing, so that every Receipt can be traced to its source image until the image retention period ends (ING-10), and to its content hash after that, and every accepted Receipt is either processed or already in the Review Queue.

The database design (the PostgreSQL-backed ProcessingJob queue, claims and leases) is in the [asynchronous receipt processing ADR](../../../../../docs/adr/0011-asynchronous-receipt-processing.md). These requirements state what can be observed. Upload idempotency keys are out of scope. Only exact-byte copies are Duplicates: different photos of the same paper receipt are not matched, and no warning is given when their Fields match ([ADR 15](../../../../../docs/adr/0015-duplicate-receipts.md)).

## ADDED Requirements

### Requirement: ING-01 Receipt upload
The system SHALL accept one JPEG or PNG image per Receipt, store its bytes unchanged, and create a Receipt with a unique identifier. A Receipt that is not a Duplicate SHALL have status `received`.

**Type:** functional.

**Priority:** Must.

#### Scenario: Valid image
- **GIVEN** no earlier Receipt has the same image bytes
- **WHEN** a Reviewer or an Agent uploads a JPEG or PNG image within the configured size limit
- **THEN** the system stores the image and returns a new receipt identifier with status `received`

#### Scenario: Original image is kept
- **WHEN** the image of an existing Receipt is retrieved before its image retention period ends (ING-10)
- **THEN** its bytes are identical to the uploaded bytes

### Requirement: ING-02 Invalid uploads are rejected
The system SHALL reject an upload that is not a decodable JPEG or PNG image, or that exceeds the configured size limit, with a structured error and without creating a Receipt.

**Type:** functional.

**Priority:** Must.

#### Scenario: Unsupported file
- **WHEN** a Reviewer or an Agent uploads a PDF
- **THEN** the system returns an unsupported-format error and no Receipt exists for it

#### Scenario: File too large
- **WHEN** a Reviewer or an Agent uploads an image larger than the configured limit
- **THEN** the system returns a size-limit error and no Receipt exists for it

### Requirement: ING-03 Upload hand-off
Exact-byte Duplicates skip background processing (ING-05). For every other Receipt, the system SHALL return `202 Accepted` with the `receipt_id` and status `received` only after: (1) the image is stored in the object store; (2) the Receipt is saved with its `receipt_id`, image reference and status `received`; (3) a durable ProcessingJob for that `receipt_id` is saved in the same database transaction; (4) that transaction commits.

**Type:** quality attribute (reliability).

**Priority:** Must.

#### Scenario: Successful hand-off
- **GIVEN** no earlier Receipt has the same image bytes, and no worker has claimed any ProcessingJob yet
- **WHEN** a Reviewer or an Agent uploads a valid image
- **THEN** the system returns `202 Accepted` with a new `receipt_id` and status `received`
- **AND** the Receipt is saved with status `received` and an image reference whose bytes equal the uploaded bytes
- **AND** exactly one ProcessingJob refers to that `receipt_id`
- **AND** no Extraction is stored for the Receipt yet

#### Scenario: Exact Duplicate is not handed off
- **GIVEN** a Receipt exists for the same image bytes
- **WHEN** a Reviewer or an Agent uploads those bytes again
- **THEN** the response contains the new `receipt_id` and its actual status, `needs_review`, and the status is never `received`
- **AND** no ProcessingJob refers to the new Receipt

### Requirement: ING-07 Failed hand-off saves nothing
If storing the image fails, the system SHALL return a structured error before any Receipt or ProcessingJob exists. If the database transaction does not commit, the system SHALL return a structured error, and no Receipt and no ProcessingJob from that upload SHALL be saved. The stored image MAY remain until it is cleaned up.

**Type:** quality attribute (reliability).

**Priority:** Must.

#### Scenario: Database transaction fails
- **GIVEN** the image can be stored, but the database transaction that saves the Receipt and its ProcessingJob fails
- **WHEN** a Reviewer or an Agent uploads a valid image that is not a Duplicate
- **THEN** the system returns a structured error and no `receipt_id`
- **AND** no Receipt and no ProcessingJob exist for the upload
- **AND** uploading the same file again, once the database is available, is acknowledged with `202 Accepted` and is not a Duplicate

#### Scenario: Image storage fails
- **GIVEN** the object store rejects the write
- **WHEN** a Reviewer or an Agent uploads a valid image
- **THEN** the system returns a structured error, and no Receipt and no ProcessingJob exist for the upload

### Requirement: ING-08 Accepted Receipts are processed
For a Receipt that requires background processing and was acknowledged with `202 Accepted`, the upload SHALL NOT wait for a worker to claim its ProcessingJob or for Extraction, and a worker MAY claim it before the client gets the acknowledgement. Every such Receipt in `received` SHALL be processed without another upload. Exact-byte Duplicates are never processed (ING-05). The status SHALL be available at any time.

**Type:** quality attribute (reliability).

**Priority:** Must.

#### Scenario: Accepted while no worker runs
- **GIVEN** no worker is running
- **WHEN** an upload that is not a Duplicate is acknowledged with `202 Accepted`, and a worker is started later
- **THEN** the Receipt leaves `received` without another upload

#### Scenario: Duplicate is not processed
- **GIVEN** a worker is running, and a Receipt exists for some image bytes
- **WHEN** a Reviewer or an Agent uploads those bytes again
- **THEN** the new Receipt stays `needs_review` with reason `duplicate`
- **AND** no ProcessingJob refers to it, and no Extraction is ever stored for it

#### Scenario: Status query
- **GIVEN** a Receipt that requires background processing is still being processed
- **WHEN** a Reviewer or an Agent requests it
- **THEN** the system returns status `received`

### Requirement: ING-04 Processing is safe to repeat
The system SHALL give every processed Receipt exactly one decision and SHALL NOT create a second active posting when processing of the same Receipt starts more than once, or when a worker stops part-way. A result from a worker that no longer owns the current claim on the ProcessingJob SHALL NOT be saved, and SHALL NOT change the ProcessingJob.

**Type:** quality attribute (reliability).

**Priority:** Must.

#### Scenario: Worker stops during processing
- **GIVEN** a worker stops while it is processing a Receipt
- **WHEN** the configured claim time passes
- **THEN** another worker processes the Receipt, and the Receipt ends with one decision and at most one active posting

#### Scenario: Late result from a replaced worker
- **GIVEN** a worker was too slow, and another worker claimed its ProcessingJob and decided the Receipt
- **WHEN** the first worker finishes and tries to save its result
- **THEN** its result is discarded, and the Receipt Status, review reasons, Ledger and ProcessingJob are unchanged

#### Scenario: Repeated delivery
- **WHEN** processing of the same Receipt is started twice
- **THEN** the Receipt has at most one active posting

### Requirement: ING-05 Duplicate detection
The system SHALL compute a SHA-256 hash of the uploaded image bytes. When an earlier Receipt has the same hash, the system SHALL commit a new Receipt that refers to the original, with status `needs_review` and review reason `duplicate`, and SHALL then return that status in the upload response. It SHALL NOT create a ProcessingJob, run Extraction or any other model call, or run the Posting Policy for it. Detection SHALL NOT use AI.

**Type:** functional.

**Priority:** Must.

#### Scenario: Same file uploaded twice
- **GIVEN** a Receipt exists for the image bytes of `IMG_0042.jpg`
- **WHEN** a Reviewer or an Agent uploads `IMG_0042.jpg` again
- **THEN** the response contains a new `receipt_id` with status `needs_review`
- **AND** the new Receipt refers to the first one and carries the review reason `duplicate`
- **AND** no Extraction is ever stored for it

#### Scenario: Two photos of one receipt
- **WHEN** two different photos of the same paper receipt are uploaded
- **THEN** neither is marked as a Duplicate

#### Scenario: Same values in a different image
- **GIVEN** a Receipt with Merchant `Kopi Kenangan`, total `Rp 45.500` and a date
- **WHEN** a different image whose Fields have the same Merchant, total and date is processed
- **THEN** it is not a Duplicate, no review reason or warning is added for the match, and only an exact hash match makes a Duplicate ([ADR 15](../../../../../docs/adr/0015-duplicate-receipts.md))

### Requirement: ING-09 One original per image
Of several uploads with the same image bytes, exactly one SHALL become the original and get a ProcessingJob, also when they arrive at the same time. Every other upload of those bytes SHALL be a Duplicate that refers to the original.

**Type:** quality attribute (data integrity).

**Priority:** Should.

#### Scenario: Identical uploads at the same time
- **GIVEN** no Receipt exists for some image bytes
- **WHEN** two uploads of those bytes arrive at the same time
- **THEN** exactly one Receipt has status `received` and a ProcessingJob
- **AND** the other has status `needs_review` with reason `duplicate`, refers to the first, and has no ProcessingJob

### Requirement: ING-06 Terminal processing failure
A technical failure (a stopped worker, a storage error, or used-up Ledger write runs, LED-04) SHALL fail the current Delivery Attempt and record its error. If Delivery Attempts remain, the Receipt SHALL stay `received` and be processed again. Only when they are exhausted SHALL it get status `needs_review`, reason `processing_failed` and the underlying error. `extraction_failed` is only for extractor failures (EXT-04).

**Type:** quality attribute (reliability).

**Priority:** Must.

#### Scenario: Failure with Delivery Attempts left
- **GIVEN** 3 Delivery Attempts are configured, and processing of a Receipt fails with a storage error on Delivery Attempt 1 only
- **WHEN** Delivery Attempt 1 fails
- **THEN** the Receipt stays `received`, does not carry `processing_failed`, and the storage error is recorded
- **AND** it is processed again and gets its decision as usual

#### Scenario: Processing fails every time
- **GIVEN** processing of a Receipt fails with a storage error on every Delivery Attempt
- **WHEN** the last configured Delivery Attempt fails
- **THEN** the Receipt has status `needs_review` with reason `processing_failed`, has no Ledger Entry, and the storage error can be read with the Receipt

#### Scenario: Model failure is not a processing failure
- **GIVEN** the model returns an error for every request
- **WHEN** a Receipt is processed
- **THEN** the Receipt Needs Review with reason `extraction_failed`, not `processing_failed`, after a single Delivery Attempt

#### Scenario: Worker stops every time
- **GIVEN** the worker stops each time it processes a particular Receipt
- **WHEN** the last configured Delivery Attempt fails
- **THEN** the Receipt has status `needs_review` with reason `processing_failed`, and the recorded error says that processing was interrupted

### Requirement: ING-10 Image retention
The system SHALL delete the stored image of a Receipt when the image retention period (90 days, ADR 14) has passed since it first reached `auto_posted`, `posted` or `rejected`. A Receipt that Needs Review SHALL keep its image. Every Receipt, including a Duplicate, SHALL have its own stored copy. A deletion SHALL affect no other copy, SHALL keep every other record, including the content hash, and SHALL be recorded with its time.

**Type:** quality attribute (privacy).

**Priority:** Must.

#### Scenario: Image deleted after the period
- **GIVEN** the image retention period is 90 days, and a Receipt became `posted` 91 days ago
- **WHEN** the image of the Receipt is requested
- **THEN** the system returns that the image was deleted under ING-10, with the time of deletion
- **AND** the Receipt, its Fields, Extractions, Corrections and Ledger Entries are unchanged

#### Scenario: A Receipt in the Review Queue keeps its image
- **GIVEN** the image retention period is 90 days, and a Receipt has Needed Review for 120 days
- **WHEN** its image is requested
- **THEN** its bytes are identical to the uploaded bytes

#### Scenario: A Duplicate keeps its own copy
- **GIVEN** the image retention period is 90 days, an original became `posted` 91 days ago, and its Duplicate still Needs Review
- **WHEN** the image of the original is deleted
- **THEN** the image of the Duplicate can still be retrieved, and its bytes are identical to the uploaded bytes

#### Scenario: Duplicate after deletion
- **GIVEN** the image of a Receipt was deleted under ING-10
- **WHEN** a Reviewer or an Agent uploads the same image bytes again
- **THEN** the new Receipt is a Duplicate that refers to the original (ING-05)

### Requirement: ING-11 Processing latency
The p95 processing time of a Receipt, from the start of its first Extraction to its Posting Policy decision, SHALL be no greater than `budget.latency_p95_seconds` in [eval/contract.yaml](../../../../../eval/contract.yaml), measured from OpenTelemetry spans over a full `dev` or `test` run. Time spent waiting in the queue SHALL NOT be included.

**Type:** quality attribute (performance).

**Priority:** Must.

#### Scenario: Latency in an evaluation run
- **WHEN** a full `dev` run is reported
- **THEN** the report gives the p50 and p95 processing time, including every repair call and categorization, and states whether the p95 is within `budget.latency_p95_seconds`

#### Scenario: The upload does not wait for the model
- **WHEN** an upload that is not a Duplicate is acknowledged with `202 Accepted` (ING-08)
- **THEN** the acknowledgement time includes no model call, and the processing time of that Receipt starts later, with its first Extraction

#### Scenario: Budget exceeded
- **GIVEN** `budget.latency_p95_seconds` is 30
- **WHEN** the p95 processing time of a run is 34 seconds
- **THEN** the report states that the latency budget is not met
