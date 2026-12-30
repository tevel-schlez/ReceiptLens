
❯ <ide_opened_file>The user opened the file /home/tevel/projects/software-engin
  eering-with-llms/llms-project/services/ai/src/receiptlens_ai/vlm_extractor.py
  in the IDE. This may or may not be related to the current
  task.</ide_opened_file>

❯ Perform a code review of the current uncommitted Retry and Fallback
  implementation on branch 18-m2-vlm-evaluation, as part of Issue #18.

  Review these files:
  - services/ai/src/receiptlens_ai/retry_fallback.py
  - services/ai/src/receiptlens_ai/vlm_extractor.py
  - services/ai/tests/test_retry_fallback.py
  - services/ai/tests/test_vlm_extractor_server.py

  Use docs/retry-fallback-policy.md, ADRs 3, 9, 10 and 17, the relevant
  OpenSpec requirements, AGENTS.md, and the M2 course requirements as the
  source of truth.

  Verify:
  1. Configuration validation and failure classification.
  2. Retry eligibility, exponential backoff and provider-requested waiting
  periods.
  3. Shared try and time budgets.
  4. One-way fallback and early termination.
  5. Hard timeout implementation, thread safety, race conditions, late
  responses and resource management.
  6. Accurate counting and recording of actual model calls, including failed
  calls and calls that never started.
  7. Preservation of the last actual failure.
  8. Preservation of the shared Extractor interface and existing Repair Loop
  behaviour.
  9. No hidden DSPy retries, adapter fallback or unintended caching.
  10. Completeness and correctness of the offline tests, including regression
  coverage.

  Pay particular attention to:
  - Unknown provider-specific failure restrictions.
  - Whether a background worker can initiate a model call after the deadline.
  - Whether late responses can affect the returned result.
  - Whether the implementation complies with the M2 retry requirements.

  Known deferred work:
  - Provider and model selection.
  - Numerical production configuration values.
  - OpenTelemetry, token and cost aggregation.
  - Evaluation Harness integration.
  - Persistence across Delivery Attempts.

  The current verification results are:
  - 509 pytest tests passed.
  - Pyright: 0 errors.
  - Strict OpenSpec validation passed.

  Classify findings as Blocking, Major or Minor.
  For each finding, provide the file, line number, violated requirement,
  explanation and recommended correction.

  Distinguish actual defects from deferred work and decisions that require team
  approval.

  Do not modify any files, documentation, journal entries or ADRs.
  Do not commit or push.
  Wait for my approval before applying any corrections.

● I'll read the implementation and the documents it has to satisfy first.

  Read 4 files, ran 10 shell commands (ctrl+o to expand)

● The slow part was my search of the whole filesystem for the M2 brief. I'll
  stop it and use narrower searches, and run the checks in parallel from here
  on.

  Ran 5 shell commands · 1 failed (ctrl+o to expand)

● Stop Task
  ⎿  cd /home/tevel/projects/software-engineering-with-llms/llms-project;
     cat services/ai/tests/test_vlm_extractor.py; sed -n 1,206p
     services/ai/tests/test_vlm_extra… · stopped

  Ran 3 shell commands (ctrl+o to expand)

● The suspected defects reproduce. One last short check covers real HTTP 429/401
  responses, connection reuse, and how long cold-start preparation takes.

  Ran 1 shell command (ctrl+o to expand)

● Five cold starts at once loaded the CPU and recorded two tries with no request
  sent. I'm measuring a cold start alone and rerunning the status codes in one
  warmed process. · summary

  Ran 2 shell commands (ctrl+o to expand)

