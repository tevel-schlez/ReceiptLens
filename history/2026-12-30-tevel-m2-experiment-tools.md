
● First I'll confirm the checkout is quiet, then read the harness, metrics and
  repair loop to find what's really missing.

  Ran 3 shell commands (ctrl+o to expand)
  ⎿  Skills restored (claude-api)

● The four gaps are confirmed. Next I'll read the pipeline, the extractor and
  the fake-server tests, since the new code has to plug into them.

  Ran 4 shell commands (ctrl+o to expand)

● The design is settled: the sweep will replay saved answers through the real
  run_repair_loop, and the provider-reported model goes into the audit without
  touching core. I still need a few details before continuing. · summary

  Ran 4 shell commands (ctrl+o to expand)

● The replay extractor has to subclass VLMExtractor because run_blind_extraction
  only accepts that type. Next I'll save the provider's reported model name and
  add two config helpers for the sweep, starting with the production side.
  · summary

  Ran 1 shell command (ctrl+o to expand)

● Production side done. Now the three evaluation tools: preflight, smoke and
  run; a usage report that absorbs arithmetic_check.py; and the offline Repair
  Limit sweep.

  Ran 1 shell command (ctrl+o to expand)

● The refusals work, and each run lists everything missing at once without
  creating a folder. optimize.py also makes paid calls but only has the EXT-09
  gate, so it should share these checks.

  Ran 1 shell command (ctrl+o to expand)

● I'll share the guards with the optimizer and fix the typing. Then come the
  end-to-end tests, with one local server that answers in both the OpenAI and
  Anthropic formats.

  Ran 3 shell commands (ctrl+o to expand)

● Three of the four test failures come from the test's own assumptions, like
  tuple versus list and sort order. The fourth might be a real defect, since a
  successful Anthropic call is showing unknown tokens, so I'm checking that
  before changing the assertion. · summary

  Ran 1 shell command (ctrl+o to expand)

● The code is correct; the unknown cache counts came from my fake server
  omitting them, not from DSPy. I'm fixing the fake server and the three test
  assumptions next. · summary

  Ran 1 shell command (ctrl+o to expand)

● The sweep matches the real runs at every limit, for all three repair arms. I'm
  updating the docs next, starting with the rest of the journal entry.
  · summary

  Ran 2 shell commands (ctrl+o to expand)

● The test showed sampling holds our pipeline's settings, so DSPy's 64,000-token
  Haiku limit won't show as a difference. I'm fixing that sentence, adding an
  equal-conditions test, updating the journal, and then running one full
  verification. · summary

  Ran 1 shell command (ctrl+o to expand)

● Everything is green: 1,677 tests passed and 2 were skipped. Last step is the
  journal entry.

  Ran 1 shell command (ctrl+o to expand)

