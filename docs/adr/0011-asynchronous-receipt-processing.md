# ADR 11: Asynchronous Receipt Processing

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-12-04 |
| Author | Tevel Schlezinger ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)) |
| Deciders | Whole team |
| Approval | Approved by the whole team as a final decision on 2026-12-04, including the shared Repair Limit (§6). On 2026-12-30, §2 step 3 changed to one stored image per Receipt, to follow ING-10 and [ADR 14](0014-image-retention-and-privacy.md) (Accepted); the exact key is still a [proposal](#open-points). Numeric values stay [proposed defaults](#proposed-defaults). |
| Refines | The queue and upload hand-off part of ADR 11 in the [M1 register](m1-shared-context.md#register-rows-of-adrs-11-12-and-16). The event store and the object store are not decided here. |
| Constrains | [ADR 16](0016-technology-stack.md) (stack): the queue's database must be PostgreSQL. |
| Related | [domain-model.md](../domain-model.md) (§3, INV-7, INV-9), [glossary.md](../glossary.md), OpenSpec change [receiptlens-core-flow](../../openspec/changes/receiptlens-core-flow/) (ING-01 to ING-10, REP-02, REP-11, LED-04, POL-01, POL-05) |

Terms follow [glossary.md](../glossary.md). **ProcessingJob** and **Delivery Attempt** are technical terms defined there. In this ADR, "database transaction" always means a PostgreSQL transaction, never a Ledger Entry.

This ADR holds the database design. The OpenSpec specs state only the observable guarantees.

**Numbers:** every numeric setting here is a proposed default, to be measured on `dev` together with the latency threshold (ADR 7). The table is in [Proposed defaults](#proposed-defaults).

## Context

### What the course brief specifies

The [P1 ReceiptLens brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) fixes the shape of the pipeline but not how it behaves:

- **Pipeline:** "Async pipeline: upload → object store → job queue → VLM extraction worker → validator → auto-post or human review queue."
- **Deployable units (§1.3):** `docker compose up` starts separate units for the API (with an OpenAPI contract), the AI component or worker, persistence and the GUI. The domain core has no import dependency on any LLM SDK.
- **Model boundary (§1.1):** model calls have "defined retry, fallback and degradation behaviour".
- **Interfaces (§1.4):** the CLI is "idempotent where possible". The P1 examples include `receipts ingest ./photos/*.jpg --json` and the agent tool `ingest_receipt`.
- **Measurement:** latency thresholds are drafted in M1 (§1.2). M4 measures "throughput and cost for 1,000 receipts". The hook measures what the Repair Loop buys against what it costs in tokens.

The brief does **not** say what is saved before an upload is acknowledged, how work reaches the worker, how worker crashes are handled, or which queue technology to use.

### What the team documents say

- **Domain model (merged, PR #5):** a Receipt is `received` during Extraction, Repair Attempts, Arithmetic Validation and the Ledger write (§3). INV-9 writes the status change and the posting Ledger Entry together. INV-7 allows at most one active posting. Q4 proposed hashing the image bytes for Duplicate detection.
- **Preliminary specs and ADRs (PR #6), before this ADR:**
  - ING-03 returned only after the image was stored and a job was queued.
  - ING-04 required at most one active posting after a repeated delivery.
  - ING-05 marked a Duplicate at upload, but the Duplicate was still processed.
  - REP-02 had separate limits for Blind Extractions and Repair Attempts (ADR 3).
  - LED-04 left a Receipt `received` when every posting run failed.
  - ADR 11 (Pending) suggested "Postgres for events and queue, if load allows".

### Forces

- An acknowledged upload must never be lost, and a failed upload must leave no Receipt behind.
- The object store and the database cannot share a database transaction.
- Model calls are slow and cost tokens. A worker can stop at any point, including during a model call.
- A lease-based queue can deliver the same ProcessingJob more than once, and two workers can briefly both believe they own it.
- Two identical uploads can arrive at the same moment.
- The expected load is small: the M4 measurement is 1,000 receipts. The team is four students, and every service has to run under `docker compose up` and in CI.

## Decision

### 1. Units and responsibilities

| Unit | Does | Never does |
| --- | --- | --- |
| API | Validates the upload, stores the image, creates the Receipt and, only for a Receipt that requires background processing, its ProcessingJob | Calls a model |
| Worker (separate deployable unit) | Claims ProcessingJobs. Runs Extraction, schema validation, normalisation, Arithmetic Validation, the Repair Loop and categorization **in its own process**. Hands the results to the application layer. | Writes a Receipt Status or a Ledger Entry itself |
| Application layer | Runs the Posting Policy and writes the decision: the Receipt Status, review reasons, the posting Ledger Entry and the job state | Calls a model |
| PostgreSQL | Receipts, ProcessingJobs, Extractions, the Ledger | |
| Object store | Original images | |

**The Ledger row is an assumption, not a decision.** This ADR decides PostgreSQL for the queue and the upload hand-off. The event store of the Ledger is not decided ([Open points](#open-points)).

The worker process calls the application layer as a library, so deterministic validation runs next to the model calls, but only the application layer decides and persists. The domain core and the application layer import no LLM SDK; the model adapters live in the worker only.

### 2. Upload: what is saved before the acknowledgement

```mermaid
flowchart TD
    A[Upload] --> B{Valid JPEG or PNG<br/>within size limit?}
    B -- no --> E1[Structured error<br/>nothing stored]
    B -- yes --> C[SHA-256 over the original bytes<br/>new receipt_id]
    C --> D[Store image unchanged in object store]
    D -- fails --> E2[Structured error<br/>no Receipt, no ProcessingJob]
    D -- ok --> T

    subgraph T [One database transaction]
        I[INSERT Receipt as original<br/>ON CONFLICT on the one-original-per-hash index<br/>DO NOTHING]
        I -- row inserted: original --> O[Receipt status received<br/>+ ProcessingJob queued]
        I -- conflict: exact-byte Duplicate --> P[SELECT the original<br/>INSERT Receipt status needs_review<br/>reason duplicate, duplicate_of = original<br/>no ProcessingJob]
    end

    T -- commit fails --> E3[Structured error<br/>nothing committed<br/>image left for cleanup]
    O -- commit --> R1[202 Accepted<br/>receipt_id, status received]
    P -- commit --> R2[Response with receipt_id<br/>status needs_review<br/>HTTP code: open point]
    O -. after commit .-> W[Worker may claim the job<br/>before the client reads the response]
```

#### Schema

The uniqueness rule is a **partial** unique index. The original and every Duplicate store the same `content_hash`, but only one row per hash may have `duplicate_of IS NULL`:

```sql
CREATE TABLE receipts (
    receipt_id     uuid        PRIMARY KEY,
    content_hash   bytea       NOT NULL CHECK (octet_length(content_hash) = 32),  -- SHA-256
    duplicate_of   uuid        NULL REFERENCES receipts (receipt_id),
    status         text        NOT NULL,
    review_reasons text[]      NOT NULL DEFAULT '{}',
    image_key      text        NOT NULL,
    created_at     timestamptz NOT NULL DEFAULT now(),
    -- a Duplicate is never processed, so it is never 'received'
    CHECK (duplicate_of IS NULL OR status <> 'received')
);

-- exactly one original per hash; Duplicates may share the hash
CREATE UNIQUE INDEX receipts_one_original_per_hash
    ON receipts (content_hash)
    WHERE duplicate_of IS NULL;

CREATE TABLE processing_jobs (
    job_id     uuid PRIMARY KEY,
    receipt_id uuid NOT NULL UNIQUE REFERENCES receipts (receipt_id),  -- at most one job per Receipt
    ...        -- see §3
);
```

#### Steps

1. Check the format and size (ING-02). Reject invalid uploads before anything is written.
2. Compute the SHA-256 content hash over the original image bytes and generate the `receipt_id`.
3. Store the image bytes, unchanged, in the object store as this Receipt's own copy, under a key that no other Receipt uses. A Duplicate also gets its own copy (ING-10, [ADR 14](0014-image-retention-and-privacy.md)), so each copy can be deleted at the end of its own retention period. The proposed key is `images/<receipt_id>` ([Open points](#open-points)). If this step fails, return a structured error before any Receipt or ProcessingJob exists. A repeated upload gets a new `receipt_id` and therefore a new object. An object that no Receipt refers to is an orphan.
4. In **one database transaction**, at the `READ COMMITTED` isolation level (PostgreSQL's default):

   ```sql
   -- 4a. try to become the original
   INSERT INTO receipts (receipt_id, content_hash, duplicate_of, status, image_key)
   VALUES (:receipt_id, :hash, NULL, 'received', :image_key)
   ON CONFLICT (content_hash) WHERE duplicate_of IS NULL DO NOTHING
   RETURNING receipt_id;
   ```

   - **4b. A row was returned: this upload is the original.** Insert its ProcessingJob:

     ```sql
     INSERT INTO processing_jobs (job_id, receipt_id, state, attempt_count, max_attempts, available_at)
     VALUES (:job_id, :receipt_id, 'queued', 0, :max_attempts, now());
     ```

   - **4c. No row was returned: this upload is an exact-byte Duplicate.** Find the original and insert the Duplicate, with **no** ProcessingJob:

     ```sql
     SELECT receipt_id AS original_id FROM receipts
     WHERE content_hash = :hash AND duplicate_of IS NULL;

     INSERT INTO receipts (receipt_id, content_hash, duplicate_of, status, review_reasons, image_key)
     VALUES (:receipt_id, :hash, :original_id, 'needs_review', '{duplicate}', :image_key);
     ```

     Neither Extraction nor the Posting Policy ever runs for it.
5. Commit. Only after the commit, return a successful response in either case:
   - original: `202 Accepted` with the `receipt_id` and status `received`;
   - Duplicate: the new `receipt_id` and its actual status, `needs_review`. The HTTP status code is an [open point](#open-points).

| Failure | Result |
| --- | --- |
| Validation fails (step 1) | Structured error. Nothing is stored. |
| Object store write fails (step 3) | Structured error. No Receipt and no ProcessingJob. Nothing in the database. |
| Database transaction fails (step 4 or the commit) | Structured error. No Receipt and no ProcessingJob from this upload are committed. A new upload of the same file is therefore not a Duplicate. The image stays in the object store, because the object store is outside the database transaction. If no Receipt refers to it, the orphan cleanup task removes it. |
| Response lost after commit (step 5) | The Receipt exists. If the user uploads the same file again, the new Receipt is a Duplicate. Upload idempotency keys are deferred. |

**Claimed before the client sees the response.** The ProcessingJob is visible to workers as soon as the database transaction commits. A worker may claim it, and even finish the Receipt, before the `202 Accepted` reaches the client. The `received` status in the response is the status at commit. Clients read the current status with a status query. The API never waits for a claim or for Extraction.

**Concurrent identical uploads.** Two uploads A and B with the same hash run step 4 at the same time:

- A's insert in 4a takes the slot in `receipts_one_original_per_hash`.
- B's insert in 4a finds A's uncommitted row in the same unique index and **waits** until A's database transaction ends.
  - **A commits:** B's `ON CONFLICT … DO NOTHING` returns no row. B runs 4c. Under `READ COMMITTED` each statement takes a new snapshot, so B's `SELECT` sees A's committed row. B becomes a Duplicate of A, with no ProcessingJob.
  - **A rolls back:** B's insert succeeds. B becomes the original and gets the only ProcessingJob.

Either way, exactly one Receipt per hash has `duplicate_of IS NULL`, and only that Receipt gets a ProcessingJob, because 4b is the only place a ProcessingJob is inserted and `processing_jobs.receipt_id` is unique. Under `REPEATABLE READ` or `SERIALIZABLE`, B would instead get a serialization error and must retry the whole database transaction. A `SELECT` before the insert would not give this guarantee (see [Alternatives Considered](#alternatives-considered)).

**Guarantees.**

- Only Receipts that require background processing have a ProcessingJob: a Receipt has a ProcessingJob if and only if it is not a Duplicate.
- Every Receipt with status `received` has a ProcessingJob. The `CHECK` constraint keeps Duplicates out of `received`.
- No upload is acknowledged unless its Receipt is either going to be processed or already in the Review Queue.

### 3. Database-backed queue

`processing_jobs`, continued:

| Column | Meaning |
| --- | --- |
| `job_id` | Identifier |
| `receipt_id` | The Receipt to process. Unique: at most one ProcessingJob per Receipt. |
| `state` | `queued`, `running`, `done` or `dead` |
| `attempt_count` | Delivery Attempts started so far |
| `max_attempts` | Delivery Attempts allowed |
| `available_at` | Earliest time the job can be claimed (backoff) |
| `claim_id` | Random identifier of the current claim. A new value on every claim. |
| `lease_expires_at` | When the current claim counts as abandoned |
| `last_error` | Error of the most recent failed Delivery Attempt |
| `error_history` | Every failed Delivery Attempt's error, with its attempt number and time |

**Claiming.** A worker claims one job in a short database transaction:

```sql
SELECT job_id, attempt_count, max_attempts FROM processing_jobs
WHERE (state = 'queued'  AND available_at     <= now())
   OR (state = 'running' AND lease_expires_at <  now())
ORDER BY available_at
LIMIT 1
FOR UPDATE SKIP LOCKED;
```

- If the selected job was `running`, its previous claim expired. The worker appends "lease expired" to `error_history` first.
- If `attempt_count < max_attempts`: set `state = 'running'`, `attempt_count = attempt_count + 1`, a new `claim_id`, and `lease_expires_at = now() + lease`. Commit. The increment is committed **before** any work starts, so a crash still uses up the attempt.
- If `attempt_count >= max_attempts`: make the terminal write in the same database transaction (see [§5](#5-failed-delivery-attempts)).

`SKIP LOCKED` lets several workers claim different jobs without blocking each other. Workers poll at a short interval. `LISTEN/NOTIFY` may wake them sooner, but correctness never depends on it.

### 4. Claim ownership

Every write a worker causes after claiming is guarded by its claim:

```sql
... WHERE job_id = :job_id AND claim_id = :claim_id AND state = 'running'
```

- **Lease extension:** while it works, the worker extends `lease_expires_at` with this guard. If no row matches, the worker has lost its claim and stops.
- **Repair accounting:** the row that reserves a Blind Extraction or Repair Attempt is inserted with this guard (see [§6](#6-repair-limit-across-delivery-attempts)).
- **Requeue after a failed Delivery Attempt:** guarded the same way (see [§5](#5-failed-delivery-attempts)).
- **Final write:** in one database transaction, the application layer:
  1. updates the job to `done` with the claim guard;
  2. updates the Receipt Status with `WHERE receipt_id = :id AND status = 'received'`;
  3. appends the posting Ledger Entry if the Receipt is posted (INV-9), or stores the review reasons if it Needs Review.

  If step 1 or step 2 matches no row, the whole database transaction is rolled back and the worker discards its result. Step 1 stops a worker whose claim was taken over. Step 2 stops any write to a Receipt that is already decided. Together with INV-9, they keep INV-7 under every redelivery.

A worker whose lease expired but whose job has not been claimed again still owns the claim, because `claim_id` has not changed. It may finish normally.

### 5. Failed Delivery Attempts

**Normal outcomes are not failures.** These end the job as `done` with a decision:

| Situation | Review reason |
| --- | --- |
| Model returns an error or times out after the configured tries and fallback (EXT-04) | `extraction_failed` |
| Model output fails schema validation (EXT-04) | `schema_invalid` |
| Arithmetic still fails at the Repair Limit | `arithmetic_failed` |

**Technical failures fail the current Delivery Attempt:**

- the worker crashes or hangs (the lease expires);
- a database or object store error;
- **every posting run of LED-04 fails.** Within one Delivery Attempt the application layer runs a failed posting write again up to the configured number of posting runs. When those are used up, the Delivery Attempt fails. The posting runs do not continue into the next Delivery Attempt; that attempt starts its own count.

**What happens next** depends on the job's Delivery Attempts:

| Delivery Attempts left? | Write, in one database transaction under the claim guard | Receipt |
| --- | --- | --- |
| Yes (`attempt_count < max_attempts`) | Append the error to `error_history` and `last_error`; set the job back to `queued` with backoff in `available_at`. | Stays `received` and is processed again. |
| No (`attempt_count >= max_attempts`) | Append the error; set the job `dead`; set the Receipt `needs_review` with review reason `processing_failed`, guarded by `status = 'received'`; store the underlying error with the Receipt. | `needs_review`, reason `processing_failed`, with the error visible to a Reviewer. |

A crashed worker cannot write anything, so its failure is recorded by the next claim (§3): that claim either starts the next Delivery Attempt or, if none are left, makes the terminal write.

If the database itself is down, these writes fail too. The Receipt stays `received` until the database is back, and the next claim records the failure. No Receipt stays `received` indefinitely once the database is available.

`extraction_failed` is kept for real Extraction failures. `processing_failed` is only for technical failures, and only once the Delivery Attempts are exhausted.

### 6. Repair Limit across Delivery Attempts

The Repair Limit is **one shared limit per Receipt** on Blind Extractions and Repair Attempts together:

- The initial Extraction does not count.
- Every Repair Attempt consumes one call from it. Every Blind Extraction (ADR 3) also consumes one call from the same limit.
- There is no separate limit for Blind Extractions.
- The four evaluation arms switch steps on or off, under the same Repair Limit: Repair Limit 0 (repair off), Blind Extractions off (Repair Attempts only), Repair Attempts off (Blind Extractions only), and both on.

If both steps are on, the rule for switching from Blind Extractions to Repair Attempts is an [open point](#open-points). Whatever that rule is, every call consumes the same shared limit.

**Persistence.** Each Blind Extraction and Repair Attempt is a row, stored per Receipt (REP-10). Before its model call, the worker **reserves** the row in a database transaction that:

1. locks the Receipt row (`SELECT … FOR UPDATE`);
2. counts the Receipt's existing Blind Extraction and Repair Attempt rows;
3. inserts a row in state `started` only if the count is below the Repair Limit, under the claim guard.

The row is completed with the model output after the call. A row left `started` by a crash still counts. A redelivered job therefore never exceeds the Repair Limit, even if the previous worker stopped during a model call.

On redelivery, the worker reuses every completed Extraction already stored for the Receipt, including the initial Extraction, and recomputes the deterministic steps from them. Only calls that have no completed row are made again: an interrupted initial Extraction, or repair calls still within the Repair Limit.

### 7. Three separate limits

| Limit | Counts | Scope |
| --- | --- | --- |
| Repair Limit | Blind Extractions plus Repair Attempts | One Receipt, across every Delivery Attempt |
| Posting runs (LED-04) | Runs of a failed Ledger write | One Delivery Attempt |
| `max_attempts` | Delivery Attempts | One ProcessingJob |

Using up the posting runs fails one Delivery Attempt. Using up the Delivery Attempts ends in `processing_failed`. Using up the Repair Limit ends in a decision, not a failure. A failed Repair Attempt does not use up a Delivery Attempt.

### Proposed defaults

None of these values is decided. Each is to be measured on `dev`.

| Setting | Proposed default |
| --- | --- |
| Lease duration | 5 minutes |
| Lease extension | Every 1 minute while working |
| `max_attempts` (Delivery Attempts) | 3 |
| Backoff after a failed Delivery Attempt | 30 s, then 2 min |
| Poll interval | 1 s |
| Posting runs per Delivery Attempt (LED-04) | 3 |
| Repair Limit (Blind Extractions and Repair Attempts together) | 4 |
| Orphan image cleanup | Images referenced by no Receipt and older than 24 hours |

## Alternatives Considered

**Documented alternatives:**

| Option | Why not chosen |
| --- | --- |
| **Redis with RQ or Celery** | Adds a deployable unit. Inserting the Receipt and enqueuing the job cannot be one database transaction, so an outbox table is needed anyway. |
| **RabbitMQ or a cloud queue (for example SQS)** | Same atomicity problem, and more weight than 1,000 receipts need. A cloud queue does not run under `docker compose up` without an emulator. |
| **Background task inside the API process** | Breaks the brief's separate worker unit. A job is lost if the API process stops. |
| **Synchronous processing in the upload request** | Contradicts the brief's async pipeline. An upload would wait for model calls and the Repair Loop. |
| **Insert the Receipt, then enqueue in a second step** | A crash between the two leaves an acknowledged Receipt that is never processed. |
| **Process Duplicates like other Receipts** | Spends model calls on bytes already processed, and the Duplicate Needs Review anyway. |
| **Duplicate check with `SELECT` before `INSERT`** | Two concurrent identical uploads both see no original, and both are processed. |
| **`UNIQUE (content_hash)` on `receipts`** | The Duplicate could not be stored with the same hash. A partial index allows that. |
| **A separate `content_hash → original` table** | Works too, but adds a table and a deferred foreign key for the same guarantee as the partial index. |
| **Guard the final write only by Receipt Status** | A worker whose claim was taken over could still update the job, or reserve repair calls after a newer claim started. |
| **Separate limits for Blind Extractions and Repair Attempts** | The total number of repair calls per Receipt would depend on two settings, and the hook's token cost would be harder to compare across arms. |
| **Count repair calls in memory per Delivery Attempt** | Each redelivery would start from zero, so a crash loop could exceed the Repair Limit. |
| **`processing_failed` as soon as the posting runs are used up** | Gives up on a Receipt after one bad moment of the database, although Delivery Attempts remain. |

**For the stored image.** One copy per Receipt is required by ING-10. The first option is what §2 described until 2026-12-30. The agent proposed the second on 2026-12-29, and there is no record that the team considered it.

| Option | Why not chosen |
| --- | --- |
| **One image for all Receipts with the same bytes** (content-addressed key `images/sha256/<hash>`) | The image would then depend on several Receipts, and each of them has its own retention period (ING-10). Deleting it for one Receipt would remove it from the others, unless references are tracked. |
| **Key with both the `receipt_id` and the hash** | Repeats the hash, which `content_hash` already holds. |

## Switching Conditions

**Approval:** drafted by the agent and approved by Tevel on 2026-12-29. Not a group decision. A condition below is a reason to reconsider the decision. It does not change it: a change needs its own decision and, where behaviour changes, an OpenSpec change.

- **PostgreSQL queue instead of a message broker:** reconsider it when the M4 measurement of 1,000 receipts shows that claiming or polling jobs, and not the model calls, limits throughput or causes the latency budget in [eval/contract.yaml](../../eval/contract.yaml) to be missed. Also reconsider it when the system needs priorities, routing or fan-out.
- **No upload idempotency keys:** reconsider it when request logs show that clients which resend after a lost response cause a noticeable part of the Duplicates in the Review Queue.
- **Image storage key, if the proposal is approved:** reconsider the form of the key, not the separate copies, when images have to be found without the database.

The event store and the object store have no condition here, because neither is chosen yet.

## Consequences

### Positive

- An upload is either fully accepted or leaves no Receipt. The only partial state is an orphan image, which is harmless and cleaned up.
- Duplicates cost no model calls and reach the Review Queue immediately.
- One fewer service to run. The queue is backed up and inspected with the rest of the data, and job state can be queried with SQL.
- A stale worker cannot overwrite a newer result, and redelivery never creates a second posting.
- The Repair Limit holds per Receipt whatever happens to the worker, so the token cost per Receipt is bounded.
- Every technical failure is visible to a Reviewer with its underlying error, and is counted separately from real Extraction failures.

### Negative

- Polling adds load to the database. Acceptable at this volume; measured in M4.
- No fan-out, routing or priorities. Adding them later means a migration to a broker.
- A crash during a model call wastes that call, and it still counts against the Repair Limit.
- An interrupted initial Extraction is repeated, at most once per Delivery Attempt.
- The design depends on `FOR UPDATE SKIP LOCKED`, partial unique indexes and `ON CONFLICT`, so it requires PostgreSQL, and the upload transaction must run at `READ COMMITTED` or retry on serialization errors.
- Upload idempotency keys are deferred: a client that resends after a lost response creates a Duplicate.
- Two different photos of the same paper receipt are not detected (deferred).

## Deferred

- Upload idempotency keys.
- Matching different photos of the same paper receipt. [ADR 15](0015-duplicate-receipts.md) (accepted) decided not to match them.

## Open points

- **HTTP status code for a Duplicate upload.** The response carries the new `receipt_id` and status `needs_review`, and the upload is complete, so `202 Accepted` would be misleading. Candidates include `201 Created` and `200 OK`. Not decided.
- **Duplicate of a rejected original.** If the original Receipt was rejected by a Reviewer, is a new upload of the same bytes still a Duplicate, or a new original? Not decided. The schema above treats it as a Duplicate, because the original keeps `duplicate_of IS NULL`.
- **The switching rule.** When the Repair Loop switches from Blind Extractions to Repair Attempts (ADR 10). The shared Repair Limit itself is decided, and Blind Extraction is adopted (ADR 3, accepted 2026-12-26).
- Final values of every [proposed default](#proposed-defaults), measured on `dev`.
- **Image storage key.** Decided by ING-10 and ADR 14: every Receipt has its own stored copy. Only the exact key is open. Tevel's proposal of 2026-12-29, pending team approval, is `images/<receipt_id>`: the `receipt_id` is enough to find the image, and the key does not repeat the hash.
- **Event store.** Not decided. Tevel's position of 2026-12-29: defer the choice until the persistence layer is implemented. PostgreSQL stays a candidate, but choosing it now would commit the architecture early, and the M2 AI component does not need it. This does not reopen PostgreSQL for the queue, accepted on 2026-12-04. **Constraint on the later choice:** the final write ([§4](#4-claim-ownership)) commits the job, the Receipt Status and the posting in one database transaction (INV-9, LED-03). An event store outside the queue's database would need another way to guarantee that.
- **Object store product.** Not decided.
- **State of a failed repair call.** [§6](#6-repair-limit-across-delivery-attempts) names only rows in state `started` and rows completed with the model output. How a call that failed is marked is not stated (REP-10, REP-12).
- **Categorization after a redelivery.** §6 lists which stored calls are reused. It does not say whether a stored categorization is reused (with Roni, who builds the categorizer).
- **Rest of the stack. Decided** in [ADR 16](0016-technology-stack.md): the Python part (2026-12-26), the CLI in `services/cli/` and the web front end in Next.js in `apps/web/` (both 2026-12-29).