● Code review: Retry and Fallback (#18)

  Verdict: not ready to commit. I found 2 Blocking, 4 Major and 4 Minor
  findings. The core loop is sound; the serious problems are in the deadline
  worker and in exceptions that escape the loop.

  I changed no project files. I reproduced 509 passing tests (187 + 322),
  Pyright with 0 errors, and strict OpenSpec validation. "Reproduced" below
  means I ran it against a local fake server or stub.

  Not checked: the M2 course brief isn't in the files I searched. For M2 I used
  Issue #18 and the brief quotes in ADR 17.

  Blocking

  B1. A worker can start a model call after the deadline, and unstarted calls
  are counted

  - Where: vlm_extractor.py:208-211
    (services/ai/src/receiptlens_ai/vlm_extractor.py#L208-L211),
    vlm_extractor.py:229-244
    (services/ai/src/receiptlens_ai/vlm_extractor.py#L229-L244)
  - Violates: Policy §4 (a try is an actual call), §5 (time limits) and §7 (a
    call that did not occur is neither a failure nor a try); EXT-04 ("only if a
    model call failed").
  - Why: The deadline is checked before extract_once(), but image encoding and
    DSPy setup come after it. future.cancel() only proves that the thread never
    ran.
  - Reproduced:
    - Late call: with slow preparation, the result was a timeout with one try
      and 0 requests sent. The request reached the server after the function had
      returned.
    - Race: if the worker is delayed just before its check, no call is ever
      made, but a timeout is still recorded.
  - Likelihood: a cold process took about 1.1 s to send its first request,
    against 0.15 s when warm. With five cold starts at once, two runs recorded
    two tries and sent no requests.
  - Fix: Put an atomic "start or expire" gate immediately before the LM call,
    after all preparation.
    - If the deadline wins, block the call and raise CallNotStarted.
    - If the call wins, count it.
    - A tiny gap between the gate and the socket write will remain, so document
      it.

  B2. A fallback setup error discards the last actual failure and all try
  records

  - Where: retry_fallback.py:250-255
    (services/ai/src/receiptlens_ai/retry_fallback.py#L250-L255),
    vlm_extractor.py:134-145
    (services/ai/src/receiptlens_ai/vlm_extractor.py#L134-L145)
  - Violates: Policy §7, EXT-04.
  - Why: _run does not catch LMNotConfiguredError, LMUnsupportedFeatureError or
    LMLockTimeoutError. The loop handles only CallNotStarted.
  - Reproduced: the primary returned schema_invalid, then the fallback had no
    API key. LMNotConfiguredError escaped, so the Receipt would become a
    technical failure instead of schema_invalid.
  - Fix: Convert known pre-call errors to CallNotStarted, keeping the cause. The
    loop then raises if nothing has failed yet, and otherwise returns the last
    failure. Don't catch every exception, because that would hide bugs.

  Major

  M1. A late permanent failure becomes a retryable timeout

  - Where: retry_fallback.py:258-272
    (services/ai/src/receiptlens_ai/retry_fallback.py#L258-L272)
  - Violates: Policy §3, §4 (a wrong API key triggers neither) and §7.
  - Why: The late check replaces failures as well as successes.
  - Reproduced (stub): an LMAuthError arriving 1 ms late led to three calls,
    including the fallback. In production the window is narrow, because the
    worker deadline usually fires first.
  - Fix: Discard only a late Extracted. Keep a FailedCall with its own
    classification.

  M2. Rate limits and model-specific invalid requests never reach the fallback

  - Where: vlm_extractor.py:189
    (services/ai/src/receiptlens_ai/vlm_extractor.py#L189),
    retry_fallback.py:122-130
    (services/ai/src/receiptlens_ai/retry_fallback.py#L122-L130)
  - Violates: Policy §3 and §5 ("consider an eligible fallback").
  - Why: scope is never passed, so it is always "unknown", which blocks
    fallback.
  - Reproduced: neither HTTP 429 (with or without Retry-After: 60) nor a
    context-length error reached the fallback.
  - Fix: Treat ContextWindowExceededError as model-specific. For other unknown
    scopes, see decision 1 below.

  M3. Abandoned workers have no lifetime or number limit

  - Where: vlm_extractor.py:216-244
    (services/ai/src/receiptlens_ai/vlm_extractor.py#L216-L244)
  - Violates: no explicit clause; this is the resource management check you
    asked for. §5 accepts that the provider may not cancel, but not unlimited
    local threads.
  - Why: The DSPy timeout limits each wait for data, not the whole call.
  - Reproduced: with a server sending one byte every 0.1 s, all three workers
    were still alive 2 s after the result returned. Each holds a thread, a
    connection and the image.
  - Fix: Close the call's connection on timeout, after checking that this is
    safe in DSPy during a call. Otherwise cap outstanding workers or use a
    killable process.

  M4. The tests miss the paths that fail

  - Where: test_retry_fallback.py:500-525
    (services/ai/tests/test_retry_fallback.py#L500-L525),
    test_retry_fallback.py:596-648
    (services/ai/tests/test_retry_fallback.py#L596-L648),
    test_vlm_extractor_server.py:261
    (services/ai/tests/test_vlm_extractor_server.py#L261)
  - Violates: Issue #18 ("test every degraded mode").
  - Why: The provider-wait test hand-builds a policy that allows fallback, which
    production never produces for a rate limit. CallNotStarted is only raised
    by stubs.
  - Fix: Add offline tests for:
    - B1, both variants, checking the server's request count after the function
      returns
    - B2 and M1
    - HTTP 401, 429 with Retry-After, 404, 500 and context length, end to end
    - a slow-drip response
    - a late success from an abandoned worker during a later try
    - backoff growth across three or more tries

  Minor

  #: m1
  Where: retry_fallback.py:83-91
    (services/ai/src/receiptlens_ai/retry_fallback.py#L83-L91), 334
    (services/ai/src/receiptlens_ai/retry_fallback.py#L334)
  Requirement: §2, "alternative model"
  Problem: A fallback equal to the primary is accepted, then silently ignored
  Fix: Reject it in validation
  ────────────────────────────────────────
  #: m2
  Where: retry_fallback.py:265-270
    (services/ai/src/receiptlens_ai/retry_fallback.py#L265-L270)
  Requirement: §8, accurate records
  Problem: In every deadline test I ran, the outer check replaced the worker's
    own timeout message
  Fix: The M1 fix resolves this
  ────────────────────────────────────────
  #: m3
  Where: retry_fallback.py:4-31
    (services/ai/src/receiptlens_ai/retry_fallback.py#L4-L31), 355
    (services/ai/src/receiptlens_ai/retry_fallback.py#L355)
  Requirement: Maintainability only
  Problem: Scattered, duplicate imports; CallNotStarted is defined after its
    use; no final newline
  Fix: Tidy up
  ────────────────────────────────────────
  #: m4
  Where: vlm_extractor.py:193-198
    (services/ai/src/receiptlens_ai/vlm_extractor.py#L193-L198)
  Requirement: Maintainability only
  Problem: model is passed separately from the extractor, so provenance could
    name the wrong model
  Fix: Read it from the extractor

  Your three priority questions

  - Unknown restrictions: they block fallback. That is cautious, but stricter
    than the policy's wording (M2).
  - Can a worker start a call after the deadline? Yes (B1).
  - Can late responses affect the result? A late success cannot: each try has
    its own future, and nothing reads it after the timeout. A late failure can
    change what happens next (M1).

  M2 compliance: partial. Retries are bounded and use typed outputs, but B1, B2
  and M4 leave gaps.

  What holds up

  - Configuration: the §2 constraints are enforced.
  - Retry timing: backoff doubles, is capped and resets on fallback. Retry-After
    is respected.
  - Budgets and fallback: tries and time are shared, and the switch is one-way.
    Success stops immediately.
  - Interface and Repair Loop: extract() and repair() still return the same
    types, and repair.py is unchanged.
  - Hidden calls: DSPy retries and caching are off, and JSONAdapter does not
    fall back to another adapter. DSPy can resend on a stale reused connection,
    but each call here gets a fresh pool.

  Decisions for the team

  1. Unknown rate-limit scope: should it allow fallback? I recommend allowing it
     when the fallback uses a different provider, and blocking it otherwise.
     State the rule in the policy.
  2. Policy approval: the policy, early termination and the last-failure rule
     are still awaiting approval.
  3. Hard deadline for repair calls: direct extract() and repair() calls,
     including Blind Extractions, still have only the per-wait timeout. This
     predates the change and is outside the policy's scope.

  Deferred, not defects

  Your five listed items stay deferred. When you add OpenTelemetry, note that
  the new thread does not inherit the caller's context, so spans will lose their
  parent unless you pass it explicitly.

  Suggested order

  Fix B1, then B2 and M1, then M3, adding each regression test with its fix. M2
  needs decision 1 first, except for the context-length case. I'll wait for your
  approval before changing anything.

❯ I reviewed your findings and approved the following corrections.

  Blocking:

  B1 — Approved.
  Implement an atomic start-or-expire gate as close as possible to the actual
  model invocation, after preparation.
  Prevent calls from starting after the deadline, do not count calls that never
  started, and discard late successful responses.
  Document any remaining gap between the gate and the actual network request.

  B2 — Approved.
  Convert known pre-call configuration and setup failures to CallNotStarted,
  preserving the original cause.
  If no previous model failure exists, propagate the technical failure.
  Otherwise, return the last actual model failure and preserve the try records.
  Do not catch arbitrary exceptions or hide programming defects.
  Only treat an exception as pre-call when it is known that no model call
  occurred.

  Major:

  M1 — Approved.
  Discard late successful extraction outputs, but preserve the original
  classification and details of failures received before execution has
  returned.
  Late responses must never affect decisions already made.

  M2 — Partially approved.
  Keep the existing conservative approach:
  - Known model-specific restrictions may allow fallback.
  - Shared restrictions do not allow fallback.
  - Unknown restrictions do not allow fallback, even across different
  providers.
  - Treat ContextWindowExceededError as model-specific where supported.

  Defer further provider-specific classification decisions to ADR 9.
  Do not change the policy to allow fallback for unknown restrictions.

  M3 — Approved.
  Implement a shared, configurable limit on outstanding workers across
  extraction executions.
  Do not create a separate worker limit for each receipt.
  Keep the worker capacity occupied until the worker actually finishes,
  including after a local timeout.
  Waiting for worker capacity must count toward the execution time budget.
  If no worker becomes available before the deadline, do not start or count a
  model call.
  Do not introduce multiprocessing.
  Do not choose final production configuration values.

  M4 — Approved.
  Add offline regression tests covering all relevant findings, including:
  - Deadline races and unstarted calls.
  - Fallback setup failures.
  - Late permanent failures.
  - HTTP 401, 429, 404 and 500 responses.
  - Retry-After handling under the conservative fallback policy.
  - Context-window errors.
  - Slow-drip responses.
  - Isolation of late responses from subsequent tries.
  - Shared worker capacity limits.
  - Exponential backoff across multiple retries.

  Minor:

  m1 — Approved. Reject configurations with identical primary and fallback
  models.
  m2 — Approved as part of M1.
  m3 — Approved. Consolidate scattered and duplicate imports,
  move CallNotStarted before its use, and restore the final
  newline. Keep the cleanup limited to the modified files
  and avoid unrelated refactoring.m4 — Approved. Obtain model identity directly
  from the extractor to prevent inaccurate provenance.

  Constraints:
  - Preserve the public Extractor interface and the existing Repair Loop.
  - Preserve all existing tests and their assertions.
  - Do not introduce live model calls or new dependencies.
  - Do not choose providers, models or production thresholds.
  - Do not change ADR statuses or unrelated architecture decisions.
  - Do not modify documentation, OpenSpec, glossary, journal or improvement-log
  files without my explicit approval.
  - If a documentation change is necessary, show the exact proposed change and
  wait for approval.
  - Do not implement deferred telemetry, evaluation or persistence work.

  After applying the approved corrections, run:
  - uv run pytest
  - uv run pyright
  - openspec validate receiptlens-core-flow --strict
  - git diff --check

  Report each correction, its regression tests, the verification results,
  remaining limitations and the complete diff, including untracked files.

  Do not stage, commit or push. Wait for my approval.

● I'll start with the gate, since most of the other fixes depend on it. First I
  need to see where DSPy hands over to the engine, and which errors are certain
  to come before the call.

  Ran 3 shell commands (ctrl+o to expand)

● The ideal gate sits right before the HTTP send, after credentials are resolved
  and the body is built. I'll check whether DSPy has a supported hook there
  before settling for an earlier one.

  Ran 2 shell commands (ctrl+o to expand)

● There's no supported hook at the socket, so I'm measuring the leftover gap and
  checking what a misconfigured fallback raises before committing to an
  approach. · summary

  Ran 1 shell command (ctrl+o to expand)

● The gate sits after the roughly 1 s of cold preparation, since the call itself
  takes only about 35 ms, and an unknown provider fails with ImportError before
  it, so that counts as no call made. I'm now checking whether lock-timeout
  errors always come before the call. · summary

  Ran 1 shell command (ctrl+o to expand)

● Both are confirmed to happen before the call. Now the implementation, starting
  with the policy module.

  Ran 1 shell command (ctrl+o to expand)

● I'll fix the typing, and make stub LMs without a gate hook claim the gate just
  before the module runs. Then I'll add the tests.

  Ran 1 shell command (ctrl+o to expand)

● All tests pass, but the new short-deadline tests could be flaky because DSPy's
  first call is slow, so I'm adding a warm-up fixture and then checking on
  scratch copies that the tests fail when each fix is removed. · summary

  Ran 1 shell command (ctrl+o to expand)

● Each removed fix makes at least one new test fail, and the unmodified copy
  passes. Now the final verification, split into parallel parts that together
  cover the full suite.

  Ran 1 shell command (ctrl+o to expand)

● All the approved corrections are in, and every check passes. Nothing is
  staged, committed or pushed, and I didn't touch the journal, OpenSpec or any
  other documentation.

  Corrections

  ID: B1
  What changed: A locked StartGate lets either the call or the deadline win,
    never both. It sits at dspy.LM.__call__, after image and prompt
    preparation. If the deadline wins, no call is made or counted.
  Regression tests: test_no_call_starts_after_the_deadline,
    test_unstarted_call_keeps_the_last_failure, three gate tests including a
    200-round thread race
  ────────────────────────────────────────
  ID: B2
  What changed: Known setup failures become CallNotStarted with the original
    cause. With no earlier failure it is raised; otherwise the last failure
    and the tries are returned, with the cause in a new not_started field.
    Other exceptions still propagate.
  Regression tests: Missing key, provider backend not installed, primary setup
    failure, programming errors not hidden
  ────────────────────────────────────────
  ID: M1, m2
  What changed: Only late successes are discarded. Late failures keep their
    classification and details.
  Regression tests: test_late_permanent_failure_keeps_its_classification,
    test_late_response_does_not_affect_later_tries
  ────────────────────────────────────────
  ID: M2
  What changed: Context-window errors may use the fallback. Unknown
    restrictions still may not.
  Regression tests: HTTP 400, 401, 404, 429 and 500; Retry-After within and
    beyond the limit
  ────────────────────────────────────────
  ID: M3
  What changed: One process-wide worker limit. A worker's slot stays occupied
    until that worker really ends.
  Regression tests: Slow drip, limit shared by two executions, waiting counts
    as elapsed time
  ────────────────────────────────────────
  ID: M4
  What changed: All the cases you listed are covered, including backoff
    growth, cap and reset.
  Regression tests: 37 new tests in total
  ────────────────────────────────────────
  ID: m1
  What changed: Identical primary and fallback models are rejected.
  Regression tests: test_fallback_must_differ_from_primary
  ────────────────────────────────────────
  ID: m3
  What changed: Imports, class order and final newlines are tidied.
  Regression tests: None needed
  ────────────────────────────────────────
  ID: m4
  What changed: The model name comes from the extractor.
  Regression tests: Checked in the slow-drip test

  I also removed six of these fixes one at a time in scratch copies: the B1
  gate, B2, M1, M2's context-window rule, m1 and m4. I did the same with M3's
  rule of holding the slot. At least one new test failed each time.

  Verification

  - Pytest: 546 passed, 0 failed. I ran uv run pytest in three parallel parts
    that cover all 546 collected tests, not as one command.
  - Pyright: 0 errors.
  - OpenSpec strict validation: valid.
  - git diff --check: clean, and the untracked files are clean too.

  Please check

  - Worker limit must be set: run_vlm_first_extraction raises an error until
    configure_worker_limit(n) is called at startup. I chose this over a hidden
    default or no limit.
  - One existing test call changed: m4 removed the model argument, so
    test_hard_execution_deadline no longer passes it. All existing assertions
    are unchanged.

  Remaining limitations

  - Gap after the gate: DSPy still resolves credentials, builds the request and
    connects after the gate. This took about 35 ms with a 4 MB image. A call
    that starts just before the deadline can reach the network just after it,
    and it counts as a try. This is noted in the code.
  - Waiting for a worker uses up that call's own timeout, so the model may get
    less time when the system is busy.
  - A server that drips data forever holds its worker until the connection ends.
    Enough of these could use up the limit.
  - Some setup errors still propagate and lose the last failure: a malformed
    model name such as openai/, or the system failing to start a thread.

  Proposed documentation changes (not applied)

  In retry-fallback-policy.md (docs/retry-fallback-policy.md):

  1. §3, LMRateLimitError fallback cell. Replace Yes, unless the restriction is
     shared with:
  ▎ Only if known to be model-specific
  2. §3, new bullets:
  ▎ - An unknown restriction does not permit Fallback, even with a different
  provider. Provider-specific classification is deferred to ADR 9.
  ▎ - ContextWindowExceededError is model-specific.
  3. §2, new bullets:
  ▎ - fallback_model must differ from primary_model.
  ▎ - The number of outstanding model call workers is limited per process and
  must be configured. A worker counts until it ends, also after a local timeout.
  4. §5, new bullets:
  ▎ - Waiting for a worker counts toward the call's time limit and
  max_elapsed_seconds. If none is free in time, no call is made or counted.
  ▎ - A call may start only before its deadline. A call that starts just before
  it can reach the network just after it, and counts as a try.

  Item 1 matters most, because the policy currently contradicts the behaviour
  you approved.

  Complete diff

  It includes the untracked files, and also your own earlier journal edit:
  /tmp/claude-1000/s/128478492163/scratchpad/complete.diff

  This is a temporary location, so copy the file if you want to keep it.

  Waiting for your approval on the code and on the four documentation changes.

❯ I approve the four proposed documentation changes in
  retry-fallback-policy.md only. Keep the policy pending team approval.

  I also approve the explicit worker-limit configuration,
  the worker waiting-time behaviour, and the test adjustment.

  Before committing:

  1. Handle known malformed-model and thread-start failures without
     losing previous model failures or try records. Ensure worker
     capacity is released if a thread fails to start.
  2. Verify that worker-limit configuration cannot bypass the shared
     limit while workers are active.
  3. Add regression tests for these cases.
  4. Run the complete pytest suite in a single invocation, followed
     by pyright, strict OpenSpec validation and git diff --check.

  Do not change unrelated files, introduce new dependencies,
  or choose production configuration values.

  Report the incremental diff and final results.
  Do not stage, commit or push without my approval.

● Taking a snapshot first so the incremental diff is exact, and checking how
  DSPy handles other malformed model names.

  Ran 1 shell command (ctrl+o to expand)

● The existing thread-start handler double-frees the slot if an interrupt
  arrives after launch, so I'll narrow it to the case where nothing launched.
  For the worker limit, I'll block changes to it while workers are still
  running. · summary

  Ran 1 shell command (ctrl+o to expand)

● The remaining fixes and the four policy changes are in, and all checks pass.
  Nothing is staged, committed or pushed.

  What changed

  1. Malformed models and thread-start failures
     - A model name with no ID, such as openai/, and a thread that can't start
       now both become CallNotStarted with the original cause. After an earlier
       model failure, that failure and the try records are returned.
     - Any other ValueError still propagates, so defects aren't hidden.
     - The worker slot is released if the thread fails to start. I also fixed a
       bug from my previous round: an interrupt just after the thread launched
       could have released the slot twice.
  2. Worker limit bypass
     - There was a gap: the count was never lost, but raising the limit while
       workers were active let more start.
     - The limit now can't change while any worker is outstanding, including one
       abandoned after a timeout. Setting the same value again is allowed and
       doesn't reset the count.
     - To change the limit, wait until no workers are active.
  3. Policy document
     - I applied the four approved changes to retry-fallback-policy.md
       (docs/retry-fallback-policy.md). The status is still "Proposed, pending
       team approval".
     - The only difference from the approved wording is that "ADR 9" is now a
       link.

  New regression tests

  - Malformed model: as fallback, it keeps the last failure and tries; as
    primary, it is a technical failure. An unrelated ValueError is not hidden.
  - Thread start: a failure on the first call releases the only slot, and the
    next run succeeds. A failure on a later call keeps the last failure and its
    try.
  - Worker limit: it can't be raised or lowered while workers are active,
    including an abandoned one. With 8 threads also trying to raise it, no more
    than 2 workers were ever active.

  I replaced test_new_worker_limit_counts_running_workers, which I added last
  round, because it expected the limit to be changeable while workers were
  running. Your original tests are unchanged in this round.

  Final results

  ┌────────────────────────────────────────────┬────────────────────────────┐
  │                   Check                    │           Result           │
  ├────────────────────────────────────────────┼────────────────────────────┤
  │ uv run pytest (single invocation)          │ 554 passed in 42.57 s      │
  ├────────────────────────────────────────────┼────────────────────────────┤
  │ uv run pyright                             │ 0 errors                   │
  ├────────────────────────────────────────────┼────────────────────────────┤
  │ openspec validate receiptlens-core-flow    │ Valid                      │
  │ --strict                                   │                            │
  ├────────────────────────────────────────────┼────────────────────────────┤
  │ git diff --check                           │ Clean, including untracked │
  │                                            │  files                     │
  └────────────────────────────────────────────┴────────────────────────────┘

  Incremental diff

  It covers only this round, in five files: the policy, the two source files and
  the two test files.
  /tmp/claude-1000/s/128478492163/scratchpad/incremental.diff

  The main source changes are in retry_fallback.py:81
  (services/ai/src/receiptlens_ai/retry_fallback.py#L81) and
  vlm_extractor.py:231 (services/ai/src/receiptlens_ai/vlm_extractor.py#L231).

  Before you commit

  docs/journal.md also has your own uncommitted entry, with the end time,
  checkboxes, commit and session export still to fill in. Do you want it in this
  commit or a separate one?

  Waiting for your approval to stage and commit.
❯ I approve the final corrections.

  Before committing, complete the existing Retry and Fallback
  Implementation session in docs/journal.md, following the exact
  existing journal structure and AGENTS.md.

  Include:
  - Completed implementation and tests.
  - Review findings and approved corrections.
  - My decision to retain conservative fallback classification.
  - My decision to use a shared configurable worker limit.
  - Final verification results: 554 tests passed, zero pyright errors
    and valid OpenSpec.
  - Remaining limitations and deferred decisions.
  - Next steps and team approvals still required.

  Update the improvement log with relevant agent errors identified
  during the session, using the existing format and accurate attribution.

  Do not modify earlier journal entries.
  Leave the personal reflection, commit reference and session export
  link for me to complete.
  Do not create additional documentation files.

  Show me the documentation diff.
  Do not stage, commit or push yet.

  Read 1 file, ran 3 shell commands (ctrl+o to expand)

● Written for: the ReceiptLens team and course reviewers.

  The journal entry is complete except for your three parts, and the improvement
  log has two new entries. Earlier entries in both files are identical to
  before. Nothing is staged, committed or pushed.

  Journal diff (this round)

  -| End | HH:MM |
  +| End | 22:15 |

   #### Achieved
  -(nine unchecked items)
  +- [x] Configuration and validation, including rejection of a fallback
  +  that is the same as the primary model.
  +- [x] Failure classification.
  +- [x] Retry mechanism.
  +- [x] Backoff policy, including provider-requested waiting periods.
  +- [x] Fallback mechanism with an irreversible switch.
  +- [x] Execution time and extraction try limits, with a hard deadline
  +  for each call of the First Extraction.
  +- [x] Extraction try records. Calls that never started are not counted.
  +- [x] Offline unit and integration tests, using stubs and a local fake
  server.
  +- [x] Code review by Claude Code: 2 Blocking, 4 Major and 4 Minor findings.
  +  Claude Code applied the corrections that Tevel approved:
  +  - A model call can no longer start after its deadline (B1).
  +  - A setup failure of the fallback no longer loses the last actual
  +    failure or the try records (B2).
  +  - A late failure keeps its classification, and a late success is discarded
  (M1).
  +  - `ContextWindowExceededError` permits the fallback (M2, partly approved).
  +  - Outstanding workers are limited for the whole process (M3).
  +  - Regression tests were added for the findings (M4), and the four Minor
  +    findings were corrected.
  +- [x] Follow-up corrections: malformed model names, threads that cannot
  start,
  +  and changes of the worker limit while workers are active.
  +- [x] The policy was updated with the four changes that Tevel approved.
  +  It is still proposed.
  +- [x] Two agent errors recorded in the improvement log (E21, E22).
  +- [x] Verification: 554 pytest tests passed, Pyright reported zero errors,
  +  and strict OpenSpec validation passed.
  +
  +No live model calls were made. The component is in retry_fallback.py and
  +vlm_extractor.py.

   #### Blockers / Decisions
  +No whole-team decision was made in this session. The decisions are Tevel's:
  +
   - Decision: Implement the existing proposed Retry and Fallback
  -  Policy without changing previously agreed behavior.
  +  Policy. The approved corrections later refined it.
  +- Decision: Keep the conservative fallback classification. An unknown
  +  restriction does not permit the fallback, even with a different provider.
  +  Claude Code had recommended permitting it for a different provider.
  +  Provider-specific classification is deferred to ADR 9.
  +- Decision: Use one configurable worker limit, shared by all First
  +  Extractions in the process. It must be set explicitly, and it cannot
  +  change while workers are outstanding. Multiprocessing was excluded.
  +- Decision: Waiting for a worker counts toward the time limit of the call
  +  and toward the execution time budget.
   - Blocker: The policy is still pending whole-team approval.
   - Blocker: Provider and model selection remain open under ADR 9.
  -- Blocker: Final numerical configuration values require Dev experiments.
  -- Known limitation: The current Extractor timeout limits inactivity
  -  rather than the entire model call.
  +- Blocker: Final numerical configuration values, including the worker
  +  limit, require Dev experiments.
  +- Known limitation: A call that starts just before its deadline can reach
  +  the network just after it, and counts as a try.
  +- Known limitation: A provider that sends data very slowly keeps its worker
  +  occupied until the connection ends.
  +- Known limitation: Direct `extract()` and `repair()` calls, including
  +  Blind Extractions, still limit inactivity rather than the entire model
  call.
  +- Deferred: OpenTelemetry, token and cost aggregation, Evaluation Harness
  +  integration, and keeping the try budget across Delivery Attempts.

   #### Next
  -| TBD | Tevel Schlezinger | TBD |
  +| Approve or reject the Retry and Fallback Policy, including the early end
  and the last-failure rule of EXT-04 | Whole team | Not set |
  +| Review the early end and the last-failure rule of EXT-04 | Roni Ostrovsky |
  Not set |
  +| Decide the provider, model and fallback (ADR 9), then the provider-specific
  classification | Whole team | Not set |
  +| Choose the configuration values and the worker limit with Dev experiments |
  Tevel Schlezinger | Not set |
  +| Set the worker limit at startup when the component is integrated | Tevel
  Schlezinger | Not set |
  +| Decide whether repair calls also need a hard deadline | Whole team | Not
  set |
  +| Add OpenTelemetry spans, tokens and cost for every model call | Tevel
  Schlezinger | Not set |

  For readability, I shortened the links and collapsed the nine removed
  checklist lines above.

  Improvement log: two new entries

  Both are my errors, class bug, and neither was committed:

  - E21, the shared worker limit could be raised while workers were active. I
    also wrote a test that expected this. It was found because you asked me to
    verify the limit.
  - E22, a worker could be released twice. This affected an interrupt arriving
    just after the thread started. I found it by reading Python's thread code
    while making the correction you asked for. The entry states that no test
    covers the interrupt itself.

  I didn't log the defects from the original review (B1, B2 and the rest) as
  agent errors, because I don't know who wrote that code. If an agent wrote it,
  tell me and I'll add them.

  Full documentation diff

  This has the exact text of both files, plus the policy changes you already
  approved:
  /tmp/claude-1000/s/128478492163/scratchpad/docs.diff

  Please check

  - End time: I set it to 22:15, when I wrote the entry. Change it if you count
    the remaining work.
  - Owners in Next: I assigned these from the policy and Issue #18. Target dates
    are "Not set".
  - Yours to complete: the personal reflection, commit reference and session
    export are still TODO.

  I didn't rerun the tests, because only documentation changed. git diff --check
  is clean. Waiting for your approval to stage and commit.