● The experiment tools are ready and tested offline, but no model has been run.
  Live runs are refused until the missing approvals, keys and contract tag are
  in place. Nothing is committed or pushed, and the other session is idle.

  Already in place

  - The harness, metrics and compare.py cover accuracy, latency, cost and the
    Baseline comparison; I left them unchanged.
  - The pipeline already had Retry, Fallback, all four Repair Loop
    configurations, the audit file and the provider gate.
  - From earlier in this session: the compiled program support, the optimizer,
    and the plans for ADR 9 and ADR 10.

  Added now

  - experiment.py (eval/experiment.py) has check, smoke and run. It lists
    everything that is missing and makes no call or folder until all of it is
    fixed. --model, --repair-limit and --compiled-program replace editing files.
  - run_report.py (eval/run_report.py) counts calls, tokens, cost and failures
    for first tries, Retries, Fallback, Blind Extractions and Repair Attempts.
    Unknown costs are never counted as 0. It also shows sampling settings, model
    versions and any condition that differs between runs.
  - repair_sweep.py (eval/repair_sweep.py) works out Repair Limits 0 to 4 from
    one paid run. In tests it matched separate runs at the limits the
    configurations allow.
  - Audit file: it now saves the model version the provider reports for each
    call.
  - Optimizer: it now has the same approval, key and contract checks.
  - Gemini: a configuration is ready, but the full workflow was not tested with
    Google's answer format.
  - Docs: ADR 9 stays Proposed and is marked postponed, with the research kept.
    ADR 10, the experiment instructions and the journal are updated. The
    improvement log had nothing new to add.

  Verification

  - 1,677 tests passed and 2 were skipped.
  - Pyright shows 0 errors, and the strict OpenSpec, lockfile and whitespace
    checks pass.

  Remaining blockers

  ┌──────────────────────────────────────────────────┬──────────────────────┐
  │                     Blocker                      │         Who          │
  ├──────────────────────────────────────────────────┼──────────────────────┤
  │ Does the Gemini ID satisfy M2 rule 4, and does   │ Course staff; the    │
  │ the account show the credit?                     │ member with AI Pro   │
  ├──────────────────────────────────────────────────┼──────────────────────┤
  │ Finalists, decision rule, $30 budget, ADR 14     │ Whole team, Roni     │
  │ terms                                            │                      │
  ├──────────────────────────────────────────────────┼──────────────────────┤
  │ Contract merged and tagged m2-contract           │ Aviel                │
  ├──────────────────────────────────────────────────┼──────────────────────┤
  │ API keys, the dev receipts, and a written        │ Tevel                │
  │ prediction                                       │                      │
  ├──────────────────────────────────────────────────┼──────────────────────┤
  │ What a Retry changes after a schema failure; ADR │ Whole team           │
  │  19                                              │                      │
  ├──────────────────────────────────────────────────┼──────────────────────┤
  │ Harness cannot open test_official for the final  │ Shay, Aviel          │
  │ run                                              │                      │
  ├──────────────────────────────────────────────────┼──────────────────────┤
  │ Auto-post Precision and Coverage stay empty      │ Roni                 │
  │ until the categorizer (PR #29) is integrated     │                      │
  └──────────────────────────────────────────────────┴──────────────────────┘

  - Approving a model needs one small code change: its entry in
    RECORDED_PROVIDERS, because EXT-09 forbids doing this through a setting. The
    steps are here (eval/experiments/adr-0009/README.md#record-a-model).
  - PR #27 is already merged without this work, so it needs another way into
    main.

  Commands for the live runs

  export OPENAI_API_KEY=... ANTHROPIC_API_KEY=...
  LITELLM_LOCAL_MODEL_COST_MAP=true
  D=$(date +%F); PREDICTION="<sentence from the journal>"
  python3 data/fetch_cord.py --split dev

  # 1. Compare the finalists. Repeat with M=claude-haiku-4.5
  M=gpt-5.4-mini; C=eval/experiments/adr-0009/$M.json; OUT=eval/runs/$M-dev-$D
  uv run python eval/experiment.py check --config $C --out $OUT --prediction
  "$PREDICTION"
  uv run python eval/experiment.py smoke --config $C --confirm-paid-calls
  uv run python eval/experiment.py run --config $C --out $OUT --prediction
  "$PREDICTION" --confirm-paid-calls
  uv run python eval/compare.py --old eval/runs/baseline-v2-dev-2026-12-25 --new
  $OUT --out eval/runs/baseline-v2-against-$M-dev-$D.json
  uv run python eval/run_report.py eval/runs/gpt-5.4-mini-dev-$D
  eval/runs/claude-haiku-4.5-dev-$D   # after both runs

  # 2. Compile the program with the chosen model
  MODEL=<chosen model>
  uv run python eval/optimize.py --model $MODEL --out
  artifacts/extraction-gepa-$D --confirm-paid-calls

  # 3. Repair Loop, all four configurations
  for ARM in arm-0-no-repair arm-1-repair-attempts arm-2-blind-extractions
  arm-3-both; do
    uv run python eval/experiment.py run --config
  eval/experiments/repair-loop/$ARM.json --model $MODEL \
      --out eval/runs/hook-$ARM-dev-$D --prediction "$PREDICTION"
  --confirm-paid-calls || break
  done
  uv run python eval/repair_sweep.py eval/runs/hook-arm-3-both-dev-$D   # also
  for arms 1 and 2
  The run order (eval/experiments/README.md) has the costs and the
  compiled-program comparison. The hook experiment (docs/m2-hook-experiment.md)
  has the comparisons between configurations.

  Want me to commit this session's work to the local branch
  18-m2-vlm-evaluation, without pushing it?

❯ Before committing, perform a focused final review.

  - Verify that the working tree contains only the intended changes and
  distinguish any changes made by the other session.
  - Verify that deriving Repair Limit results from a single run is
  methodologically valid, including trigger rotation, switching thresholds and
  nondeterministic model responses. Do not claim equivalence beyond what the
  tests establish.
  - Verify GEPA and compiled-program integration against the M2 requirements.
  - Keep the $30 budget explicitly proposed, not approved.
  - Confirm that all documentation and research findings are preserved.

  Since PR #27 has already been merged, prepare a safe plan to bring these
  changes onto a new branch based on the latest main, without losing work or
  duplicating merged changes.

  Do not repeat completed research or implement unrelated improvements. Do not
  commit or push yet. Give me a concise report.

● I'll start with the working tree and how it relates to the merged main, then
  the sweep logic and the M2 text on optimizers.

  Ran 3 shell commands (ctrl+o to expand)

∷ Interrupted · What should Claude do instead?

❯ keep going

● main has the same files as my base commit, so moving the work is low risk. The
  sweep tests only ever hit one trigger, so trigger rotation is unproven; I'm
  reading the M2 compilation text and adding a harder sweep test next. · summary

  Ran 2 shell commands · 1 failed (ctrl+o to expand)
● Rotation and random answers check out value by value. I'm fixing overstated
  wording, marking the budget as proposed, reviewing ADR removals, and
  rehearsing the branch move in a throwaway clone. · summary

  Ran 1 shell command · 1 failed (ctrl+o to expand)

● The rehearsal merge matches the working tree with no conflicts; I'm updating
  the journal and rerunning the full checks once, since the review touched a
  test and some text. · summary

  Ran 1 shell command (ctrl+o to expand)

● The work is ready to commit. The review found one gap in the Repair Limit
  tests and some wording that claimed too much; both are fixed. All 1,680 tests
  pass (2 skipped), and the Pyright, OpenSpec, lockfile and whitespace checks
  pass. Nothing is committed or pushed.

  Working tree

  - Only this session's changes are there: 24 entries in git status, all
    intended.
  - The other session's edits are not mixed in. They are in commit cb3134c, and
    Roni's are in 5957b0a. Both are already in main, and the other session is
    idle.
  - The "deleted" ADR 18 is a rename. It is now ADR 19
    (docs/adr/0019-ai-decomposition.md), with only the title and a note changed,
    because the frozen contract uses number 18.

  Repair Limit results from one run

  The method is valid for comparing limits on the answers of that one run, and
  no further.

  Point: Trigger rotation
  Finding: It depends only on earlier calls, not on how many are left. The
    tests had never exercised it, so I added Receipts with several faults and
    random answers. Every extracted value matches a separate run that gets the
    same answers
  ────────────────────────────────────────
  Point: Switching threshold
  Finding: Only the configured switch after 2 calls is covered; another
    threshold needs its own run. With both steps on, limits 1 and 2 show Blind
    Extractions only
  ────────────────────────────────────────
  Point: Changing model answers
  Finding: Not covered. A new live run can differ even at temperature 0, and
    the tests use a server that repeats its answers
  ────────────────────────────────────────
  Point: Choosing the limit
  Finding: One Receipt can decide the suggested limit, so the plan now also
    compares rule passes, broken Receipts, cost and latency

  ADR 10, the hook experiment (docs/m2-hook-experiment.md) and the tool's
  description now state these limits.

  GEPA and the compiled program

  - Meets M2 so far: GEPA is one of the three optimizers M2 allows. It uses only
    the fixed optimizer slice, records its cost and saves the program with its
    instructions. The compiled program runs through the pipeline, and compare.py
    makes the paired comparison.
  - Still missing, because it needs live runs: the program in artifacts/, its
    real cost, a member reading its instructions, and the comparison itself.
  - Watch for: GEPA optimises only the total, so also check Field-level F1
    before submitting the compiled program.

  Budget and research

  - The $30 is now marked as proposed and not approved in ADR 9 and the run
    order, and as proposed in the journal.
  - The model comparison, sources, costs, privacy findings and Gemini credit
    research are all still in ADR 9 (docs/adr/0009-provider-and-model.md), which
    stays Proposed.

  Plan for the new branch

  main has exactly the same files as my starting commit. I rehearsed steps 2 and
  3 in a temporary clone: no conflicts, nothing merged twice, and the same
  files as here.

  1. Back up the changes outside the repository, as a patch plus the new files.
  2. Create the branch with git switch -c 18-m2-experiment-tools origin/main.
     Uncommitted work moves along, so no stash, rebase or cherry-pick is needed.
  3. Commit by file name, code and tests first, then documentation. Then check
     that the result matches the backup.
  4. Push and open a PR only when you approve each. The old branch stays
     untouched.

  Expected conflicts later: the journal will conflict with Aviel's contract
  branch and Roni's PR #29 branch. The ADR index will also conflict with
  Aviel's. In both files, keep both sides.

  Shall I do steps 1 to 3: back up the changes, create the local branch
  18-m2-experiment-tools from the latest main, and commit this work there
  without pushing?

❯ Approved. Proceed with steps 1–3.

  - Back up all intended changes.
  - Create 18-m2-experiment-tools from the latest origin/main.
  - Commit the implementation and tests separately from the documentation.
  - Complete the requested Aviel handover document and include it in the
  documentation commit.
  - Verify that no work was lost, duplicated or unintentionally changed.
  - Update the journal and improvement log where required.

  Leave my personal reflection and session export for me.

  Then provide the commit hashes, final branch status and a proposed PR title
  and description.

  Do not push or open the PR until I approve.

● Before anything moves, I'll check the state and look for the handover request:
  I don't have one for Aviel in my notes, so it may have been made elsewhere.

  Ran 2 shell commands (ctrl+o to expand)

● No handover request exists in the repository or any earlier session, so I'll
  treat this message as the request and base the document on Aviel's tasks in
  issue #19. Backup and branch come first.

  Ran 1 shell command (ctrl+o to expand)

● Backup and branch are verified identical. Committing the implementation and
  tests first.

  Ran 1 shell command (ctrl+o to expand)

● E34 explains why the draft was wrong, and I wrote that from memory. I'll check
  it in the session record before committing it.

  Ran 2 shell commands · 1 failed (ctrl+o to expand)

● The record shows the draft cited only the terms, and the usage-policies page
  was read later. I'm committing the documentation next, then checking the
  committed state against the backup and running the full checks. · summary

  Ran 1 shell command (ctrl+o to expand)

● The work is committed locally in two commits on 18-m2-experiment-tools.
  Nothing has been pushed and no PR is open.

  Commits

  ┌─────────┬─────────────────────────────────────────────────────┐
  │  Hash   │                       Content                       │
  ├─────────┼─────────────────────────────────────────────────────┤
  │ c1099c9 │ Implementation, configurations and tests (21 files) │
  ├─────────┼─────────────────────────────────────────────────────┤
  │ ca5b998 │ Documentation (12 files)                            │
  └─────────┴─────────────────────────────────────────────────────┘

  Branch status: clean, two commits ahead of the latest origin/main (7cc83de),
  and not on GitHub yet.

  Verification

  - Nothing lost: every backed-up file is in the commits. All match the backup
    except the journal and the hook experiment, which I edited afterwards on
    purpose.
  - Nothing duplicated: the branch adds only these two commits to main. The only
    additions since the backup are the handover and the improvement log
    entries.
  - Checks on the committed state: 1,680 tests passed and 2 were skipped.
    Pyright, strict OpenSpec, lockfile and whitespace checks pass.
  - Backup: /home/tevel/projects/software-engineering-with-llms/backup-18-m2-exp
    eriment-tools-2026-12-30. Delete it once the PR is merged.

  Documents

  - Handover (docs/m2-aviel-handover.md) (written for: Aviel, as evaluation
    owner). I found no earlier request with details, so I based it on issue #19.
    It covers what we need from Aviel first, what is ready for each task, where
    the report's numbers come from, and the known limits. The handover talk
    section is empty for the two of you.
  - Improvement log (docs/improvement-log.md): E33 covers the sweep claim that
    went beyond its tests. E34 covers the wrong statement about Google's data
    retention.
  - Journal (docs/journal.md): updated. Your reflection is empty, and the
    session export is still yours to add.

  Proposed PR

  Written for: the team members reviewing it.

  Title: M2 (#18): Experiment tools, compiled program and VLM selection proposal

  Part of #18. Prepares the evaluation runs of #19. Follows PR #27.

  **No live model has been called, so there are no results here.** The choice of
  the provider and model is postponed.

  ## What is new
  - `eval/experiment.py`: checks, smoke-tests and runs one configuration. It
  refuses to start while an approval, an API key, the `m2-contract` tag, a
  prediction or the receipts are missing.
  - `eval/run_report.py`: calls, tokens, cost and failures per step, and the
  conditions in which runs differ.
  - `eval/repair_sweep.py`: Repair Limits 0 to 4 from the saved answers of one
  run (ADR 10).
  - `eval/optimize.py` and `compiled_pipeline.py`: compile the Extraction
  program with GEPA and run it. No examples are used, because of EXT-08.
  - Configurations for the ADR 9 candidates and the four Repair Loop arms.
  - The audit file saves the model that the provider reports. OpenAI requests
  send `store: false`.

  ## Documents
  - ADR 9 and ADR 10: Proposed, not decided.
  - The decomposition ADR moves from 18 to 19, because the frozen contract uses
  18.
  - Run order, hook experiment design and handover to Aviel. Hypotheses and
  predictions are empty for the members.

  ## Please review
  - **Everyone:** the finalists, the decision rule and the proposed budget of 30
  USD in ADR 9. Merging this PR does not approve them.
  - **Aviel:** `docs/m2-aviel-handover.md` and `docs/m2-hook-experiment.md`.
  - **Roni:** the proposed ADR 14 rows in ADR 9.
  - **Shay:** the new files in `eval/`. The harness and the metrics are
  unchanged.

  ## Limits
  - The sweep compares limits on the answers of one run. A new live run can
  differ, and another switching threshold needs its own run.
  - Auto-post figures stay empty until the categorizer (#29) is integrated.
  - The harness cannot open `test_official` yet.
  - The full workflow was not tested with Google's answer format.

  ## Checks
  1680 tests pass and 2 are skipped, all offline. Pyright, strict OpenSpec
  validation and the lockfile check pass.

  Expected conflicts: `docs/journal.md` with #29, and `docs/journal.md` and
  `docs/adr/README.md` with `19-m2-contract-freeze`. Keep both sides.

  🤖 Generated with [Claude Code](https://claude.com/claude-code)

  If you want your reflection and the session export in this PR, add them before
  the push.

  Shall I push the branch 18-m2-experiment-tools to GitHub and open this PR
  against main?

❯ Approved. Finalize the journal, link my session export, commit the remaining
  documentation changes, push 18-m2-experiment-tools and open the proposed PR
  against main.

  Temporary handover instructions for Aviel

  Create a temporary file named docs/aviel-instructions.md containing practical
  instructions addressed directly to Aviel.

  Use the existing handover document, implementation, ADRs and experiment plans
  as sources. Do not duplicate the architectural documentation unnecessarily.

  Include:

  1. The exact branch and commit from which Aviel should continue.
  2. A summary of completed work, so that he does not repeat implementation,
  research or tests unnecessarily.
  3. An ordered checklist of all remaining tasks, grouped into immediate
  actions, external blockers, experiments and submission tasks.
  4. Instructions for obtaining the remaining team and course staff approvals.
  5. The Gemini student-credit alternative and the unresolved dated-model
  requirement.
  6. Instructions for choosing the provider and finalizing ADR 9 according to
  the experimental results.
  7. Contract freeze requirements and creation of the m2-contract tag.
  8. Categorizer integration and other remaining dependencies.
  9. Exact commands and configuration paths for smoke tests, candidate
  evaluation, Baseline comparison, GEPA optimization, compiled-program
  evaluation, the four Repair Loop arms and the Repair Limit sweep.
  10. Expected output files, metrics, cost estimates and criteria for
  interpreting the results.
  11. Instructions for finalizing ADR 10 and completing the evaluation report.
  12. Final test execution and submission requirements.
  13. Remaining reviews, documentation updates and team decisions.
  14. Known limitations and work explicitly deferred to M3.

  State explicitly that:
  - Aviel should continue independently using the existing implementation.
  - No paid calls are permitted before the required approvals.
  - Sealed test data must remain untouched until the authorized final
  evaluation.
  - Offline verification does not constitute real model evaluation.
  - Proposed decisions must not be treated as approved.
  - This instruction file is temporary. After completing its checklist, Aviel
  must delete docs/aviel-instructions.md and commit its removal. Permanent
  ADRs, journal entries, evaluation documentation and evidence must be
  preserved.

  GitHub

  - Include the temporary instruction file in the PR.
  - Request reviews from Aviel, Shay and Roni.
  - Post a concise comment addressed to Aviel, linking the instructions and
  identifying his immediate priorities.
  - Mention in the PR description that Aviel is taking over the remaining
  evaluation work.
  - Do not close Issue #18 or merge the PR.

  Do not conduct further research, make live model calls or introduce new
  implementation changes.

  Return the PR link, the direct link to Aviel's instruction file, the
  permanent handover document link, the final commit hash and the remaining
  blockers with their owners.

● I'll check what you've added since the commit (export, reflection) and collect
  the facts the instructions need: reviewers' logins, PR #29's questions and
  the M2 submission rules.

  Ran 3 shell commands (ctrl+o to expand)

● The session export isn't in history/ yet, and I can't link a file that doesn't
  exist, so I'll check whether it was saved elsewhere. I'm also confirming a
  few facts the commands depend on.

  Ran 1 shell command (ctrl+o to expand)

● No session export exists on the machine, so I'm pushing without it and leaving
  that journal item open. M2 is due tonight and the sealed run happens only
  once, so Aviel should build categories before it. · summary

  Ran 1 shell command (ctrl+o to expand)

● The links, file paths and command syntax all check out, and the preflight
  still refuses to run. Next: commit, push and open the PR.

  Ran 2 shell commands (ctrl+o to expand)

● PR #30 is open against main, with reviews requested from Aviel, Shay and Roni.
  Your session export is not linked, because no export of this session exists
  in history/ or anywhere else I searched. The journal and the PR both list it
  as still open.

  Links

  - PR: https://github.com/tevel-schlez/ReceiptLens/pull/30
  - Aviel's instructions (temporary): https://github.com/tevel-schlez/ReceiptLen
    s/blob/18-m2-experiment-tools/docs/aviel-instructions.md
  - Permanent handover: https://github.com/tevel-schlez/ReceiptLens/blob/18-m2-e
    xperiment-tools/docs/m2-aviel-handover.md
  - Comment to Aviel:
    https://github.com/tevel-schlez/ReceiptLens/pull/30#issuecomment-8221050869
  - Final commit: b68e48b73fbc4dd04dbeaa91a580383a83e777a5

  GitHub reports no merge conflicts with main. The PR is not merged and Issue
  #18 is still open. Only documentation changed since the last full test run, so
  I did not repeat it.

  Remaining blockers

  ┌────────────────────────────────────────────────────┬────────────────────┐
  │                      Blocker                       │       Owner        │
  ├────────────────────────────────────────────────────┼────────────────────┤
  │ Finalists, decision rule, proposed $30 budget and  │ Whole team         │
  │ API keys                                           │                    │
  ├────────────────────────────────────────────────────┼────────────────────┤
  │ ADR 14 terms for the providers                     │ Whole team; Roni   │
  │                                                    │ for the ADR        │
  ├────────────────────────────────────────────────────┼────────────────────┤
  │ Contract merged and tagged m2-contract             │ Aviel              │
  ├────────────────────────────────────────────────────┼────────────────────┤
  │ Gemini only: written answer on the undated ID,     │ Course staff;      │
  │ before the tag                                     │ Aviel asks         │
  ├────────────────────────────────────────────────────┼────────────────────┤
  │ Gemini only: check that the $10 credit is shown    │ Member with Google │
  │                                                    │  AI Pro            │
  ├────────────────────────────────────────────────────┼────────────────────┤
  │ Ten categorizer questions (PR #29), then its merge │ Whole team, Roni   │
  ├────────────────────────────────────────────────────┼────────────────────┤
  │ Saving each Receipt's category in a run            │ Roni, Shay         │
  ├────────────────────────────────────────────────────┼────────────────────┤
  │ A one-time way for the harness to open             │ Shay, Aviel        │
  │ test_official                                      │                    │
  ├────────────────────────────────────────────────────┼────────────────────┤
  │ Hypotheses and predictions before each run         │ Aviel, or whoever  │
  │                                                    │ runs it            │
  ├────────────────────────────────────────────────────┼────────────────────┤
  │ Retry rule after a schema failure; ADR 19          │ Whole team         │
  ├────────────────────────────────────────────────────┼────────────────────┤
  │ Session export, journal reflection and             │ You                │
  │ docs/reflections/m2-tevel.md                       │                    │
  └────────────────────────────────────────────────────┴────────────────────┘

  - Time is short: M2 is due this evening, and the approvals will probably take
    longest. The instructions tell Aviel to ask for them first, and to report
    any missing run as "not done".
  - The final sealed run happens only once: the instructions say to wait until
    the categorizer is connected, unless the team knowingly decides otherwise.
    Without it, the three Auto-post claims could no longer be measured on the
    test set.

  To add the export, run /export
  history/2026-12-30-tevel-m2-experiment-tools.md, then link that file in the
  journal entry and push it to the same branch.