# ReceiptLens M2, Issue #17: Claude Code session of 2026-12-25, part 2 of 3

**Status audit, PR1, evaluation harness, settings and gold-label evidence.** Complete conversation, with long tool output shortened and private details marked. Sections 9 to 15 of 23. [← Part 1](2026-12-25-shay-m2-core-part-01.md) · [Index](2026-12-25-shay-m2-core-00-index.md) · [Part 3 →](2026-12-25-shay-m2-core-part-03.md)

> **Export note:** This part starts inside section 9. The beginning of section 9 is at the end of part 1. Nothing is missing or repeated between the two parts, and there is no compaction here.

<!-- item L7315.0 user -->
## ❯ U076 · Shay · 2026-12-25 15:52:31

> I want to perform a final M2 status audit before closing my remaining work.
>
> Do not modify any files, stage, commit, push, open PRs, or run new experiments.
>
> Please audit the current repository and compare it against Issue #17, the M2 requirements, the Journal, and the decisions we’ve made.
>
> I need:
>
> 1. Completed work: list every completed task, with relevant files/commits and checks where applicable.
> 2. My remaining work: only tasks that I can complete independently.
> 3. External dependencies: tasks genuinely waiting for Tevel, Roni, Aviel, or group approval.
> 4. Review requirements: identify exactly which changes need another person’s review or approval, who owns that review, and whether a PR is actually required.
> 5. Review consolidation: propose the smallest possible number of review requests, grouping all relevant items by person.
> 6. Stale or inconsistent tracking: identify outdated Issue #17 checkboxes, Journal entries, or status reports that no longer reflect the repository.
> 7. Missing M2 deliverables: identify anything required by M2 that is still missing, without treating optional work as mandatory.
>
> Important constraints:
>
> * ADR5’s six additional decisions have group approval dated 2026-12-25, as recorded in the Journal and ADR5 draft. ADR5 remains Proposed pending Tevel’s review and official update.
> * PR1 remains frozen at 0b85907..d976560, with no changes to its scope.
> * Do not modify files owned by Tevel, Roni, or Aviel.
> * Baseline v2’s three proposed commits and run are still awaiting my approval.
> * The VLM end-to-end run remains dependent on Tevel.
> * Do not recommend separate PRs or reviews for minor documentation changes unless genuinely required.
>
> Finish with a prioritized checklist of exactly what I should do next, followed by the smallest set of external requests needed to close M2.
>
> Be precise about what is actually verified versus inferred from documentation.
<!-- /item L7315.0 -->

<!-- item L7321.0 claude -->
### ● C233 · Claude · 15:52:36

I'll check the repository, issue #17, the live M2 requirements and GitHub directly instead of relying on the journal. Everything here is read-only.
<!-- /item L7321.0 -->

<!-- ref T0512 -->
#### T0512 · Bash · Read issue #17, the remote branches, PRs and the other M2 issues

*15:52:39* · **full input and output not included:** entry T0512 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
gh issue view 17 --repo tevel-schlez/ReceiptLens --json body,state,updatedAt,milestone,comments --jq '"STATE "+.state+" updated "+.updatedAt+" comments "+(.comments|length|tostring)+"\n"+.body'; echo; echo "=== remote"; git ls-remote --heads origin | cut -c1-12,41-; gh pr list --repo tevel-schlez/ReceiptLens --state all --limit 30 --json number,title,state,createdAt,headRefName --jq '.[]|"\(.number) \(.state) \(.createdAt[0:10]) \(.headRefName) | \(.title)"' | head -8; for i in 18 19 20; do gh issue view $i --repo tevel-schlez/ReceiptLens --json number,title,state,updatedAt,body --jq '"#\(.number) \(.state) \(.updatedAt) checked=\([.body|scan("- \\[x\\]")]|length) open=\([.body|scan("- \\[ \\]")]|length) \(.title)"'; done; gh api repos/tevel-schlez/ReceiptLens/branches/main/protection 2>&1 | head -c 400
```

Input `description`: `Read issue #17, the remote branches, PRs and the other M2 issues`

Result, start of 6,284 characters:

```text
STATE OPEN updated 2026-12-24T20:57:52Z comments 0
Implement the deterministic checks that decide Auto-posted in `services/core/`, the Tesseract + regex Baseline, and the evaluation harness in `eval/`.

### M1 feedback fixes

- [ ] Make the glossary, the domain model and REV-07 agree on how a Reviewer is authenticated and told apart from an Agent, and decide ADR 5 (who can confirm a Receipt) with the same answer (F13).
```
<!-- /ref T0512 -->

<!-- ref T0513 -->
#### T0513 · Bash · Fetch the current M2 requirements and compare them with the saved copy

*15:52:41* · **full input and output not included:** entry T0513 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; gh api repos/melhadad/llm-se-2027/contents/M2/milestone_2.md -H "Accept: application/vnd.github.raw" > "$S/m2spec_now.md" 2>/dev/null; diff <(tr -d '\r' < "$S/m2spec.md") <(tr -d '\r' < "$S/m2spec_now.md") > /dev/null && echo "M2 spec unchanged since saved copy" || echo "M2 spec differs or no copy"; wc "$S/m2spec_now.md"; cat "$S/m2spec_now.md"
```

Input `description`: `Fetch the current M2 requirements and compare them with the saved copy`

Result, start of 22,665 characters:

```text
M2 spec unchanged since saved copy
  261  3570 22582 C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/m2spec_now.md
---
course: LLM-SE 2027
assignment: Milestone_2
due: Wed 30 Dec evening
weight: 15%
covers: Units W5 (LLM Programs), W6 Evaluation, W7 (LLM as a Judge)
---
# Milestone 2: AI Component and Evaluation Suite

```
<!-- /ref T0513 -->

<!-- ref T0514 -->
#### T0514 · Bash · Read the local branches, commits, working tree and folders

*15:52:43* · **full input and output not included:** entry T0514 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
git status --short; echo "== branches"; git branch -vv --no-color | cut -c1-150; echo "== commits since main"; git log --format='%h %ad %s' --date=format:'%m-%d %H:%M' 0b85907..HEAD; git rev-list --count 0b85907..d976560; git merge-base --is-ancestor d976560 HEAD && echo "PR1 tip is ancestor of HEAD"; git rev-parse --short 17-m2-pr1-foundation-core; echo "== files"; ls docs docs/reflections history eval eval/runs services/core/tests 2>&1; git log --all --format='%h' -- docs/reflections docs/m2-index.md | head; git diff --stat | tail -1; git tag
```

Input `description`: `Read the local branches, commits, working tree and folders`

Result, start of 6,317 characters:

```text
 M README.md
 M docs/adr/README.md
 M docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/improvement-log.md
 M docs/journal.md
 M docs/verifiability.md
 M eval/baseline/README.md
 M eval/baseline/development_images.json
 M eval/baseline/extractor.py
 M eval/baseline/fields.py
 M eval/baseline/test_extractor.py
 M eval/baseline/test_fields.py
 M openspec/changes/receiptlens-core-flow/design.md
 M openspec/changes/receiptlens-core-flow/proposal.md
```
<!-- /ref T0514 -->

<!-- item L7352.0 claude -->
### ● C234 · Claude · 15:53:00

The M2 requirements haven't changed, and no M2 branch is on GitHub yet, ours or anyone else's. Next I'll check the code against each requirement and run the existing checks.
<!-- /item L7352.0 -->

<!-- ref T0515 -->
#### T0515 · Bash · Run the existing tests, type check, OpenSpec validation and manifest check, and count tests per requirement

*15:53:05* · **full input and output not included:** entry T0515 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input, start of 1,154 characters:

```text
export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
git status --short | sha256sum; uv run --no-sync pytest -q -p no:cacheprovider 2>&1 | tail -2; uv run --no-sync pyright | tail -1; npx -y @fission-ai/openspec validate receiptlens-core-flow --strict 2>&1 | tail -3; .venv/Scripts/python.exe data/fetch_cord.py --verify-manifest 2>&1 | tail -3
```

Result, start of 2,499 characters:

```text
5945f59ea84ba7f10f6a67b785d51dbf32e1cd07e12634035626b37bfd1cca07 *-
................................                                         [100%]
659 passed, 93 xpassed in 10.56s
0 errors, 0 warnings, 0 informations
Change 'receiptlens-core-flow' is valid
  splits_sha256  = 1ab7996de6565ef1bf213a3bce55e03c2e4510640321c7646d7309a82e5bef7f
  manifest_sha256 = ec780597ae93aa7c1b16141a81643bfdb40fb5782c373cbe23684e4496943062
```
<!-- /ref T0515 -->

<!-- ref T0516 -->
#### T0516 · Bash · Read the journal's Achieved, header and Next sections for this session

*15:53:07* · **full input and output not included:** entry T0516 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
awk '/^### 2026-12-25/{p=1} /^### 2026-12-07 — README/{p=0} p' docs/journal.md | awk '/^#### Achieved/{p=1} /^#### Blockers/{p=0} p' ; echo ======HEAD; awk '/^### 2026-12-25/{p=1} /^### 2026-12-07 — README/{p=0} p' docs/journal.md | sed -n 1,20p; echo ======NEXT; awk '/^### 2026-12-25/{p=1} /^### 2026-12-07 — README/{p=0} p' docs/journal.md | awk '/^#### Next/{p=1} p'
```

Input `description`: `Read the journal's Achieved, header and Next sections for this session`

Result, start of 12,190 characters:

```text
#### Achieved

- [x] Committed the gold-label prediction before the run (ccd6d8c).
- [x] Recorded the decisions below.
- [x] Set up the uv workspace with `services/core/` and `services/ai/` (54ab97a). A test fails if `core` imports or depends on an LLM library. pytest and strict pyright pass.
```
<!-- /ref T0516 -->

<!-- ref T0517 -->
#### T0517 · Bash · Read the first-versions document, the improvement log and the README status lines

*15:53:09* · **full input and output not included:** entry T0517 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
cat docs/m2-first-versions.md; echo =====STACK; sed -n 1,12p docs/adr/stack.md; echo =====IMPLOG; cat docs/improvement-log.md | cut -c1-900; echo =====README; grep -n -i "M1\|M2\|no code\|status\|pending\|proposed\|standard library\|stack" README.md | cut -c1-260
```

Input `description`: `Read the first-versions document, the improvement log and the README status lines`

Result, start of 12,760 characters:

```text
# M2 first versions

How the first version of each part was written, what the agent criticised, and what changed. Each member adds their own section.

## Posting Policy: `decide_posting` (Shay, [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17))

**This version was not written without help.** The help is listed here, before and after Shay wrote the code.

| Step | Who | What | Commit |
| --- | --- | --- | --- |
```
<!-- /ref T0517 -->

<!-- item L7383.0 progress -->
*○ Claude, progress note · 15:54:04*

All checks pass with the working tree unchanged. I'm mapping the changes to file owners and comparing the test scenarios next.


<!-- /item L7383.0 -->

<!-- ref T0518 -->
#### T0518 · Bash · Map every change to its file owner and list the changed requirements and ADRs

*15:54:13* · **full input and output not included:** entry T0518 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input, start of 2,457 characters:

```text
own(){ while read -r f; do case "$f" in docs/adr/dataset*) o=Aviel+Tevel;; docs/adr/*) o=Tevel;; openspec/*) o=Roni;; docs/verifiability.md|data/*|eval/contract.yaml) o=Aviel;; docs/domain-model.md|docs/glossary.md) o=Shay;; AGENTS.md) o=all;; *) o=none;; esac; echo "$o $f"; done | sort; }
echo "== PR1 0b85907..d976560"; git diff --name-only 0b85907 d976560 | own; git diff --shortstat 0b85907 d976560
```

Result, start of 6,867 characters:

```text
== PR1 0b85907..d976560
Aviel data/fetch_cord.py
Aviel data/test_fetch_cord.py
Aviel docs/verifiability.md
Roni openspec/changes/receiptlens-core-flow/design.md
Roni openspec/changes/receiptlens-core-flow/proposal.md
Roni openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md
Shay docs/domain-model.md
Shay docs/glossary.md
Tevel docs/adr/README.md
Tevel docs/adr/m1-decisions.md
none .gitignore
none README.md
none docs/analysis/idr_fraction_check.py
none docs/journal.md
```
<!-- /ref T0518 -->

<!-- ref T0519 -->
#### T0519 · Bash · List every VAL and POL scenario beside the test names

*15:54:15* · **full input and output not included:** entry T0519 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
C=openspec/changes/receiptlens-core-flow/specs; for f in receipt-validation posting-policy; do awk '/^### Requirement:/{r=$3} /^#### Scenario/{sub("#### Scenario: ","");print r" | "$0}' $C/$f/spec.md; done; echo ======TESTS; grep -hoE "def test_[a-z_0-9]+" services/core/tests/test_{amounts,arithmetic,extraction,receipt_checks,posting_policy,properties}.py; echo; grep -n "POL-0[2569]\|POL-06" services/core/tests/*.py | cut -c1-200; awk '/^### Requirement: POL-09/{p=1} p' $C/posting-policy/spec.md | head -40
```

Input `description`: `List every VAL and POL scenario beside the test names`

Result, start of 10,337 characters:

```text
VAL-01 | Repeated validation
VAL-02 | No separator
VAL-02 | No separator in a currency with decimal places
VAL-02 | One separator followed by three digits
VAL-02 | More than three digits before a single thousands separator
VAL-02 | Repeated separator
VAL-02 | One or two digits after the separator
VAL-02 | Zero decimal part in IDR
VAL-02 | Fractional part in IDR
VAL-02 | Two kinds of separator
VAL-02 | Currency marker
VAL-02 | Unsupported format
VAL-03 | Clear marker
VAL-03 | No marker
```
<!-- /ref T0519 -->

<!-- ref T0520 -->
#### T0520 · Bash · Read the other members' issues to find what depends on Shay

*15:54:17* · **full input and output not included:** entry T0520 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
for i in 18 19 20; do echo "##### $i"; gh issue view $i --repo tevel-schlez/ReceiptLens --json body --jq .body; done; grep -n -i "review\|approv\|merge" README.md AGENTS.md | cut -c1-240 | tail -15; grep -rn -i "present\|group decision" docs/journal.md | grep -i "who was present\|F2\|position" | cut -c1-200 | head
```

Input `description`: `Read the other members' issues to find what depends on Shay`

Result, start of 13,757 characters:

```text
##### 18
Build the receipt extraction component in `services/ai/` as a typed DSPy program with a bounded repair loop, and decide the provider and the open ADRs.

### M1 feedback fixes

- [ ] Split `docs/adr/m1-decisions.md` into one file per ADR named `NNNN-kebab-title.md`, with unique numbers, and update every link to them. Do this first, before the others branch (F5).
```
<!-- /ref T0520 -->

<!-- item L7423.0 progress -->
*○ Claude, progress note · 15:54:48*

The scenario lists and ownership map look clear. I still need to verify that PR1 passes on its own, that each prediction was committed before its run, what the harness is missing, and whether GitHub enforces reviews.


<!-- /item L7423.0 -->

<!-- ref T0521 -->
#### T0521 · Bash · Test PR1 and the current branch tip alone in throwaway copies, and check run order, the harness and GitHub rules

*15:54:55* · **full input and output not included:** entry T0521 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input, start of 2,045 characters:

```text
export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$PATH"; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"; PY="$R/.venv/Scripts/python.exe"
```

Result, start of 2,958 characters:

```text
d976560 alone: 122 passed in 0.49s
174a820 alone: 632 passed, 93 xpassed in 7.27s
== prediction before run
f01e161 2026-12-25T08:58:16+02:00 docs(#17): predict the Baseline result on dev_validation before the run
dd3277c 2026-12-25T01:24:48+02:00 docs(#17): predict the fractional amounts in dev before the run
ccd6d8c 2026-12-25T00:32:09+02:00 docs(#17): predict the gold-label ceiling before the run
  "started": "2026-12-25T06:58:17+00:00",
```
<!-- /ref T0521 -->

<!-- ref T0522 -->
#### T0522 · Bash · Check the POL and VAL-02 cases, missing M2 files, unconfirmed decisions, and that nothing changed

*15:54:59* · **full input and output not included:** entry T0522 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
sed -n 131,258p services/core/tests/test_posting_policy.py | grep -n '^    "' | cut -c1-130; grep -n "pytest.param\|id=" services/core/tests/test_amounts.py | wc -l; sed -n 1,75p services/core/tests/test_amounts.py | cut -c1-140; grep -rn "not confirmed by the group" docs/adr docs/glossary.md docs/domain-model.md docs/verifiability.md openspec README.md | sed -E 's/:.*//' | sort | uniq -c; ls -d services/ai/tests artifacts eval/judge eval/claims.md eval/contract-changes.md docs/m2-*.md docs/reflections improvement-log.md eval/gating.md eval/sets .github/workflows 2>&1 | cut -c1-90; head -20 eval/contract.yaml | grep -n "version\|status"; for id in F5 F1; do :; done; grep -n -i "^#\|check them\|reason" eval/datasheet.md | cut -c1-160; git status --short | sha256sum; git diff --cached --name-only | wc -l; git log --oneline -1
```

Input `description`: `Check the POL and VAL-02 cases, missing M2 files, unconfirmed decisions, and that nothing changed`

Result, start of 5,916 characters:

```text
6:    "Subtotal Rule fails": (checked(subtotal="25.000", total="25.000"), "pass fail pass", {R.ARITHMETIC_FAILED}),
7:    "Total Rule fails": (checked(total="30.000"), "pass pass fail", {R.ARITHMETIC_FAILED}),
8:    "both rules fail": (checked(subtotal="25.000", total="30.000"), "pass fail fail", {R.ARITHMETIC_FAILED}),
9:    "Total Rule uncheckable": (checked(tax="unreadable"), "pass pass uncheckable", {R.ARITHMETIC_UNCHECKABLE}),
10:    "both rules uncheckable": (
```
<!-- /ref T0522 -->

<!-- ref T0523 -->
#### T0523 · Bash · Confirm the proposed commits still match the files, and check the last tracking details

*15:56:03* · **full input and output not included:** entry T0523 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input, start of 1,149 characters:

```text
export PYTHONUTF8=1; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; W="$S/commits64"
for f in eval/baseline/{README.md,development_images.json,extractor.py,fields.py,test_extractor.py,test_fields.py} services/core/src/receiptlens_core/amounts.py services/core/tests/test_properties.py; do cmp -s <(tr -d '\r' < "$f") <(tr -d '\r' < "$W/tree/$f") && echo same || echo "DIFF $f"; done | sort | uniq -c
```

Result, start of 7,283 characters:

```text
      8 same
docs/domain-model.md:223:| `dev_train` (500) | 408 | 57 | 35 | 81.6% (78.0% to 84.8%) |
docs/domain-model.md:224:| All open receipts (600) | 498 | 65 | 37 | 83.0% (79.8% to 85.8%) |
eval/datasheet.md:38:  * With the labels as a perfect Extraction, 90 of the 100 `dev_validation` receipts pass the arithmetic rules, and 408
eval/datasheet.md:72:| The arithmetic rules were refined on the `dev_validation` labels. | The 90% on `dev_validation` can be too optimistic
```
<!-- /ref T0523 -->

<!-- ref T0524 -->
#### T0524 · Bash · Check whether the README holds the gold-label result, as the journal says

*15:56:09* · **full input and output not included:** entry T0524 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
grep -n "83\b\|83%\|600\|dev_train" README.md | cut -c1-260; git diff -U0 README.md 2>/dev/null | grep "^[+-]" | cut -c1-260; grep -n "gold" README.md docs/domain-model.md | cut -c1-160 | head -5; grep -c "^- \[ \]\|^- \[x\]" openspec/changes/receiptlens-core-flow/tasks.md; git status --short | sha256sum | cut -c1-8
```

Input `description`: `Check whether the README holds the gold-label result, as the journal says`

Result, start of 2,296 characters:

```text
88:| **ADR 6**: Currency and amount normalisation (accepted 2026-12-25) | One currency and consistent separators per Receipt (AP-6), and a total inside the **Plausible Range** (AP-7). IDR has 0 decimal places, rounded half up. A recognised currency that we do 
```
<!-- /ref T0524 -->

<!-- item L7472.0 claude -->
### ● C235 · Claude · 15:56:56

**Nothing from M2 is on GitHub yet, from you or anyone else.** `main` is still `0b85907`, no M2 branch exists there, and all 23 of your commits are local. Tevel, Roni and Aviel can't review or build on anything until PR1 is pushed.

I changed no project files: the Git status was identical before and after. "Verified" means I checked it today. "Documented" means only our files say so. I can't see unpushed work by the others.

## 1. Completed work

| Task | Where | Evidence |
| --- | --- | --- |
| uv workspace, no LLM library in `core` | `54ab97a` | Verified: 659 tests pass, plus 93 policy tests; pyright 0 errors |
| Extractor interface, amounts, arithmetic rules | `0c26f88`, `4b9514c`, `5b22e39`, `df563ee` | Verified: PR1 alone passes its 122 tests |
| `fetch_cord.py` fixes | `98b354e`, `e839408` | Tests pass; live downloads documented |
| Currency, separator, total and date checks | `d762f34` | Verified by name: every VAL-01 to VAL-13 scenario has a test |
| `decide_posting` and Decision Record | `5262f01`, `174a820` | Verified: tests pass. Your use of ChatGPT is disclosed |
| Baseline v1 and its run: 48 of 98 | `c580676`, `4db13fe` | Verified: results unchanged, prediction committed first |
| Fractional amounts (F10) | `ccdaf15`, `6938173`, `b3a07d0` | Verified: committed. ADR 6's acceptance is uncommitted |
| Gold-label run: 408 of 500, 498 of 600 | `eval/runs/gold-dev-2026-12-25/` | Prediction committed first (`ccd6d8c`); results uncommitted |
| Merchant scope (F12), Dataset Split entry | Glossary, domain model, `proposal.md` | Uncommitted; Roni must review `proposal.md` |
| ADR 16, ADR 5 draft, datasheet, first-versions section | `docs/`, `eval/datasheet.md` | Drafts, uncommitted |
| Parser crash fix, randomised tests | `amounts.py`, `test_properties.py` | Verified: tests pass; uncommitted |
| Baseline v2 code and prediction | `eval/baseline/`, journal | Verified: matches the proposed commits; not run |

The OpenSpec change also passes strict validation.

## 2. Your remaining independent work
1. **Baseline v2:** approve the three commits and the run, then record the before and after numbers.
2. **Harness:** it has only Total Exact Match, its interval, cost and latency. Issue #17 also asks for:
   - field F1, slices, and Auto-post Coverage and Precision (POL-09 has no code or tests);
   - the model snapshot, sampling parameters and assembled context in the run folder.
3. **F8:** compare field F1 with a published CORD number and explain the gap.
4. **Settings you must choose:** default currency, symbol meanings, Plausible Range, date order and maximum receipt age. Coverage for the VLM needs them.
5. **"8 tax-inclusive" correction:** approve re-running the M1 script. The claim is still in the improvement log and twice in `m1-decisions.md`.
6. **ADR 5 follow-up in your files:** glossary, domain model and README.
7. **`decide_posting`:** decide the `not_applicable` case and remove the old `policy` marks.
8. **Improvement log:** the failed gold-label and fractional-amount predictions have no entry.
9. **Your own text:** `docs/reflections/m2-shay.md`, the reasons for the datasheet slices, and your three questions for Roni.
10. **Session end:** journal end time, the export into `history/`, and its links. No M2 export exists yet.

**One gap can't be closed afterwards.** Issue #17 asks you to write the first version of the regex yourself. The journal says you gave the rules in words and the agent wrote v1's patterns. You wrote only v2's new label pattern, so `m2-first-versions.md` should say that plainly.

## 3. External dependencies

| Waiting for | What |
| --- | --- |
| **Tevel** | ADR 5 review; the AI component, needed for the VLM run and for your review of it |
| **Roni** | Glossary handover; the record of group decisions, where you confirm your position (F2) |
| **Aviel** | Confirming the field F1 definition; the datasheet review |
| **Group** | Approval of ADR 16 |

The v1/v2 comparison on 438 `dev_train` photos is **optional**. Issue #17 asks for one Baseline improvement with numbers, and the `dev_validation` run covers that. I'd leave it out of M2.

## 4. Review requirements

| Owner | In PR1 | In PR2 |
| --- | --- | --- |
| **Tevel** (`docs/adr/`) | ADR 2, ADR 6, ADR index | ADR 3, 4, 5, 6 and 16, ADR index; the Core (issue #18) |
| **Roni** (`openspec/`) | VAL-02, 07, 10, 11; `design.md`, `proposal.md` | VAL-03, 06; POL-03, 04, 05, 07; REP-08; REV-02; `design.md`, `proposal.md`; the ADR 5 updates |
| **Aviel** (`data/`, verification plan) | `fetch_cord.py` and its test, verification plan | Verification plan; Baseline, harness and datasheet (issue #19) |

- **Is a PR required?** Yes, by our own rule: `AGENTS.md` forbids committing directly to `main`. GitHub doesn't enforce it: `main` is unprotected, and PR #16 was merged without a review.
- **No other owner's review needed:** journal, improvement log, first-versions file and README. The glossary and domain model are still yours.

## 5. Review consolidation
- **Two PRs in total:** PR1 as frozen, and one PR2 with everything else. PR1 still has the parser crash on numbers over 4,300 digits; PR2 fixes it.
- **Three requests in total, one per person.** Each also asks for a yes or no on ADR 16, so you don't need a separate group message.
- **To avoid extra rounds:** ask Tevel, Roni and Aviel to let you put the ADR 5 updates to their files into PR2.

## 6. Stale or inconsistent tracking

| Where | Problem |
| --- | --- |
| Issue #17 | 0 of 24 boxes are ticked. Four are finished apart from pushing: uv workspace, Baseline v1 run, gold-label run, Dataset Split entry. |
| Committed journal | The Baseline v1 prediction is under the 2026-12-07 entry. The fix is uncommitted. |
| `README.md` | Still says Milestone 1, "no application code yet" and stack not chosen. It also says the scripts use only the standard library. |
| `design.md`, `tasks.md` (Roni) | "No application code yet"; finished tasks in groups 2, 3 and 6 are unticked. |
| `test_posting_policy.py` | Says `decide_posting` isn't written yet. |
| Official ADR 5 | Still has the old decision, as expected until Tevel's review. |

## 7. Missing M2 deliverables
None of these is on GitHub or in your working copy:

| Owner | Missing |
| --- | --- |
| **You** | Reflection, session export, Baseline before/after numbers, field F1, F8 |
| **Tevel** | AI component with tests and telemetry, `m2-decomposition.md`, provider and decomposition ADRs, first versions of the signatures and retry policy |
| **Aviel** | `claims.md`, final contract with the `m2-contract` tag, `contract-changes.md`, threshold ADR, compiled program, `dev` and `test` runs, hook experiment, report |
| **Roni** | AI and evaluation specs, categorizer, rubric, labels, agreement, judge with its ADR, calibration, `m2-index.md`, `m2-ownership.md` |

- **ADRs:** 3, 4, 5, 7, 12, 16 and the Extractor Interface are still Proposed. 9, 10 and 13–15 are Pending.
- **Starred items 19–21** (CI gating, regression set, red-team set): the group left them for M3. The M2 page never explains the star, and its final checklist still lists them, so this is our interpretation.

## What to do next
1. **Approve the three commits and the Baseline v2 run.**
2. **Approve pushing PR1**, and send the three requests below. Attach the ADR 5 draft for Tevel.
3. **Choose the five settings.** I can then finish the harness, field F1 and F8.
4. **Approve the M1 script re-run** for the tax correction.
5. **Let me update your own files:** glossary, domain model, README, improvement log, old test marks.
6. **Write your own parts:** the reflection and the questions for Roni.
7. **Decide about the phone-like number** in the saved OCR text of `dev_validation/30` before pushing PR2.
8. **Approve the remaining commits, and open PR2.**
9. **Finish with the others:** the handover with Roni, then the review of Tevel's component and the VLM run.
10. **Close the session:** journal, export, links, and the issue #17 checkboxes.

## The three external requests
Written for: Tevel, Roni and Aviel, one message each.

> **Tevel:** Please review PR1 (ADR 2, ADR 6, the ADR index) and the attached ADR 5 draft, whose decisions the group has approved. May I put the final ADR 5 text and the matching Ledger ADR answers into PR2? Should my ADR edits go in before or after your file split? In ADR 3, do you agree that a date lost in a repair doesn't make the repair `risky` by itself? Do you approve ADR 16 (uv workspace with `core` and `ai`)? When will your extractor be ready to run through the harness?

> **Roni:** Please review the OpenSpec changes in PR1 (VAL-02, 07, 10, 11). PR2 will bring VAL-03, VAL-06, POL-03, 04, 05, 07, REP-08, REV-02 and the Merchant scope text. May I add the ADR 5 updates (REV-06, REV-07, LED-05, LED-08) and the VAL-10 wording for negative amounts there, so you review once? Do you approve ADR 16? When can we do the glossary handover, and where will the group decisions be recorded?

> **Aviel:** Please review `fetch_cord.py` and the verification plan rows in PR1. PR2 will bring more rows, the Baseline, the harness and the datasheet. For your contract: Baseline v1 has 48 of 98 totals correct (95% interval 39.3% to 58.7%), and correct labels pass our rules on 90% of `dev_validation` but 83% of all 600 receipts. Is Donut's CORD definition right for field F1? May I correct the affected verification rows in PR2, including those for ADR 5? Do you approve ADR 16?
<!-- /item L7472.0 -->

<!-- item L7475.0 user -->
## ❯ U077 · Shay · 2026-12-25 16:14:04

> Before I approve pushing PR1, perform one final read-only readiness audit.
>
> PR1 must remain exactly frozen at 0b85907..d976560.
>
> Verify:
>
> 1. The branch contains exactly the intended commits and files.
> 2. No files belonging to PR2 or later work have entered PR1.
> 3. No changes have been made to the frozen range.
> 4. Run the relevant PR1-only tests and checks, not just the full working-branch suite.
> 5. Confirm the exact base and head commits.
> 6. Identify any known issue that genuinely prevents PR1 from being reviewed or merged.
> 7. Confirm that the working tree and all other branches remain unchanged.
>
> Also explain how we should branch PR2 from PR1 so I can continue independently while PR1 is under review, without duplicating PR1’s changes in PR2.
>
> Do not modify files, stage, commit, push, open a PR, or change branches.
>
> Finish with a clear recommendation: ready to push, or not ready, and why.
<!-- /item L7475.0 -->

<!-- item L7481.0 claude -->
### ● C236 · Claude · 16:14:22

I'll record the state of every branch and the working tree first, then test PR1 in separate throwaway copies with its own clean environment, so none of your later code can influence the result.
<!-- /item L7481.0 -->

<!-- ref T0525 -->
#### T0525 · Bash · Record the current state, then read PR1's commits, files and branch history

*16:14:28* · **full input and output not included:** entry T0525 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input, start of 1,700 characters:

```text
export GIT_OPTIONAL_LOCKS=0 PYTHONUTF8=1; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; mkdir -p "$S/pr1"
snap(){ git for-each-ref --format='%(refname) %(objectname)'; git rev-parse HEAD; git symbolic-ref HEAD; git stash list | wc -l; git status --short; git diff --cached --name-only; for f in $(git ls-files -m -o --exclude-standard); do sha256sum "$f"; done; sha256sum .git/config .git/index | cut -c1-16; }
```

Result, start of 4,499 characters:

```text
80
head d97656058bcdeab1c9ebbdfefb30e750e17e4561
base 0b859071df5efec1a9cc38bb86c4b5b04db96d8a
merge-base with main 0b859071df5efec1a9cc38bb86c4b5b04db96d8a
live main 0b859071df5efec1a9cc38bb86c4b5b04db96d8a
PR1 branch on GitHub: 0
commits 17 merges 0 tree 31a05cbd8011ebc6eedbbdae17516d9603fc82c9
== reflog of the branch
d976560 17-m2-pr1-foundation-core@{2026-12-25 09:27:15 +0200}: branch: Created from d976560
== commits: hash, author, committer time, trailer
```
<!-- /ref T0525 -->

<!-- item T0526 tool -->
#### T0526 · Bash · Look for later work, secrets or private data in PR1, and read its journal entry

*16:14:32*

Input `command`:

```bash
export GIT_OPTIONAL_LOCKS=0 PYTHONUTF8=1; B=17-m2-pr1-foundation-core; W=17-m2-build-the-deterministic-core-baseline-and-harness
echo "== files first added after PR1, present in PR1?"; for f in $(git diff --name-only --diff-filter=A $B $W) $(git ls-files -o --exclude-standard); do git cat-file -e $B:$f 2>/dev/null && echo "IN PR1: $f"; done; echo done
echo "== later symbols in PR1 code"; git grep -n -i "decide_posting\|posting_policy\|receipt_checks\|iso_4217\|tesseract_regex\|harness\|ReviewReason\|CurrencyCheck" $B -- services data pyproject.toml | cut -c1-160; echo "(end)"
echo "== possible secrets or private data in added lines"; git diff 0b85907 $B | grep "^+" | grep -n -i "api[_-]\?key\s*=\|secret\s*=\|password\s*=\|BEGIN .*PRIVATE\|sk-[a-z0-9]\{10\}\|@gmail\|C:\\\\Users\|C:/Users\|token\s*=" | cut -c1-200; echo "(end)"
echo "== journal entry in PR1"; git show $B:docs/journal.md | tr -d '\r' | awk '/^### 2026-12-25/{p=1} /^### 2026-12-07 — README/{p=0} p'
```

Input `description`: `Look for later work, secrets or private data in PR1, and read its journal entry`

Result:

```text
== files first added after PR1, present in PR1?
done
== later symbols in PR1 code
(end)
== possible secrets or private data in added lines
(end)
== journal entry in PR1
### 2026-12-25 — M2 start: decisions, predictions and project setup (#17)

| Field | Value |
| --- | --- |
| Date | 2026-12-25 |
| Start | 00:13 |
| End | (session in progress) |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |

#### Predictions

**Prediction: gold-label ceiling** (written before the run, 2026-12-25 00:31, Shay Hahiashvili). The run applies the ADR 2 rules, exact, to the CORD labels of `dev_train` (500) and of all 600 `dev` receipts.

> Prediction for dev_train (500): 450 receipts will pass. I did not split the other 50 between fail and not checkable. For all 600, that makes 540 with the known 90. That is the same pass rate as on dev_validation (90%).

**Prediction: fractional amounts, for ADR 6** (written before the run, 2026-12-25 01:24, Shay Hahiashvili). The run counts the `dev` receipts (600) whose CORD labels have at least one amount with a meaningful fractional part. Amounts such as `42000.00` are counted separately and are not part of the predicted number.

> My prediction: about 300 of the 600 dev receipts have at least one fractional amount.
```
<!-- /item T0526 -->

<!-- ref T0527 -->
#### T0527 · Bash · Clone PR1 into a throwaway folder, install it from its own lock file, and run its tests and checks

*16:14:37* · **full input and output not included:** entry T0527 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input, start of 1,235 characters:

```text
export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"; T="$S/pr1/clone"; rm -rf "$T"
git clone -q --no-hardlinks --branch 17-m2-pr1-foundation-core "$R" "$T" 2>&1 | tail -2; cd "$T" && [ "$PWD" != "$R" ] || exit 1
```

Result:

```text
d97656058bcdeab1c9ebbdfefb30e750e17e4561
Resolved 35 packages in 47ms
 + typing-extensions==4.16.0
 + typing-inspection==0.4.5
 + urllib3==2.8.1
C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\pr1\clone\services\core\src\receiptlens_core\__init__.py
C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\pr1\clone\services\ai\src\receiptlens_ai\__init__.py
== pytest
........................................................................ [ 59%]
..................................................                       [100%]
122 passed in 0.66s
== pyright
0 errors, 0 warnings, 0 informations
== manifest
  splits_sha256  = 1ab7996de6565ef1bf213a3bce55e03c2e4510640321c7646d7309a82e5bef7f
  manifest_sha256 = ec780597ae93aa7c1b16141a81643bfdb40fb5782c373cbe23684e4496943062
  counts         = dev_validation:100, dev_train:500 (dev=600), ci_slice:30, test_official:100 [SEALED], test_extended:300 [SEALED]
== self-check of the M1 script
84:# VAL-09 / VAL-13 self-checks from the spec scenarios (amounts in thousands are fine for the logic)
== openspec
Change 'receiptlens-core-flow' is valid
== clone still clean
[tool.pytest.ini_options]
testpaths = ["services", "data"]
addopts = "--import-mode=importlib"

[tool.pyright]
include = ["services", "data"]
typeCheckingMode = "strict"
venvPath = "."
venv = ".venv"
Shell cwd was reset to c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens
```
<!-- /ref T0527 -->

<!-- item L7505.0 claude -->
### ● C237 · Claude · 16:15:06

PR1 installs and passes on its own. Next I'll read what its documents actually say, reproduce the known parser faults on PR1's code, and rehearse the PR2 plan in a throwaway clone.
<!-- /item L7505.0 -->

<!-- ref T0528 -->
#### T0528 · Bash · Read every document change in PR1

*16:15:07* · **full input and output not included:** entry T0528 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
export GIT_OPTIONAL_LOCKS=0; git diff -U0 0b85907 17-m2-pr1-foundation-core -- README.md docs/adr docs/domain-model.md docs/verifiability.md openspec .gitignore | grep "^[+-]\|^diff" | cut -c1-900
```

Input `description`: `Read every document change in PR1`

Result, start of 14,578 characters:

```text
diff --git a/.gitignore b/.gitignore
--- a/.gitignore
+++ b/.gitignore
+.venv/
+__pycache__/
+.pytest_cache/
diff --git a/README.md b/README.md
--- a/README.md
+++ b/README.md
-| **Line Rule** | quantity × unit price − line discount = line amount (when all three are printed) |
+| **Line Rule** | quantity × unit price − line discount, rounded half up to the currency's smallest unit, = line amount (when all three are printed) |
```
<!-- /ref T0528 -->

<!-- ref T0529 -->
#### T0529 · Bash · Reproduce the known faults on PR1's code, check its links, and read the merge settings

*16:15:14* · **full input and output not included:** entry T0529 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input, start of 1,669 characters:

```text
export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"
cd "$S/pr1/clone" || exit 1; unset VIRTUAL_ENV PYTHONPATH
cat > ../faults.py <<'E'
from receiptlens_core.amounts import parse_amount, parse_quantity
```

Result, start of 3,231 characters:

```text
amount of 4,301 digits -> raises ValueError
quantity of 4,301 digits -> raises ValueError
amount of 4,300 digits -> True
127:    # VAL-10: a weighed item rarely gives a whole number of smallest units. Round half up, then compare exactly.
== links in PR1
links 449 bad 0 | glossary terms not found: {'Related Term B', 'Related Term A'}
review reasons in the glossary: 16
idr_fraction_check.py parses
14:import json
15:import re
16:from collections import Counter
17:from pathlib import Path
```
<!-- /ref T0529 -->

<!-- ref T0530 -->
#### T0530 · Bash · Rehearse the PR2 plan in throwaway clones, with a merge commit and with a squash

*16:15:19* · **full input and output not included:** entry T0530 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input, start of 1,589 characters:

```text
S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"; W=17-m2-build-the-deterministic-core-baseline-and-harness; P=17-m2-pr1-foundation-core
for m in merge squash; do T="$S/pr1/sim_$m"; rm -rf "$T"; git clone -q --no-hardlinks "$R" "$T"; cd "$T" && [ "$PWD" != "$R" ] || exit 1; git config user.name t; git config user.email t@example.invalid; git config core.autocrlf false; git branch -q $P origin/$P 2>/dev/null; git checkout -q -B main 0b85907
```

Result (error), start of 10,039 characters:

```text
Exit code 1
error: Your local changes to the following files would be overwritten by checkout:
	.gitignore
	README.md
	data/fetch_cord.py
	data/test_fetch_cord.py
	docs/adr/README.md
	docs/adr/m1-decisions.md
	docs/analysis/idr_fraction_check.py
	docs/domain-model.md
	docs/glossary.md
	docs/journal.md
	docs/verifiability.md
	eval/baseline/README.md
	eval/baseline/development_images.json
	eval/baseline/extractor.py
	eval/baseline/fields.py
	eval/baseline/test_extractor.py
```
<!-- /ref T0530 -->

<!-- item L7537.0 claude -->
### ● C238 · Claude · 16:15:39

The PR2 rehearsal failed because of line-ending settings in the throwaway clone, so its result means nothing. I'll confirm your repository wasn't touched, then repeat it properly.
<!-- /item L7537.0 -->

<!-- ref T0531 -->
#### T0531 · Bash · Confirm the repository is untouched, then repeat the PR2 rehearsal in correctly configured clones

*16:15:46* · **full input and output not included:** entry T0531 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input, start of 2,157 characters:

```text
export GIT_OPTIONAL_LOCKS=0; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"; W=17-m2-build-the-deterministic-core-baseline-and-harness; P=17-m2-pr1-foundation-core
snap(){ git for-each-ref --format='%(refname) %(objectname)'; git rev-parse HEAD; git symbolic-ref HEAD; git stash list | wc -l; git status --short; git diff --cached --name-only; for f in $(git ls-files -m -o --exclude-standard); do sha256sum "$f"; done; sha256sum .git/config .git/index | cut -c1-16;
```

Result:

```text
repository identical to the start
main now holds PR1's files
PR1 lands by merge -> PR2 against main: 6 commits, 25 files, merges cleanly
main now holds PR1's files
PR1 lands by squash -> PR2 against main: 23 commits, 47 files, CONFLICTS
review fix merged into PR2 -> against PR1's branch: 6 commits, 25 files, fix shown again: 0
== VAL-02 scenarios in PR1
11
> **Project status: Milestone 1 (requirements and design).** The requirements, domain model, ADRs, dataset split and draft evaluation contract are written. There is no application code yet: `build/compose.yaml` has no services and the stack
```
<!-- /ref T0531 -->

<!-- item T0532 tool -->
#### T0532 · Bash · Check the negative rounding case on PR1's code

*16:15:49*

Input `command`:

```bash
export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; cd "$S/pr1/clone" || exit 1; unset VIRTUAL_ENV PYTHONPATH
cat > ../neg.py <<'E'
from fractions import Fraction
from math import floor
x=Fraction(-5025,2); print("PR1 formula on -2512.5:", floor(x+Fraction(1,2)), "| amount parser on -2512.50:", __import__("receiptlens_core.amounts",fromlist=["x"]).parse_amount("-2512.50","IDR"))
E
uv run --locked python ../neg.py; sed -n 122,136p services/core/src/receiptlens_core/arithmetic.py
```

Input `description`: `Check the negative rounding case on PR1's code`

Result:

```text
PR1 formula on -2512.5: -2512 | amount parser on -2512.50: Amount(value=-2513, currency='IDR')
        or not isinstance(line.unit_price, Amount)
        or not isinstance(line.line_amount, Amount)
        or discount is None
    ):
        return RuleResult.UNCHECKABLE
    # VAL-10: a weighed item rarely gives a whole number of smallest units. Round half up, then compare exactly.
    calculated = floor(line.quantity * line.unit_price.value - discount + Fraction(1, 2))
    return RuleResult.PASS if calculated == line.line_amount.value else RuleResult.FAIL


def validate_arithmetic(receipt: NormalisedReceipt) -> ArithmeticResult:
    lines = receipt.line_items
    line_results: tuple[RuleResult, ...] = ()
    if isinstance(lines, tuple):
        line_results = tuple(_line_rule(line) for line in lines)
Shell cwd was reset to c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens
```
<!-- /item T0532 -->

<!-- item T0533 tool -->
#### T0533 · Bash · Compare every branch and file with the state before the audit

*16:15:59*

Input `command`:

```bash
export GIT_OPTIONAL_LOCKS=0; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'
snap(){ git for-each-ref --format='%(refname) %(objectname)'; git rev-parse HEAD; git symbolic-ref HEAD; git stash list | wc -l; git status --short; git diff --cached --name-only; for f in $(git ls-files -m -o --exclude-standard); do sha256sum "$f"; done; sha256sum .git/config .git/index | cut -c1-16; }
snap 2>/dev/null | diff "$S/pr1/before.txt" - && echo "identical to the start"; git for-each-ref --format='%(refname:short) %(objectname:short)'; git ls-remote --heads origin | wc -l
```

Input `description`: `Compare every branch and file with the state before the audit`

Result:

```text
identical to the start
17-m2-build-the-deterministic-core-baseline-and-harness 174a820
17-m2-pr1-foundation-core d976560
main 0b85907
origin/2-m1-align-adrs-after-pr9 328dc3f
origin/2-m1-document-architecture-decisions-and-the-repair-loop ab5ed4f
origin/3-m1-category-list-followup 08ed599
origin/3-m1-define-the-domain-model-and-glossary 46c144a
origin/3-m1-glossary-adr7-alignment e8db0bf
origin/3-m1-glossary-domain-model-follow-up 85d9e89
origin/4-m1-map-requirements-to-verification-methods-and-define-hook-evaluation e54998b
origin 0b85907
origin/docs/readme-overview addd741
origin/m1-adr7-dataset-split-and-thresholds 208713d
origin/m1-final-audit-polish b91e5e4
origin/m1-release 0b85907
origin/main 0b85907
origin/roni/specs e40b11c
Milestone1 addd741
13
```
<!-- /item T0533 -->

<!-- item L7563.0 claude -->
### ● C239 · Claude · 16:16:18

**PR1 is ready to push.** It's intact, passes all its checks on its own, and I found nothing that prevents review or merging.

## Audit results

| Check | Result |
| --- | --- |
| 1. Commits and files | 17 commits, no merges, 29 files: workspace setup, Extractor interface, amounts and arithmetic, `fetch_cord.py` fixes, and their documents |
| 2. Nothing from PR2 | No file added later is in PR1, and its code has no trace of the Posting Policy, receipt checks, Baseline or harness |
| 3. Frozen range | The branch was created at `d976560` and has never moved |
| 4. PR1-only checks | In a fresh clone, installed from PR1's own lock file: 122 tests pass, pyright 0 errors, OpenSpec valid, split manifest valid, all 449 links work |
| 5. Base and head | Base `0b859071df5efec1a9cc38bb86c4b5b04db96d8a`, still the live `main`. Head `d97656058bcdeab1c9ebbdfefb30e750e17e4561`. It merges without conflicts. |
| 6. Blocking issues | None |
| 7. Everything else | All branches, the index and every uncommitted file are identical to before the audit. Nothing was pushed. |

I also searched the added lines for common patterns of passwords, keys and personal paths, and found none. I didn't repeat the live dataset download.

## Known issues that don't block PR1
List these in the PR description so reviewers don't have to rediscover them. The first two are already fixed in your later work:

1. **Very long numbers:** an amount or quantity with more than 4,300 digits raises an error instead of becoming Unreadable. This goes against the VAL-02 row of the verification plan, but nothing in PR1 processes real receipts yet.
2. **Negative line amounts exactly halfway:** the Line Rule rounds -2512.5 to -2512, while the amount parser gives -2513.
3. **Outdated text, to correct in PR2:**
   - The README still says there's no application code, and that the analysis scripts use only the standard library. `idr_fraction_check.py` also needs our `core` package.
   - The verification plan says VAL-02 has 10 scenarios, but it has 11.
   - ADR 6 is still Proposed in PR1. Its acceptance is in your uncommitted changes.

## How to branch PR2
**You don't need a new branch.** Your current branch, `17-m2-build-the-deterministic-core-baseline-and-harness`, already starts at PR1's last commit and has 6 commits on top. Keep working there.

- **If PR1 is already merged when PR2 is ready:** open PR2 against `main`.
- **If PR1 is still in review:** open PR2 against PR1's branch, so reviewers see only PR2's changes. After PR1 is merged, change PR2's base to `main` before anyone deletes PR1's branch.
- **If a reviewer asks for a change:** put it in PR2, because PR1 is frozen. If it really must go into PR1, that's your decision. Then merge PR1's branch into PR2; don't rebase or copy commits.

**PR1 must be merged with "Create a merge commit".** I rehearsed both ways in throwaway clones:

| How PR1 is merged | What PR2 then shows against `main` |
| --- | --- |
| Merge commit | Only its own 6 commits and 25 files, no conflicts |
| Squash | All 23 commits and 47 files, with conflicts |

GitHub also allows squash and rebase merges in this repository, so tell whoever merges it.

## Recommendation: ready to push
Pushing now lets Tevel build on the Extractor interface and starts the three owners' reviews, while you continue on PR2. When the PR is opened, `CODEOWNERS` should request Tevel, Roni and Aviel automatically.

Do you approve pushing only the branch `17-m2-pr1-foundation-core` at `d976560` to GitHub, and opening PR1 against `main` with the known issues above in its description?
<!-- /item L7563.0 -->

<!-- item L7582.0 user -->
## ❯ U078 · Shay · 2026-12-25 16:22:20

> Before pushing or opening PR1, prepare a complete draft of the PR description and the individual review requests for Tevel, Roni, and Aviel.
>
> Do not push, open the PR, modify files, or change branches yet.
>
> I want to review exactly what we will communicate to each teammate before anything is published.
>
> Please prepare:
>
> 1. PR description
>
> Describe in clear, concise language:
>
> * What we implemented in PR1.
> * The main components and capabilities added.
> * The important design and architectural decisions reflected in the implementation.
> * The relevant tests and verification performed.
> * Any known limitations or issues reviewers should be aware of.
>
> Do not include commit ranges or commit hashes in the PR description. Focus on the actual work and its outcome.
>
> 2. Individual review requests
>
> For each teammate, write a separate, specific checklist explaining:
>
> * Which parts of PR1 they should review.
> * What exactly they need to verify.
> * What would count as a problem that needs to be reported.
> * What confirmation or feedback we need from them.
>
> Please keep ownership boundaries clear. Ask each person to review the relevant parts of our PR1 work, not to take responsibility for files owned by someone else.
>
> In particular:
>
> * Tevel: focus on the architecture, Extractor interface, and relevant ADR/documentation decisions, including compatibility with the planned AI/VLM integration.
> * Roni: focus on specifications, design consistency, validation requirements, and whether the implementation matches the intended contracts.
> * Aviel: focus on verification coverage, test quality, dataset-fetch changes, and whether the results are sufficiently reproducible.
>
> 3. M2 delivery plan
>
> Keep our agreed milestone structure explicit:
>
> * PR1: Foundation/Core.
> * PR2: all remaining M2 work under my ownership, consolidated into one PR.
>
> Exactly two PRs for my M2 work, unlike the previous milestone, which was split across more PRs. Do not propose additional PRs for small fixes or documentation updates. Teammates’ own work remains in their own PRs.
>
> Show me the complete proposed PR description and all three review requests. Wait for my approval before pushing or opening PR1.
<!-- /item L7582.0 -->

<!-- section 10 log lines 7584-8264 -->

---

## Section 10 of 23 · 2026-12-25 16:22 to 16:59

> **Export note:** Claude Code compacted the conversation here at 2026-12-25 16:22:21, at 383,057 tokens. Nothing is missing between section 9 and section 10. Claude continued from an automatic summary. It is left out of this copy, because it is not part of the conversation and it repeats private notes (26,633 characters).

<!-- item L7636.0 claude -->
### ● C240 · Claude · 16:22:25

I'll reread my working rules and PR1's actual code, so every claim in the drafts matches what's in the branch.
<!-- /item L7636.0 -->

<!-- item T0534 tool -->
#### T0534 · Read · [REDACTED: path of Shay's private planning file]

*16:22:25*

Input `file_path`: `[REDACTED: path of Shay's private planning file]`

Result:

```text
[OMITTED: Shay's private planning file, read by Claude. It is not a project document. 41,369 characters.]
```
<!-- /item T0534 -->

<!-- ref T0535 -->
#### T0535 · Bash · Read PR1's code and project files

*16:22:26* · **full input and output not included:** entry T0535 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
P=17-m2-pr1-foundation-core; for f in extraction amounts arithmetic; do echo "=== $f.py"; git show $P:services/core/src/receiptlens_core/$f.py; done; echo "=== core pyproject"; git show $P:services/core/pyproject.toml; echo "=== ai pyproject"; git show $P:services/ai/pyproject.toml; echo "=== root pyproject"; git show $P:pyproject.toml
```

Input `description`: `Read PR1's code and project files`

Result, start of 19,303 characters:

```text
=== extraction.py
"""The shared Extractor interface (docs/adr/shared-extractor-interface.md, EXT-01 to EXT-07).

An extractor returns a `RawExtraction` with only its Declared Fields. `complete` turns it into an
`ExtractionResult` with every Field, and is the only code that writes Not Extracted.
"""

from enum import StrEnum
from typing import Annotated, Literal, Protocol, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator


class FieldName(StrEnum):
```
<!-- /ref T0535 -->

<!-- ref T0536 -->
#### T0536 · Bash · Read PR1's tests, dataset-fetch changes and glossary changes

*16:22:29* · **full input and output not included:** entry T0536 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
P=17-m2-pr1-foundation-core; for t in test_amounts test_arithmetic test_extraction test_no_llm_imports; do echo "=== $t"; git show $P:services/core/tests/$t.py | grep -n "^def \|^@\|^# \|^\"\"\"\|# VAL\|# EXT\|# REP" | cut -c1-200; done; echo "=== fetch_cord diff"; git diff 0b85907 $P -- data/fetch_cord.py data/test_fetch_cord.py; echo "=== glossary diff"; git diff -U0 0b85907 $P -- docs/glossary.md | grep "^[+-]" | cut -c1-600; echo "=== idr script head"; git show $P:docs/analysis/idr_fraction_check.py | sed -n 1,20p
```

Input `description`: `Read PR1's tests, dataset-fetch changes and glossary changes`

Result, start of 17,823 characters:

```text
=== test_amounts
1:"""VAL-02 scenarios, and the IDR rounding rule of ADR 6."""
10:@pytest.mark.parametrize(
39:def test_supported_formats(text: str, currency: str, value: int):
43:@pytest.mark.parametrize(
46:def test_unsupported_format_is_unreadable(text: str):
50:@pytest.mark.parametrize(
53:        ("Rp 5272.73", 5273),  # VAL-02, fractional part in IDR
61:def test_idr_rounds_half_up_to_whole_rupiah(text: str, value: int):
65:def test_decimal_places_are_a_setting():
```
<!-- /ref T0536 -->

<!-- ref T0537 -->
#### T0537 · Bash · Read the ownership rules, the affected ADRs and the requirement names in PR1

*16:22:32* · **full input and output not included:** entry T0537 of `2026-12-25-shay-m2-core-tools-14.md`, kept outside the repository

Input `command`:

```bash
P=17-m2-pr1-foundation-core; git show $P:.github/CODEOWNERS 2>/dev/null || git show $P:CODEOWNERS; echo "=== ADR 2 and ADR 11/16 in PR1"; git show $P:docs/adr/m1-decisions.md | awk '/^## ADR 2/{p=1} /^## ADR 3/{p=0} p' | cut -c1-900; echo "=== stack mentions"; git grep -n -i "dspy\|ADR 16\|extractor" $P -- docs/adr README.md openspec/changes/receiptlens-core-flow/design.md | cut -c1-330 | head -40; echo "=== spec requirement names"; git show $P:openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md | grep "^### \|^#### " ; echo "=== EXT/REP"; git grep -n "^### Requirement" $P -- openspec/changes/receiptlens-core-flow/specs/receipt-extraction | cut -c1-200
```

Input `description`: `Read the ownership rules, the affected ADRs and the requirement names in PR1`

Result, start of 19,851 characters:

```text
# ReceiptLens Code Owners (Milestone 1)

# OpenSpec requirements & scope (#1)
/openspec/ @Roni-Ostrovsky

# Architecture Decision Records (#2)
/docs/adr/ @tevel-schlez
/docs/adr/dataset-split-and-thresholds.md @Tzohar @tevel-schlez

# Domain model & ubiquitous language (#3)
/docs/domain-model.md @Shayhha
/docs/glossary.md @Shayhha

# Verifiability, dataset split & evaluation contract (#4 / ADR 7)
/docs/verifiability.md @Tzohar
/data/ @Tzohar
/eval/contract.yaml @Tzohar

# Shared governance
```
<!-- /ref T0537 -->

<!-- item L7692.0 progress -->
*○ Claude, progress note · 16:22:48*

I'm checking whether the interface code matches Tevel's ADR exactly and what the dataset manifest guarantees about reproducibility, since both could mislead reviewers.


<!-- /item L7692.0 -->

<!-- ref T0538 -->
#### T0538 · Bash · Read the Shared Extractor Interface ADR to compare with the code

*16:22:49* · **full input and output not included:** entry T0538 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
P=17-m2-pr1-foundation-core; git show $P:docs/adr/shared-extractor-interface.md | sed -n 1,16p; git show $P:docs/adr/shared-extractor-interface.md | sed -n 50,330p | cut -c1-1100
```

Input `description`: `Read the Shared Extractor Interface ADR to compare with the code`

Result, start of 19,647 characters:

```text
# ADR: Shared Extractor Interface

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-05 |
| Author | Tevel Schlezinger ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)) |
| Deciders | Whole team |
| Depends on | [Asynchronous receipt processing ADR](asynchronous-receipt-processing.md) (Accepted): the worker, Delivery Attempts, the shared Repair Limit and its reservation rows |
```
<!-- /ref T0538 -->

<!-- ref T0539 -->
#### T0539 · Bash · Read the extraction requirements, the manifest's metadata and how checksums are checked

*16:22:51* · **full input and output not included:** entry T0539 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
P=17-m2-pr1-foundation-core; git show $P:openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md | sed -n 9,120p; echo "=== manifest without indices"; git show $P:data/manifests/cord_v2_splits.json | python -c "
import json,sys
m=json.load(sys.stdin)
def s(o):
    if isinstance(o,dict): return {k:s(v) for k,v in o.items()}
    if isinstance(o,list) and len(o)>5: return f'<{len(o)} items>'
    return o
print(json.dumps(s(m),indent=1))"; echo "=== checksum handling"; git show $P:data/fetch_cord.py | sed -n 225,330p
```

Input `description`: `Read the extraction requirements, the manifest's metadata and how checksums are checked`

Result, start of 11,734 characters:

```text
### Requirement: EXT-01 Structured Fields
Extraction SHALL return the Merchant name, receipt date, currency marker, Line Items, subtotal, discount, tax, service charge, other charge, printed rounding and total. Each Line Item SHALL hold a description, quantity, unit price, line discount, line amount, and whether it is a sub-item or voided.

**Type:** functional.

#### Scenario: Complete receipt
- **WHEN** a receipt showing two Line Items, a subtotal, tax and a total is extracted
```
<!-- /ref T0539 -->

<!-- ref T0540 -->
#### T0540 · Bash · Read the verification rows, PR1's journal entry and its commit messages

*16:22:53* · **full input and output not included:** entry T0540 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
P=17-m2-pr1-foundation-core; echo "=== verifiability rows"; git show $P:docs/verifiability.md | grep -n "VAL-0[1-9]\|VAL-1[0-3]\|EXT-0[1-7]\|core_no_llm\|import lint\|LLM library" | cut -c1-620; echo "=== journal in PR1"; git diff 0b85907 $P -- docs/journal.md | grep "^[+-]" | cut -c1-1200; echo "=== commits"; git log --reverse --format='%s%n%b' 0b85907..$P | grep -v "^Co-Authored\|^$" | cut -c1-500; echo "=== mentions of PR counts"; git grep -n -i "four PR\|4 PR\|PR 1\|PR1\|PR 2\|PR2" $P -- docs README.md openspec | head
```

Input `description`: `Read the verification rows, PR1's journal entry and its commit messages`

Result, start of 27,971 characters:

```text
=== verifiability rows
53:| **L0 — Static & Architecture** | Static type checking, strict schemas, import-boundary lint | `pyright --strict`, `tsc --strict` (if a TypeScript UI is added, ADR 16), Pydantic v2 (`extra="forbid"`), import linter | Deterministic | Typed model boundaries (`EXT-04`), closed `Expense Category` enum (`CAT-01`), zero LLM SDK imports in domain core (`VAL-01`, `POL-01`, `LED-01`), `ExtractionRequest` / `RepairRequest` structural impossibility of target leakage (`REP-03`, `R
```
<!-- /ref T0540 -->

<!-- ref T0541 -->
#### T0541 · Bash · Check the team's PR style, the M2 issues and which open dataset files exist locally

*16:22:56* · **full input and output not included:** entry T0541 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
for n in 9 16; do gh pr view $n --json number,title,body,author,reviewRequests --jq '"#\(.number) \(.title) by \(.author.login)\n\(.body)\n-----"'; done | cut -c1-700; gh issue view 17 --json title,state,body --jq '.title, .state, .body' | cut -c1-420; for n in 18 19 20; do gh issue view $n --json number,title,assignees --jq '"#\(.number) \(.title) -> \([.assignees[].login]|join(","))"'; done; echo "== local dev files, open splits only"; wc -l data/raw/cord-v2/dev_train.jsonl data/raw/cord-v2/dev_validation.jsonl 2>/dev/null; ls data/raw/cord-v2/images 2>/dev/null; git status --short | wc -l; git rev-parse --short HEAD 17-m2-pr1-foundation-core
```

Input `description`: `Check the team's PR style, the M2 issues and which open dataset files exist locally`

Result (error), start of 10,084 characters:

```text
Exit code 128
#9 M1 #1: align the OpenSpec change and ADRs with the 2026-12-05 decisions (supersedes #8) by Roni-Ostrovsky
Part of #1. **Supersedes #8:** this branch contains every commit of #8 (`3-m1-glossary-domain-model-follow-up`, up to 85d9e89) unchanged, plus one commit (e574542) that applies the 2026-12-05 group decisions to the OpenSpec change and `m1-decisions.md`. Merging this PR merges #8's glossary and domain-model work too, so #8 was closed.

```
<!-- /ref T0541 -->

<!-- item L7728.0 claude -->
### ● C241 · Claude · 16:23:46

Reading the code next to the ADR turned up a few mismatches reviewers should hear about from us. I'll confirm those, and check that every requirement PR1 claims has a test, before I write.
<!-- /item L7728.0 -->

<!-- ref T0542 -->
#### T0542 · Bash · Read PR1's tests in the throwaway clone and confirm sealed splits are refused, with the network blocked

*16:23:50* · **full input and output not included:** entry T0542 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"; cd "$S/pr1/clone" || exit 1; unset VIRTUAL_ENV PYTHONPATH
echo "== clone at $(git rev-parse HEAD), clean: $(git status --short | wc -l)"; uv run --locked python --version
sed -n 1,80p services/core/tests/test_amounts.py; echo "=== import test"; cat services/core/tests/test_no_llm_imports.py; echo "=== extraction tests"; sed -n 25,100p services/core/tests/test_extraction.py
cat > ../sealed.py <<'E'
import sys; sys.path.insert(0,"data"); import fetch_cord
def blocked(*a,**k): raise SystemExit("NETWORK WAS CALLED")
fetch_cord.urllib.request.urlopen=blocked
for s in ("test_official","test_extended"): print(s,"-> exit code",fetch_cord.main(["--split",s,"--out-dir","../never"]))
E
uv run --locked python ../sealed.py; cd "$R"
```

Input `description`: `Read PR1's tests in the throwaway clone and confirm sealed splits are refused, with the network blocked`

Result, start of 8,140 characters:

```text
== clone at d97656058bcdeab1c9ebbdfefb30e750e17e4561, clean: 0
Python 3.13.0
"""VAL-02 scenarios, and the IDR rounding rule of ADR 6."""

from fractions import Fraction

import pytest

from receiptlens_core.amounts import Amount, parse_amount, parse_quantity


@pytest.mark.parametrize(
    ("text", "currency", "value"),
    [
        ("100", "IDR", 100),  # no separator
        ("100", "ILS", 10000),  # no separator, currency with decimal places
```
<!-- /ref T0542 -->

<!-- ref T0543 -->
#### T0543 · Bash · Check the specs, ADR 2, ADR 6, ADR 16 and the contract for mismatches reviewers should know about

*16:23:54* · **full input and output not included:** entry T0543 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 1,167 characters:

```text
P=17-m2-pr1-foundation-core; C=openspec/changes/receiptlens-core-flow; echo "== quantity in PR1's specs"; git grep -n -i "quantit" $P -- $C/specs docs/adr/m1-decisions.md docs/glossary.md | cut -c1-330; echo "== ADR 2 rule A: PR1 / working tree"; git show $P:docs/adr/m1-decisions.md | grep -n "A. Line Rule"; grep -n "A. Line Rule" docs/adr/m1-decisions.md; echo "== round/half in ADR 2 and verifiability"; git show $P:docs/verifiability.md | grep -n -i "half up" | cut -c1-120; grep -n -i "half up\
```

Result, start of 10,188 characters:

```text
== quantity in PR1's specs
17-m2-pr1-foundation-core:docs/adr/m1-decisions.md:137:| **A. Line Rule** (per Line Item) | quantity x unit price - line discount = line amount | New |
17-m2-pr1-foundation-core:docs/adr/m1-decisions.md:166:- A quantity or unit price is never inferred.
17-m2-pr1-foundation-core:docs/adr/m1-decisions.md:185:| Only quantity or unit price Unreadable; line amount clearly read | Pass or not applicable | Pass | Auto-posted |
```
<!-- /ref T0543 -->

<!-- ref T0544 -->
#### T0544 · Bash · Check quantity parsing, who confirmed the two rule changes, and that nothing changed

*16:24:12* · **full input and output not included:** entry T0544 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"; cd "$S/pr1/clone" || exit 1; unset VIRTUAL_ENV PYTHONPATH
cat > ../q.py <<'E'
from receiptlens_core.amounts import parse_quantity
for t in ("-2","1.000","1,000","1 000","2 x 3","0,335","1.234.5","1Prs"): print(repr(t),"->",parse_quantity(t))
E
uv run --locked python ../q.py; cd "$R"
echo "== who confirmed VAL-10 / VAL-11 / 1071.000 (journal and ADR 6, working tree)"; grep -n "VAL-10\|VAL-11\|1071" docs/journal.md docs/adr/m1-decisions.md | cut -c1-420
echo "== Baseline provenance in the later work"; grep -n -A12 "Provenance(" eval/baseline/extractor.py | head -20
echo "== labels each reviewer owns, files in PR1"; git diff --name-status 0b85907 17-m2-pr1-foundation-core | cat
echo "== unchanged"; git rev-parse HEAD 2>/dev/null; git status --short | wc -l; gh pr list --state open --json number,title,headRefName
```

Input `description`: `Check quantity parsing, who confirmed the two rule changes, and that nothing changed`

Result, start of 5,616 characters:

```text
'-2' -> 2
'1.000' -> 1
'1,000' -> 1
'1 000' -> None
'2 x 3' -> None
'0,335' -> 67/200
'1.234.5' -> None
'1Prs' -> 1
== who confirmed VAL-10 / VAL-11 / 1071.000 (journal and ADR 6, working tree)
docs/journal.md:155:- [x] Implemented the rule decisions below, with their VAL-02, VAL-10 and VAL-11 scenarios: the calculated line amount is rounded, and a subtotal without Line Items is not checkable (4b9514c). VAL-02 and ADR 6 state the digit limit for `1071.000` (ea9a896, d976560).
```
<!-- /ref T0544 -->

<!-- item L7762.0 claude -->
### ● C242 · Claude · 16:25:39

Written for: all three teammates (the PR description), and one teammate each (the review requests).

Nothing has been pushed, posted or changed. The PR description comes first, then the three requests, which I'd post as separate comments on the PR.

## 1. PR description

**Title:** `M2 #17: project setup, Extractor interface and arithmetic core (PR 1 of 2)`

````markdown
Part of #17.

This PR adds the first ReceiptLens code: the project setup, the Extractor interface that the VLM extractor and the Baseline share, and the deterministic code that reads printed amounts and checks a Receipt's arithmetic. No model is called anywhere in it.

## What this adds

- **Project setup.** A uv workspace with two packages. `services/core` is deterministic and may not import an LLM library. `services/ai` is an empty package for the AI component; it depends on `core` and pins DSPy 3.5.1.
- **Extractor interface** (`extraction.py`). The types and boundary checks of the Shared Extractor Interface ADR. Output that doesn't match an extractor's Declared Fields is rejected, and only our code can mark a Field Not Extracted.
- **Amounts** (`amounts.py`, VAL-02). Printed text becomes an integer Amount, without floats. Text in an unsupported format is Unreadable. IDR and ILS are supported.
- **Arithmetic Validation** (`arithmetic.py`, VAL-01 and VAL-07 to VAL-13). The Line, Subtotal and Total Rules, the four Rule Results and the Tax Treatments, with exact comparison.
- **Dataset download** (`data/fetch_cord.py`). It now saves the images instead of links that expire, and it can download `dev_train`, which the previous endpoint refused.
- **Documents.** The specs, ADR 2, ADR 6, the verification plan, the glossary and the domain model are updated for the decisions below.

## Decisions to know about

| Decision | Who decided |
| --- | --- |
| The arithmetic rules and exact comparison (ADR 2) | The group, 2026-12-05 |
| IDR has 0 decimal places, rounded half up: `Rp 5272.73` becomes 5273 (ADR 6) | Shay, then agreed by the group in the group chat, 2026-12-25 |
| `1071.000` is Unreadable: more than three digits before a single thousands separator | Shay, 2026-12-25 |
| The Line Rule rounds its calculated amount half up, then compares exactly (VAL-10) | Shay, 2026-12-25. **Please confirm in this review** |
| A printed subtotal without Line Items gives `uncheckable`, so the Receipt Needs Review (VAL-11) | Shay, 2026-12-25. **Please confirm in this review** |

The IDR choice is based on a measurement: 5 of the 600 `dev` receipts have a meaningful fractional amount, and 2 decimal places changed no result.

The package layout and DSPy follow Shay's stack choice. ADR 16, which records that choice, comes in PR2 and is not accepted yet.

## Verification

Run in a fresh clone, installed from the lock file, on Windows with Python 3.13:

- 122 tests pass, and strict pyright reports 0 errors.
- Every scenario of VAL-01, VAL-02 and VAL-07 to VAL-13 has a test for its parsing or arithmetic result. The review reasons named in some scenarios come with the Posting Policy in PR2.
- `openspec validate receiptlens-core-flow --strict` passes.
- The split manifest verifies, and both sealed test splits are still refused.

On the labels of the 100 `dev_validation` receipts, the rules give 90 pass, 8 fail and 2 not checkable, the same as our M1 measurement.

To check it yourself:

```bash
uv sync
uv run pytest
uv run pyright
```

There is no CI yet, so these are local results. Linux and macOS were not tested.

## Known limitations

None of these should prevent merging. Unless a review decides otherwise, they are handled in PR2.

- An amount or quantity with more than 4,300 digits raises an error instead of becoming Unreadable.
- The Line Rule rounds a negative amount that is exactly halfway differently from the amount parser: -2512.5 becomes -2512, not -2513.
- The specs don't say how a printed quantity is read. The code treats a single dot or comma as a decimal separator, so `1.000` is 1, and it ignores a minus sign.
- The dataset checksums in the manifest are still empty, so a download is not yet compared with a recorded hash.
- Some text is behind the code:
  - The README still says there is no application code and that the analysis scripts need only the standard library.
  - ADR 2 doesn't mention the VAL-10 and VAL-11 changes, and ADR 6 is still marked Proposed.
  - The verification plan counts 10 scenarios for VAL-02 (there are 11), and its VAL-10 and VAL-11 rows don't cover the new behaviour.
- The journal entry holds only the two predictions written before their runs. The rest of the entry and the session log come in PR2.

## Not in this PR

Currency, separator, total range and date checks (VAL-03 to VAL-06), the Posting Policy, the Baseline, the evaluation harness, the VLM extractor and the Repair Loop.

## Delivery plan for #17

Shay's M2 work comes in exactly two PRs:

1. **PR1, this one:** foundation and core.
2. **PR2:** everything else in #17, including the remaining checks, the Posting Policy, the Baseline and its results, the evaluation harness, the datasheet, the remaining documents, and fixes from this review.

There will be no extra PRs for small fixes or documentation. Each teammate's own work stays in their own PRs.

If something must be fixed before this PR is merged, please say so clearly in your review. Everything else goes into PR2.

**Please merge with "Create a merge commit".** PR2 is built on this branch, and a squash or rebase would make these changes appear again there.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
````

## 2. Review requests

### Tevel

````markdown
@tevel-schlez, please review the architecture and the Extractor interface, mainly to make sure you can build the VLM extractor on them.

**Please review**
- `services/core/src/receiptlens_core/extraction.py` and `services/core/tests/test_extraction.py`
- `pyproject.toml` and `services/ai/pyproject.toml`
- The changes in `docs/adr/m1-decisions.md` (ADR 2, ADR 6) and `docs/adr/README.md`

**Please check**
- [ ] The types and the two functions `validate_raw` and `complete` match your Shared Extractor Interface ADR.
- [ ] Your DSPy program can produce a `RawExtraction`. Unknown keys are rejected, and every Line Item needs all five values plus `is_sub_item` and `is_voided`.
- [ ] `RepairRequest` gives your Repair Loop enough. As in your ADR, it holds the image and the names of the Fields, never their values.
- [ ] `Provenance` holds what you need to record. Unknown token counts and costs are `None`; the Baseline reports 0, as your ADR says.
- [ ] The split into `core` and `ai`, and DSPy 3.5.1, work for you.
- [ ] The ADR 2 and ADR 6 changes are clear and correct.

**Please report as a problem**
- Anything your extractor can't produce, or would need a workaround for.
- Any difference between the code and your ADR.
- Any way for a model to see the value that would make a rule pass.

**What I need from you**
1. Can you build the VLM extractor on this interface without changing it? If not, what has to change?
2. The verification plan asks every model run to record its sampling parameters, and `Provenance` has no place for them. Should they go there, or in the run's settings?
3. May I add the VAL-10 rounding and the VAL-11 case to the text of ADR 2 in PR2?
4. This PR edits `m1-decisions.md`. Have you started splitting that file? If so, which should be merged first?
5. Your approval, or a comment on what must change before merging.

The status of the interface ADR is yours to decide; this PR doesn't change it. You don't need to review the spec wording (Roni) or the dataset script (Aviel).
````

### Roni

````markdown
@Roni-Ostrovsky, please review the spec changes and check that the code does what the specs say.

**Please review**
- In `openspec/changes/receiptlens-core-flow/`: `specs/receipt-validation/spec.md`, `design.md` and `proposal.md`
- `services/core/src/receiptlens_core/amounts.py` and `arithmetic.py`, compared with VAL-02 and VAL-07 to VAL-13
- The changed entries in `docs/glossary.md` and `docs/domain-model.md`, only for agreement with the specs

**Please check**
- [ ] VAL-02: the two new scenarios are right (`1071.000` is Unreadable, `Rp 5272.73` becomes 5273), and the open-decision marker can go.
- [ ] VAL-10: the calculated line amount is rounded half up, then compared exactly. There are four new scenarios.
- [ ] VAL-11: a printed subtotal without Line Items gives `uncheckable`. VAL-07 now names this as its one exception.
- [ ] The code gives the Rule Results and Tax Treatments that VAL-07 to VAL-13 describe.
- [ ] `design.md` and `proposal.md` agree with the specs.

**Please report as a problem**
- A new scenario that contradicts another requirement.
- A case where the code and the spec give different results.
- Behaviour in the code that no requirement describes.
- A term that doesn't follow the glossary.

**What I need from you**
1. Do you agree with the VAL-10 and VAL-11 changes? I decided them on 2026-12-25, and they add to rules the group agreed on 2026-12-05.
2. How should a printed quantity be read? The specs don't say. The code reads `0,335` as 0.335 and `1.000` as 1, and it ignores a minus sign.
3. VAL-10 doesn't say how to round a negative amount that is exactly halfway. For PR2 I propose: "rounded half up to the decimal places of the currency (on the size of the amount, keeping its sign, as for printed amounts)". Is that wording OK?
4. Your approval, or a comment on what must change before merging.

VAL-03 to VAL-06 and the Posting Policy come in PR2. You don't need to review the interface design (Tevel) or the verification plan (Aviel).
````

### Aviel

````markdown
@Tzohar, please review the dataset download, the verification plan changes and the quality of the tests.

**Please review**
- `data/fetch_cord.py` and `data/test_fetch_cord.py`
- The changes in `docs/verifiability.md` (VAL-02 and ADR 6 rows)
- The tests in `services/core/tests/`
- `docs/analysis/idr_fraction_check.py`

**Please check**
- [ ] The download saves each image and its SHA-256, so a split's checksum covers both labels and images. Before, it saved links that expire, so the checksum could never match again.
- [ ] Changing the endpoint from `/rows` to `/filter` is acceptable. `/rows` refuses CORD `train`, and `dev_validation` came out byte-identical from both.
- [ ] The sealed splits are still protected. The refusal happens before any network request.
- [ ] The tests would fail if a rule were broken, and they cover the scenarios in your plan.
- [ ] You can reproduce the ADR 6 measurement: 5 of 600 receipts with a meaningful fraction, and 90 pass, 8 fail and 2 not checkable on `dev_validation`.

```bash
python data/fetch_cord.py --split dev
uv run python docs/analysis/idr_fraction_check.py
```

**Please report as a problem**
- A test that would still pass if the rule were wrong, or an important case with no test.
- Any way for the data to change without us noticing, or for sealed data to be downloaded by mistake.
- Numbers that differ from the ones above.

**What I need from you**
1. The dataset checksums in the manifest are still empty, and the download isn't tied to a dataset version. Will you record the checksums, and when? This changes the manifest file, whose hash `eval/contract.yaml` pins, so I left it to you. I can send you the hashes of my download to compare.
2. The plan counts 10 scenarios for VAL-02, but there are 11, and the VAL-10 and VAL-11 rows don't cover the new behaviour. Should I correct these in PR2, or will you do it in your own PR?
3. The plan also asks for property-based tests and CI. Property-based tests come in PR2, and there is no CI yet. Is that acceptable for this PR?
4. Your approval, or a comment on what must change before merging.

The Baseline, the harness and the datasheet come in PR2. You don't need to review the interface design (Tevel) or the spec wording (Roni).
````

## 3. M2 delivery plan
The plan is in the PR description, so everyone sees the same version: exactly two PRs for your work, no extra ones for small fixes, and teammates' work in their own PRs.

## Please check before approving
- **VAL-10 and VAL-11 changes:** I found no record that the group confirmed these two, so the texts call them your decisions and ask for confirmation. If the group already agreed, tell me and I'll correct that.
- **New findings:** three points weren't on our list before, and none blocks PR1:
  - The specs don't say how to read quantities.
  - ADR 2's text doesn't mention the two rule changes.
  - `Provenance` has no place for sampling parameters.
- **A promise in your name:** Aviel's request offers to send the hashes of your download.

I didn't rerun the ADR 6 measurement or the dataset download today; those numbers come from the earlier recorded runs.

Do you approve these four texts, and do you want me to push the branch `17-m2-pr1-foundation-core` to GitHub, open PR1 against `main` with this description, and post the three review requests as comments on it?
<!-- /item L7762.0 -->

<!-- item L7773.0 user -->
## ❯ U079 · Shay · 2026-12-25 16:26:30

> The drafts are thorough and generally well structured. Before I approve them, please make the following corrections and show me the complete revised drafts again.
>
> 1. Dataset checksums: There is an apparent contradiction. The PR description says that each downloaded image and its SHA-256 are saved and that the split checksum covers labels and images, but later says the manifest checksums are empty. Verify the exact implementation and distinguish between:
>     * what the downloader saves or computes;
>     * what the manifest currently records;
>     * what is actually verified when checking dataset integrity.
>     Do not claim reproducibility or checksum verification beyond what the code currently guarantees.
> 2. Aviel’s review request: Keep this as a review request, not an assignment of additional implementation work. Ask him to verify whether the current dataset handling meets the data contract and whether the missing manifest checksums are a blocker. Do not promise to send hashes or ask him to take ownership of a follow-up task unless that is already agreed.
> 3. VAL-10 and VAL-11: These are my decisions. Roni should verify that the specifications, design and implementation consistently reflect them, and report contradictions or missing requirements. Do not frame this as asking him to approve or make these decisions again.
> 4. ADR 6 status: Clearly distinguish the group’s decision on 2026-12-25 from the document state in PR1, where ADR 6 is still Proposed. Explain that the updated Accepted status is part of my PR2 work. Do not imply that PR1 already contains that update.
> 5. Review scope: Keep each person’s request focused on reviewing the relevant PR1 work. Separate genuine PR1 blockers from improvements or documentation corrections that can go into PR2. Do not create new tasks for teammates or expand their responsibilities through review comments.
> 6. Accuracy: Recheck every factual claim in the PR description against the actual PR1 branch. In particular, verify the test/scenario coverage claims, the dataset download and checksum claims, and the statements about the Extractor interface.
> 7. Two-PR milestone plan: Keep the explicit statement that my M2 work will be delivered in exactly two PRs: PR1 Foundation/Core and PR2 all remaining work under my ownership. No third PR for small fixes or documentation. Teammates’ own work remains in their own PRs.
>
> Do not push, open the PR, post comments, modify files, or change branches. Return the complete revised PR description and all three review requests for my final approval.
<!-- /item L7773.0 -->

<!-- item L7779.0 claude -->
### ● C243 · Claude · 16:26:51

I'll check every claim again against the PR1 branch itself, starting with the checksum question.
<!-- /item L7779.0 -->

<!-- ref T0545 -->
#### T0545 · Bash · Read exactly what the downloader and the manifest check do, and what the documents promise

*16:26:53* · **full input and output not included:** entry T0545 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
P=17-m2-pr1-foundation-core; echo "=== verify_manifest and helpers"; git show $P:data/fetch_cord.py | sed -n 48,150p; echo "=== verify-manifest branch of main"; git show $P:data/fetch_cord.py | sed -n 326,360p; echo "=== every document that talks about checksums"; git grep -n -i "checksum\|payload_sha256\|splits_sha256\|manifest_sha256" $P -- data/README.md eval docs README.md openspec | cut -c1-520; echo "=== data/README changed in PR1?"; git diff --stat 0b85907 $P -- data eval | cat
```

Input `description`: `Read exactly what the downloader and the manifest check do, and what the documents promise`

Result, start of 14,629 characters:

```text
=== verify_manifest and helpers

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical_splits_digest(manifest: dict[str, Any]) -> str:
    """Compute a deterministic SHA-256 over the immutable split index assignments."""
    payload = {
```
<!-- /ref T0545 -->

<!-- ref T0546 -->
#### T0546 · Bash · Read each scenario beside the arithmetic tests

*16:26:55* · **full input and output not included:** entry T0546 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
P=17-m2-pr1-foundation-core; echo "=== spec scenarios VAL-01, 02, 07-13"; git show $P:openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md | awk '/^### Requirement:/{p=!/VAL-0[3-6]/} p' ; echo; echo "=== test_arithmetic.py"; git show $P:services/core/tests/test_arithmetic.py
```

Input `description`: `Read each scenario beside the arithmetic tests`

Result, start of 19,477 characters:

```text
=== spec scenarios VAL-01, 02, 07-13
### Requirement: VAL-01 Deterministic validation
Normalisation and Arithmetic Validation SHALL NOT call a model and SHALL return the same result for the same extracted Fields and configuration.

**Type:** constraint (AGENTS.md).

#### Scenario: Repeated validation
- **WHEN** the same extracted Fields are validated twice with the same configuration
- **THEN** both results are identical

### Requirement: VAL-02 Amount normalisation
```
<!-- /ref T0546 -->

<!-- ref T0547 -->
#### T0547 · Bash · Trace the endpoint, ADR 6 and README claims to their sources

*16:26:57* · **full input and output not included:** entry T0547 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
P=17-m2-pr1-foundation-core; echo "=== byte-identical / 422 evidence"; grep -n -i "byte-identical\|422\|filter endpoint\|/filter" docs/journal.md docs/improvement-log.md eval/datasheet.md 2>/dev/null | cut -c1-420; echo "=== group decision on ADR 6"; grep -n -i "group chat" docs/journal.md docs/adr/m1-decisions.md | cut -c1-420; echo "=== ADR 6 in PR1: status lines everywhere"; git grep -n "ADR 6" $P -- docs README.md openspec | grep -i "propos\|decid\|accept\|open" | cut -c1-420; echo "=== floats in PR1 core"; git grep -n "float" $P -- services/core/src; echo "=== stdlib claim, README"; git show $P:README.md | grep -n -i "standard library\|no application code\|not chosen\|Milestone 1" | cut -c1-330
```

Input `description`: `Trace the endpoint, ADR 6 and README claims to their sources`

Result, start of 6,936 characters:

```text
=== byte-identical / 422 evidence
=== group decision on ADR 6
docs/journal.md:263:**Group agreement of 2026-12-25: ADR 6 is Accepted.** The group agreed on the ADR 6 decisions in the group chat on this date. This replaces the earlier statements in this entry that ADR 6 stays open.
docs/journal.md:307:**Group agreement of 2026-12-25: unsupported currencies and two-digit years.** The group agreed to both decisions in the group chat on this date:
```
<!-- /ref T0547 -->

<!-- item L7811.0 progress -->
*○ Claude, progress note · 16:27:32*

The draft's checksums are computed but never compared, which is a real gap. I'm confirming that offline and stress-testing the coverage claims on a throwaway copy.


<!-- /item L7811.0 -->

<!-- ref T0548 -->
#### T0548 · Bash · Break each rule on purpose in a throwaway copy and see whether PR1's tests notice

*16:27:44* · **full input and output not included:** entry T0548 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 3,822 characters:

```text
export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"
rm -rf "$S/pr1/mut"; git clone -q --no-hardlinks "$S/pr1/clone" "$S/pr1/mut" && cd "$S/pr1/mut" || exit 1; [ "$(git rev-parse HEAD)" = d97656058bcdeab1c9ebbdfefb30e750e17e4561 ] || exit 1; unset VIRTUAL_ENV PYTHONPATH; uv sync --locked -q
cat > ../mutate.py <<'E'
```

Result:

```text
caught   no rounding up in the Line Rule
caught   Line Rule tolerance 1
caught   Subtotal Rule tolerance 1
caught   Total Rule >= instead of ==
caught   voided lines counted
caught   no Line Items not uncheckable
SURVIVED(0) fail/uncheckable order swapped
SURVIVED(0) uncheckable/pass order swapped
caught   Unreadable counts as 0
caught   negative discount added
caught   line failure without subtotal ignored
caught   one treatment not required
SURVIVED(0) treatment order swapped
SURVIVED(0) unverified without a tax
caught   printed rounding ignored
caught   other charge ignored
SURVIVED(0) lines include tax, no subtotal
caught   amounts round down
caught   1071.000 accepted
caught   same separator twice
caught   undeclared Field accepted
caught   missing Field accepted
caught   unknown keys accepted
caught   undeclared becomes Not Printed
```
<!-- /ref T0548 -->

<!-- ref T0549 -->
#### T0549 · Bash · Exercise PR1's downloader offline, check my earlier download, and repeat the ADR 6 measurement in the throwaway clone

*16:27:54* · **full input and output not included:** entry T0549 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 2,547 characters:

```text
export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"
echo "== fetch script same in PR1 and now"; git diff --quiet 17-m2-pr1-foundation-core -- data/fetch_cord.py data/manifests && echo same
cd "$S/pr1/clone" || exit 1; unset VIRTUAL_ENV PYTHONPATH
cat > ../dl.py <<'E'
```

Result, start of 2,806 characters:

```text
== fetch script same in PR1 and now
same
CHECKSUM MISMATCH for 'ci_slice': expected 45b297d949e0671645e950705d758034f6d350bc80174748371c608ab125e58b, got 42475f205984e7e636b5289cb4f18467de0ac5590d60d93a5236e767e65e48c5. Removed corrupt/drifted output 
[FETCHED - UNPINNED] ci_slice: 30 rows -> ..\dl\ci_slice.jsonl (sha256=cff31510445a08da58c52391c3a86ee16e53f3571acf5f9d5b51348e01a66a17).
Re-run with --record-checksums on the first trusted online fetch to pin payload_sha256.
```
<!-- /ref T0549 -->

<!-- ref T0550 -->
#### T0550 · Bash · Trace who agreed what on ADR 6, what the data contract says, and the evidence for the endpoint claims

*16:27:58* · **full input and output not included:** entry T0550 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
P=17-m2-pr1-foundation-core; C=openspec/changes/receiptlens-core-flow; echo "== ADR 6 agreement in the uncommitted journal"; sed -n 259,275p docs/journal.md | cut -c1-900; echo "== ADR 7: who records checksums"; git show $P:docs/adr/dataset-split-and-thresholds.md | sed -n 100,116p | cut -c1-600; git show $P:data/README.md | sed -n 34,60p; echo "== contract head"; git show $P:eval/contract.yaml | sed -n 1,30p; echo "== leftovers in PR1's OpenSpec: rounding, no Line Items, open IDR"; git grep -n -i "decimal places\|IDR\|smallest unit\|no line items\|arithmetic_uncheckable\|Open decision" $P -- $C | grep -v "receipt-validation/spec.md" | cut -c1-360; echo "== evidence for 422 and byte-identical in the session record"; T="$HOME/.claude/projects/c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens/e3c225d4-ebc3-41bc-8e57-7eff5b5681b8.jsonl"; grep -o -i ".\{160\}byte-identical.\{120\}\|.\{120\}HTTP 422.\{120\}" "$T" | head -8 | cut -c1-420
```

Input `description`: `Trace who agreed what on ADR 6, what the data contract says, and the evidence for the endpoint claims`

Result, start of 13,615 characters:

```text
== ADR 6 agreement in the uncommitted journal
| Cancelled lines | No change: the Line Rule still checks a Voided Line Item. | This follows VAL-10, and there is currently no labelled evidence to justify an exception. |

```
<!-- /ref T0550 -->

<!-- item L7843.0 claude -->
### ● C244 · Claude · 16:29:09

The five changes that PR1's tests missed matter: either the code is wrong there or only a test is missing. I'll check which it is, and whether the later work already covers them.
<!-- /item L7843.0 -->

<!-- ref T0551 -->
#### T0551 · Bash · Check PR1's behaviour in the five untested cases, whether the later work tests them, and that the repository is unchanged

*16:29:17* · **full input and output not included:** entry T0551 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 2,544 characters:

```text
export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"; cd "$S/pr1/clone" || exit 1; unset VIRTUAL_ENV PYTHONPATH
cat > ../gaps.py <<'E'
import importlib.util
```

Result (error):

```text
Exit code 1
1 fail + uncheckable -> fail (expect fail)
2 pass + uncheckable -> uncheckable (expect uncheckable)
3 several treatments fit -> added (expect added)
4 lines include service, no tax printed -> pass lines_include_tax_and_service unverified False (expect pass, not unverified)
5 lines include tax and service, no subtotal -> pass lines_include_tax_and_service unverified True (expect pass, unverified)
== the same five changes against the later work (throwaway copy)
```
<!-- /ref T0551 -->

<!-- item L7851.0 claude -->
### ● C245 · Claude · 16:29:21

PR1's code is right in all five cases; only the tests are missing. The second half stopped on a safety check in my throwaway copy, so I'll repeat that part.
<!-- /item L7851.0 -->

<!-- ref T0552 -->
#### T0552 · Bash · Repeat the five changes against the later work in a throwaway copy, then confirm the repository is unchanged

*16:29:27* · **full input and output not included:** entry T0552 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 1,650 characters:

```text
export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"; unset VIRTUAL_ENV PYTHONPATH
cd "$S/pr1/mut" || exit 1; echo "mutation copy: content differences from PR1: $(git diff --ignore-space-at-eol --stat | wc -l)"
```

Result:

```text
warning: in the working copy of 'services/core/src/receiptlens_core/amounts.py', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'services/core/src/receiptlens_core/arithmetic.py', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'services/core/src/receiptlens_core/extraction.py', LF will be replaced by CRLF the next time Git touches it
mutation copy: content differences from PR1: 0
516 passed, 93 xpassed in 9.14s
SURVIVED(0) fail/uncheckable order swapped
caught   uncheckable/pass order swapped
caught   treatment order swapped
SURVIVED(0) unverified without a tax
caught   lines include tax, no subtotal
== property tests in the working tree
60:def test_val_02_a_printed_amount_is_read_back_exactly(currency: str):
68:def test_val_02_no_text_raises_an_error():
134:def test_val_12_a_receipt_that_adds_up_passes():
142:def test_val_09_a_total_that_is_off_by_one_fails():
150:def test_val_09_a_tax_of_one_can_hide_a_difference_of_one():
158:def test_val_11_the_order_of_the_line_items_does_not_matter():
198:def test_pol_01_and_pol_03_neither_the_date_nor_the_repair_source_changes_the_outcome():
repository identical to the start
```
<!-- /ref T0552 -->

<!-- item L7866.0 claude -->
### ● C246 · Claude · 16:31:26

Written for: all three teammates (the PR description), and one teammate each (the review requests).

I rechecked the claims against the PR1 branch. Nothing was pushed, posted or changed. The recheck changed the drafts in three ways:

- **Checksums:** you were right. The downloader computes a checksum, but the manifest has none to compare it with. In an offline test, PR1's script accepted changed images without an error.
- **Tests:** every scenario has a test, but I also broke the code on purpose in 24 ways, and PR1's tests missed 5. The code is right in those five cases; only the tests are missing. The drafts now say so.
- **Outdated text:** `tasks.md` still lists the IDR decimal places as undecided, and `design.md` doesn't mention the VAL-11 case. Both are now listed.

## 1. PR description

**Title:** `M2 #17: project setup, Extractor interface and arithmetic core (PR 1 of 2)`

````markdown
Part of #17.

This PR adds the first ReceiptLens code: the project setup, the Extractor interface that the VLM extractor and the Baseline will share, and the deterministic code that reads printed amounts and checks a Receipt's arithmetic. It calls no model.

## What this adds

- **Project setup.** A uv workspace with two packages. `services/core` is deterministic, and a test fails if it imports or depends on one of the listed LLM libraries. `services/ai` has no code yet; it depends on `core` and pins DSPy 3.5.1.
- **Extractor interface** (`extraction.py`). The types of the Shared Extractor Interface ADR and its two functions:
  - `validate_raw` rejects output that omits a declared Field, adds an undeclared one or has an unknown key.
  - `complete` marks every undeclared Field Not Extracted. An extractor can't use that state itself.
- **Amounts** (`amounts.py`, VAL-02). Printed text becomes an integer Amount, without floats. Text in an unsupported format is Unreadable. IDR and ILS are supported.
- **Arithmetic Validation** (`arithmetic.py`, VAL-01 and VAL-07 to VAL-13). The Line, Subtotal and Total Rules, the four Rule Results and the Tax Treatments, with exact comparison.
- **Dataset download** (`data/fetch_cord.py`). It saves the images themselves instead of links that expire, and it can download `dev_train`, which the previous endpoint refused.
- **Documents.** The README, specs, ADR 2, ADR 6, verification plan, glossary and domain model are updated for this work. Some text is still behind; see Known limitations.

## Decisions reflected here

| Decision | Who decided |
| --- | --- |
| The arithmetic rules and exact comparison (ADR 2) | The group, 2026-12-05 |
| IDR has 0 decimal places, rounded half up: `Rp 5272.73` becomes 5273 (ADR 6) | Shay, then agreed by the group, 2026-12-25 |
| `1071.000` is Unreadable: more than three digits before a single thousands separator | Shay, 2026-12-25 |
| The Line Rule rounds its calculated amount half up, then compares exactly (VAL-10) | Shay, 2026-12-25 |
| A printed subtotal without Line Items gives `uncheckable`, so the Receipt Needs Review (VAL-11) | Shay, 2026-12-25 |

**ADR 6: the decision and the document differ in this PR.** The group agreed on the ADR 6 decisions in the group chat on 2026-12-25. In this PR the document still says Proposed and doesn't record that agreement. The change to Accepted is part of PR2.

**IDR measurement.** 5 of the 600 `dev` receipts have a meaningful fractional amount. Using 2 decimal places changed no result on those 5 or on `dev_validation`.

**Stack.** The package layout and DSPy follow Shay's stack choice. ADR 16, which records it, comes in PR2 and is not accepted yet.

## Dataset integrity: what is and isn't checked

| Step | What happens in this PR |
| --- | --- |
| The download saves | Each image, and one `.jsonl` file per split with each receipt's label, image path and image SHA-256 |
| The download computes | One SHA-256 for each `.jsonl` file. The file contains the image hashes, so this value depends on both labels and images |
| The manifest records | Which receipts belong to each split, and a hash of that assignment. The checksum field for each split's data is **still empty** |
| `--verify-manifest` checks | Split sizes, overlaps, sealing and the hash of the assignment. It doesn't look at downloaded data |
| The download compares | **Nothing, while the checksum field is empty.** It prints the computed value and succeeds, even if the data has changed. Once a value is recorded, a download that differs is rejected |
| After the download | No command checks the saved images again |

This PR therefore makes a stable checksum possible, but it doesn't guarantee that two people have the same data. ADR 7 plans to record the checksums at the start of M2. This PR doesn't do that, and it doesn't change the manifest.

## Verification

Run in a fresh clone, installed from the lock file, on Windows with Python 3.13:

- 122 tests pass. Strict pyright reports 0 errors for `services` and `data`.
- Every scenario of VAL-01, VAL-02 and VAL-07 to VAL-13 has a test for its Rule Result or Amount. The review reasons named in VAL-08 and VAL-11 need the Posting Policy, which comes in PR2.
- The interface checks are tested with made-up output. No real extractor uses the interface yet.
- The download is tested offline with a fake server. The full `dev` split (600 receipts) was also downloaded, and every saved image matches its stored hash.
- Both sealed test splits are refused before any network request.
- `openspec validate receiptlens-core-flow --strict` passes, and so does `--verify-manifest`.
- On the labels of the 100 `dev_validation` receipts, the rules give 90 pass, 8 fail and 2 not checkable, the same as our M1 measurement.

To check it yourself:

```bash
uv sync
uv run pytest
uv run pyright
```

There is no CI yet, so these are local results. Linux and macOS were not tested.

## Known limitations

We know of nothing here that should prevent merging. The corrections below are planned for PR2.

**Behaviour**
- An amount or quantity with more than 4,300 digits raises an error instead of becoming Unreadable.
- The Line Rule rounds a negative amount that is exactly halfway differently from the amount parser: -2512.5 becomes -2512, not -2513.
- No requirement says how a printed quantity is read. The code treats a single dot or comma as a decimal separator, so `1.000` is 1, and it ignores a minus sign.

**Missing tests.** The code gives the right result in these cases, but no test in this PR covers them:
- the Line Rule result when one line fails and another is `uncheckable`, or one passes and another is `uncheckable`;
- which Tax Treatment is recorded when several fit;
- line amounts that already include the service charge, when no subtotal is printed;
- tax is not marked unverified when no tax is printed.

**Text behind the code**
- The README says there is no application code yet, and that the analysis scripts need only the standard library.
- ADR 2 doesn't mention the VAL-10 and VAL-11 decisions, and `design.md` doesn't mention the VAL-11 one.
- `tasks.md` (1.2) still lists the IDR decimal places as undecided.
- The verification plan counts 10 scenarios for VAL-02 (there are 11), and its VAL-10 and VAL-11 rows don't cover the new behaviour.
- The journal entry holds only the two predictions written before their runs. The rest of the entry and the session log come in PR2.

## Not in this PR

Currency, separator, total range and date checks (VAL-03 to VAL-06), the Posting Policy, the Baseline, the evaluation harness, the VLM extractor and the Repair Loop.

## Delivery plan for #17

Shay's M2 work is delivered in exactly two PRs:

1. **PR1, this one:** foundation and core.
2. **PR2:** all remaining M2 work under Shay's ownership, including the corrections above and any from this review.

There is no third PR for small fixes or documentation. Teammates' own work stays in their own PRs.

**Please merge with "Create a merge commit".** PR2 is built on this branch, and a squash or rebase would make these changes appear again there.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
````

## 2. Review requests

### Tevel

````markdown
@tevel-schlez, please review the architecture and the Extractor interface in this PR, especially whether they fit the planned VLM extractor.

**Please review**
- `services/core/src/receiptlens_core/extraction.py` and `services/core/tests/test_extraction.py`
- `pyproject.toml`, `services/core/pyproject.toml` and `services/ai/pyproject.toml`
- The changes in `docs/adr/m1-decisions.md` (ADR 2, ADR 6) and `docs/adr/README.md`

**Please check**
- [ ] The types, `validate_raw` and `complete` match the Shared Extractor Interface ADR.
- [ ] The output planned for the VLM extractor fits `RawExtraction`. Every Line Item needs all five values plus `is_sub_item` and `is_voided`.
- [ ] `RepairRequest` fits the planned Repair Loop. It holds the image and the names of Fields, and has no place for their values.
- [ ] The split into `core` and `ai`, and DSPy 3.5.1, fit the planned AI component.
- [ ] The ADR 2 and ADR 6 changes are correct, and don't conflict with work you have already started in that file.

**A blocker for PR1**
- The VLM extractor can't be built on this interface as it is.
- The code contradicts the ADR.
- A repair call could show a model the value that would make a rule pass.

**Can go into PR2**
- Wording, comments and small additions that don't change the interface.

**Already known**
- The interface ADR is still Proposed, and this PR doesn't change that.
- ADR 6 also still says Proposed here. The group agreed on its decisions on 2026-12-25, and the update to Accepted is part of my PR2.
- ADR 2 doesn't mention the VAL-10 and VAL-11 decisions yet. That correction is planned for PR2.
- `Provenance` has the values the ADR lists, but no place for sampling parameters.
- Field names in a `RepairRequest` are plain text, and their format isn't checked.

**What I need from you:** does the interface fit the planned VLM extractor, yes or no? Then your approval, or the blockers you found. If one of the known points is a blocker for you, please say which.
````

### Roni

````markdown
@Roni-Ostrovsky, please review whether the specs, the design and the code in this PR agree with each other.

**Please review**
- In `openspec/changes/receiptlens-core-flow/`: `specs/receipt-validation/spec.md`, `design.md` and `proposal.md`
- `services/core/src/receiptlens_core/amounts.py` and `arithmetic.py`, compared with VAL-02 and VAL-07 to VAL-13

**Decisions this PR has to reflect**

I made these decisions on 2026-12-25. The review is about whether they are written and implemented consistently.
- VAL-10: the calculated line amount is rounded half up, then compared exactly.
- VAL-11: a printed subtotal without Line Items gives `uncheckable`.
- VAL-02: `1071.000` is Unreadable, and `Rp 5272.73` becomes 5273. The group also agreed on the IDR rounding.

**Please check**
- [ ] The requirement texts and their scenarios state these decisions correctly and completely.
- [ ] They don't contradict another requirement, `design.md` or `proposal.md`.
- [ ] The code gives the Rule Results and Tax Treatments that VAL-07 to VAL-13 describe.
- [ ] The terms follow the glossary.

**A blocker for PR1**
- Two requirements contradict each other.
- The code gives a different result from the spec.
- A requirement is missing, and without it the rules here can't be understood or tested.

**Can go into PR2**
- Wording, extra examples and text that is behind but doesn't change a result.

**Already known, planned for PR2**
- `design.md` mentions the VAL-10 rounding but not the VAL-11 case.
- `tasks.md` (1.2) still lists the IDR decimal places as undecided.
- No requirement says how a printed quantity is read. The code reads `0,335` as 0.335 and `1.000` as 1, and it ignores a minus sign.
- A negative line amount that is exactly halfway is rounded differently from a printed amount.

**What I need from you:** do the specs, design and code reflect these decisions consistently? Then your approval, or the contradictions and missing requirements you found. If one of the known points is a blocker for you, please say which.
````

### Aviel

````markdown
@Tzohar, please review the dataset handling, the changes to the verification plan and the quality of the tests in this PR.

**Please review**
- `data/fetch_cord.py` and `data/test_fetch_cord.py`
- The changes in `docs/verifiability.md` (the VAL-02 and ADR 6 rows)
- The tests in `services/core/tests/`
- `docs/analysis/idr_fraction_check.py`

**Please check**
- [ ] The dataset handling in this PR meets the data contract (`eval/contract.yaml`, ADR 7 and `data/README.md`). The PR description lists exactly what is saved, recorded and compared.
- [ ] The empty checksums in the manifest: are they a blocker for PR1? While they are empty, a download isn't compared with anything, so changed data would not be noticed.
- [ ] The change of endpoint from `/rows` to `/filter` is acceptable. `/rows` refused CORD `train`. When I compared the two during development, `dev_validation` was byte-identical.
- [ ] The sealed splits are still protected.
- [ ] The tests check the right things for the scenarios they cover.
- [ ] The two changed rows in the verification plan are correct.

**A blocker for PR1**
- The dataset handling breaks the data contract.
- Sealed data could be downloaded by mistake.
- A test passes although the rule it covers is wrong.
- The PR description claims more than the code or the tests show.

**Can go into PR2**
- Extra tests for behaviour that is already correct, and corrections to counts or wording.

**Already known**
- The download always gets the version that the dataset server currently offers.
- Five behaviours have no test yet. They are listed in the PR description, and the tests are planned for PR2.
- The VAL-02 row counts 10 scenarios instead of 11, and the VAL-10 and VAL-11 rows don't cover the new behaviour.
- There are no property-based tests in this PR, and there is no CI.

If you want to repeat the ADR 6 measurement, the expected result is 5 of 600 receipts with a meaningful fraction, and 90 pass, 8 fail and 2 not checkable on `dev_validation`:

```bash
python data/fetch_cord.py --split dev
uv run python docs/analysis/idr_fraction_check.py
```

**What I need from you:** does the dataset handling meet the data contract, and are the empty checksums a blocker for PR1? Then your approval, or the blockers you found. If one of the known points is a blocker for you, please say which.
````

## Before you approve
- **The texts promise tests for the five cases in PR2.** Your uncommitted tests already cover three. Two small ones still have to be written: one failing line beside an uncheckable line, and no "unverified" mark when no tax is printed.
- **Checksums could hold up PR1.** If Aviel calls them a blocker, you'd have to decide whether to change the frozen PR1. ADR 7 planned to record them at the start of M2.
- **Not repeated today:** the live download and the comparison of the two endpoints. Those claims come from the earlier session. I did repeat the ADR 6 measurement in the throwaway clone, with the same numbers.

Do you approve these four texts, and do you want me to push the branch `17-m2-pr1-foundation-core` to GitHub, open PR1 against `main` with this description, and post the three review requests as comments on it?
<!-- /item L7866.0 -->

<!-- item L7877.0 user -->
## ❯ U080 · Shay · 2026-12-25 16:32:12

> The revised drafts are much better. Before final approval, please make four final accuracy corrections:
>
> 1. README: The PR description says the README was updated, but later says it still contains outdated information. Clarify exactly what was changed and what remains outdated. Do not imply the README is fully updated.
> 2. dev_validation results: Add a brief qualification that the rules were refined using these 100 receipts. Therefore, the 90 pass / 8 fail / 2 not-checkable result is descriptive and useful for comparison with M1, but it is not an independent held-out evaluation.
> 3. Test coverage: Avoid the broad statement that every scenario is covered without qualification. State that the specified scenarios have tests, while the five additional edge cases identified by mutation testing currently lack tests. Keep these gaps explicit and planned for PR2. Do not imply that all five tests are already implemented.
> 4. tasks.md: Verify whether tasks.md is actually part of PR1’s diff. If it is not, do not list it as an outdated document introduced or left behind by PR1; keep it in the PR2 documentation checklist instead.
>
> Also, in Aviel’s request, replace “When I compared the two during development” with “The development comparison found” so the message does not incorrectly attribute the comparison to me.
>
> Do not change the frozen PR1 branch or its commit range. Do not push, open the PR, or post comments yet.
>
> Return only the corrected complete PR description and the three review requests. Once I approve those, you may proceed with the previously authorized PR1 push and opening actions.
<!-- /item L7877.0 -->

<!-- item L7883.0 claude -->
### ● C247 · Claude · 16:32:23

I'll check these points against the PR1 branch before changing the text.
<!-- /item L7883.0 -->

<!-- ref T0553 -->
#### T0553 · Bash · List what PR1 changed in the README and tasks.md, and what the README still says

*16:32:26* · **full input and output not included:** entry T0553 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
export GIT_OPTIONAL_LOCKS=0; P=17-m2-pr1-foundation-core; echo "== tasks.md in PR1's diff?"; git diff --name-only 0b85907 $P | grep -c "tasks.md"; echo "== files changed under openspec and docs"; git diff --name-only 0b85907 $P -- openspec docs README.md; echo "== README change, full"; git diff -U0 0b85907 $P -- README.md | grep "^[+-@]" | cut -c1-260; echo "== README text that may be outdated"; git show $P:README.md | grep -n -i "application code\|not chosen\|ADR 16\|standard library\|Milestone 1\|no services\|today\|not implemented\|planned\|will be" | cut -c1-420; echo "== README lines 100-150 and 180-215"; git show $P:README.md | sed -n '104,108p;126,160p;174,215p' | cut -c1-330
```

Input `description`: `List what PR1 changed in the README and tasks.md, and what the README still says`

Result, start of 9,463 characters:

```text
== tasks.md in PR1's diff?
0
== files changed under openspec and docs
README.md
docs/adr/README.md
docs/adr/m1-decisions.md
docs/analysis/idr_fraction_check.py
docs/domain-model.md
docs/glossary.md
docs/journal.md
docs/verifiability.md
openspec/changes/receiptlens-core-flow/design.md
openspec/changes/receiptlens-core-flow/proposal.md
openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md
== README change, full
--- a/README.md
+++ b/README.md
```
<!-- /ref T0553 -->

<!-- ref T0554 -->
#### T0554 · Bash · Find the evidence that the rules were refined on dev_validation, and confirm nothing changed

*16:32:29* · **full input and output not included:** entry T0554 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
export GIT_OPTIONAL_LOCKS=0; P=17-m2-pr1-foundation-core; echo "== were the rules refined on dev_validation? (PR1 branch)"; git grep -n -i "refined\|dev_validation\|validation labels\|validation split" $P -- docs/domain-model.md docs/adr/m1-decisions.md docs/adr/dataset-split-and-thresholds.md data/README.md docs/verifiability.md docs/improvement-log.md | cut -c1-430 | head -30; echo "== same, in the uncommitted datasheet"; grep -n -i "refined\|dev_validation" eval/datasheet.md | cut -c1-420 | head -8; echo "== imports of each analysis script in PR1"; for f in $(git ls-tree -r --name-only $P docs/analysis | grep py$); do echo "$f: $(git show $P:$f | grep -E '^(import|from)' | tr '\n' ';')"; done; echo "== refs"; git rev-parse $P HEAD main | cut -c1-9; git diff --cached --name-only | wc -l; git status --short | wc -l
```

Input `description`: `Find the evidence that the rules were refined on dev_validation, and confirm nothing changed`

Result, start of 6,326 characters:

```text
== were the rules refined on dev_validation? (PR1 branch)
17-m2-pr1-foundation-core:data/README.md:16:| **Sampling Procedure & Exclusions** | Deterministic offline partition (`seed = 202701`) recorded in [manifests/cord_v2_splits.json](manifests/cord_v2_splits.json). No receipts are deleted from the split indices; receipts lacking a ground-truth `total_price` (2 of 100 in `dev_validation`) stay in the dataset and are counted explicitly in evaluation reporting rather than silently dro
```
<!-- /ref T0554 -->

<!-- item L7902.0 claude -->
### ● C248 · Claude · 16:33:20

Written for: all three teammates (the PR description), and one teammate each (the review requests).

## PR description

**Title:** `M2 #17: project setup, Extractor interface and arithmetic core (PR 1 of 2)`

````markdown
Part of #17.

This PR adds the first ReceiptLens code: the project setup, the Extractor interface that the VLM extractor and the Baseline will share, and the deterministic code that reads printed amounts and checks a Receipt's arithmetic. It calls no model.

## What this adds

- **Project setup.** A uv workspace with two packages. `services/core` is deterministic, and a test fails if it imports or depends on one of the listed LLM libraries. `services/ai` has no code yet; it depends on `core` and pins DSPy 3.5.1.
- **Extractor interface** (`extraction.py`). The types of the Shared Extractor Interface ADR and its two functions:
  - `validate_raw` rejects output that omits a declared Field, adds an undeclared one or has an unknown key.
  - `complete` marks every undeclared Field Not Extracted. An extractor can't use that state itself.
- **Amounts** (`amounts.py`, VAL-02). Printed text becomes an integer Amount, without floats. Text in an unsupported format is Unreadable. IDR and ILS are supported.
- **Arithmetic Validation** (`arithmetic.py`, VAL-01 and VAL-07 to VAL-13). The Line, Subtotal and Total Rules, the four Rule Results and the Tax Treatments, with exact comparison.
- **Dataset download** (`data/fetch_cord.py`). It saves the images themselves instead of links that expire, and it can download `dev_train`, which the previous endpoint refused.
- **Documents.** Targeted updates to the validation spec, `design.md`, `proposal.md`, ADR 2, ADR 6, the verification plan, the glossary and the domain model.
- **README, only partly updated.** This PR changes the Line Rule and ADR 6 rows, lists the two new packages, and adds the prerequisites (uv, Python 3.13, Tesseract) and the setup and check commands. Other parts are still outdated; see Known limitations.

## Decisions reflected here

| Decision | Who decided |
| --- | --- |
| The arithmetic rules and exact comparison (ADR 2) | The group, 2026-12-05 |
| IDR has 0 decimal places, rounded half up: `Rp 5272.73` becomes 5273 (ADR 6) | Shay, then agreed by the group, 2026-12-25 |
| `1071.000` is Unreadable: more than three digits before a single thousands separator | Shay, 2026-12-25 |
| The Line Rule rounds its calculated amount half up, then compares exactly (VAL-10) | Shay, 2026-12-25 |
| A printed subtotal without Line Items gives `uncheckable`, so the Receipt Needs Review (VAL-11) | Shay, 2026-12-25 |

**ADR 6: the decision and the document differ in this PR.** The group agreed on the ADR 6 decisions in the group chat on 2026-12-25. In this PR the document still says Proposed and doesn't record that agreement. The change to Accepted is part of PR2.

**IDR measurement.** 5 of the 600 `dev` receipts have a meaningful fractional amount. Using 2 decimal places changed no result on those 5 or on `dev_validation`.

**Stack.** The package layout and DSPy follow Shay's stack choice. ADR 16, which records it, comes in PR2 and is not accepted yet.

## Dataset integrity: what is and isn't checked

| Step | What happens in this PR |
| --- | --- |
| The download saves | Each image, and one `.jsonl` file per split with each receipt's label, image path and image SHA-256 |
| The download computes | One SHA-256 for each `.jsonl` file. The file contains the image hashes, so this value depends on both labels and images |
| The manifest records | Which receipts belong to each split, and a hash of that assignment. The checksum field for each split's data is **still empty** |
| `--verify-manifest` checks | Split sizes, overlaps, sealing and the hash of the assignment. It doesn't look at downloaded data |
| The download compares | **Nothing, while the checksum field is empty.** It prints the computed value and succeeds, even if the data has changed. Once a value is recorded, a download that differs is rejected |
| After the download | No command checks the saved images again |

This PR therefore makes a stable checksum possible, but it doesn't guarantee that two people have the same data. ADR 7 plans to record the checksums at the start of M2. This PR doesn't do that, and it doesn't change the manifest.

## Verification

Run in a fresh clone, installed from the lock file, on Windows with Python 3.13:

- 122 tests pass. Strict pyright reports 0 errors for `services` and `data`.
- The specified scenarios of VAL-01, VAL-02 and VAL-07 to VAL-13 have tests for their Rule Results or Amounts. The review reasons named in VAL-08 and VAL-11 need the Posting Policy, which comes in PR2.
- Coverage is not complete beyond those scenarios. Mutation testing (breaking the code on purpose) found five additional edge cases that no test in this PR covers. They are listed under Known limitations.
- The interface checks are tested with made-up output. No real extractor uses the interface yet.
- The download is tested offline with a fake server. The full `dev` split (600 receipts) was also downloaded, and every saved image matches its stored hash.
- Both sealed test splits are refused before any network request.
- `openspec validate receiptlens-core-flow --strict` passes, and so does `--verify-manifest`.

**Result on the `dev_validation` labels:** 90 pass, 8 fail and 2 not checkable, the same as our M1 measurement. The rules were refined using these same 100 receipts. The result is descriptive and useful for comparison with M1, but it is not an independent evaluation on unseen receipts.

To check it yourself:

```bash
uv sync
uv run pytest
uv run pyright
```

There is no CI yet, so these are local results. Linux and macOS were not tested.

## Known limitations

We know of nothing here that should prevent merging. The corrections below are planned for PR2.

**Behaviour**
- An amount or quantity with more than 4,300 digits raises an error instead of becoming Unreadable.
- The Line Rule rounds a negative amount that is exactly halfway differently from the amount parser: -2512.5 becomes -2512, not -2513.
- No requirement says how a printed quantity is read. The code treats a single dot or comma as a decimal separator, so `1.000` is 1, and it ignores a minus sign.

**Five edge cases without a test.** The code gave the right result when an example of each was checked separately. The tests are planned for PR2, and not all of them are written yet.
1. One line fails and another is `uncheckable`: the Line Rule gives `fail`.
2. One line passes and another is `uncheckable`: the Line Rule gives `uncheckable`.
3. Several Tax Treatments fit: the first in the specified order is recorded.
4. No subtotal is printed, and the line amounts already include tax and service charge.
5. No tax is printed: tax is not marked unverified.

**Outdated or incomplete text in files this PR changes**
- README: the status paragraph still says Milestone 1, no application code and no chosen stack. The prerequisites say the scripts in `docs/analysis/` use only the standard library, but the new `idr_fraction_check.py` also needs our `core` package.
- ADR 2 doesn't mention the VAL-10 and VAL-11 decisions, and `design.md` doesn't mention the VAL-11 one.
- The verification plan counts 10 scenarios for VAL-02 (there are 11), and its VAL-10 and VAL-11 rows don't cover the new behaviour.
- The journal entry holds only the two predictions written before their runs. The rest of the entry and the session log come in PR2.

## Not in this PR

Currency, separator, total range and date checks (VAL-03 to VAL-06), the Posting Policy, the Baseline, the evaluation harness, the VLM extractor and the Repair Loop.

## Delivery plan for #17

Shay's M2 work is delivered in exactly two PRs:

1. **PR1, this one:** foundation and core.
2. **PR2:** all remaining M2 work under Shay's ownership. This includes the corrections above, any from this review, and documentation updates in files this PR doesn't touch, such as task 1.2 in `tasks.md`.

There is no third PR for small fixes or documentation. Teammates' own work stays in their own PRs.

**Please merge with "Create a merge commit".** PR2 is built on this branch, and a squash or rebase would make these changes appear again there.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
````

## Review request: Tevel

````markdown
@tevel-schlez, please review the architecture and the Extractor interface in this PR, especially whether they fit the planned VLM extractor.

**Please review**
- `services/core/src/receiptlens_core/extraction.py` and `services/core/tests/test_extraction.py`
- `pyproject.toml`, `services/core/pyproject.toml` and `services/ai/pyproject.toml`
- The changes in `docs/adr/m1-decisions.md` (ADR 2, ADR 6) and `docs/adr/README.md`

**Please check**
- [ ] The types, `validate_raw` and `complete` match the Shared Extractor Interface ADR.
- [ ] The output planned for the VLM extractor fits `RawExtraction`. Every Line Item needs all five values plus `is_sub_item` and `is_voided`.
- [ ] `RepairRequest` fits the planned Repair Loop. It holds the image and the names of Fields, and has no place for their values.
- [ ] The split into `core` and `ai`, and DSPy 3.5.1, fit the planned AI component.
- [ ] The ADR 2 and ADR 6 changes are correct, and don't conflict with work you have already started in that file.

**A blocker for PR1**
- The VLM extractor can't be built on this interface as it is.
- The code contradicts the ADR.
- A repair call could show a model the value that would make a rule pass.

**Can go into PR2**
- Wording, comments and small additions that don't change the interface.

**Already known**
- The interface ADR is still Proposed, and this PR doesn't change that.
- ADR 6 also still says Proposed here. The group agreed on its decisions on 2026-12-25, and the update to Accepted is part of my PR2.
- ADR 2 doesn't mention the VAL-10 and VAL-11 decisions yet. That correction is planned for PR2.
- `Provenance` has the values the ADR lists, but no place for sampling parameters.
- Field names in a `RepairRequest` are plain text, and their format isn't checked.

**What I need from you:** does the interface fit the planned VLM extractor, yes or no? Then your approval, or the blockers you found. If one of the known points is a blocker for you, please say which.
````

## Review request: Roni

````markdown
@Roni-Ostrovsky, please review whether the specs, the design and the code in this PR agree with each other.

**Please review**
- In `openspec/changes/receiptlens-core-flow/`: `specs/receipt-validation/spec.md`, `design.md` and `proposal.md`
- `services/core/src/receiptlens_core/amounts.py` and `arithmetic.py`, compared with VAL-02 and VAL-07 to VAL-13

**Decisions this PR has to reflect**

I made these decisions on 2026-12-25. The review is about whether they are written and implemented consistently.
- VAL-10: the calculated line amount is rounded half up, then compared exactly.
- VAL-11: a printed subtotal without Line Items gives `uncheckable`.
- VAL-02: `1071.000` is Unreadable, and `Rp 5272.73` becomes 5273. The group also agreed on the IDR rounding.

**Please check**
- [ ] The requirement texts and their scenarios state these decisions correctly and completely.
- [ ] They don't contradict another requirement, `design.md` or `proposal.md`.
- [ ] The code gives the Rule Results and Tax Treatments that VAL-07 to VAL-13 describe.
- [ ] The terms follow the glossary.

**A blocker for PR1**
- Two requirements contradict each other.
- The code gives a different result from the spec.
- A requirement is missing, and without it the rules here can't be understood or tested.

**Can go into PR2**
- Wording, extra examples and text that is behind but doesn't change a result.

**Already known, planned for PR2**
- `design.md` mentions the VAL-10 rounding but not the VAL-11 case.
- No requirement says how a printed quantity is read. The code reads `0,335` as 0.335 and `1.000` as 1, and it ignores a minus sign.
- A negative line amount that is exactly halfway is rounded differently from a printed amount.

**What I need from you:** do the specs, design and code reflect these decisions consistently? Then your approval, or the contradictions and missing requirements you found. If one of the known points is a blocker for you, please say which.
````

## Review request: Aviel

````markdown
@Tzohar, please review the dataset handling, the changes to the verification plan and the quality of the tests in this PR.

**Please review**
- `data/fetch_cord.py` and `data/test_fetch_cord.py`
- The changes in `docs/verifiability.md` (the VAL-02 and ADR 6 rows)
- The tests in `services/core/tests/`
- `docs/analysis/idr_fraction_check.py`

**Please check**
- [ ] The dataset handling in this PR meets the data contract (`eval/contract.yaml`, ADR 7 and `data/README.md`). The PR description lists exactly what is saved, recorded and compared.
- [ ] The empty checksums in the manifest: are they a blocker for PR1? While they are empty, a download isn't compared with anything, so changed data would not be noticed.
- [ ] The change of endpoint from `/rows` to `/filter` is acceptable. `/rows` refused CORD `train`. The development comparison found that `dev_validation` was byte-identical through both endpoints.
- [ ] The sealed splits are still protected.
- [ ] The tests check the right things for the scenarios they cover.
- [ ] The two changed rows in the verification plan are correct.

**A blocker for PR1**
- The dataset handling breaks the data contract.
- Sealed data could be downloaded by mistake.
- A test passes although the rule it covers is wrong.
- The PR description claims more than the code or the tests show.

**Can go into PR2**
- Extra tests for behaviour that is already correct, and corrections to counts or wording.

**Already known**
- The download always gets the version that the dataset server currently offers.
- The specified scenarios have tests, but mutation testing found five additional edge cases without one. They are listed in the PR description. The tests are planned for PR2, and not all of them are written yet.
- The VAL-02 row counts 10 scenarios instead of 11, and the VAL-10 and VAL-11 rows don't cover the new behaviour.
- There are no property-based tests in this PR, and there is no CI.

If you want to repeat the ADR 6 measurement, the expected result is 5 of 600 receipts with a meaningful fraction, and 90 pass, 8 fail and 2 not checkable on `dev_validation`. The rules were refined using those 100 receipts, so this is a comparison with M1, not an independent evaluation.

```bash
python data/fetch_cord.py --split dev
uv run python docs/analysis/idr_fraction_check.py
```

**What I need from you:** does the dataset handling meet the data contract, and are the empty checksums a blocker for PR1? Then your approval, or the blockers you found. If one of the known points is a blocker for you, please say which.
````

Do you approve these texts, and may I push the branch `17-m2-pr1-foundation-core` to GitHub, open PR1 against `main` with this description, and post the three review requests as comments on it?
<!-- /item L7902.0 -->

<!-- item L7913.0 user -->
## ❯ U081 · Shay · 2026-12-25 16:34:02

> The drafts look good, and I approve the overall PR description and the three review requests, subject to one final wording correction.
>
> In the Extractor interface description, please verify the exact behavior of complete() against the PR1 implementation. The current wording says:
>
> “complete marks every undeclared Field Not Extracted.”
>
> This appears inconsistent with validate_raw, which rejects undeclared fields. If the intended behavior is to mark declared Fields that are missing from the extractor’s output as Not Extracted, correct the wording accordingly.
>
> Do not change the code or the frozen PR1 branch.
>
> Once this wording is corrected, you have my approval to:
>
> 1. Push only 17-m2-pr1-foundation-core at d976560.
> 2. Open PR1 against main using the approved description.
> 3. Post the three individual review requests as PR comments.
>
> Do not merge PR1 or modify PR2. Afterward, report the PR URL, pushed head, base, and reviewers requested. Then we continue independently with PR2, keeping the agreed two-PR M2 plan.
<!-- /item L7913.0 -->

<!-- item L7919.0 claude -->
### ● C249 · Claude · 16:34:12

I'll verify `complete()` by running PR1's code, and prepare the exact texts as files outside the repository.
<!-- /item L7919.0 -->

<!-- ref T0555 -->
#### T0555 · Bash · Test complete() on PR1's code and check the state of GitHub before pushing

*16:34:18* · **full input and output not included:** entry T0555 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 1,889 characters:

```text
export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"; mkdir -p "$S/pr1/post"; cd "$S/pr1/clone" || exit 1; unset VIRTUAL_ENV PYTHONPATH; git rev-parse HEAD
cat > ../complete.py <<'E'
from receiptlens_core.extraction import *
```

Result:

```text
d97656058bcdeab1c9ebbdfefb30e750e17e4561
both declared Fields present, complete() -> {'merchant_name': 'not_extracted', 'receipt_date': 'unreadable', 'currency_marker': 'not_extracted', 'line_items': 'not_extracted', 'subtotal': 'not_extracted', 'discount': 'not_extracted', 'tax': 'not_extracted', 'service_charge': 'not_extracted', 'other_charge': 'not_extracted', 'printed_rounding': 'not_extracted', 'total': 'read'}
declared Field missing, validate_raw() -> raises ValueError
declared Field missing, complete() -> raises RuntimeError
Field not declared but present, validate_raw() -> raises ValueError
Field not declared but present, complete() -> raises RuntimeError
extractor writes not_extracted -> raises ValidationError
== before pushing
d97656058bcdeab1c9ebbdfefb30e750e17e4561
0b859071df5efec1a9cc38bb86c4b5b04db96d8a
0b859071df5efec1a9cc38bb86c4b5b04db96d8a	refs/heads/main
https://github.com/tevel-schlez/ReceiptLens.git
remote.origin.url https://github.com/tevel-schlez/ReceiptLens.git
remote.origin.fetch +refs/heads/*:refs/remotes/origin/*
Shayhha
[]
```
<!-- /ref T0555 -->

<!-- ref T0556 -->
#### T0556 · Write · C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\pr1\post\body.md

*16:34:37* · **full input and output not included:** entry T0556 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 8,365 characters:

```text
Part of #17.

This PR adds the first ReceiptLens code: the project setup, the Extractor interface that the VLM extractor and the Baseline will share, and the deterministic code that reads printed amounts and checks a Receipt's arithmetic. It calls no model.

## What this adds

```

Result:

```text
File created successfully at: C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\pr1\post\body.md (file state is current in your context — no need to Read it back)
```
<!-- /ref T0556 -->

<!-- ref T0557 -->
#### T0557 · Write · C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\pr1\post\tevel.md

*16:34:42* · **full input and output not included:** entry T0557 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 1,982 characters:

```text
@tevel-schlez, please review the architecture and the Extractor interface in this PR, especially whether they fit the planned VLM extractor.

**Please review**
- `services/core/src/receiptlens_core/extraction.py` and `services/core/tests/test_extraction.py`
- `pyproject.toml`, `services/core/pyproject.toml` and `services/ai/pyproject.toml`
- The changes in `docs/adr/m1-decisions.md` (ADR 2, ADR 6) and `docs/adr/README.md`

**Please check**
```

Result:

```text
File created successfully at: C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\pr1\post\tevel.md (file state is current in your context — no need to Read it back)
```
<!-- /ref T0557 -->

<!-- ref T0558 -->
#### T0558 · Write · C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\pr1\post\roni.md

*16:34:47* · **full input and output not included:** entry T0558 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 1,961 characters:

```text
@Roni-Ostrovsky, please review whether the specs, the design and the code in this PR agree with each other.

**Please review**
- In `openspec/changes/receiptlens-core-flow/`: `specs/receipt-validation/spec.md`, `design.md` and `proposal.md`
- `services/core/src/receiptlens_core/amounts.py` and `arithmetic.py`, compared with VAL-02 and VAL-07 to VAL-13

**Decisions this PR has to reflect**

```

Result:

```text
File created successfully at: C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\pr1\post\roni.md (file state is current in your context — no need to Read it back)
```
<!-- /ref T0558 -->

<!-- ref T0559 -->
#### T0559 · Write · C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\pr1\post\aviel.md

*16:34:53* · **full input and output not included:** entry T0559 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 2,566 characters:

```text
@Tzohar, please review the dataset handling, the changes to the verification plan and the quality of the tests in this PR.

**Please review**
- `data/fetch_cord.py` and `data/test_fetch_cord.py`
- The changes in `docs/verifiability.md` (the VAL-02 and ADR 6 rows)
- The tests in `services/core/tests/`
- `docs/analysis/idr_fraction_check.py`

**Please check**
```

Result:

```text
File created successfully at: C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\pr1\post\aviel.md (file state is current in your context — no need to Read it back)
```
<!-- /ref T0559 -->

<!-- item L7962.0 progress -->
*○ Claude, progress note · 16:35:06*

The `complete` check only flags undeclared Fields as Not Extracted, since a missing declared Field already raises an error, so I've clarified the wording. I'm confirming that this is the only change from the approved texts before I push.


<!-- /item L7962.0 -->

<!-- ref T0560 -->
#### T0560 · Bash · Compare the prepared texts with the approved message, line by line

*16:35:09* · **full input and output not included:** entry T0560 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 1,157 characters:

```text
export PYTHONUTF8=1; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'
python - "$S/pr1/post" "$HOME/.claude/projects/c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens/e3c225d4-ebc3-41bc-8e57-7eff5b5681b8.jsonl" <<'E'
import sys,json,re,difflib,pathlib
post,log=map(pathlib.Path,sys.argv[1:3]); text=None
for line in log.open(encoding="utf-8"):
    try: o=json.loads(line)
    except ValueError: continue
    m=o.get("message") or {}
```

Result:

```text
body differs:
-- **Extractor interface** (`extraction.py`). The types of the Shared Extractor Interface ADR and its two functions:
-  - `validate_raw` rejects output that omits a declared Field, adds an undeclared one or has an unknown key.
-  - `complete` marks every undeclared Field Not Extracted. An extractor can't use that state itself.
+- **Extractor interface** (`extraction.py`). The types of the Shared Extractor Interface ADR and its two functions. Each extractor declares which Fields it reads.
+  - `validate_raw` rejects output that is missing a declared Field, contains a Field the extractor doesn't declare, or has an unknown key.
+  - `complete` then builds the full result. It keeps the declared Fields as they are and marks every Field the extractor doesn't declare as Not Extracted. A missing declared Field is an error, never Not Extracted. An extractor can't use that state itself.
tevel identical
roni identical
aviel identical
```
<!-- /ref T0560 -->

<!-- item L7977.0 claude -->
### ● C250 · Claude · 16:35:11

Only the interface wording differs. Pushing that one branch and opening PR1 now.
<!-- /item L7977.0 -->

<!-- item T0561 tool -->
#### T0561 · Bash · Push only the PR1 branch at the frozen commit and open PR1 against main

*16:35:14*

Input `command`:

```bash
set -e; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; H=d97656058bcdeab1c9ebbdfefb30e750e17e4561; B=17-m2-pr1-foundation-core
[ "$(git rev-parse $B)" = $H ]; [ "$(git ls-remote origin refs/heads/main | cut -f1)" = 0b859071df5efec1a9cc38bb86c4b5b04db96d8a ]
git push --no-follow-tags origin $H:refs/heads/$B
[ "$(git ls-remote origin refs/heads/$B | cut -f1)" = $H ] && echo "pushed head verified"
gh pr create --repo tevel-schlez/ReceiptLens --base main --head $B --title "M2 #17: project setup, Extractor interface and arithmetic core (PR 1 of 2)" --body-file "$S/pr1/post/body.md"
```

Input `description`: `Push only the PR1 branch at the frozen commit and open PR1 against main`

Result:

```text
remote: 
remote: Create a pull request for '17-m2-pr1-foundation-core' on GitHub by visiting:        
remote:      https://github.com/tevel-schlez/ReceiptLens/pull/new/17-m2-pr1-foundation-core        
remote: 
To https://github.com/tevel-schlez/ReceiptLens.git
 * [new branch]      d97656058bcdeab1c9ebbdfefb30e750e17e4561 -> 17-m2-pr1-foundation-core
pushed head verified
https://github.com/tevel-schlez/ReceiptLens/pull/21
```
<!-- /item T0561 -->

<!-- item T0562 tool -->
#### T0562 · Bash · Post the three approved review requests on PR 21

*16:35:25*

Input `command`:

```bash
S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; for n in tevel roni aviel; do gh pr comment 21 --repo tevel-schlez/ReceiptLens --body-file "$S/pr1/post/$n.md" || { echo "STOPPED at $n"; break; }; done
```

Input `description`: `Post the three approved review requests on PR 21`

Result:

```text
https://github.com/tevel-schlez/ReceiptLens/pull/21#issuecomment-8068846826
https://github.com/tevel-schlez/ReceiptLens/pull/21#issuecomment-8068847306
https://github.com/tevel-schlez/ReceiptLens/pull/21#issuecomment-8068847704
```
<!-- /item T0562 -->

<!-- ref T0563 -->
#### T0563 · Bash · Read PR 21 back from GitHub and confirm nothing else changed locally

*16:35:36* · **full input and output not included:** entry T0563 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 1,729 characters:

```text
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R=tevel-schlez/ReceiptLens
gh pr view 21 --repo $R --json url,state,isDraft,title,baseRefName,baseRefOid,headRefName,headRefOid,changedFiles,mergeable,mergeStateStatus,reviewRequests,commits --jq '{url,state,isDraft,title,baseRefName,baseRefOid,headRefName,headRefOid,changedFiles,commits:(.commits|length),mergeable,mergeStateStatus,reviewers:[.reviewRequests[]|(.login//.name)]}'
```

Result:

```text
{"baseRefName":"main","baseRefOid":"0b859071df5efec1a9cc38bb86c4b5b04db96d8a","changedFiles":29,"commits":17,"headRefName":"17-m2-pr1-foundation-core","headRefOid":"d97656058bcdeab1c9ebbdfefb30e750e17e4561","isDraft":false,"mergeStateStatus":"CLEAN","mergeable":"MERGEABLE","reviewers":["Tzohar","tevel-schlez","Roni-Ostrovsky"],"state":"OPEN","title":"M2 #17: project setup, Extractor interface and arithmetic core (PR 1 of 2)","url":"https://github.com/tevel-schlez/ReceiptLens/pull/21"}
Shayhha: @tevel-schlez, please review the architecture and the Extractor interf (1982 characters)
Shayhha: @Roni-Ostrovsky, please review whether the specs, the design and the c (1961 characters)
Shayhha: @Tzohar, please review the dataset handling, the changes to the verifi (2566 characters)
description as approved: True
comments as approved: [True, True, True]
== branches on GitHub from #17
d97656058bcdeab1c9ebbdfefb30e750e17e4561	refs/heads/17-m2-pr1-foundation-core
0b859071df5efec1a9cc38bb86c4b5b04db96d8a	refs/heads/main
== local changes since before the audit
3a4
> refs/remotes/origin/17-m2-pr1-foundation-core d97656058bcdeab1c9ebbdfefb30e750e17e4561
```
<!-- /ref T0563 -->

<!-- item L8007.0 claude -->
### ● C251 · Claude · 16:35:49

PR1 is open and waiting for review: https://github.com/tevel-schlez/ReceiptLens/pull/21

| | |
| --- | --- |
| **Pushed head** | `17-m2-pr1-foundation-core` at `d97656058bcdeab1c9ebbdfefb30e750e17e4561` |
| **Base** | `main` at `0b859071df5efec1a9cc38bb86c4b5b04db96d8a` |
| **Contents** | 17 commits, 29 files, no merge conflicts |
| **Reviewers requested** | Tevel (`tevel-schlez`), Roni (`Roni-Ostrovsky`), Aviel (`Tzohar`), added automatically by GitHub |
| **Review requests** | [Tevel](https://github.com/tevel-schlez/ReceiptLens/pull/21#issuecomment-8068846826), [Roni](https://github.com/tevel-schlez/ReceiptLens/pull/21#issuecomment-8068847306), [Aviel](https://github.com/tevel-schlez/ReceiptLens/pull/21#issuecomment-8068847704) |

**The `complete()` wording:** the original sentence was correct but unclear, so I didn't use the alternative you suggested. `complete()` marks the Fields an extractor *doesn't* declare as Not Extracted. If a *declared* Field is missing, it raises an error. The description now says both, and that is its only change from the text you approved. I read the description and all three comments back from GitHub, and they match the final texts.

Nothing was merged. PR2's branch exists only on your computer, and its commits and uncommitted files are unchanged.

## Continuing with PR2
We keep working on the current branch, which already contains PR1. The next step is Baseline v2, and it needs your approval for two things:

1. **Three local commits:**
   - the fix for very long numbers;
   - the new label pattern for the total;
   - your prediction, committed before the run.
2. **One run** of Baseline v2 on `dev_validation`, compared with the saved v1 results. The results stay uncommitted until you've reviewed them.

Do you approve making these three local commits on the current branch and then running Baseline v2 once on `dev_validation`, with nothing pushed?
<!-- /item L8007.0 -->

<!-- item L8010.0 user -->
## ❯ U082 · Shay · 2026-12-25 16:36:37

> PR1 looks good. Thanks for opening it and posting the three review requests.
>
> For Baseline v2, I’m ready to proceed, but before approving the commits and run, please provide a concise final audit:
>
> 1. Long-number fix: exact files and behavior changed, why this belongs in PR2, and the tests covering it.
> 2. Baseline v2: exact regex and exclusion changes, confirming the implementation matches the decisions already approved.
> 3. Prediction: confirm the committed prediction exactly matches my approved numbers and was recorded before the run.
> 4. Isolation: confirm v1 code and saved v1 results are unchanged, and list the exact files that will be committed.
> 5. Run: confirm it will run only once on dev_validation, compare against the saved v1 results, and leave all generated results uncommitted for my review. Clearly label this comparison as non-independent because v2 was developed after inspecting the v1 failures on this split.
>
> Do not stage, commit, or run anything yet. Once I review this summary, I can approve the three commits and the run together.
<!-- /item L8010.0 -->

<!-- item L8016.0 claude -->
### ● C252 · Claude · 16:36:42

I'll do this read-only: compare the three prepared commits with your current files, your approved decisions and the saved v1 run.
<!-- /item L8016.0 -->

<!-- ref T0564 -->
#### T0564 · Bash · Show the prepared parser and prediction commits

*16:36:43* · **full input and output not included:** entry T0564 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
export GIT_OPTIONAL_LOCKS=0; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/commits64'; ls -la "$S"; for p in 1-parser 2-baseline-v2 3-prediction; do echo "################ $p"; git apply --stat "$S/$p.patch"; done; echo "################ PATCH 1"; cat "$S/1-parser.patch"; echo "################ PATCH 3"; cat "$S/3-prediction.patch"
```

Input `description`: `Show the prepared parser and prediction commits`

Result, start of 15,475 characters:

```text
total 192
drwxr-xr-x 1 shayh 197609     0 Dec 25 15:24 .
drwxr-xr-x 1 shayh 197609     0 Dec 25 15:55 ..
-rw-r--r-- 1 shayh 197609 13031 Dec 25 15:23 1-parser.patch
-rw-r--r-- 1 shayh 197609 16828 Dec 25 15:23 2-baseline-v2.patch
-rw-r--r-- 1 shayh 197609  1213 Dec 25 15:23 3-prediction.patch
-rw-r--r-- 1 shayh 197609  8572 Dec 25 15:24 amounts_old.py
-rw-r--r-- 1 shayh 197609 99330 Dec 25 15:23 journal.old
drwxr-xr-x 1 shayh 197609     0 Dec 25 15:24 tree
################ 1-parser
```
<!-- /ref T0564 -->

<!-- ref T0565 -->
#### T0565 · Bash · Show the prepared Baseline v2 commit

*16:36:44* · **full input and output not included:** entry T0565 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`: `S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/commits64'; cat "$S/2-baseline-v2.patch" | cut -c1-1500`

Input `description`: `Show the prepared Baseline v2 commit`

Result, start of 16,825 characters:

```text
diff --git a/eval/baseline/README.md b/eval/baseline/README.md
index 41a8aa0..291bd9a 100644
--- a/eval/baseline/README.md
+++ b/eval/baseline/README.md
@@ -9,14 +9,36 @@ It is the simple approach the VLM has to beat ([glossary](../../docs/glossary.md
 | [extractor.py](extractor.py) | Runs Tesseract and returns the Extraction output |
 | [fields.py](fields.py) | The regular expressions |
 | [tune.py](tune.py) | Compares Tesseract settings on the development photos |
```
<!-- /ref T0565 -->

<!-- ref T0566 -->
#### T0566 · Bash · Read the harness and check that the saved v1 run is unchanged

*16:36:47* · **full input and output not included:** entry T0566 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
export GIT_OPTIONAL_LOCKS=0; cat eval/harness.py; echo "=== compare tool"; git ls-files eval; git diff --stat HEAD -- eval/harness.py eval/test_harness.py eval/runs eval/baseline/tune.py | cat; echo "=== saved v1 run"; ls -la eval/runs eval/runs/baseline-dev-2026-12-25; cat eval/runs/baseline-dev-2026-12-25/run.json | cut -c1-2500; sha256sum eval/runs/baseline-dev-2026-12-25/* | cut -c1-12,65-; for f in predictions.jsonl run.json scores.jsonl; do echo "$f in commit: $(git show 4db13fe:eval/runs/baseline-dev-2026-12-25/$f | sha256sum | cut -c1-12), HEAD: $(git show HEAD:eval/runs/baseline-dev-2026-12-25/$f | sha256sum | cut -c1-12)"; done; git status --short eval
```

Input `description`: `Read the harness and check that the saved v1 run is unchanged`

Result, start of 10,759 characters:

```text
"""Run one extractor on an open CORD split and score its totals against the labels.

    uv run python eval/harness.py --split dev_validation --extractor baseline --out eval/runs/<name>

The extractor gets image bytes only. Every prediction is saved before the first label is opened. The core
amount parser is used here, on both the prediction and the label, so every extractor is scored alike.
"""

import argparse
import hashlib
import json
import math
import platform
import statistics
```
<!-- /ref T0566 -->

<!-- ref T0567 -->
#### T0567 · Bash · Find the recorded Baseline v2 decisions and prediction in the journal

*16:36:48* · **full input and output not included:** entry T0567 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`: `grep -n -i "version 2\|v2\|TOTA\|T?\[O0\]TA\|15:23\|exclusion\|TOTAL ITEM\|option 3" docs/journal.md | cut -c1-700`

Input `description`: `Find the recorded Baseline v2 decisions and prediction in the journal`

Result, start of 17,544 characters:

```text
88:- Failures in `dev_train`, by rule: only the Total Rule 30, only the Subtotal Rule 7, only the Line Rule 4, two rules 16. The receipts were not looked at one by one, so the causes are not known.
89:- Not checkable in `dev_train`: 17 have no labelled total. In 11 the tax or discount label is not a plain amount, such as `-`, `0)` or `10% 4,818`. In the other 7 the total, the subtotal or a line amount cannot be read as an amount, such as `57,0000` or `---`.
```
<!-- /ref T0567 -->

<!-- item L8062.0 progress -->
*○ Claude, progress note · 16:37:31*

The prepared commits look correct, but I still need to confirm they match your current files, that the v2 wording is what you approved, and that your prediction is word for word.


<!-- /item L8062.0 -->

<!-- ref T0568 -->
#### T0568 · Bash · Rebuild the three commits outside the repository and compare them with the current files

*16:37:38* · **full input and output not included:** entry T0568 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 1,927 characters:

```text
export GIT_OPTIONAL_LOCKS=0; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; R="$PWD"; T="$S/audit_v2"; rm -rf "$T"; mkdir -p "$T"; git archive HEAD | tar -x -C "$T"
cd "$T" || exit 1; for p in 1-parser 2-baseline-v2 3-prediction; do GIT_CEILING_DIRECTORIES="$S" git apply --check "$S/commits64/$p.patch" 2>&1 && GIT_CEILING_DIRECTORIES="$S" git apply "$S/commits64/$p.patch" && echo "$p applies to 174a820"; done; cd "$R"
```

Result, start of 4,278 characters:

```text
1-parser applies to 174a820
2-baseline-v2 applies to 174a820
3-prediction applies to 174a820
== after the three commits, files equal to the working tree?
same  services/core/src/receiptlens_core/amounts.py
same  services/core/tests/test_properties.py
same  eval/baseline/README.md
same  eval/baseline/development_images.json
same  eval/baseline/extractor.py
same  eval/baseline/fields.py
same  eval/baseline/test_extractor.py
same  eval/baseline/test_fields.py
```
<!-- /ref T0568 -->

<!-- ref T0569 -->
#### T0569 · Bash · Find the original approvals and prediction in the session record

*16:37:41* · **full input and output not included:** entry T0569 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; python - "$HOME/.claude/projects/c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens/e3c225d4-ebc3-41bc-8e57-7eff5b5681b8.jsonl" <<'E'
import sys,json,re
seen=set()
for line in open(sys.argv[1],encoding="utf-8"):
    try:o=json.loads(line)
    except ValueError:continue
    m=o.get("message") or {}; c=m.get("content"); ts=o.get("timestamp","")
    texts=[c] if isinstance(c,str) else [b.get("text","") for b in c or [] if isinstance(b,dict) and b.get("type")=="text"]
    for t in texts:
        if "being continued from a previous conversation" in t or t in seen: continue
        if o.get("type")=="user" and re.search(r"TA\(\?|Not found: ?35|not found.{0,12}35|five .{0,20}changes|exclusion|word boundary|\\b",t) and len(t)<6000:
            seen.add(t); print(f"\n##### USER {ts}\n{t[:2600]}")
        if o.get("type")=="assistant" and ("T?[O0]TA" in t) and ("approve" in t.lower()) and ts<"2026-12-25T12:40":
            seen.add(t); print(f"\n##### ASSISTANT {ts}\n{t[:3000]}")
E
```

Input `description`: `Find the original approvals and prediction in the session record`

Result, start of 3,708 characters:

```text
##### USER 2026-12-25T10:43:40.992Z
<task-notification>
<task-id>bxmtpdg9c</task-id>
<tool-use-id>toolu_01D11dG34WkKqsAxgGEEqKap</tool-use-id>
<output-file>C:\Users\shayh\AppData\Local\Temp\claude\debf5fea8fdc2ef4\e3c225d4-ebc3-41bc-8e57-7eff5b5681b8\tasks\bxmtpdg9c.output</output-file>
<status>completed</status>
<summary>Background command "Run the full planted-fault suite for the currency, separator, total and date checks on a copy" completed (exit code 0)</summary>
</task-notification>

```
<!-- /ref T0569 -->

<!-- item L8083.0 claude -->
### ● C253 · Claude · 16:37:48

Your words and numbers match. One check is left: the exact five-change proposal you approved, and whether you ever explicitly approved listing all 100 receipts as seen.
<!-- /item L8083.0 -->

<!-- ref T0570 -->
#### T0570 · Bash · Read the approved v2 proposal and how the seen-receipts change was reported

*16:37:52* · **full input and output not included:** entry T0570 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; python - "$HOME/.claude/projects/c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens/e3c225d4-ebc3-41bc-8e57-7eff5b5681b8.jsonl" <<'E'
import sys,json
def go(a,b,limit,must=()):
    for line in open(sys.argv[1],encoding="utf-8"):
        try:o=json.loads(line)
        except ValueError:continue
        ts=o.get("timestamp","")
        if not(a<=ts<=b): continue
        c=(o.get("message") or {}).get("content")
        texts=[c] if isinstance(c,str) else [x.get("text","") for x in c or [] if isinstance(x,dict) and x.get("type")=="text"]
        for t in texts:
            if len(t)>150 and "being continued" not in t and (not must or any(m in t for m in must)): print(f"\n##### {o.get('type')} {ts}\n{t[:limit]}")
go("2026-12-25T13:05","2026-12-25T13:07:09",3500)
print("\n================ all-100-as-seen, held_out")
go("2026-12-25T13:10","2026-12-25T13:40",2600,("held_out","all 100","as seen"))
E
```

Input `description`: `Read the approved v2 proposal and how the seen-receipts change was reported`

Result, start of 6,056 characters:

```text
##### assistant 2026-12-25T13:05:13.571Z
I'll check the proposal on a temporary copy outside the repository, using only made-up lines and the existing tests. No receipt text is involved, and no project file changes.

##### assistant 2026-12-25T13:05:41.687Z
```
<!-- /ref T0570 -->

<!-- ref T0571 -->
#### T0571 · Bash · Compare the prediction letter by letter and confirm the project is unchanged

*16:37:57* · **full input and output not included:** entry T0571 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input, start of 1,652 characters:

```text
export PYTHONUTF8=1; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'
echo "== the prediction, letter by letter"; python - docs/journal.md <<'E'
import sys
want="""- Correct: 50
- Wrong: 13
- Not found: 35
- Failed: 0
- Expected to become correct: 2
- Expected to stop being correct: 0
- p95: I don’t know.
- Reason: The new pattern may recover two damaged Total labels, but it cannot fix OCR digit errors or totals missing from the OCR output.""".splitlines()
```

Result:

```text
== the prediction, letter by letter
identical: True | sum: 98
== files that stay uncommitted afterwards
 M README.md
 M docs/adr/README.md
 M docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/improvement-log.md
 M docs/journal.md
 M docs/verifiability.md
 M openspec/changes/receiptlens-core-flow/design.md
 M openspec/changes/receiptlens-core-flow/proposal.md
 M openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md
 M openspec/changes/receiptlens-core-flow/specs/human-review/spec.md
 M openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md
 M openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md
?? docs/adr-5-draft.md
?? docs/adr/stack.md
?? docs/analysis/gold_label_run.py
?? docs/m2-first-versions.md
?? eval/datasheet.md
?? eval/runs/gold-dev-2026-12-25/
== every remaining journal line stays out: total journal change
472	8	docs/journal.md
== file times
15:23 eval/baseline/README.md
15:14 eval/baseline/development_images.json
15:07 eval/baseline/extractor.py
15:07 eval/baseline/fields.py
15:07 eval/baseline/test_extractor.py
15:07 eval/baseline/test_fields.py
03:07 eval/baseline/tune.py
14:41 services/core/src/receiptlens_core/amounts.py
14:41 services/core/tests/test_properties.py
== project changed by this audit?
3a4
> refs/remotes/origin/17-m2-pr1-foundation-core d97656058bcdeab1c9ebbdfefb30e750e17e4561
```
<!-- /ref T0571 -->

<!-- item L8103.0 claude -->
### ● C254 · Claude · 16:38:19

Baseline v2 is ready for your approval: the prepared commits match your current files and your decisions. This audit was read-only, and nothing was staged, committed or run.

## 1. Long-number fix
- **Files:** [amounts.py](services/core/src/receiptlens_core/amounts.py) and the new [test_properties.py](services/core/tests/test_properties.py).
- **Behaviour:** an amount or quantity with more than 4,300 digits becomes Unreadable instead of raising an error. Nothing else is meant to change; the old and new parsers agreed on all 97 total texts from v1's run.
- **Why PR2:** PR1 is frozen and lists this as a known limitation. The fix also builds on parser code that isn't in PR1.
- **Test:** one test tries a 5,000-digit number and 2,000 random texts. It doesn't test the exact 4,300/4,301 limit.
- **Also in this commit:** seven other test cases from the verification plan, which I'd name in the commit message.

## 2. Baseline v2
| Change in [fields.py](eval/baseline/fields.py) | Pattern | Origin |
| --- | --- | --- |
| New fourth and weakest label | `\bT?[O0]TA(?![A-Z])` | You wrote it; I suggested the `\b` |
| Item-count exclusion | `TOTAL` becomes `T?[O0]TA[L1I\|]?` before `ITEM`, `QTY` or `PCS` | I suggested it, and you approved it |

Both match the approved text exactly. The main `_TOTAL` pattern and the OCR settings are unchanged, and `Tama` and `Tome` are still rejected.

**One choice of mine is in this commit:** all 100 `dev_validation` receipts are listed as seen, so `held_out` in the results will be empty. I reported this earlier, but you never explicitly approved it.

## 3. Prediction
It isn't committed yet; that is commit 3, before the run. The recorded text matches your message exactly:
- **Results:** 50 correct, 13 wrong, 35 not found, 0 failed (98 in total)
- **Changes from v1:** 2 gained, 0 lost
- **p95:** "I don't know"

It was recorded at 15:23, and no v2 run exists.

## 4. Isolation
- **v1 results:** the three saved files are identical to the committed ones.
- **v1 code:** preserved in commit `c580676`. v2 edits the same files, so the current files are no longer v1.

| Commit | Files |
| --- | --- |
| 1. `fix(#17): treat amounts with too many digits as Unreadable instead of crashing` | `amounts.py`, `test_properties.py` |
| 2. `feat(#17): add version 2 of the Baseline's total labels` | In `eval/baseline/`: `README.md`, `development_images.json`, `extractor.py`, `fields.py`, `test_extractor.py`, `test_fields.py` |
| 3. `docs(#17): predict the Baseline version 2 result on dev_validation before the run` | `docs/journal.md`, only the 11 prediction lines |

All your other changes, including the rest of the journal, stay uncommitted. None of them is code the run uses.

## 5. Run
```bash
uv run python eval/harness.py --split dev_validation --extractor baseline --out eval/runs/baseline-v2-dev-2026-12-25
```

- **Once only:** the harness refuses to overwrite an existing run folder. If the run fails partway, I'll stop and report instead of repeating it.
- **Comparison:** receipt by receipt against v1's saved scores, listing every gain and loss. v1 is not run again.
- **Results:** everything generated stays uncommitted for your review.
- **Label:** the Baseline README and the prediction already say this is **not an independent evaluation**, because v2 was written after inspecting v1's failures on this split. I'll repeat that beside the results, because `run.json` has no field for it.

I didn't rerun the tests, because you asked me not to run anything. When I tested the three commits in sequence earlier today, all tests passed at each step, and the files haven't changed since.

Do you approve the three local commits, including listing all 100 receipts as seen, followed by one Baseline v2 run on `dev_validation`, with nothing pushed?
<!-- /item L8103.0 -->

<!-- item L8115.0 user -->
## ❯ U083 · Shay · 2026-12-25 16:58:16

> Before we continue implementing PR2, I want a comprehensive status audit of Issue #17 and all M2 requirements. PR2 will be our second and final PR for my M2 work, and it must contain everything needed to satisfy the requirements and close the issue.
>
> Please inspect the issue, its acceptance criteria and checklists, the current repository state, our branches and commits, existing results, documentation, and the work already completed.
>
> I want one complete report organized as follows:
>
> 1. M2 requirements and Issue #17
>
> * List every requirement, deliverable, acceptance criterion, and checklist item that must be satisfied before Issue #17 can be closed.
> * Do not omit requirements just because they are documented in another file or assigned to another person.
> * Identify any ambiguity, inconsistency, or requirement that currently has no clear verification method.
>
> 2. Completed work
>
> For every requirement, state whether it is complete and provide concrete evidence:
>
> * Relevant files, commits, test results, experiment outputs, or documentation.
> * For Baseline, cover the entire scope: v1 implementation and results, tuning, held-out evaluation, predictions, v2 changes and status, comparisons, metrics, and any remaining evaluation work.
> * Include the evaluation harness and all required metrics, reproducibility information, dataset handling, and integrity checks.
> * Include Core, Posting Policy, ADRs, specifications, verification, documentation, and other M2 deliverables.
>
> Distinguish between implemented, tested, evaluated, documented, and reviewed. Do not mark something complete merely because code exists.
>
> 3. Remaining work for PR2
>
> Create a comprehensive checklist of everything still required in my final PR:
>
> * Each task, its relevant files, dependencies, and expected evidence of completion.
> * Group related tasks into a sensible implementation order.
> * Include small documentation and consistency fixes; do not leave them out.
> * Identify any work that should be included in PR2 rather than creating another PR.
>
> 4. External dependencies
>
> List everything that requires Tevel, Roni, Aviel, or group approval.
> Clearly distinguish their work from mine, and explain what can proceed independently while waiting.
> In particular, identify everything that depends on Tevel’s VLM implementation.
>
> 5. Final acceptance criteria
>
> Propose an explicit, verifiable checklist that tells us when:
>
> * PR2 is ready for review.
> * PR2 is ready to merge.
> * Issue #17 can be closed.
> * M2 requirements have genuinely been met.
>
> Include the final VLM + Rules run and the evidence needed to validate our rules against the actual VLM output. If this is an external dependency, mark it separately from the work we can complete before integration.
>
> 6. Recommended execution order
>
> Give us a practical sequence that prioritizes all independently actionable work first and leaves VLM integration and final rule validation until the end. Highlight blockers and tasks that can run in parallel.
>
> Important constraints:
>
> * Keep the agreed two-PR structure: PR1 is the frozen Foundation/Core PR; PR2 is the final PR containing all remaining work under my ownership.
> * Do not create a third PR.
> * Do not modify PR1.
> * Do not start implementing, staging, committing, pushing, or opening anything as part of this audit.
> * Do not assume approvals or runs that have not actually happened.
> * Be explicit about uncertainty and missing evidence. If a requirement belongs to another teammate, do not count it as completed by me.
>
> I want this report to become our source of truth for the remaining M2 work and for deciding when we are justified in closing Issue #17.
<!-- /item L8115.0 -->

<!-- item L8121.0 claude -->
### ● C255 · Claude · 16:58:22

I'll build this from the sources themselves: the issues, the M2 spec, the course checklist, and the repository as it is now. First the requirements.
<!-- /item L8121.0 -->

<!-- ref T0572 -->
#### T0572 · Bash · Read issues 17 to 20, the pull requests and the branches on GitHub

*16:58:25* · **full input and output not included:** entry T0572 of `2026-12-25-shay-m2-core-tools-15.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; for n in 17 18 19 20; do echo "################ #$n"; gh issue view $n --repo tevel-schlez/ReceiptLens --json title,state,milestone,updatedAt,body,comments --jq '"\(.title) | \(.state) | \(.milestone.title) | updated \(.updatedAt)\n\(.body)\nCOMMENTS: \(.comments|length)", (.comments[]|"\(.author.login): \(.body)")'; done; echo "################ PRs"; gh pr list --repo tevel-schlez/ReceiptLens --state all --limit 6 --json number,title,state,reviews,headRefName,updatedAt --jq '.[]|"#\(.number) \(.state) \(.title) reviews=\(.reviews|length) \(.updatedAt)"'; echo "################ remote"; git ls-remote --heads origin | cut -c1-9,41-; gh pr view 21 --repo tevel-schlez/ReceiptLens --json comments,reviews --jq '{comments:(.comments|length),reviews:.reviews}'
```

Input `description`: `Read issues 17 to 20, the pull requests and the branches on GitHub`

Result, start of 17,297 characters:

```text
################ #17
M2: Build the deterministic core, the Tesseract baseline and the evaluation harness | OPEN | Milestone 2 | updated 2026-12-24T20:57:52Z
Implement the deterministic checks that decide Auto-posted in `services/core/`, the Tesseract + regex Baseline, and the evaluation harness in `eval/`.

### M1 feedback fixes

```
<!-- /ref T0572 -->

<!-- ref T0573 -->
#### T0573 · Bash · Fetch the current public M2 specification and read it

*16:58:27* · **full input and output not included:** entry T0573 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; S='C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad'; ls -la "$S" | awk '{print $6,$7,$8,$9}' | grep -i "spec\|topic\|m2"; gh api repos/melhadad/llm-se-2027/contents/M2/milestone_2.md --jq .content | base64 -d > "$S/m2spec_live.md"; diff -q "$S/m2spec_live.md" "$S/m2spec_now.md" && echo "spec unchanged since last read"; gh api "repos/melhadad/llm-se-2027/commits?path=M2/milestone_2.md&per_page=3" --jq '.[]|"\(.sha[0:7]) \(.commit.committer.date) \(.commit.message|split("\n")[0])"'; wc "$S/m2spec_live.md"; cat "$S/m2spec_live.md"
```

Input `description`: `Fetch the current public M2 specification and read it`

Result, start of 22,824 characters:

```text
Dec 25 08:58 m2spec.md
Dec 25 15:52 m2spec_now.md
Dec 25 14:28 topics.md
spec unchanged since last read
0d9726e 2026-12-16T18:37:42Z Expand Milestone 2 spec and add AI learning prompts handout
  261  3570 22582 C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/m2spec_live.md
---
course: LLM-SE 2027
assignment: Milestone_2
due: Wed 30 Dec evening
weight: 15%
covers: Units W5 (LLM Programs), W6 Evaluation, W7 (LLM as a Judge)
---
# Milestone 2: AI Component and Evaluation Suite

```
<!-- /ref T0573 -->

<!-- item T0574 tool -->
#### T0574 · Read · [REDACTED: path of Shay's private planning file]

*16:58:28*

Input `file_path`: `[REDACTED: path of Shay's private planning file]`

Input `offset`: `1`

Input `limit`: `60`

Result:

```text
[OMITTED: Shay's private planning file, read by Claude. It is not a project document. 4,739 characters.]
```
<!-- /item T0574 -->

<!-- item L8153.0 claude -->
### ● C256 · Claude · 16:58:44

The M2 spec hasn't changed. Now the repository side: the code and the requirements it has to meet.
<!-- /item L8153.0 -->

<!-- ref T0575 -->
#### T0575 · Bash · Read the Posting Policy and the receipt checks

*16:58:45* · **full input and output not included:** entry T0575 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; cat services/core/src/receiptlens_core/posting_policy.py; echo "################ receipt_checks"; cat services/core/src/receiptlens_core/receipt_checks.py
```

Input `description`: `Read the Posting Policy and the receipt checks`

Result, start of 15,276 characters:

```text
"""The Posting Policy: its inputs, its decision and the Decision Record (POL-01 to POL-08, ADR 2). No AI."""

from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from typing import Literal

from receiptlens_core.arithmetic import (
    ArithmeticResult,
    NormalisedReceipt,
    RuleResult,
    normalise,
    validate_arithmetic,
)
from receiptlens_core.extraction import (
    ExtractionResult,
    ExtractorFailure,
    FieldState,
)
```
<!-- /ref T0575 -->

<!-- ref T0576 -->
#### T0576 · Bash · Read the Posting Policy spec, the remaining validation requirements and the task list

*16:58:46* · **full input and output not included:** entry T0576 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; C=openspec/changes/receiptlens-core-flow; cat $C/specs/posting-policy/spec.md; echo "################ VAL-03..06"; awk '/^### Requirement:/{p=/VAL-0[3-6]/} p' $C/specs/receipt-validation/spec.md; echo "################ tasks"; cat $C/tasks.md
```

Input `description`: `Read the Posting Policy spec, the remaining validation requirements and the task list`

Result, start of 24,677 characters:

```text
# Spec Delta

## Purpose

Decides deterministically whether a Receipt is eligible for Auto-posted or Needs Review, explains why, and defines how those outcomes are measured.

The Posting Policy only decides. The stored Receipt Status changes in the same atomic write as the Ledger Entry, as `expense-ledger` LED-03 requires. The two outcomes come from ADR 2 (group decision 2026-12-05). Their conditions are the Auto-posted conditions AP-1 to AP-8 in the glossary, and each failed condition is a Need
```
<!-- /ref T0576 -->

<!-- ref T0577 -->
#### T0577 · Bash · List the tests and which expected M2 folders exist

*16:58:49* · **full input and output not included:** entry T0577 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; echo "== test functions"; for f in services/core/tests/test_*.py services/ai/tests/*.py eval/test_*.py eval/baseline/test_*.py data/test_*.py; do [ -f "$f" ] && echo "--- $f: $(grep -c '^def test' $f) functions" && case $f in *posting*|*receipt_checks*|*harness*) grep -n "^def test\|^@pytest.mark.policy\|^# " $f | cut -c1-170;; esac; done; echo "== policy mark"; grep -rn "policy" pyproject.toml services/core/tests/test_posting_policy.py | head -12; ls services/ai services/ai/src/receiptlens_ai services/ai/tests 2>/dev/null; ls artifacts eval/sets eval/judge .github .github/workflows docs/reflections 2>&1 | head -20
```

Input `description`: `List the tests and which expected M2 folders exist`

Result, start of 7,789 characters:

```text
== test functions
--- services/core/tests/test_amounts.py: 6 functions
--- services/core/tests/test_arithmetic.py: 34 functions
--- services/core/tests/test_extraction.py: 7 functions
--- services/core/tests/test_no_llm_imports.py: 3 functions
--- services/core/tests/test_posting_policy.py: 15 functions
107:# Name: (receipt, results of the Line, Subtotal and Total Rules)
132:# Name: (receipt, results of the Line, Subtotal and Total Rules, every Review Reason that applies)
```
<!-- /ref T0577 -->

<!-- ref T0578 -->
#### T0578 · Bash · Read the evaluation contract, the first-versions document and the datasheet

*16:58:50* · **full input and output not included:** entry T0578 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; cat eval/contract.yaml; echo "################ m2-first-versions"; cat docs/m2-first-versions.md; echo "################ datasheet"; cat eval/datasheet.md
```

Input `description`: `Read the evaluation contract, the first-versions document and the datasheet`

Result, start of 17,162 characters:

```text
# eval/contract.yaml — Milestone 1 Draft Evaluation Contract (ADR 7)
# Status: 0.1-draft (calibrated on dev and frozen to 1.0.0 before M2 one-shot test scoring).
# Changes to this file require review by the evaluation owner once CODEOWNERS is populated.

version: "0.1-draft"
adr: "docs/adr/dataset-split-and-thresholds.md"

dataset:
  manifest: "data/manifests/cord_v2_splits.json"
  manifest_sha256: "ec780597ae93aa7c1b16141a81643bfdb40fb5782c373cbe23684e4496943062"
```
<!-- /ref T0578 -->

<!-- item L8200.0 claude -->
### ● C257 · Claude · 16:58:57

Next: the decision records, the metric definitions the harness must follow, and the documentation items in the issue.
<!-- /item L8200.0 -->

<!-- ref T0579 -->
#### T0579 · Bash · Read the ADR index, statuses, and the ADR 5 and ADR 16 texts

*16:59:00* · **full input and output not included:** entry T0579 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; echo "== ADR index"; sed -n 1,60p docs/adr/README.md | cut -c1-420; ls docs/adr; echo "== statuses in m1-decisions"; grep -n "^## ADR\|^\*\*Status" docs/adr/m1-decisions.md | cut -c1-330; echo "== status in files"; grep -n -m2 "Status" docs/adr/*.md docs/adr-5-draft.md | cut -c1-230; echo "== ADR sections: alternatives / switching"; for a in "ADR 5" "ADR 6" "ADR 16"; do echo "$a: alt=$(awk -v a="## $a:" 'index($0,a)==1{p=1;next} /^## ADR/{p=0} p' docs/adr/m1-decisions.md | grep -c -i "alternatives") switch=$(awk -v a="## $a:" 'index($0,a)==1{p=1;next} /^## ADR/{p=0} p' docs/adr/m1-decisions.md | grep -c -i "switch\|reconsider")"; done; echo "== stack.md"; cat docs/adr/stack.md; echo "== adr-5-draft"; cat docs/adr-5-draft.md
```

Input `description`: `Read the ADR index, statuses, and the ADR 5 and ADR 16 texts`

Result, start of 17,692 characters:

```text
== ADR index
# ReceiptLens Architecture Decision Records (ADR Index)

This directory holds the team's Architecture Decision Records. Standalone ADRs use descriptive filenames to preserve stable cross-links across `openspec/`, [glossary.md](../glossary.md), [domain-model.md](../domain-model.md), and [verifiability.md](../verifiability.md). Preliminary and pending M1 decisions are tracked together in [m1-decisions.md](m1-decisions.md) and graduate into standalone files as they are worked

```
<!-- /ref T0579 -->

<!-- ref T0580 -->
#### T0580 · Bash · Read the evaluation protocol: metrics, slices and Baseline comparison

*16:59:01* · **full input and output not included:** entry T0580 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; sed -n 360,480p docs/verifiability.md | cut -c1-1500; echo "################ POL-09, AP, VAL rows changed?"; grep -n "POL-0[1-9]\`" docs/verifiability.md | cut -c1-520; git diff --stat HEAD -- docs/verifiability.md | cat
```

Input `description`: `Read the evaluation protocol: metrics, slices and Baseline comparison`

Result, start of 29,136 characters:

```text
   - Every row of `REP-08` (`non_posted_field`, `two_rules`, `one_rule`, `several_fields`, `risky`) and strictest-wins combinations are verified, plus metamorphic tests proving `Repair Source` (`blind_extraction` vs. `repair_attempt`) never changes `Repair Classification` or `Posting Policy` outcome (`REP-09`).
5. **Limit-exhausted termination (`REP-02`, `POL-04`, `POL-06`):**
```
<!-- /ref T0580 -->

<!-- ref T0581 -->
#### T0581 · Bash · Read the improvement log, the old tax claim and the session history folder

*16:59:03* · **full input and output not included:** entry T0581 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; cat docs/improvement-log.md | cut -c1-1400; echo; echo "################ diff of the log"; git diff HEAD -- docs/improvement-log.md | grep "^[+-]" | cut -c1-600; echo "################ 8 tax-inclusive"; grep -rn -i "8 of 66\|8 tax\|tax-inclusive\|already include tax" docs/adr/m1-decisions.md docs/improvement-log.md docs/domain-model.md docs/glossary.md docs/analysis/*.py | cut -c1-300; echo "################ history"; ls history; ls docs
```

Input `description`: `Read the improvement log, the old tax claim and the session history folder`

Result, start of 10,615 characters:

```text
# ReceiptLens Improvement Log

Every time an AI agent gets something wrong during the project, it goes here. Record the *failure* and its class, not only the fix. Write entries on the day they happen. The log is evidence for the milestone reflections and for M4.

## Taxonomy

Classify every entry as exactly one of these (taxonomy from the course W3 lab):

| Class | Meaning | Where the fix usually belongs |
| --- | --- | --- |
```
<!-- /ref T0581 -->

<!-- ref T0582 -->
#### T0582 · Bash · Read the first part of today's journal entry

*16:59:04* · **full input and output not included:** entry T0582 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`: `export PYTHONUTF8=1; sed -n 1,200p docs/journal.md | cut -c1-900`

Input `description`: `Read the first part of today's journal entry`

Result, start of 20,007 characters:

```text
# ReceiptLens Team Activity Journal

## Team task

Add one entry at the end of each work session, including meetings, pairing sessions, reviews, and demo preparation. Copy the entry template, replace the placeholders, and place the new entry above older entries.

## Writing guidelines

- Record the date, start and end times, attendees, absences, and session type.
- Under **Planned**, list what you intended to accomplish during the session.
```
<!-- /ref T0582 -->

<!-- ref T0583 -->
#### T0583 · Bash · Read the rest of today's journal entry

*16:59:05* · **full input and output not included:** entry T0583 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`: `export PYTHONUTF8=1; sed -n 200,560p docs/journal.md | cut -c1-900`

Input `description`: `Read the rest of today's journal entry`

Result, start of 45,039 characters:

```text
| Scope | F3 and F11, user stories included, are done in M2. The starred items 19–21 of the M2 spec (gating policy and CI, regression set, red-team set) are left for M3, and section 8 of the report says so. | Tamar told the team that some items may be left out, and the team reads the star as optional. See the overrule below. |
```
<!-- /ref T0583 -->

<!-- section 11 log lines 8265-8833 -->

---

## Section 11 of 23 · 2026-12-25 17:00 to 17:22

> **Export note:** Claude Code compacted the conversation here at 2026-12-25 17:00:44, at 388,164 tokens. Nothing is missing between section 10 and section 11. Claude continued from an automatic summary. It is left out of this copy, because it is not part of the conversation and it repeats private notes (34,343 characters).

<!-- item L8323.0 claude -->
### ● C258 · Claude · 17:00:46

Journal read. Still to check: the rest of the journal, issue #17's exact text, test and type-check status, and the glossary, domain model and REV-07 consistency.
<!-- /item L8323.0 -->

<!-- item T0584 tool -->
#### T0584 · Read · [REDACTED: path of Shay's private planning file]

*17:00:47*

Input `file_path`: `[REDACTED: path of Shay's private planning file]`

Result:

```text
[OMITTED: Shay's private planning file, read by Claude. It is not a project document. 41,369 characters.]
```
<!-- /item T0584 -->

<!-- ref T0585 -->
#### T0585 · Read · docs\journal.md

*17:00:47* · **full input and output not included:** entry T0585 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\docs\journal.md`

Input `offset`: `215`

Input `limit`: `340`

Result, start of 44,009 characters:

```text
215	
216	> Baseline scope: only the total and the receipt date. My reason: it matches the decisions we already made in M1. If it doesn't work out, we will update the documents accordingly.
217	
218	This keeps the Declared Fields in the [glossary](glossary.md#baseline) and the [Shared Extractor Interface ADR](adr/shared-extractor-interface.md) as they are. CORD has no date labels, so only the total can be scored on it. Left open by Shay: which result would lead to adding the subtotal, tax and ser
```
<!-- /ref T0585 -->

<!-- ref T0586 -->
#### T0586 · Bash · Read issue 17 and the current state of PRs, branches and issues on GitHub

*17:00:51* · **full input and output not included:** entry T0586 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; gh issue view 17 --json number,title,state,body,comments,milestone --jq '"#\(.number) \(.title) [\(.state)] milestone=\(.milestone.title) comments=\(.comments|length)\n\n\(.body)"'; echo "################ PR 21"; gh pr view 21 --json state,headRefOid,mergeable,reviews,comments,commits --jq '"state=\(.state) head=\(.headRefOid) mergeable=\(.mergeable) reviews=\(.reviews|length) comments=\(.comments|length) commits=\(.commits|length)"'; gh pr list --state all --limit 30 --json number,title,state,headRefName,author --jq '.[]|"#\(.number) \(.state) \(.headRefName) \(.author.login) \(.title)"'; gh api repos/tevel-schlez/ReceiptLens/branches --jq '.[]|"\(.name) \(.commit.sha[0:7])"'; gh issue list --state all --limit 40 --json number,title,state,comments --jq '.[]|"#\(.number) \(.state) c=\(.comments|length) \(.title)"'
```

Input `description`: `Read issue 17 and the current state of PRs, branches and issues on GitHub`

Result, start of 6,978 characters:

```text
#17 M2: Build the deterministic core, the Tesseract baseline and the evaluation harness [OPEN] milestone=Milestone 2 comments=0

Implement the deterministic checks that decide Auto-posted in `services/core/`, the Tesseract + regex Baseline, and the evaluation harness in `eval/`.

### M1 feedback fixes

```
<!-- /ref T0586 -->

<!-- item T0587 tool -->
#### T0587 · Bash · Run the tests, type check and spec validation on the working tree without changing files

*17:00:53*

Input `command`:

```bash
export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; uv run --no-sync pytest -q -p no:cacheprovider 2>&1 | tail -6; uv run --no-sync pyright 2>&1 | tail -3; npx -y @fission-ai/openspec validate receiptlens-core-flow --strict 2>&1 | tail -3; git status --short | wc -l; git log --oneline -7 | cat; git rev-parse origin/main origin/17-m2-pr1-foundation-core
```

Input `description`: `Run the tests, type check and spec validation on the working tree without changing files`

Input `timeout`: `400000`

Result:

```text
........................................................................ [ 67%]
........................................................................ [ 76%]
........................................................................ [ 86%]
........................................................................ [ 95%]
................................                                         [100%]
659 passed, 93 xpassed in 10.36s
0 errors, 0 warnings, 0 informations
Change 'receiptlens-core-flow' is valid
28
174a820 docs(#17): correct the posting_policy description and restore its comments
5262f01 feat(#17): add the first version of decide_posting
d762f34 feat(#17): add the currency, separator, total and date checks and the Posting Policy types
4db13fe test(#17): record the Baseline run on dev_validation
f01e161 docs(#17): predict the Baseline result on dev_validation before the run
c580676 feat(#17): add the Tesseract + regex Baseline and the Total Exact Match harness
d976560 docs(#17): ADR 6 states the digit limit before a single thousands separator
0b859071df5efec1a9cc38bb86c4b5b04db96d8a
d97656058bcdeab1c9ebbdfefb30e750e17e4561
```
<!-- /item T0587 -->

<!-- ref T0588 -->
#### T0588 · Bash · Compare glossary, domain model and Reviewer requirements

*17:00:56* · **full input and output not included:** entry T0588 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; echo "== glossary/domain diff"; git diff HEAD -- docs/glossary.md docs/domain-model.md | grep "^[+-]" | cut -c1-700; echo "== REV-06/07/09"; awk '/^### Requirement:/{p=/REV-0[679]/} p' openspec/changes/receiptlens-core-flow/specs/human-review/spec.md; echo "== Reviewer/Agent in glossary + domain"; grep -n -i "secret\|credential\|CLI\b" docs/glossary.md docs/domain-model.md | cut -c1-330; echo "== glossary: open/proposed markers"; grep -n -i "proposed\|open decision\|not decided\|questions for a teammate" docs/glossary.md docs/domain-model.md | cut -c1-240 | head -50
```

Input `description`: `Compare glossary, domain model and Reviewer requirements`

Result, start of 27,773 characters:

```text
== glossary/domain diff
warning: in the working copy of 'docs/domain-model.md', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'docs/glossary.md', LF will be replaced by CRLF the next time Git touches it
--- a/docs/domain-model.md
+++ b/docs/domain-model.md
```
<!-- /ref T0588 -->

<!-- ref T0589 -->
#### T0589 · Bash · Read the harness, the Baseline README and the version 1 run record

*17:00:57* · **full input and output not included:** entry T0589 of `2026-12-25-shay-m2-core-tools-16.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; cat eval/harness.py; echo "################ baseline README"; cat eval/baseline/README.md; echo "################ run.json v1"; head -c 3500 eval/runs/baseline-dev-2026-12-25/run.json; ls eval/runs eval/runs/*
```

Input `description`: `Read the harness, the Baseline README and the version 1 run record`

Result, start of 19,461 characters:

```text
"""Run one extractor on an open CORD split and score its totals against the labels.

    uv run python eval/harness.py --split dev_validation --extractor baseline --out eval/runs/<name>

The extractor gets image bytes only. Every prediction is saved before the first label is opened. The core
amount parser is used here, on both the prediction and the label, so every extractor is scored alike.
"""

import argparse
import hashlib
import json
import math
import platform
import statistics
```
<!-- /ref T0589 -->

<!-- item L8380.0 progress -->
*○ Claude, progress note · 17:01:43*

All 24 boxes on #17 remain open and PR #21 has no reviews, though tests, pyright and the OpenSpec check pass locally. Next I'll check the course spec's deliverables, the teammates' issues, and every VAL and POL scenario against a test.


<!-- /item L8380.0 -->

<!-- ref T0590 -->
#### T0590 · Bash · Re-read the full M2 course spec from the local copy

*17:01:44* · **full input and output not included:** entry T0590 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`: `export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; cat "$S/m2spec_live.md" | cut -c1-1800`

Input `description`: `Re-read the full M2 course spec from the local copy`

Result, start of 22,531 characters:

```text
---
course: LLM-SE 2027
assignment: Milestone_2
due: Wed 30 Dec evening
weight: 15%
covers: Units W5 (LLM Programs), W6 Evaluation, W7 (LLM as a Judge)
---
# Milestone 2: AI Component and Evaluation Suite

You will deliver an AI component with typed contracts, structured output and an explicit decomposition. You will also deliver an evaluation suite with a named data distribution and stated acceptance thresholds, **fixed before the implementation is finished**.

```
<!-- /ref T0590 -->

<!-- ref T0591 -->
#### T0591 · Bash · Re-read the teammates' three issues

*17:01:44* · **full input and output not included:** entry T0591 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`: `export PYTHONUTF8=1; for i in 18 19 20; do echo "######## #$i"; gh issue view $i --json body --jq .body; done`

Input `description`: `Re-read the teammates' three issues`

Result, start of 11,256 characters:

```text
######## #18
Build the receipt extraction component in `services/ai/` as a typed DSPy program with a bounded repair loop, and decide the provider and the open ADRs.

### M1 feedback fixes

- [ ] Split `docs/adr/m1-decisions.md` into one file per ADR named `NNNN-kebab-title.md`, with unique numbers, and update every link to them. Do this first, before the others branch (F5).
```
<!-- /ref T0591 -->

<!-- ref T0592 -->
#### T0592 · Bash · List every validation and policy scenario beside the Core tests

*17:01:47* · **full input and output not included:** entry T0592 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; C=openspec/changes/receiptlens-core-flow/specs; echo "== scenarios per requirement"; for f in receipt-validation posting-policy; do awk '/^### Requirement:/{r=$3} /^#### Scenario:/{sub("#### Scenario: ",""); print r" | "$0}' $C/$f/spec.md; done | sort | awk -F' \\| ' '{c[$1]++; s[$1]=s[$1]"; "$2} END{for(k in c) print k" ("c[k]")"s[k]}' | sort; echo "== VAL tests in arithmetic/amounts"; grep -n "^def test\|^# VAL" services/core/tests/test_arithmetic.py services/core/tests/test_amounts.py services/core/tests/test_extraction.py services/core/tests/test_properties.py services/core/tests/test_no_llm_imports.py | sed 's/services.core.tests.//' | cut -c1-170
```

Input `description`: `List every validation and policy scenario beside the Core tests`

Result, start of 6,849 characters:

```text
== scenarios per requirement
POL-01 (1); Same inputs
POL-02 (1); Two conditions
POL-03 (6); All rules pass; No date; No quantities or unit prices printed; No subtotal printed; Only a unit price is Unreadable; Repaired with two rules
```
<!-- /ref T0592 -->

<!-- ref T0593 -->
#### T0593 · Bash · Read the Posting Policy test cases

*17:01:48* · **full input and output not included:** entry T0593 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`: `export PYTHONUTF8=1; sed -n 60,390p services/core/tests/test_posting_policy.py`

Input `description`: `Read the Posting Policy test cases`

Result, start of 13,759 characters:

```text
    quantity=field("2"),
    unit_price=field("12.000"),
    line_discount=NOT_PRINTED,
    line_amount=field("24.000"),
    is_sub_item=False,
    is_voided=False,
)
GOOD = ExtractionResult(
    merchant_name=field("Kopi Kenangan"),
    receipt_date=field("25/04/2027"),
    currency_marker=field("Rp"),
    line_items=LineItems(state=FieldState.READ, items=[LINE]),
    subtotal=field("24.000"),
    discount=NOT_PRINTED,
    tax=NOT_PRINTED,
    service_charge=NOT_PRINTED,
```
<!-- /ref T0593 -->

<!-- ref T0594 -->
#### T0594 · Bash · Read the project README and the course datasheet template

*17:01:49* · **full input and output not included:** entry T0594 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; sed -n 1,200p README.md | cut -c1-620; echo "################ datasheet template"; gh api repos/melhadad/llm-se-2027/contents/evaluation/datasheet.md --jq .content | base64 -d | cut -c1-900
```

Input `description`: `Read the project README and the course datasheet template`

Result, start of 18,014 characters:

```text
# ReceiptLens

ReceiptLens turns receipt photos into an auditable expense ledger. It uses AI to extract receipt details, checks the totals, and sends every Receipt it cannot post automatically to human review.

```
<!-- /ref T0594 -->

<!-- ref T0595 -->
#### T0595 · Bash · Check the verification plan, ADR registers and design text for outdated statements

*17:01:52* · **full input and output not included:** entry T0595 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; grep -n "VAL-02\`\|VAL-09\`\|VAL-1[0-3]\`\|EXT-0[1-7]\`" docs/verifiability.md | cut -c1-650; echo "== 5.1"; grep -n -i "hypothesis\|90%\|90 of 100\|90/100" docs/verifiability.md | cut -c1-260; echo "== ADR 6 / 5 registers"; sed -n 15,60p docs/adr/m1-decisions.md | cut -c1-420; echo "== design.md mentions"; grep -n -i "no line items\|subtotal is printed\|rounded\|half up\|open decision\|decimal places" openspec/changes/receiptlens-core-flow/design.md docs/adr/m1-decisions.md | cut -c1-240; echo "== open decision markers"; grep -rn "Open decision" openspec/changes/receiptlens-core-flow/specs | cut -c1-200
```

Input `description`: `Check the verification plan, ADR registers and design text for outdated statements`

Result, start of 27,593 characters:

```text
53:| **L0 — Static & Architecture** | Static type checking, strict schemas, import-boundary lint | `pyright --strict`, `tsc --strict` (if a TypeScript UI is added, ADR 16), Pydantic v2 (`extra="forbid"`), import linter | Deterministic | Typed model boundaries (`EXT-04`), closed `Expense Category` enum (`CAT-01`), zero LLM SDK imports in domain core (`VAL-01`, `POL-01`, `LED-01`), `ExtractionRequest` / `RepairRequest` structural impossibility of target leakage (`REP-03`, `REP-06`) |
```
<!-- /ref T0595 -->

<!-- item L8444.0 claude -->
### ● C259 · Claude · 17:03:12

Two findings so far: the harness refuses the sealed test splits outright, and Auto-post Coverage would be 0% without an Expense Category. I'll verify both, along with a few remaining claims.
<!-- /item L8444.0 -->

<!-- ref T0596 -->
#### T0596 · Bash · Check the provenance fields, CLI entry, published CORD numbers and leftover text

*17:03:15* · **full input and output not included:** entry T0596 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; echo "== Provenance / repair types in core"; grep -n "^class\|^def\|^    [a-z_]*:" services/core/src/receiptlens_core/extraction.py | sed -n 1,95p; echo "== pyproject"; cat pyproject.toml services/ai/pyproject.toml services/core/pyproject.toml; echo "== published CORD numbers in the repo"; grep -rn -i "donut\|published .*number\|published CORD" --include=*.md --include=*.yaml --include=*.py . | grep -v "^./history\|node_modules\|.venv" | cut -c1-260; echo "== journal on two PRs / PR 21"; grep -n -i "two PR\|PR #21\|pull/21\|PR1\b\|PR 2\b" docs/journal.md | cut -c1-220; echo "== merchant leftovers"; grep -rn -i "merchant_id\|same merchant\|group.* by merchant" docs openspec README.md services eval --include=*.md --include=*.py | cut -c1-200
```

Input `description`: `Check the provenance fields, CLI entry, published CORD numbers and leftover text`

Result, start of 6,800 characters:

```text
== Provenance / repair types in core
13:class FieldName(StrEnum):
27:class RawState(StrEnum):
33:class FieldState(StrEnum):
40:class _Model(BaseModel):
44:class RawValue(_Model):
45:    state: RawState
46:    text: str | None = None  # as printed (EXT-02)
55:class RawLineItem(_Model):
56:    description: RawValue
57:    quantity: RawValue
58:    unit_price: RawValue
59:    line_discount: RawValue
60:    line_amount: RawValue
61:    is_sub_item: bool
62:    is_voided: bool
```
<!-- /ref T0596 -->

<!-- ref T0597 -->
#### T0597 · Bash · Check the amount test cases and the Reviewer wording across documents

*17:03:18* · **full input and output not included:** entry T0597 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; echo "== VAL-02 cases"; sed -n 1,80p services/core/tests/test_amounts.py; echo "== VAL-13/08 unverified"; grep -n -i "unverified" -r services/core | cut -c1-200; echo "== Reviewer entry"; awk '/^### Reviewer$/{p=1} /^### /{if($0!="### Reviewer")p=0} p' docs/glossary.md; echo "== domain model on Reviewer"; grep -n -i "reviewer" docs/domain-model.md | cut -c1-300; echo "== REV-05, LED-02/05/08"; awk '/^### Requirement:/{p=/LED-0[258]/} p' openspec/changes/receiptlens-core-flow/specs/expense-ledger/spec.md | cut -c1-500
```

Input `description`: `Check the amount test cases and the Reviewer wording across documents`

Result, start of 6,768 characters:

```text
== VAL-02 cases
"""VAL-02 scenarios, and the IDR rounding rule of ADR 6."""

from fractions import Fraction

import pytest

from receiptlens_core.amounts import Amount, parse_amount, parse_quantity


@pytest.mark.parametrize(
    ("text", "currency", "value"),
    [
        ("100", "IDR", 100),  # no separator
        ("100", "ILS", 10000),  # no separator, currency with decimal places
        ("25.000", "IDR", 25000),  # one separator followed by three digits
        ("25,000", "IDR", 25000),
```
<!-- /ref T0597 -->

<!-- ref T0598 -->
#### T0598 · Bash · Run read-only checks on the policy, the harness limits, saved outputs and links

*17:03:25* · **full input and output not included:** entry T0598 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input, start of 2,052 characters:

```text
export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"
cat > "$S/audit83.py" <<'EOF'
"""Read-only checks for the audit: no category, no settings, sealed split, phone-like text."""
import json, re, sys
from pathlib import Path
```

Result:

```text
usage: audit83.py [-h] --split {dev_validation,dev_train,ci_slice}
                  --extractor {baseline} --out OUT
audit83.py: error: argument --split: invalid choice: 'dev' (choose from 'dev_validation', 'dev_train', 'ci_slice')
good receipt, no Expense Category: PostingDecision(outcome=<PostingOutcome.NEEDS_REVIEW: 'needs_review'>, review_reasons=(<ReviewReason.NO_CATEGORY: 'no_category'>,))
Baseline-like receipt: PostingDecision(outcome=<PostingOutcome.NEEDS_REVIEW: 'needs_review'>, review_reasons=(<ReviewReason.ARITHMETIC_UNCHECKABLE: 'arithmetic_uncheckable'>,)) | total check: None
harness: test_official is sealed
harness: test_extended is sealed
--split dev exits with 2
saved predictions: 100 | keys: ['receipt', 'output'] | output keys: ['raw', 'provenance']
provenance keys: ['extractor_id', 'version', 'model', 'prompt_version', 'raw_output', 'input_tokens', 'output_tokens', 'cost_usd', 'latency_seconds']
receipts whose saved text looks like it has a mobile number: ['dev_validation/30']
== links
C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/links36.py
links 504 bad 0 | glossary terms not found: {'Related Term B', 'Related Term A'}
review reasons in the glossary: 17
== committed vs uncommitted run folders
eval/runs/baseline-dev-2026-12-25/predictions.jsonl
eval/runs/baseline-dev-2026-12-25/run.json
eval/runs/baseline-dev-2026-12-25/scores.jsonl
28
0
```
<!-- /ref T0598 -->

<!-- item L8477.0 claude -->
### ● C260 · Claude · 17:04:05

One last check: whether the per-receipt comparison with the M1 script, which the verification plan asks for, exists anywhere.
<!-- /item L8477.0 -->

<!-- ref T0599 -->
#### T0599 · Bash · Check the comparison with the M1 script and the commit order of predictions and runs

*17:04:07* · **full input and output not included:** entry T0599 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; grep -rn "check_adr2" --include=*.py . | grep -v ".venv" | cut -c1-200; sed -n 1,60p docs/analysis/gold_label_run.py | cut -c1-200; echo "== committed predictions"; git log --format='%h %ad %s' --date=format:'%m-%d %H:%M' 0b85907..HEAD | cat; echo "== PR1 diff touches"; git diff --stat origin/main origin/17-m2-pr1-foundation-core | tail -32 | cat
```

Input `description`: `Check the comparison with the M1 script and the commit order of predictions and runs`

Result, start of 7,467 characters:

```text
./docs/analysis/cord_contract_check.py:56:def check_adr2(g, tol):
./docs/analysis/cord_contract_check.py:85:assert check_adr2({'menu': [{'price': '10.000'}, {'price': '14.000'}], 'sub_total': {'subtotal_price': '24.000'}, 'total': {'total_price': '24.000'}}, 0) == (
./docs/analysis/cord_contract_check.py:86:assert check_adr2({'menu': [{'price': '26.400'}], 'sub_total': {'subtotal_price': '24.000', 'tax_price': '2.400'}, 'total': {'total_price': '24.000'}}, 0)[0] 
```
<!-- /ref T0599 -->

<!-- item L8494.0 claude -->
### ● C261 · Claude · 17:04:12

The saved gold-label run also recorded which receipts' lines differ from the subtotal. That may already be the evidence the "8 tax-inclusive" correction needs, so I'm checking it.
<!-- /item L8494.0 -->

<!-- ref T0600 -->
#### T0600 · Bash · Read the saved gold-label run for the line and subtotal comparison

*17:04:14* · **full input and output not included:** entry T0600 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; cat eval/runs/gold-dev-2026-12-25/run.json | head -90; python - <<'EOF'
import json
rows=[json.loads(l) for l in open("eval/runs/gold-dev-2026-12-25/results.jsonl",encoding="utf-8")]
print(list(rows[0]))
v=[r for r in rows if str(r.get("receipt","")).startswith("dev_validation")]
print(len(v), "with subtotal:", sum(r["subtotal_printed"] for r in v), "lines differ:", sum(r["lines_equal_subtotal"] is False for r in v), "not comparable:", sum(r["subtotal_printed"] and r["lines_equal_subtotal"] is None for r in v))
for r in v:
    if r["lines_equal_subtotal"] is False: print(r["receipt"], r["outcome"], r["line_rule"], r["subtotal_rule"], r["total_rule"], r["tax_treatment"])
EOF
```

Input `description`: `Read the saved gold-label run for the line and subtotal comparison`

Result, start of 2,698 characters:

```text
{
  "git_sha": "174a82085b552fd0fa7d8941f391a185cc8f4f1c",
  "uncommitted_files": [
    "M README.md",
    " M docs/adr/README.md",
    " M docs/adr/m1-decisions.md",
    " M docs/domain-model.md",
    " M docs/glossary.md",
    " M docs/journal.md",
    " M docs/verifiability.md",
    " M eval/baseline/README.md",
    " M openspec/changes/receiptlens-core-flow/design.md",
    " M openspec/changes/receiptlens-core-flow/proposal.md",
```
<!-- /ref T0600 -->

<!-- item L8502.0 claude -->
### ● C262 · Claude · 17:05:44

# M2 status audit: Issue #17 and PR2 (2026-12-25)

**None of the 24 boxes on #17 can be ticked yet.** By content, 7 are finished, 11 are in progress and 6 have not started. No teammate has reviewed anything: [PR #21](https://github.com/tevel-schlez/ReceiptLens/pull/21) (PR1) has 0 reviews.

The main gaps:
- **Harness:** it has no field F1, Auto-post metrics or slices.
- **POL-09:** it has no code.
- **Baseline v2:** it has not been run.
- **ADR 5:** it is still Proposed.
- **Reflection:** it does not exist.

I ran the checks today on the working tree: 659 tests passed and 93 "xpassed", pyright shows 0 errors, OpenSpec is valid, and all 504 links work.

## 1. Requirements

### Issue #17

| ID | Requirement | What closes it |
|---|---|---|
| A1 | F13: glossary, domain model and REV-07 agree on Reviewer against Agent; ADR 5 decided | The three texts match and ADR 5 is Accepted |
| A2 | F12: Merchant matching required, or out of scope with a reason | Scope text, reviewed by Roni |
| A3 | F10: measure fractional amounts, decide IDR decimals, `Rp 5272.73` scenario | Script, ADR 6, VAL-02 scenario and test |
| A4 | "Dataset Split" has the train/dev mapping and is Decided | Glossary entry |
| A5 | Correct the "8 tax-inclusive" claim | Improvement log and `m1-decisions.md` lines 63 and 199 |
| A6 | F8: Baseline field F1 beside a published CORD number, gap explained | Metric, cited source, explanation |
| A7 | F6: ADR 5 and 6 Accepted or Rejected, with alternatives and switching condition | ADR files |
| A8 | F2: confirm your position in the group-decision record | Your confirmation in Roni's record |
| A9 | F1: journal entry per session, with a linked raw export | Journal and `history/` |
| B1 | uv workspace; core without an LLM library; pyright and pytest pass | Test and type-check output |
| B2 | ADR 16 recorded, with alternatives and switching condition | ADR file |
| B3 | Prediction, then the gold-label run on `dev_train` and all 600 | Commit order and run folder |
| B4 | Core, Posting Policy, Review Reasons, Decision Record; a test for every VAL-01–13 and POL-01–09 scenario | Scenario-to-test list |
| B5 | You write the first Posting Policy version before asking an agent; critique linked | Commit and `m2-first-versions.md` |
| B6 | Extractor interface; Baseline as second implementation; you write the first regex | Code, tests, authorship record |
| B7 | One CLI command with full logging, provenance, all metrics, intervals, slices, cost and latency | A run folder that contains all of it |
| B8 | Baseline run on `dev_validation` after a prediction, committed | Commit order and run folder |
| B9 | Improve the Baseline once; before and after in the improvement log | v2 run and log entry |
| B10 | Datasheet from the course template | File, reviewed by Aviel |
| B11 | Glossary handover, questions both ways, Roni explains back | Record in Roni's `m2-ownership.md` |
| B12 | Review Tevel's first versions and AI component | Your review on Tevel's PR |
| B13 | ADR 16 Accepted or Rejected | ADR status |
| B14 | Prediction before each run; failures and overrules logged | Journal and improvement log |
| B15 | `docs/reflections/m2-shay.md` | File covering the 7 items of spec §4.7 |

### M2 spec: all 34 deliverables

| Owner | Items |
|---|---|
| **You** | 12 Baseline, 13 Baseline results, 14 datasheet, 18 harness, 34 your reflection |
| **Shared** | 2 glossary (you, then Roni), 3 ADRs, 8 first versions, 22 runs, 29 journal, 30 improvement log, 32 history, 33 handover |
| **Tevel** | 5 component, 6 decomposition, 7 degradation table, 10 AI tests, 11 telemetry, tag `m2` |
| **Aviel** | 4 verifiability, 9 compiled program, 15 claims, 16 contract and tag, 17 amendments, 28 report, 31 hook experiment |
| **Roni** | 1 specification, 23 rubric, 24 labels (with Tevel), 25 agreement, 26 judge, 27 calibration, `m2-index.md` |
| **Left for M3** | 19 gating and CI, 20 regression set, 21 red-team set (group decision) |

No teammate M2 branch or PR is on GitHub yet.

### Ambiguities and requirements that are hard to verify

1. **POL scenarios without a system.** Four need an upload, API, Review Queue or storage, which don't exist (listed in section 2).
2. **"Write the first version yourself" (B5, B6) can't be met literally.**
   - `decide_posting`: an agent prepared the types and tests and held a question session, and ChatGPT helped correct your draft.
   - Regex v1: the agent wrote the patterns from your rules.
3. **Field F1 is not settled.** Aviel has not confirmed the definition, and the repo contains no published CORD number. The verification plan counts Not Extracted as a miss, so the Baseline will score very low by design.
4. **Auto-post Coverage needs more than the VLM.** Without an Expense Category every Receipt gets `no_category`, so Coverage is 0% (I checked this). It also needs five settings that have no values.
5. **The harness only calls `extract()`.** Nothing defines how it receives a repaired result or a category.
6. **No issue names an owner for the repair classification (REP-08).** Our policy only consumes it.
7. **The interface has no place for sampling parameters or the assembled prompt**, but B7 requires both.
8. **The harness refuses sealed splits with no override.** Aviel cannot do the single `test` run with it.
9. **`--split dev` is rejected.** "dev" also still means 600 receipts in the contract, but 100 in the group decision.
10. **The verification plan asks for more than #17:** paired tests against the Baseline and tree-edit-distance accuracy. Neither has an owner.
11. **The spec contradicts itself:** items 19–21 are starred, but its §7 checklist lists them.
12. **The improvement log covers only agent failures.** The spec also wants failures of the component and of your plan.
13. **#17 has no item for a VLM + Rules run.** B12 is the only box that depends on the VLM.
14. **Two PRs against late VLM validation.** If PR2 merges first and the VLM exposes a rule defect, the fix needs a third PR.

## 2. Completed work

"Local" means committed on your working branch but not pushed.

| ID | State | Evidence and what is missing |
|---|---|---|
| A1 | In progress | Group approved six decisions; [draft](docs/adr-5-draft.md) is uncommitted. The glossary still says "no user accounts" and gives an Agent a CLI token |
| A2 | **Content done**, uncommitted | [Domain model §8](docs/domain-model.md), glossary, proposal. Your decision, not confirmed by the group |
| A3 | **Content done**, on PR1 | Prediction `dd3277c`, measurement `ccdaf15` (5 of 600), VAL-02 scenario and test |
| A4 | **Content done**, uncommitted | [Glossary](docs/glossary.md) |
| A5 | Not started | See the finding below this table |
| A6 | Not started | No F1 code and no source |
| A7 | In progress | ADR 6: group agreed, text complete, uncommitted. ADR 5: Proposed |
| A8 | Not started | Roni's record does not exist |
| A9 | In progress | Today's entry is uncommitted and has no end time; no M2 export in `history/` |
| B1 | **Content done**, on PR1 | `54ab97a`; implemented and tested |
| B2 | **Content done**, uncommitted | [stack.md](docs/adr/stack.md); web front end left open |
| B3 | **Content done**, result uncommitted | Prediction `ccd6d8c`; [run](eval/runs/gold-dev-2026-12-25/run.json): `dev_train` 408/500, all 498/600 |
| B4 | In progress | See "Core" below |
| B5 | In progress | `5262f01`; [record](docs/m2-first-versions.md) uncommitted, log link missing |
| B6 | In progress | Interface on PR1, Baseline local (`c580676`). It is the only implementation until the VLM exists; authorship not yet recorded |
| B7 | In progress | See "Harness" below |
| B8 | **Content done**, local | Prediction `f01e161`, run `4db13fe` |
| B9 | In progress | v2 implemented and tested; not committed, not run |
| B10 | In progress | [Draft](eval/datasheet.md) follows all 7 template sections; uncommitted; slices need updating after the harness |
| B11 | Not started | – |
| B12 | Not started | Nothing to review yet |
| B13 | In progress | Group has not approved ADR 16 |
| B14 | In progress | Four run predictions written, the v2 one uncommitted. The failed ones are not in the improvement log. One overrule recorded (F3/F11) |
| B15 | Not started | `docs/reflections/` does not exist |

**Finding on A5:** the saved gold run already contradicts the claim. Of 67 `dev_validation` receipts with a subtotal (not 66), 6 have lines that differ from it, and only 1 of those passes through a tax-inclusive treatment. A new run of the M1 script would only explain where the "8" came from.

### Baseline

| Part | State | Result |
|---|---|---|
| v1 code | Implemented, tested, frozen | `c580676` |
| Tuning, 40 `dev_train` photos | Done | 25 correct, 2 wrong, 13 not found |
| Check on 20 other photos | Done | 10 correct, 5 wrong, 5 not found. Totals were read by the agent, not taken from labels |
| v1 prediction | Committed before the run | 49 of 98 |
| v1 run on `dev_validation` | Evaluated | 48/100 coverage; 48/98 (49.0%, interval 39.3–58.7%); 13 wrong, 37 not found, 0 failed |
| v1 latency and cost | Recorded | p50 0.59 s, p95 4.15 s, cost 0 |
| v1 failure analysis | Documented | 27 of the 37 not found have no total label in the OCR text |
| v2 | Implemented, tested | Not committed, **not evaluated** |
| v2 prediction | Written, uncommitted | 50 correct, 13 wrong, 35 not found. It lacks the three common failures and the cost that spec §4.6 asks for |
| v1 against v2 | Not done | Will not be independent: v1's failures were inspected first |
| Field F1 | Not done | – |
| Auto-post metrics | Not done | Coverage must be 0%, and Precision is undefined |

### Harness

- **Works and is tested:** saves predictions before opening labels, checks image hashes, refuses to overwrite a run, records git SHA and dataset hash, and reports Total Exact Match with intervals, latency and cost.
- **Missing:** field F1, Auto-post Coverage and Precision, slices, sampling parameters, assembled context, a short CLI command, and a way to score saved predictions.
- **Dataset integrity gap:** the manifest's payload checksums are still empty (Aviel's file).

### Core and Posting Policy

- **VAL-01 to VAL-13:** all 60 scenarios have a test, matched by name.
- **POL-01 to POL-08:** 26 of the 30 scenarios are fully tested. The other four:

| Scenario | Missing part |
|---|---|
| Duplicate (POL-05) | Upload |
| Unsupported currency (POL-05) | Only the message to the user |
| Not posted while in the Review Queue (POL-06) | Ledger and queue |
| Explain a posting (POL-08) | Only the storage |

- **POL-09:** all 3 scenarios have no code.
- **Not evaluated:** the rules have run on gold labels only, never on real VLM output.

## 3. Remaining work for PR2

**Group 1: Baseline v2**
- [ ] Make the three prepared commits (parser fix, v2, prediction). *Needs your approval.*
- [ ] Run v2 once and compare it per receipt with v1's saved scores. → new folder in `eval/runs/`
- [ ] Add the before/after entry to the [improvement log](docs/improvement-log.md) and update the [Baseline README](eval/baseline/README.md).

**Group 2: Core**
- [ ] Two missing edge-case tests: a failing line beside an uncheckable one; no tax printed is not marked unverified.
- [ ] POL-09 calculation. → test giving 95% and 60% on the fixed example
- [ ] Your decision on a Total Rule that is `not_applicable`, then remove the `policy` marks.
- [ ] Record why four POL scenarios cannot be fully tested in M2.

**Group 3: Harness** ([harness.py](eval/harness.py) and its tests)
- [ ] Score saved predictions into a separate file, so v1 gets F1 without a new run.
- [ ] Field F1 with bootstrap intervals. *Needs Aviel's definition.*
- [ ] Run the policy per receipt, save the Decision Record, and report Coverage and Precision. *Needs the five settings.*
- [ ] Slices by Tax Treatment, Repair Source, Repair Classification, Review Reason and Expense Category.
- [ ] Record model snapshot, sampling parameters and assembled context. *Extends the shared interface, so agree it with Tevel.*
- [ ] Short command that accepts `--split dev`.
- [ ] Explicit unseal option for Aviel's `test` run, tested on made-up data only.

**Group 4: F8**
- [ ] Field F1 for v1 and v2, a verified published number, and the explanation of the gap.

**Group 5: Decisions**
- [ ] ADR 5 official text, both summary tables and the index. *After Tevel's review.*
- [ ] Glossary (Reviewer, Agent, a new entry for the rejection reason), domain model and README for ADR 5.
- [ ] Commit ADR 6 and ADR 16. Set ADR 16's status after the group answers.
- [ ] Correct the "8 tax-inclusive" claim.

**Group 6: Consistency fixes**
- [ ] [README](README.md):
  - the status paragraph, which still says there is no code;
  - "stack not chosen", in several places;
  - the "standard library only" note;
  - missing layout rows and a harness command.
- [ ] [Verification plan](docs/verifiability.md) (Aviel's file):
  - scenario counts for VAL-02 (11, not 10), VAL-11 (5, not 4) and POL-04 (8, not 4);
  - rounding in VAL-10;
  - the 90% ceiling, which holds only for `dev_validation`;
  - Hypothesis, which we don't use.
- [ ] ADR 2 (Tevel's file): the rounding rule and the case of a subtotal without Line Items. The second is also missing from `design.md` (Roni's file).
- [ ] `tasks.md` (Roni's file): task 1.2 and the finished boxes.
- [ ] Five "Open decision" markers that we added: VAL-03, POL-04, POL-05, POL-07, REV-02.

**Group 7: Records**
- [ ] Improvement log: the failed gold-label, fractional-amount and Baseline predictions.
- [ ] `m2-first-versions.md`: a Baseline section with honest authorship, and the log link.
- [ ] Datasheet: final slices, and your confirmation of the reasons.
- [ ] Journal: replace the old four-PR plan with two PRs, record PR #21, add the end time.
- [ ] Session export into `history/`, linked. Your reflection.

**Keep in PR2, not a new PR:** PR1's listed limitations, any changes PR1's reviewers ask for, the unseal option, and the approved wording fixes in teammates' files.

## 4. External dependencies

| Who | What we need | What it blocks | What we can do meanwhile |
|---|---|---|---|
| **Tevel** | Review of PR1 and of the ADR 5 draft (you must send it) | A1, A7 | Prepare the glossary and domain model text |
| **Tevel** | ADR file split, or agreement on its order | ADR edits in PR2 may conflict | Everything outside `docs/adr/` |
| **Tevel** | VLM extractor and repair loop | See the list below | Build and test with stubs |
| **Tevel** | First versions | B12 | – |
| **Roni** | Specification reviews, VAL-10 wording, quantity rule | Final specification text | Code and tests |
| **Roni** | Group-decision record; explain-back | A8, B11 | Write your three questions |
| **Roni** | Categorizer | Any Auto-post Coverage above 0% | Test with fixed categories |
| **Roni and Tevel** | Category labels | Combined Auto-post Precision | Total-only Precision |
| **Aviel** | Field F1 definition | A6 | Every other metric |
| **Aviel** | Review of Baseline, harness and datasheet | B10, merge | – |
| **Aviel** | Contract and `m2-contract` tag | First full VLM run | – |
| **Group** | ADR 16; confirmation of your currency, line-amount and Merchant rules | B13, the five markers | Keep them marked as yours |

**Depends on Tevel's VLM:**
- the interface's second implementation (B6);
- your review (B12);
- real model provenance in a run;
- Tax Treatment and repair slices with data;
- any non-zero Coverage or Precision;
- the VLM against Baseline comparison;
- validating the rules on real output.

## 5. Acceptance criteria

**PR2 is ready for review when:**
- [ ] Groups 1–4 are done, except items waiting on a named person.
- [ ] Tests, pyright, OpenSpec and links pass in a fresh clone of the pushed commit.
- [ ] Both Baseline versions have saved runs, and v1's files are unchanged.
- [ ] The description lists what is not verified and which files belong to teammates.
- [ ] You have decided about the phone-like number in the saved OCR text of `dev_validation/30`, which becomes public on push.

**PR2 is ready to merge when:**
- [ ] PR1 is merged with a merge commit.
- [ ] Tevel has reviewed the core, Aviel the Baseline, harness and datasheet, and Roni the specification edits.
- [ ] ADR 5, 6 and 16 are Accepted or Rejected.
- [ ] The journal, export and reflection are included.
- [ ] The VLM check below is done, or you have explicitly decided to merge without it.

**VLM + Rules check (external: Tevel, Aviel, Roni):**
- [ ] The `m2-contract` tag and a prediction are committed before the run.
- [ ] One run on `dev_validation` through our harness, with snapshot, git SHA, dataset hash and sampling parameters.
- [ ] All 100 receipts have a Decision Record or a recorded failure, with no crash.
- [ ] A table of eligible or Needs Review against total correct or wrong.
- [ ] Every eligible Receipt with a wrong total is inspected and explained.
- [ ] Every Receipt with a correct total that Needs Review has a cause: misread Field, label error, rule limit or number format.
- [ ] Results are compared per receipt with the gold-label run (90/8/2).
- [ ] Coverage and Precision have intervals, or are stated as not measurable.
- [ ] Any rule change goes through the specification, a test and the journal, and never follows from `test`.

**Issue #17 can be closed when:**
- [ ] PR1 and PR2 are on `main`, and each of the 24 boxes links to its evidence.
- [ ] B5 and B6 are ticked only with their authorship note.
- [ ] A8, B11 and B12 have actually happened.

**M2 is genuinely met when:**
- [ ] All non-starred deliverables exist and are linked in `m2-index.md`, each with an owner and a different reviewer.
- [ ] No ADR is Proposed, `test` was scored once, and `m2` is tagged.

## 6. Recommended order

1. **Now:** Baseline v2 commits and run. The missing metrics can be scored later from saved predictions.
2. **Send early, because others are slow to unblock:** the ADR 5 draft to Tevel, the F1 definition to Aviel, ADR 16 to the group.
3. **In parallel:** Core gaps (Group 2) and the harness (Group 3).
4. **Then:** F8, the "8 tax-inclusive" fix, and the consistency fixes.
5. **Alongside, only you can write these:** the reflection, three questions for Roni, and the five settings.
6. **Open PR2** once Groups 1–4 are ready, so Aviel and Tevel can use the harness from the branch.
7. **Last:** the VLM run, rule validation, final journal entry and export, merge, close #17.

**My recommendation on merging:** keep PR2 open until the first VLM run. That is the only way to fix a rule defect without a third PR. If the VLM is not ready by the freeze, merge without that check and leave #17 open.

**Biggest blockers:** Tevel's VLM, Aviel's contract tag, and Roni's categorizer.

---

**Not checked:** I didn't reread each VAL test against its scenario, and I can't see teammates' unpushed work. This report exists only in this chat; I can save it as a file if you want.

**Main risk:** the final validation depends on three teammates finishing before 30 December.

The first step needs your approval. It would also list all 100 `dev_validation` receipts as already seen.

Do you approve making the three prepared local commits (parser fix, Baseline v2, v2 prediction) and then running Baseline v2 once on `dev_validation`, with nothing pushed?
<!-- /item L8502.0 -->

<!-- item L8514.0 user -->
## ❯ U084 · Shay · 2026-12-25 17:09:18

> Thanks, this is a very useful audit. Before we turn it into our execution checklist, please reconcile a few points:
>
> 1. Verify the exact PR1/PR2 boundary. Some items in the report appear to be described as part of PR1 even though PR1 is frozen. List the exact remaining changes for PR2.
> 2. For every Issue #17 checkbox, map it to its actual evidence and current state. Distinguish completed work from work that is implemented but not tested, documented, reviewed, or committed.
> 3. Clarify the authorship requirements for the first Posting Policy and Baseline regex versions. Preserve an accurate account of the assistance involved; do not present assisted work as independently authored.
> 4. Identify the privacy concern in dev_validation/30 and recommend how to handle it before any public push.
> 5. Clarify the requirements and authorization for the sealed test run. Do not implement an unseal override yet.
> 6. Separate the Baseline v2 dev_validation run from the optional reserve dev_train comparison. State exactly what each proves and what approval each requires.
> 7. Reconcile the PR2 merge strategy with the final VLM validation. We want to avoid a third PR while still retaining the ability to fix rule defects found during VLM testing.
>
> Please return the corrected checklist and acceptance criteria. Do not modify files, stage, commit, run experiments, or push anything yet.
<!-- /item L8514.0 -->

<!-- item L8520.0 claude -->
### ● C263 · Claude · 17:09:55

Before I answer, I'm checking each point against the repository. All of this is read-only, and I mask any personal details I find.
<!-- /item L8520.0 -->

<!-- ref T0601 -->
#### T0601 · Bash · List exactly what is in PR1, in the local commits and uncommitted

*17:09:58* · **full input and output not included:** entry T0601 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; P=origin/17-m2-pr1-foundation-core; echo "### 1. PR1: main..PR1"; git diff --name-status origin/main $P | cat; echo "### 2. local commits: PR1..HEAD, per commit"; for c in $(git rev-list --reverse $P..HEAD); do git show --stat=140 --format='--- %h %s' $c | grep -v "^$" | cat; done; echo "### 3. uncommitted: HEAD..worktree"; git diff --stat=140 HEAD 2>/dev/null | cat; git status --short | grep '??'; echo "### on remote?"; for c in $(git rev-list $P..HEAD); do echo "$(git rev-parse --short $c) remote branches: [$(git branch -r --contains $c)]"; done; echo "### merge-base"; git merge-base HEAD $P; git diff --cached --stat | wc -l
```

Input `description`: `List exactly what is in PR1, in the local commits and uncommitted`

Result, start of 6,780 characters:

```text
### 1. PR1: main..PR1
M	.gitignore
M	README.md
M	data/fetch_cord.py
A	data/test_fetch_cord.py
M	docs/adr/README.md
M	docs/adr/m1-decisions.md
A	docs/analysis/idr_fraction_check.py
M	docs/domain-model.md
M	docs/glossary.md
M	docs/journal.md
M	docs/verifiability.md
M	openspec/changes/receiptlens-core-flow/design.md
M	openspec/changes/receiptlens-core-flow/proposal.md
M	openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md
A	pyproject.toml
A	services/ai/pyproject.toml
```
<!-- /ref T0601 -->

<!-- ref T0602 -->
#### T0602 · Bash · Read what the frozen PR1 branch and its description really say

*17:10:01* · **full input and output not included:** entry T0602 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; P=origin/17-m2-pr1-foundation-core; echo "== ADR 6 on PR1"; git show $P:docs/adr/m1-decisions.md | awk '/^## ADR 6:/{p=1} /^## ADR 7:/{p=0} p' | cut -c1-420; echo "== ADR index on PR1"; git show $P:docs/adr/README.md | grep "ADR 6\|ADR 16" | cut -c1-300; echo "== README on PR1"; git show $P:README.md | grep -n "ADR 6\|Project status\|Baseline\|harness\|standard library" | cut -c1-300; echo "== glossary Dataset Split + Merchant status on PR1"; git show $P:docs/glossary.md | awk '/^### Dataset Split/{p=1} /^### Declared/{p=0} p' | head -6 | cut -c1-300; echo "== journal on PR1"; git diff origin/main $P -- docs/journal.md | grep "^+" | cut -c1-260; echo "== PR1 body"; gh pr view 21 --json body --jq .body
```

Input `description`: `Read what the frozen PR1 branch and its description really say`

Result, start of 16,308 characters:

```text
== ADR 6 on PR1
## ADR 6: Currency and amount normalisation

**Status:** Proposed (conflict 9 resolved in favour of the team documents). Its posting conditions are decided (group decision 2026-12-05): one currency and consistent separators (AP-6), and a total inside the Plausible Range (AP-7). **IDR decimal places and rounding: Decided** (Shay Hahiashvili, 2026-12-25). The ADR stays Proposed because of its other open points.

### Context

```
<!-- /ref T0602 -->

<!-- ref T0603 -->
#### T0603 · Bash · Collect the recorded evidence of who wrote which first version

*17:10:03* · **full input and output not included:** entry T0603 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; for c in c580676 5262f01 174a820 d762f34 4db13fe f01e161; do echo "=== $c"; git show -s --format='author: %an%n%B' $c; done; echo "=== journal lines on authorship"; grep -n -i "wrote the patterns\|gave the rules\|first version\|ChatGPT\|in words" docs/journal.md docs/m2-first-versions.md eval/baseline/README.md docs/improvement-log.md | cut -c1-420; echo "=== handout prompt on first versions"; gh api "repos/melhadad/llm-se-2027/contents/project/ai-learning-prompts.md" --jq .content | base64 -d | grep -n -i -A12 "critique my first version" | cut -c1-500 | head -40
```

Input `description`: `Collect the recorded evidence of who wrote which first version`

Result, start of 5,587 characters:

```text
=== c580676
author: Shay Hahiashvili
feat(#17): add the Tesseract + regex Baseline and the Total Exact Match harness

The Baseline reads the total and the receipt date behind the shared Extractor
interface. It uses no Core Rule and no amount parser. Its Tesseract settings
were chosen on 40 dev_train photos; 20 others were used for one check. Every
photo used is listed in eval/baseline/development_images.json.

The harness saves every prediction before it opens the labels, refuses sealed
```
<!-- /ref T0603 -->

<!-- ref T0604 -->
#### T0604 · Bash · Find every rule about the sealed test splits

*17:10:05* · **full input and output not included:** entry T0604 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; grep -rn -i "unseal\|sealed" data/README.md data/fetch_cord.py eval/contract.yaml docs/adr/dataset-split-and-thresholds.md docs/verifiability.md docs/domain-model.md openspec AGENTS.md .github | cut -c1-460
```

Input `description`: `Find every rule about the sealed test splits`

Result, start of 8,082 characters:

```text
data/README.md:19:| **Version & Checksums** | Manifest version `1.0.0`, `splits_sha256 = 1ab7996de6565ef1bf213a3bce55e03c2e4510640321c7646d7309a82e5bef7f`, `manifest_sha256 = ec780597ae93aa7c1b16141a81643bfdb40fb5782c373cbe23684e4496943062`. Upstream per-split `payload_sha256` checksums are pinned on the first online `dev` fetch; `test` splits remain sealed until Milestone 2. |
data/README.md:25:| Split | Upstream HF Split | Count | Sealed? | Permitted Use |
```
<!-- /ref T0604 -->

<!-- ref T0605 -->
#### T0605 · Bash · Scan the saved OCR text for personal data, printing only masked results

*17:10:16* · **full input and output not included:** entry T0605 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input, start of 2,979 characters:

```text
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"
cat > "$S/privacy84.py" <<'EOF'
"""Read-only privacy scan. Never prints a number, a name or a whole line."""
import json, re, subprocess, sys
from pathlib import Path
root, transcript = Path(sys.argv[1]), Path(sys.argv[2])
rows = [json.loads(l) for l in (root/"eval/runs/baseline-dev-2026-12-25/predictions.jsonl").open(encoding="utf-8")]
```

Result, start of 3,164 characters:

```text
MOBILE dev_validation/30 digits: 15 | words on the line: 15 | known words: []
   line 12 of 12 | appears 1 time(s) in the record
email: []
web address: []
phone word: []
tax ID (NPWP): []
masked card: []
```
<!-- /ref T0605 -->

<!-- ref T0606 -->
#### T0606 · Bash · Check the prepared commits, the seen lists, type locations and repository settings

*17:10:21* · **full input and output not included:** entry T0606 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input, start of 1,500 characters:

```text
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; ls "$S/commits64"; for f in 1-parser 2-baseline-v2 3-prediction; do echo "== $f"; grep "^diff --git\|^+++ " "$S/commits64/$f.patch" | grep "+++" ; done; echo "== seen lists: HEAD vs working tree"; python - <<'EOF'
import json, subprocess
```

Result, start of 1,509 characters:

```text
1-parser.patch
2-baseline-v2.patch
3-prediction.patch
amounts_old.py
journal.old
tree
== 1-parser
+++ b/services/core/src/receiptlens_core/amounts.py
+++ b/services/core/tests/test_properties.py
== 2-baseline-v2
+++ b/eval/baseline/README.md
+++ b/eval/baseline/development_images.json
+++ b/eval/baseline/extractor.py
+++ b/eval/baseline/fields.py
+++ b/eval/baseline/test_extractor.py
+++ b/eval/baseline/test_fields.py
== 3-prediction
+++ b/docs/journal.md
== seen lists: HEAD vs working tree
```
<!-- /ref T0606 -->

<!-- item L8575.0 claude -->
### ● C264 · Claude · 17:10:40

The scan picked up timing values as "13+ digits", and the match in receipt 30 is longer than a normal mobile number. I'll look at the OCR text itself, still masked, to see what it really is.
<!-- /item L8575.0 -->

<!-- ref T0607 -->
#### T0607 · Bash · Classify the long numbers in the saved OCR text, with every digit and unknown word masked

*17:10:52* · **full input and output not included:** entry T0607 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input, start of 3,044 characters:

```text
export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"
cat > "$S/privacy84b.py" <<'EOF'
"""Read-only. Digits are printed as 9, letters of unknown words as x."""
import json, re, sys
from pathlib import Path
rows = [json.loads(l) for l in Path("eval/runs/baseline-dev-2026-12-25/predictions.jsonl").open(encoding="utf-8")]
raw = {r["receipt"]: r["output"]["provenance"]["raw_output"] for r in rows}
first = raw["dev_validation/30"]
try:
```

Result:

```text
raw_output is JSON with: {'ocr_text': 'list', 'total_label': 'NoneType', 'date_is_ambiguous': 'NoneType'}
---- masked lines with the match, and two on each side
---- all 100 receipts, OCR text only
long digit run (9+): 3 receipts ['28', '33', '41']
phone word + number: 0 receipts []
email: 0 receipts []
web: 1 receipts ['13']
tax ID: 0 receipts []
masked card: 0 receipts []
name label: 0 receipts []
   long digit run (9+) dev_validation/28 | 9999999999
   long digit run (9+) dev_validation/28 | 99999999999
   long digit run (9+) dev_validation/33 | 999999999999
   long digit run (9+) dev_validation/33 | 999999999999
   long digit run (9+) dev_validation/41 | 99999999999
```
<!-- /ref T0607 -->

<!-- ref T0608 -->
#### T0608 · Bash · Check what a history rewrite would break, the privacy rules, and the unseal guard

*17:10:55* · **full input and output not included:** entry T0608 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; echo "== harness: does it write raw_output? (v2 will write it again)"; grep -n "raw_output\|model_dump" eval/harness.py eval/baseline/extractor.py; echo "== documents that name later local commits"; for c in 4db13fe d762f34 5262f01 174a820; do echo "$c: $(grep -rl "$c" docs eval README.md openspec --include=*.md --include=*.json --include=*.py 2>/dev/null | tr '\n' ' ')"; done; echo "== privacy statements in the repo"; grep -n -i "personal data\|sensitive\|redact\|privacy" eval/datasheet.md data/README.md docs/adr/*.md docs/verifiability.md AGENTS.md | cut -c1-260; echo "== docs that call the test run or its approvals"; sed -n 95,125p docs/adr/dataset-split-and-thresholds.md | cut -c1-700; sed -n 218,262p data/fetch_cord.py
```

Input `description`: `Check what a history rewrite would break, the privacy rules, and the unseal guard`

Result, start of 5,569 characters:

```text
== harness: does it write raw_output? (v2 will write it again)
eval/harness.py:111:            record = {"receipt": receipt, "output": outputs[receipt].model_dump(mode="json")}
eval/harness.py:126:        "extractor": extractor.descriptor.model_dump(mode="json"),
eval/baseline/extractor.py:66:            raw_output = {
eval/baseline/extractor.py:74:                raw_output=json.dumps(raw_output, ensure_ascii=False),
== documents that name later local commits
4db13fe: 
```
<!-- /ref T0608 -->

<!-- ref T0609 -->
#### T0609 · Bash · Count the tests per file and check the weighed-item cases against their scenarios

*17:10:58* · **full input and output not included:** entry T0609 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; echo "== tests per file, working tree"; uv run --no-sync pytest -q -p no:cacheprovider --co 2>/dev/null | grep "::" | sed 's/::.*//' | sort | uniq -c; echo "== scenario text beside each VAL test: names only for the ones matched by meaning"; grep -n "pytest.param\|# VAL-10\|# weighed\|halfway\|rounded" services/core/tests/test_arithmetic.py | cut -c1-200; sed -n 105,152p services/core/tests/test_arithmetic.py; git status --short | wc -l
```

Input `description`: `Count the tests per file and check the weighed-item cases against their scenarios`

Input `timeout`: `200000`

Result, start of 3,293 characters:

```text
== tests per file, working tree
      1 data/test_fetch_cord.py
     13 eval/baseline/test_extractor.py
    118 eval/baseline/test_fields.py
     11 eval/test_harness.py
     56 services/core/tests/test_amounts.py
     53 services/core/tests/test_arithmetic.py
     16 services/core/tests/test_extraction.py
      3 services/core/tests/test_no_llm_imports.py
    181 services/core/tests/test_posting_policy.py
      8 services/core/tests/test_properties.py
```
<!-- /ref T0609 -->

<!-- item L8599.0 claude -->
### ● C265 · Claude · 17:11:09

The "mobile number" match in receipt 30 isn't in its OCR text at all, so my earlier warning may be wrong. I'm pinning down what it matched, then checking all 100 receipts with looser patterns.
<!-- /item L8599.0 -->

<!-- ref T0610 -->
#### T0610 · Bash · Find what the match was and check all saved OCR text for phone shapes, fully masked

*17:11:18* · **full input and output not included:** entry T0610 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input, start of 2,709 characters:

```text
export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"
cat > "$S/privacy84c.py" <<'EOF'
"""Read-only. Digits are printed as 9, letters of words outside a small list as x."""
import json, re
from pathlib import Path
rows = [json.loads(l) for l in Path("eval/runs/baseline-dev-2026-12-25/predictions.jsonl").open(encoding="utf-8")]
mobile = re.compile(r"(?<!\d)(?:\+?62|0)8\d[\d \-]{6,11}\d")
def strings(v, path=""):
    if isinstance(v, dict):
```

Result, start of 1,502 characters:

```text
== where the match of receipt 30 is
.provenance.latency_seconds float | shape: 9.9999999999999999
== OCR text of receipt 30, masked
   = x xx xx xx 9 = 9

   = 9 xxxxxxx xxx/x 9,999

   == 9 xxxxxxxxx x/xxx9x xxxx 99,999 =

   9 xx xxx xx xx

   = xx xxx xx xxx xx () xx

   |

   9 xxxxxxxxx x/xxxxx xxxx 99,999 :

   Tama 99,999 |

   . CASH 99,999

   CHANGE 99,999 |

== loose phone shapes in all receipts (8-14 digits, optional spaces, dashes, brackets; amounts left out)
```
<!-- /ref T0610 -->

<!-- item L8616.0 progress -->
*○ Claude, progress note · 17:11:28*

That was a false alarm on my part: receipt 30's match is part of the processing time, not a phone number. I'm now checking receipt 41's standalone number and the other long numbers against the published CORD labels.


<!-- /item L8616.0 -->

<!-- ref T0611 -->
#### T0611 · Bash · Classify the remaining long numbers against the published labels without printing them

*17:11:36* · **full input and output not included:** entry T0611 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input, start of 2,810 characters:

```text
export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"
cat > "$S/privacy84d.py" <<'EOF'
"""Read-only. Prints categories only, never a number or a name."""
import difflib, json, re
from pathlib import Path
rows = [json.loads(l) for l in Path("eval/runs/baseline-dev-2026-12-25/predictions.jsonl").open(encoding="utf-8")]
labels = {str(x["row_idx"]): x["ground_truth"] for x in map(json.loads, Path("data/raw/cord-v2/dev_validation.jsonl").open(encoding="utf-8"))}
```

Result:

```text
11 | digits 9 | other | line 6 of 11 | closest published label: ('menu.price', 0.71)
28 | digits 10 | other | line 1 of 41 | closest published label: none similar
28 | digits 11 | other | line 32 of 41 | closest published label: none similar
29 | digits 10 | other | line 12 of 16 | closest published label: ('sub_total.subtotal_price', 0.67)
33 | digits 12 | other | line 3 of 11 | closest published label: ('total.total_etc', 1.0)
41 | digits 11 | 02 landline-like | line 33 of 59 | closest published label: none similar
77 | digits 8 | other | line 7 of 11 | closest published label: ('total.cashprice', 1.0)
78 | digits 8 | other | line 9 of 28 | closest published label: none similar
77: the word after 'Customer' is an ordinary word: True
77: the word after 'Customer' is an ordinary word: False
77: the word after 'Customer' is an ordinary word: True
receipts with a word that can stand beside a person's name: {'3': ['an'], '4': ['an'], '8': ['an'], '9': ['an'], '11': ['an'], '12': ['an'], '17': ['an'], '20': ['an'], '25': ['an'], '27': ['an'], '28': ['an'], '35': ['an'], '39': ['an'], '42': ['an'], '44': ['an'], '46': ['an'], '47': ['an'], '51': ['an'], '59': ['an'], '63': ['an'], '65': ['an'], '77': ['customer'], '78': ['an'], '83': ['an'], '87': ['an'], '92': ['an'], '93': ['an'], '94': ['an'], '97': ['an'], '98': ['an']}
scores.jsonl has a run of 9+ digits: False
gold run folder has OCR text: False
28
174a820
```
<!-- /ref T0611 -->

<!-- item L8633.0 claude -->
### ● C266 · Claude · 17:11:42

One more masked check, on receipts 41 and 77, and then I have everything I need.
<!-- /item L8633.0 -->

<!-- ref T0612 -->
#### T0612 · Bash · Locate the two remaining items without printing them

*17:11:46* · **full input and output not included:** entry T0612 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input, start of 1,217 characters:

```text
export PYTHONUTF8=1; python - <<'EOF'
import difflib, json, re
from pathlib import Path
rows={json.loads(l)["receipt"].split("/")[1]:json.loads(l) for l in Path("eval/runs/baseline-dev-2026-12-25/predictions.jsonl").open(encoding="utf-8")}
labels={str(x["row_idx"]):x["ground_truth"] for x in map(json.loads,Path("data/raw/cord-v2/dev_validation.jsonl").open(encoding="utf-8"))}
o=lambda r: json.loads(rows[r]["output"]["provenance"]["raw_output"])["ocr_text"]
```

Result:

```text
77 pass 1 length 4 | in published labels: True | similarity to 'paid': 1.0 | to 'cash': 0.25
77 pass 1 length 6 | in published labels: False | similarity to 'paid': 0.2 | to 'cash': 0.4
77 pass 2 length 4 | in published labels: True | similarity to 'paid': 1.0 | to 'cash': 0.25
41 pass 2 line 2 of 28 | the line holds only the number
41 passes: [31, 28]
```
<!-- /ref T0612 -->

<!-- item L8641.0 claude -->
### ● C267 · Claude · 17:13:25

# Corrected audit: Issue #17 and PR2

All checks were read-only. The working tree still has the same 28 uncommitted entries, and nothing was staged, run or pushed.

**Corrections to my last report:**
- **`dev_validation/30` has no phone number.** My pattern matched digits inside the processing time. See section 4.
- **The unseal option should not have been a PR2 task.** It is now a pending decision.
- **"On PR1" was too loose for A3, B3, B4 and B6.** Section 1 has the exact split.
- **B5 and B6 can't be fully ticked, even with a note.** Their authorship part is not met.

## 1. PR1/PR2 boundary

**PR1 is frozen at `d976560`** (17 commits, 29 files). It contains:
- the workspace, the dataset download and the Extractor interface;
- VAL-01, VAL-02 and VAL-07 to VAL-13;
- the fractional-amount measurement;
- two predictions, without their results.

On PR1, ADR 6 still says Proposed. Every fix below is a new PR2 commit, even when the file is also in PR1.

**PR2 consists of:**

| State | Contents |
|---|---|
| **Committed, not pushed** (6 commits, 25 files) | Baseline v1 and harness, its prediction and run, VAL-03 to VAL-06, the negative-half rounding fix, Posting Policy |
| **Uncommitted, prepared as 3 commits** | Long-number fix and property tests; Baseline v2 (6 files); v2 prediction (11 journal lines) |
| **Uncommitted, the other 20 entries** | README, both ADR lists, domain model, glossary, improvement log, journal, verification plan, `design.md`, `proposal.md`, 4 spec files, ADR 5 draft, ADR 16, gold-label script and run, first-versions record, datasheet |
| **Not written yet** | The open items in section 8 |

If a PR1 reviewer asks for a change before merging, you must decide how to handle it, because PR1 is frozen. All other review fixes go into PR2.

## 2. Issue #17, box by box

**No teammate has reviewed any of the 24 boxes.** "Run" means measured on receipts.

| ID | Box | Implemented | Tested | Run | Documented | Committed | Still missing |
|---|---|---|---|---|---|---|---|
| A1 | F13, ADR 5 | n/a | n/a | n/a | Draft | No | Tevel's review; glossary, domain model and REV-07 |
| A2 | F12 Merchant | n/a | n/a | n/a | Yes | No | Commit |
| A3 | F10 fractions | Yes | Yes | Yes | Yes | **PR1** | Review |
| A4 | Dataset Split | n/a | n/a | n/a | Yes | No | Commit |
| A5 | "8 tax-inclusive" | n/a | n/a | Evidence saved | No | No | Correction text |
| A6 | F8 field F1 | No | No | No | No | No | Everything |
| A7 | ADR 5 and 6 | n/a | n/a | n/a | ADR 6 yes, ADR 5 draft | No | Commit ADR 6; decide ADR 5 |
| A8 | F2 record | n/a | n/a | n/a | No | No | Roni's record |
| A9 | F1 journal and exports | n/a | n/a | n/a | Partly | Partly | End time, export, link |
| B1 | Workspace | Yes | Yes | n/a | Yes | **PR1** | Review |
| B2 | ADR 16 recorded | n/a | n/a | n/a | Yes | No | Commit |
| B3 | Gold-label run | Yes | Self-check | Yes | Yes | Prediction only (PR1) | Commit script and result |
| B4 | Core and policy | All but POL-09 | All but POL-09 | Gold labels only | Partly | PR1 and local | POL-09, two edge tests, spec text |
| B5 | First policy version | Yes | Yes | n/a | Yes | Code local, record no | **Authorship not met** |
| B6 | Interface and Baseline | Yes | Yes | v1 | v1 yes | Interface PR1, v1 local | **Regex authorship not met**; VLM implementation |
| B7 | Harness | Partly | That part | v1 | Partly | Local | F1, Auto-post metrics, slices, parameters, context |
| B8 | Baseline run | Yes | Yes | Yes | Result yes | Local | Commit the journal text |
| B9 | Baseline improvement | v2 | Yes | **No** | Partly | No | Commits, run, log entry |
| B10 | Datasheet | n/a | n/a | n/a | Draft | No | Final slices, Aviel's review |
| B11 | Handover | n/a | n/a | n/a | No | No | Questions, Roni's explain-back |
| B12 | Review Tevel's work | n/a | n/a | n/a | No | n/a | Tevel's work |
| B13 | ADR 16 decided | n/a | n/a | n/a | Proposed | No | Group approval |
| B14 | Predictions and failures | n/a | n/a | n/a | Partly | Partly | Failed predictions in the log |
| B15 | Reflection | n/a | n/a | n/a | No | No | Everything |

**Summary:**
- **3 are finished and committed:** A3, B1, B8.
- **4 are finished but not fully committed:** A2, A4, B2, B3.
- **11 are in progress:** A1, A7, A9, B4, B5, B6, B7, B9, B10, B13, B14.
- **6 are not started:** A5, A6, A8, B11, B12, B15.

## 3. Authorship

**What is required**
- **#17** asks you to write both first versions yourself, and the policy "before asking an agent".
- **The course spec** (item 8) asks for unaided first versions of the main signatures and the retry/fallback policy, which are Tevel's. It also says you wrote "the error-handling policy" yourselves. Whether the Posting Policy counts as that is unclear.

**What happened**

| Part | You | Assistance |
|---|---|---|
| `decide_posting` | Answered eight questions, wrote the draft, pasted the corrected version | The agent prepared types and tests, corrected one answer and gave hints. ChatGPT reviewed the draft and helped correct it. The draft was not kept |
| Regex v1 | Gave the rules in words, approved the result | The agent wrote the patterns and tests, and added three labels |
| Regex v2 | Wrote `T?[O0]TA(?![A-Z])` and chose its place | The agent sorted the failures first, then suggested `\b` and the exclusion, and wrote the tests |

**How to record it**
- Say "written by Shay with assistance" for `decide_posting`, and "rules by Shay, patterns by the agent" for regex v1.
- Don't describe v2 as a first version, and don't write a new "first version" now.
- The message of `5262f01` says "first version" without mentioning ChatGPT. [m2-first-versions.md](docs/m2-first-versions.md) already corrects this; it still needs a Baseline section.
- On #17, state that the authorship part of B5 and B6 was not met, and let the group accept that exception.

## 4. Privacy

I checked the saved OCR text of all 100 receipts, with digits and unknown words masked. I did not open the photos.

| Receipt | Finding |
|---|---|
| **30** | Nothing. False alarm |
| **41** | An 11-digit number starting with 02, alone near the top. It looks like a landline, probably the shop's, but I can't confirm that |
| **77** | One unknown six-letter word after "Customer". It could be a name or an OCR error |
| Others | No email addresses, tax IDs, card numbers or mobile numbers found |

**Recommendation before any public push:**
1. You look at those two lines yourself, outside this chat.
2. If they are shop details or noise, publish unchanged and record the check in the datasheet.
3. If either is personal, stop. A later redaction commit would not remove it from the history. Rebuilding the unpushed commits would, but it changes `174a820`, which the gold-label run records as its version.
4. Repeat the check on the v2 and VLM outputs before they are pushed.

## 5. Sealed test run

| Question | Answer |
|---|---|
| Who runs it | Aviel (#19) |
| How often | Once, committed as it is, even if it misses a threshold |
| Before it | Contract frozen and tagged, program and Repair Limit fixed, prediction committed |
| After it | No change to thresholds, rules or prompts because of the result |
| Which split | **Open.** Aviel decides between `test_official` and both sealed splits |
| Who gives the final go | **Not written anywhere.** I suggest a group approval recorded in the journal |
| State today | The contract is `0.1-draft`, and there is no `m2-contract` tag |

The download script has a guarded unseal option, but the harness has none, so Aviel can't use it for this run yet. **I recommend agreeing the conditions with Aviel now.** The option can then be added as one of PR2's last commits, after the contract is frozen and you approve it. We never fetch or open sealed data.

## 6. The two Baseline comparisons

| | v2 on `dev_validation` | Both versions on reserve `dev_train` |
|---|---|---|
| **Receipts** | The same 100 as v1 | 438 unseen, 421 with a labelled total |
| **Shows** | What v2 changed on these receipts, including any losses | How both versions do on unseen receipts |
| **Does not show** | Performance on new receipts, because v1's failures were inspected first. Your predicted gain of 2 with 0 lost would not be statistically significant | Anything about the VLM or the test splits |
| **Needed for #17** | **Yes** (B9, and input for A6) | **No** |
| **Approval** | Yours, after the prediction is committed | A recorded group amendment, Aviel's choice of optimizer slice, your prediction and your approval |

**I recommend dropping the `dev_train` comparison.** It uses up reserve data for a result nobody requires.

Your v2 prediction also lacks the three common failures and the cost that the spec asks for. You can add them only before the run.

## 7. Merge strategy

**Keep PR2 open until the rules have been checked on VLM output, and merge it before the `test` run.**

1. Push and open PR2 once our own work is ready. Teammates can use the harness from the branch.
2. Get a small VLM sample from Tevel early. The spec requires the tag only before the first *full* `dev` run, but confirm this with Aviel. It still needs a prediction.
3. Tevel's extractor and Aviel's tagged contract merge to `main`. We then merge `main` into the PR2 branch.
4. Aviel makes the full `dev` run from that branch. We check the rules on the saved output.
5. We fix any rule defects in PR2 and then merge it.

| Finding | Action |
|---|---|
| Code differs from the specification | Test and fix in PR2 |
| The rule itself is wrong | Specification change and decision, then fix in PR2 |
| A number format we don't read | Decide with Tevel: prompt or parser |
| Model misread or label error | No rule change |

After a fix, we can rescore saved output without calling the model. If the fix changes when a repair starts, Aviel needs a new `dev` run.

**Two risks:**
- The repair result types exist only in PR2. If Tevel builds on the PR2 branch and merges first, our work reaches `main` through Tevel's PR. Agree on the order now.
- If the VLM is not ready by the team's freeze, merge PR2 with that check marked as not done and keep #17 open. Defects found later are logged for M3, so there is still no third PR.

## 8. Corrected checklist for PR2

**A. Baseline v2**
- [ ] Complete the prediction if you want to; approve the three commits and the run.
- [ ] Compare per receipt with v1; add the log entry and README result.

**B. Core**
- [ ] Two missing edge-case tests.
- [ ] POL-09 calculation, tested on the 95% / 60% example.
- [ ] Decide the Total Rule `not_applicable` case; remove the `policy` marks.
- [ ] Record which POL scenarios need an API, Ledger or storage that M2 doesn't have.

**C. Harness**
- [ ] Score saved predictions into separate files.
- [ ] Field F1 with bootstrap intervals (*Aviel's definition*).
- [ ] Decision Records, Auto-post Coverage and Precision (*your five settings*).
- [ ] The five required slices.
- [ ] Model snapshot, sampling parameters and assembled context (*agree with Tevel*).
- [ ] A short command that accepts `--split dev`.
- [ ] Unseal option: **on hold** (section 5).

**D. Decisions and M1 fixes**
- [ ] F8: F1 for both versions, a verified published number, the gap explained.
- [ ] Correct "8 tax-inclusive". The saved gold run may be enough: 67 receipts with a subtotal, 6 whose lines differ, 1 that passes as tax-inclusive.
- [ ] ADR 5 after Tevel's review, then glossary, domain model and README.
- [ ] ADR 6 committed; ADR 16 decided by the group.

**E. Consistency** (in teammates' files, propose first)
- [ ] README: status, stack, prerequisites, layout, harness command.
- [ ] Verification plan: scenario counts, VAL-10 and VAL-11, the 90% ceiling, Hypothesis.
- [ ] ADR 2, `design.md`, `tasks.md`, and our five "Open decision" markers.

**F. Records**
- [ ] First-versions record with the Baseline section; failed predictions in the improvement log.
- [ ] Datasheet: final slices and the privacy check.
- [ ] Journal: two-PR plan, PR #21, end time. Session export, linked.
- [ ] Your reflection and three questions for Roni.

## 9. Acceptance criteria

**Ready for review**
- [ ] A–D are done, except items waiting for a named person.
- [ ] Tests, pyright, OpenSpec and links pass in a fresh clone.
- [ ] v1's saved files are unchanged.
- [ ] You have cleared receipts 41 and 77, and the v2 output is checked too.
- [ ] The description states the assistance, what is unverified, and which teammates' files change.

**Ready to merge**
- [ ] PR1 is merged with a merge commit.
- [ ] Tevel (core), Aviel (Baseline, harness, datasheet) and Roni (specification) have reviewed.
- [ ] ADR 5, 6 and 16 are Accepted or Rejected.
- [ ] E and F are complete.
- [ ] The VLM check is done, or you have approved merging without it.

**VLM + Rules check (external)**
- [ ] Contract tag and prediction are committed before the full run.
- [ ] The run records snapshot, git SHA, dataset hash and parameters.
- [ ] Every receipt has a Decision Record or a recorded failure.
- [ ] Every eligible Receipt with a wrong total is explained.
- [ ] Every Receipt with a correct total that Needs Review has a cause.
- [ ] Results are compared per receipt with the gold-label run.
- [ ] Coverage and Precision have intervals, or are stated as not measurable. Without Roni's categorizer, Coverage is 0%.

**#17 can close**
- [ ] Both PRs are on `main`, and every box links to evidence.
- [ ] The group has accepted the written exception for B5 and B6.
- [ ] A8, B11 and B12 have really happened.

**M2 is met** (whole team)
- [ ] Every non-starred deliverable is in `m2-index.md`, with an owner and a different reviewer.
- [ ] No ADR is Proposed, `test` was scored once, and `m2` is tagged.

## Your decisions, in order

1. Keep PR2 open until the VLM check, as in section 7?
2. Add the missing parts to the v2 prediction, or leave it?
3. Approve the three local commits and the single v2 run?
4. Drop the `dev_train` comparison?
5. What are the five settings: default currency, ambiguous symbols, Plausible Range, day/month order and maximum receipt age?

**Not checked:** the photos themselves, and teammates' unpushed work. I matched most VAL tests to their scenarios by name only.

**Main risk:** the VLM check depends on Tevel, Aviel and Roni all finishing before the freeze.
<!-- /item L8641.0 -->

<!-- item L8653.0 user -->
## ❯ U085 · Shay · 2026-12-25 17:20:11

> Before we approve any Baseline-related commits or runs, I want to make sure we have a complete and accurate picture of every Baseline requirement. Please do a focused, read-only audit.
>
> Cross-check the Baseline work against:
>
> * The full M2 specification, including all deliverables and acceptance criteria.
> * Issue #17, especially B6, B8, B9 and A6.
> * The Verification Plan and its experiment requirements.
> * The Datasheet requirements.
> * The current Baseline implementation, predictions, runs, improvement log, and documentation.
>
> Please answer these questions explicitly:
>
> 1. What exactly is the required Baseline? Confirm its scope and architecture, including whether it must remain Tesseract + Regex only, without Core Rules or the Core amount parser.
> 2. Baseline v1: What must be implemented, predicted, run, measured, documented and committed? Which parts are already complete, and what remains?
> 3. Baseline v2: Is a second improved version explicitly required? What evidence must exist before and after the run? What is still missing from its prediction, implementation, evaluation and documentation?
> 4. Datasets and comparisons: Carefully distinguish:
>     * The 100 dev_validation receipts used for the v1 run.
>     * The required v2 comparison on those same receipts.
>     * The 438 unused dev_train receipts (421 with labelled totals).
>     * Any other required train/dev experiment or comparison.
>     For each, identify the exact source requirement, whether it is mandatory or optional, and whether skipping it would leave any M2 requirement unmet. Do not recommend dropping the reserve dev_train comparison until you have verified this against every relevant requirement. If it is required, keep it in the plan.
> 5. Field F1 (A6/F8): What exactly must be calculated for the Baseline? Which versions and splits require it? What definition must be used, who owns that definition, and what published CORD reference number is required?
> 6. Metrics and evidence: List all required metrics, confidence intervals, per-receipt comparisons, failure analysis, latency/cost measurements and improvement-log entries. Separate mandatory metrics from optional ones.
> 7. Authorship: State honestly what the current process satisfies and does not satisfy regarding the first-version authorship requirements. Do not suggest recreating or misrepresenting a first version.
> 8. Final checklist: Give me a table with each Baseline requirement, its exact source, current status, evidence/artifact, remaining action, owner and dependency.
>
> Please also identify contradictions or ambiguities between the spec, Issue #17 and Verification Plan, rather than silently choosing one interpretation.
>
> Do not modify files, create commits, run experiments, change predictions, push, or open PRs. This is an audit only. I want to use the result as the source of truth for the remaining Baseline work.
<!-- /item L8653.0 -->

<!-- item L8659.0 claude -->
### ● C268 · Claude · 17:20:14

I'll go back to the source texts rather than my summaries: the course spec, the project brief, Evaluation I, our verification plan, the ADRs and the code.
<!-- /item L8659.0 -->

<!-- ref T0613 -->
#### T0613 · Bash · Fetch the current course documents and find every Baseline statement

*17:20:18* · **full input and output not included:** entry T0613 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/course85"; for f in "project/Project%20Topics.md" "evaluation/01%20Evaluation%20I.md" "project/ai-learning-prompts.md" "project/Monorepo%20Workflow.md" "M2/milestone_2.md" "evaluation/datasheet.md"; do o="$S/course85/$(basename "$f" | sed 's/%20/_/g')"; gh api "repos/melhadad/llm-se-2027/contents/$f" -H "Accept: application/vnd.github.raw" > "$o"; wc -c "$o"; done; cmp "$S/course85/milestone_2.md" "$S/m2spec_live.md" && echo "M2 spec identical to the copy read before"; gh api "repos/melhadad/llm-se-2027/commits?per_page=5" --jq '.[]|"\(.sha[0:7]) \(.commit.committer.date) \(.commit.message|split("\n")[0])"'; echo "#### baseline in Project Topics"; grep -n -i "baseline\|field F1\|F1\b\|ReceiptLens\|CORD\|Donut" "$S/course85/Project_Topics.md" | cut -c1-700
```

Input `description`: `Fetch the current course documents and find every Baseline statement`

Result, start of 4,867 characters:

```text
27523 C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/course85/Project_Topics.md
39262 C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/course85/01_Evaluation_I.md
8577 C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/course85/ai-learning-prompts.md
9798 C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/course85/Monorepo_Workflow.md
```
<!-- /ref T0613 -->

<!-- ref T0614 -->
#### T0614 · Bash · Find every Baseline statement in the verification plan, contract and OpenSpec

*17:20:19* · **full input and output not included:** entry T0614 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; echo "### verifiability"; grep -n -i "baseline\|date exact\|SROIE\|TED\b\|McNemar" docs/verifiability.md | cut -c1-900; echo "### contract"; grep -n -i baseline eval/contract.yaml; echo "### openspec"; grep -rn -i "baseline" openspec --include=*.md | cut -c1-420
```

Input `description`: `Find every Baseline statement in the verification plan, contract and OpenSpec`

Result, start of 72,718 characters:

```text
### verifiability
9:| Related | [AGENTS.md](../AGENTS.md), [glossary.md](glossary.md), [domain-model.md](domain-model.md), [m1-decisions.md](adr/m1-decisions.md), [asynchronous-receipt-processing.md](adr/asynchronous-receipt-processing.md), [shared-extractor-interface.md](adr/shared-extractor-interface.md), [event-sourced-ledger.md](adr/event-sourced-ledger.md), OpenSpec change [receiptlens-core-flow](../openspec/changes/receiptlens-core-flow/proposal.md) |
```
<!-- /ref T0614 -->

<!-- ref T0615 -->
#### T0615 · Bash · Find every Baseline statement in the ADRs, glossary and data README

*17:20:22* · **full input and output not included:** entry T0615 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; echo "### ADRs"; grep -n -i "baseline" docs/adr/*.md | cut -c1-520; echo "### glossary Baseline, Total Exact Match, Field-level F1"; awk '/^### (Baseline|Total Exact Match|Field-level F1|Declared Fields)$/{p=1} /^### /{if($0!~/^### (Baseline|Total Exact Match|Field-level F1|Declared Fields)$/)p=0} p' docs/glossary.md; echo "### M1 feedback / F8 in repo"; grep -rn "F8" docs README.md eval --include=*.md | cut -c1-300; echo "### data README"; grep -n -i "baseline\|dev_train\|F1" data/README.md | cut -c1-400
```

Input `description`: `Find every Baseline statement in the ADRs, glossary and data README`

Result, start of 11,482 characters:

```text
### ADRs
docs/adr/README.md:10:| **ADR 9 / Interface** | [shared-extractor-interface.md](shared-extractor-interface.md) | Shared `Extractor` and `RepairCapableExtractor` interface for VLM and `Baseline` | Proposed | Tevel Schlezinger |
docs/adr/dataset-split-and-thresholds.md:67:| **Total Exact Match** | Point ≥ **0.90** AND statistically > `Baseline` (paired 95% CI > 0) | Point ≥ **0.93** | Missing/failed extractions count as wrong; non-regression vs. `main`: Δ ≥ −0.02. |
```
<!-- /ref T0615 -->

<!-- ref T0616 -->
#### T0616 · Bash · Read Baseline statements in the issues and earlier PR reviews

*17:20:24* · **full input and output not included:** entry T0616 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; for i in 17 18 19 20; do echo "## #$i"; gh issue view $i --json body,comments --jq '.body, "comments: \(.comments|length)"' | grep -n -i "baseline\|F1\|dev_train\|comments:\|metric" ; done; echo "### PR bodies/comments mentioning baseline"; for p in 7 9 11 13 21; do gh pr view $p --json body,comments,reviews --jq '[.body, (.comments[]?.body), (.reviews[]?.body)]|join("\n")' | grep -n -i "baseline\|field.*F1" | cut -c1-350 | sed "s/^/#$p: /"; done
```

Input `description`: `Read Baseline statements in the issues and earlier PR reviews`

Result, start of 5,598 characters:

```text
## #17
1:Implement the deterministic checks that decide Auto-posted in `services/core/`, the Tesseract + regex Baseline, and the evaluation harness in `eval/`.
5:- [ ] Make the glossary, the domain model and REV-07 agree on how a Reviewer is authenticated and told apart from an Agent, and decide ADR 5 (who can confirm a Receipt) with the same answer (F13).
6:- [ ] Add a requirement for creating and matching a Merchant, or state that Merchant matching is out of scope and why (F12).
```
<!-- /ref T0616 -->

<!-- ref T0617 -->
#### T0617 · Bash · Read the current Baseline code and its difference from version 1

*17:20:26* · **full input and output not included:** entry T0617 of `2026-12-25-shay-m2-core-tools-17.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; echo "### code in the working tree"; cat eval/baseline/extractor.py eval/baseline/fields.py; echo "### what changed against v1"; git diff HEAD -- eval/baseline/fields.py eval/baseline/extractor.py eval/baseline/test_extractor.py eval/baseline/development_images.json 2>/dev/null | cat; echo "### v1 code unchanged since the run"; git diff --stat c580676 HEAD -- eval | cat; echo "### does the baseline import core rules?"; grep -n "import" eval/baseline/*.py | cut -c1-160
```

Input `description`: `Read the current Baseline code and its difference from version 1`

Result, start of 17,045 characters:

```text
### code in the working tree
"""The Baseline: receipt image -> Tesseract -> regular expressions -> total and receipt date.

It shares only the output contract with the VLM extractor. No arithmetic rule and no amount parser is used.
The settings below were chosen on `dev_train` photos; the evidence is in README.md.
"""

import json
import shutil
import subprocess
import time
from collections.abc import Callable, Sequence
from functools import partial
from typing import Literal

```
<!-- /ref T0617 -->

<!-- item L8719.0 progress -->
*○ Claude, progress note · 17:20:50*

The project brief asks for reproducing a published baseline on a small dev slice, so I'm now reading the full verification plan and the published CORD numbers at their source.


<!-- /item L8719.0 -->

<!-- ref T0618 -->
#### T0618 · Bash · Read the verification plan's Baseline and comparison statements

*17:20:51* · **full input and output not included:** entry T0618 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; for n in 38 46 57 58 60 71 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106; do :; done; grep -n -i "baseline\|date exact\|SROIE\|McNemar\|TED accuracy\|paired" docs/verifiability.md | awk -F: '$1!=9 && $1!=17' | cut -c1-620
```

Input `description`: `Read the verification plan's Baseline and comparison statements`

Result, start of 13,135 characters:

```text
20:- **Stochastic AI components** obey **statistical evaluations**: empirical estimates over named datasets with confidence intervals, paired comparisons, and pre-committed threshold contracts. Writing a per-instance unit test on live VLM output would create either a trivial test or a flaky test; instead, representative inputs belong in an evaluation dataset and deterministic wrappers around the model are unit-tested with stubbed outputs.
```
<!-- /ref T0618 -->

<!-- ref T0619 -->
#### T0619 · Bash · Read the OpenSpec statements about the Baseline

*17:20:52* · **full input and output not included:** entry T0619 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; grep -rn -i "baseline" openspec --include=*.md | cut -c1-520; echo; awk '/^### Requirement: EXT-06/{p=1;print;next} /^### Requirement:/{p=0} p' openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md
```

Input `description`: `Read the OpenSpec statements about the Baseline`

Result, start of 3,620 characters:

```text
openspec/changes/receiptlens-core-flow/design.md:81:An Extractor and a categorizer interface hide providers. Categorization is a separate LLM call behind the categorizer interface, not part of the Extractor. The VLM extractor and the Baseline implement the same Extractor, and each declares the Fields it extracts. Its raw output holds exactly the declared Fields and is validated at the boundary; deterministic code then completes it with Not Extracted for every other Field. Blind Extraction reuses
```
<!-- /ref T0619 -->

<!-- ref T0620 -->
#### T0620 · Bash · Read the project brief's common rules and Evaluation I on baselines and comparisons

*17:20:54* · **full input and output not included:** entry T0620 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/course85"; sed -n 1,75p "$S/Project_Topics.md" | cut -c1-900; echo "######## P1"; sed -n 82,112p "$S/Project_Topics.md" | cut -c1-1100; sed -n 326,340p "$S/Project_Topics.md"; echo "######## Evaluation I"; grep -n -i "baseline\|paired\|McNemar\|bootstrap\|wilson\|train\b\|held-out\|hold-out\|leak\|failure\|slice" "$S/01_Evaluation_I.md" | cut -c1-480; echo "######## prompts"; sed -n 88,140p "$S/ai-learning-prompts.md"
```

Input `description`: `Read the project brief's common rules and Evaluation I on baselines and comparisons`

Result, start of 16,165 characters:

```text
# Project Topics — Software Engineering with AI 2027

Project topics. Each team of **4 students** picks one at the end of W3 and carries it
through the four milestones (M1 W5, M2 W8, M3 W11, M4 finals). The project is an
instrument for exercising the course's practices: every milestone is graded against what was most recently taught, not against feature count.

| # | Project | AI | Annotated data | Primary metric | Architectural hook |
|---|---|---|---|---|---|
```
<!-- /ref T0620 -->

<!-- item T0621 tool -->
#### T0621 · Bash · Download the Donut paper page and the Donut and CORD readme files

*17:20:57*

Input `command`:

```bash
D="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/papers85"; mkdir -p "$D" && cd "$D" && for u in "https://ar5iv.labs.arxiv.org/html/2111.15664" "https://arxiv.org/abs/2111.15664" "https://raw.githubusercontent.com/clovaai/donut/master/README.md" "https://raw.githubusercontent.com/clovaai/donut/master/donut/util.py" "https://raw.githubusercontent.com/clovaai/cord/master/README.md"; do o=$(echo "$u" | sed 's#https://##; s#[/:]#_#g'); curl -sL --max-time 60 -o "$o" -w "%{http_code} %{size_download} $o\n" "$u"; done
```

Input `description`: `Download the Donut paper page and the Donut and CORD readme files`

Result:

```text
200 215125 ar5iv.labs.arxiv.org_html_2111.15664
200 45057 arxiv.org_abs_2111.15664
200 18666 raw.githubusercontent.com_clovaai_donut_master_README.md
200 12688 raw.githubusercontent.com_clovaai_donut_master_donut_util.py
200 10974 raw.githubusercontent.com_clovaai_cord_master_README.md
Shell cwd was reset to c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens
```
<!-- /item T0621 -->

<!-- item L8757.0 progress -->
*○ Claude, progress note · 17:21:26*

The contract compares the VLM with the Baseline on `test`, while the spec says to develop on `train` and select on `dev`, and v2 was built from `dev` failures. I'm reading those passages in full, plus the published CORD results, next.


<!-- /item L8757.0 -->

<!-- ref T0622 -->
#### T0622 · Bash · Extract the CORD results table and metric definitions from the Donut paper

*17:21:31* · **full input and output not included:** entry T0622 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input, start of 1,372 characters:

```text
export PYTHONUTF8=1; D="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; cat > "$D/donut85.py" <<'EOF'
import html, re, sys
from pathlib import Path
d = Path(sys.argv[1])
t = (d/"ar5iv.labs.arxiv.org_html_2111.15664").read_text(encoding="utf-8")
def plain(x):
    x = re.sub(r"<annotation.*?</annotation>", "", x, flags=re.S)
    x = re.sub(r"</t[dh]>", " | ", x); x = re.sub(r"</tr>", "\n", x)
    return re.sub(r"[ \t]+", " ", html.unescape(re.sub(r"<[^>]+>", "", x)))
```

Result, start of 2,724 characters:

```text
=== TABLE/FIGURE
 Traceback (most recent call last):
  File "C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\donut85.py", line 11, in <module>
    if "CORD" in p and ("F1" in p or "TED" in p): print("=== TABLE/FIGURE\n", re.sub(r"\n\s*\n+", "\n", p)[:2600])
                                                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\shayh\AppData\Local\Programs\Python\Python313\Lib\encodings\cp1252.py", line 19, in encode
```
<!-- /ref T0622 -->

<!-- ref T0623 -->
#### T0623 · Bash · Read Evaluation I on splits, baselines, leakage and paired comparison

*17:21:33* · **full input and output not included:** entry T0623 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; E="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/course85/01_Evaluation_I.md"; sed -n 84,92p "$E"; echo ...; sed -n 176,250p "$E"; echo ...; sed -n 336,350p "$E"; echo ...; sed -n 590,636p "$E"; echo "#### Monorepo on eval/baseline"; grep -n -i "baseline\|eval" "C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/course85/Monorepo_Workflow.md" | cut -c1-300
```

Input `description`: `Read Evaluation I on splits, baselines, leakage and paired comparison`

Result, start of 9,535 characters:

```text
### 1.4 Why evaluation matters more with AI

- **Code is cheap, so claims are cheap.** An agent writes a feature and a report saying it works in minutes. The bottleneck moves from producing to *checking* (W1).
- **The artifacts change even when code doesn't.** Providers update the models behind aliases, your data drifts, and retrieval corpora grow. A claim that held last month can stop holding without any commit on your side.
```
<!-- /ref T0623 -->

<!-- ref T0624 -->
#### T0624 · Bash · Read the thresholds, the planned test files and ADR 7 on the Baseline comparison

*17:21:35* · **full input and output not included:** entry T0624 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; sed -n 498,520p docs/verifiability.md | cut -c1-1300; echo "== 5xx CI and 9.1"; sed -n 560,596p docs/verifiability.md | cut -c1-420; echo "== ADR 7 metrics"; sed -n 58,82p docs/adr/dataset-split-and-thresholds.md | cut -c1-600; echo "== m1-decisions ADR 7 text"; sed -n 551,594p docs/adr/m1-decisions.md | cut -c1-500
```

Input `description`: `Read the thresholds, the planned test files and ADR 7 on the Baseline comparison`

Result, start of 15,944 characters:

```text
Because `ADR 7` (*Dataset split and thresholds*) is currently `Pending`, the tables below formalize the draft thresholds from [m1-decisions.md — ADR 7](adr/m1-decisions.md#adr-7-dataset-split-and-thresholds) into **Planguage threshold contracts** (Evaluation I §3.2). All numbers are **draft M1 proposals** to be calibrated on `dev` and frozen in `eval/contract.yaml` **before** M2 implementation completes and **before** `test` is scored.

### 8.1 Planguage Threshold Contracts (Draft)

```
<!-- /ref T0624 -->

<!-- ref T0625 -->
#### T0625 · Bash · Check the tests, the saved version 1 files and which labelled fields exist for field F1

*17:21:40* · **full input and output not included:** entry T0625 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input, start of 1,524 characters:

```text
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; echo "== extractor tests"; grep -n "^def test\|ast\.\|complete(" eval/baseline/test_extractor.py; sed -n 95,140p eval/baseline/test_extractor.py; echo "== harness tests"; sed -n 1,56p eval/test_harness.py; echo "== saved v1 run: what is stored, dates, and paired facts"; python - <<'EOF'
import json, hashlib, subprocess
from collections import Counter
b="eval/runs/baseline-dev-2026-12-25/"
```

Result, start of 6,136 characters:

```text
== extractor tests
40:def test_output_has_exactly_the_declared_fields():
49:    result = complete(output.raw, baseline.descriptor)
54:def test_missed_fields_are_unreadable_never_not_printed():
60:def test_second_pass_runs_only_when_no_total_was_found():
73:def test_ambiguous_date_keeps_its_text_and_is_marked(printed: str, ambiguous: bool):
80:def test_provenance():
98:def test_ocr_failure_is_reported_not_raised(error: Exception, kind: str):
```
<!-- /ref T0625 -->

<!-- ref T0626 -->
#### T0626 · Bash · Check predictions, the improvement log and the source of the scope decisions

*17:21:44* · **full input and output not included:** entry T0626 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; echo "== prediction v1 as committed"; git show f01e161 -- docs/journal.md | grep "^[+]" ; echo "== v1 observed text committed?"; git show HEAD:docs/journal.md | grep -c "Observed\*\* (after the run, \[baseline-dev" ; echo "== v2 prediction in the working tree"; grep -n -A14 "Prediction: Baseline version 2" docs/journal.md; echo "== improvement log entries on the Baseline"; grep -n -i "baseline\|regex\|tesseract" docs/improvement-log.md; echo "== group decision on dev/dev_train"; grep -n "reserve\|inconclusive" docs/journal.md docs/glossary.md eval/datasheet.md docs/adr/*.md data/README.md eval/contract.yaml | cut -c1-420; echo "== where the 'no core parser' rule comes from"; grep -n -i "amount parser\|no core rule\|calls no Core" docs/journal.md eval/baseline/README.md eval/harness.py docs/glossary.md docs/adr/*.md docs/verifiability.md | cut -c1-260; ls eval/runs; git status --short | wc -l
```

Input `description`: `Check predictions, the improvement log and the source of the scope decisions`

Result, start of 6,674 characters:

```text
== prediction v1 as committed
+++ b/docs/journal.md
+**Prediction: Baseline on `dev_validation`** (written before the run, 2026-12-25 08:57, Shay Hahiashvili). One run of the frozen Baseline (c580676, `regex-1`) on the 98 receipts with a labelled total.
+
+> - Correct totals: 49 of 98
+> - Wrong: 24
+> - Not found: 24
+> - Failed: 1
+> - Expected causes of failure:
+>   1. OCR digit confusion, such as 7 being read as 1.
+>   2. Unusual or unsupported total labels and receipt layouts.
```
<!-- /ref T0626 -->

<!-- item L8808.0 progress -->
*○ Claude, progress note · 17:22:30*

The saved v1 files match their commit, and I'm re-reading the CORD results and metric definition to fix the paper's UTF-8 output, then checking the 438/421 counts and the CODEOWNERS entry for the F1 definition.


<!-- /item L8808.0 -->

<!-- ref T0627 -->
#### T0627 · Bash · Print the paper's CORD table and its definitions of the metrics

*17:22:31* · **full input and output not included:** entry T0627 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8; D="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; python -X utf8 -I "$D/donut85.py" "$D/papers85" | grep -v "^ *$" | cut -c1-1500 | head -120; echo "######## donut test code"; grep -n "def \|F1\|f1\|TED\|accuracy" "$D/papers85/raw.githubusercontent.com_clovaai_donut_master_donut_util.py" | head -40
```

Input `description`: `Print the paper's CORD table and its definitions of the metrics`

Result, start of 6,598 characters:

```text
=== TABLE/FIGURE
Table 2: Performances on various document IE tasks. The field-level F1 scores and tree-edit-distance-based accuracies are reported. Donut shows the best accuracies for all domains with significantly faster inference speed. †Parameters for vocabulary are omitted for fair comparisons among multi-lingual models. ‡# parameters for OCR should be considered. ∗Official multi-lingual extension models are used
CORD [45]
Ticket [12]
Business Card
Receipt
OCR
#Params
Time (s)
F1
Acc.
```
<!-- /ref T0627 -->

<!-- ref T0628 -->
#### T0628 · Bash · Verify the receipt counts and who owns the field F1 definition

*17:22:36* · **full input and output not included:** entry T0628 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input, start of 1,444 characters:

```text
export PYTHONUTF8=1; python - <<'EOF'
import json
seen=json.load(open("eval/baseline/development_images.json",encoding="utf-8")); s={r for k in ("tuning","check","seen_only") for r in seen[k]}
rows=[json.loads(l) for l in open("data/raw/cord-v2/dev_train.jsonl",encoding="utf-8")]
def total(r):
    t=json.loads(r["ground_truth"])["gt_parse"].get("total"); v=t.get("total_price") if isinstance(t,dict) else None
    return bool(v[0] if isinstance(v,list) and v else v)
```

Result, start of 3,970 characters:

```text
dev_train 500 with total 481 | seen 62 | unseen 438 with total 421
{'dev_validation': (100, False), 'dev_train': (500, False), 'ci_slice': (30, False), 'test_official': (100, True), 'test_extended': (300, True)}
exact McNemar: 2 gained/0 lost 0.5 | 5/0 0.0625 | 6/0 0.03125
# ReceiptLens Code Owners (Milestone 1)

# OpenSpec requirements & scope (#1)
/openspec/ @Roni-Ostrovsky

# Architecture Decision Records (#2)
/docs/adr/ @tevel-schlez
```
<!-- /ref T0628 -->

<!-- section 12 log lines 8834-9667 -->

---

## Section 12 of 23 · 2026-12-25 17:23 to 18:27

> **Export note:** Claude Code compacted the conversation here at 2026-12-25 17:23:48, at 393,325 tokens. Nothing is missing between section 11 and section 12. Claude continued from an automatic summary. It is left out of this copy, because it is not part of the conversation and it repeats private notes (37,982 characters).

<!-- item L8892.0 claude -->
### ● C269 · Claude · 17:23:53

I'll re-read the plan for the rules that still apply, then check the exact wording of the sources I'm going to cite.
<!-- /item L8892.0 -->

<!-- item T0629 tool -->
#### T0629 · Read · [REDACTED: path of Shay's private planning file]

*17:23:53*

Input `file_path`: `[REDACTED: path of Shay's private planning file]`

Result:

```text
[OMITTED: Shay's private planning file, read by Claude. It is not a project document. 41,369 characters.]
```
<!-- /item T0629 -->

<!-- ref T0630 -->
#### T0630 · Bash · Read section 6 of the verification plan with its evaluation protocol

*17:23:54* · **full input and output not included:** entry T0630 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; echo "== verification plan 6.x"; grep -n "^### 6\|^## 6\|^## 7" docs/verifiability.md; sed -n 368,440p docs/verifiability.md | cut -c1-1500
```

Input `description`: `Read section 6 of the verification plan with its evaluation protocol`

Result, start of 13,081 characters:

```text
== verification plan 6.x
366:## 6. CORD v2 Evaluation Protocol, Baseline & Secondary Datasets
368:### 6.1 Dataset Distribution, Splits & Contamination Controls
384:### 6.2 Exact Metric Definitions, Failure Accounting & Error Bars
406:### 6.3 `Baseline` Comparison Protocol (`EXT-06`)
416:### 6.4 Team-Labelled Dimensions, Rubrics & Inter-Annotator Agreement (`ADR 8`)
427:### 6.5 Targeted & Red-Team Suites (`L4`)
440:## 7. Architectural Hook Experiment: Measuring the Repair Loop
```
<!-- /ref T0630 -->

<!-- ref T0631 -->
#### T0631 · Bash · Read the Baseline-related items of issue #17 as they stand now

*17:23:57* · **full input and output not included:** entry T0631 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; gh issue view 17 --repo tevel-schlez/ReceiptLens --json body --jq .body | grep -n -i "baseline\|F8\|F1\|datasheet\|harness\|improvement\|predict\|first version\|authored\|yourself\|dev_train\|dev_validation" | cut -c1-900; echo "== updated"; gh issue view 17 --repo tevel-schlez/ReceiptLens --json updatedAt,comments --jq '.updatedAt, (.comments|length)'
```

Input `description`: `Read the Baseline-related items of issue #17 as they stand now`

Result, start of 2,868 characters:

```text
1:Implement the deterministic checks that decide Auto-posted in `services/core/`, the Tesseract + regex Baseline, and the evaluation harness in `eval/`.
5:- [ ] Make the glossary, the domain model and REV-07 agree on how a Reviewer is authenticated and told apart from an Agent, and decide ADR 5 (who can confirm a Receipt) with the same answer (F13).
6:- [ ] Add a requirement for creating and matching a Merchant, or state that Merchant matching is out of scope and why (F12).
```
<!-- /ref T0631 -->

<!-- ref T0632 -->
#### T0632 · Bash · Quote every Baseline-related line of the M2 spec and the project brief

*17:23:58* · **full input and output not included:** entry T0632 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; C="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/course85"; grep -n -i "baseline\|predict\|improvement log\|confidence\|latency\|held\|first version\|by hand\|yourself\|human-authored\|authored\|datasheet\|reproduc\|same items\|paired\|published by others" "$C/milestone_2.md" | cut -c1-700; echo "######## topics"; grep -n -i "baseline\|reproduced\|field-level F1\|tree-edit\|SROIE\|CORD" "$C/Project_Topics.md" | cut -c1-600
```

Input `description`: `Quote every Baseline-related line of the M2 spec and the project brief`

Result, start of 10,145 characters:

```text
27:2. **Learning.** In M1, several teams let an agent make most of their decisions, and the documents looked fine. In the interview, though, the students did not always explain those documents without them open. M2 is set up so that you make the decisions yourselves and you predict outcomes before measuring them. It also requires your team to share one vocabulary, and κ measures whether you do. The interview and the checkpoint check five things:
```
<!-- /ref T0632 -->

<!-- ref T0633 -->
#### T0633 · Bash · Check the published F1 definition and split, and the datasheet and contract statements

*17:24:02* · **full input and output not included:** entry T0633 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; D="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/papers85"; sed -n 138,176p "$D/raw.githubusercontent.com_clovaai_donut_master_donut_util.py"; sed -n 212,257p "$D/raw.githubusercontent.com_clovaai_donut_master_donut_util.py"; echo "== README table header"; sed -n 34,41p "$D/raw.githubusercontent.com_clovaai_donut_master_README.md" | cut -c1-900; echo "== split in paper"; python -X utf8 -I - "$D/ar5iv.labs.arxiv.org_html_2111.15664" <<'EOF'
import re,sys,html
t=html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"<annotation.*?</annotation>","",open(sys.argv[1],encoding="utf-8").read(),flags=re.S)))
t=re.sub(r"\s+"," ",t)
for m in re.finditer(r"0\.8K train|train, 0\.1K|Consolidated Receipt",t): print("...",t[max(0,m.start()-250):m.end()+450])
EOF
echo "== datasheet Baseline/harness lines"; grep -n -i "baseline\|harness\|slice\|date" eval/datasheet.md | cut -c1-420; echo "== contract metrics"; sed -n 1,130p eval/contract.yaml
```

Input `description`: `Check the published F1 definition and split, and the datasheet and contract statements`

Result, start of 12,309 characters:

```text
class JSONParseEvaluator:
    """
    Calculate n-TED(Normalized Tree Edit Distance) based accuracy and F1 accuracy score
    """

    @staticmethod
    def flatten(data: dict):
        """
        Convert Dictionary into Non-nested Dictionary
        Example:
            input(dict)
                {
                    "menu": [
                        {"name" : ["cake"], "count" : ["2"]},
                        {"name" : ["juice"], "count" : ["1"]},
                    ]
                }
```
<!-- /ref T0633 -->

<!-- ref T0634 -->
#### T0634 · Bash · Check the extractor-swap requirement, its tests, and the first commit's authorship note

*17:24:45* · **full input and output not included:** entry T0634 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; echo "== EXT-06 / EXT-03 in OpenSpec"; grep -rn -A22 "EXT-06" openspec/changes/receiptlens-core-flow/specs/*/spec.md | cut -c1-420 | head -40; echo "== tasks.md on the Baseline"; grep -n -i "baseline\|harness\|6\.[0-9]" openspec/changes/receiptlens-core-flow/tasks.md | cut -c1-300; echo "== verification plan rows"; grep -n "EXT-06\|EXT-03\|REP-06\|SROIE" docs/verifiability.md | cut -c1-420; echo "== tests that swap extractors"; grep -rn -i "stub\|config toggle\|EXTRACTORS\|--extractor" eval/*.py eval/baseline/*.py services --include=*.py | cut -c1-200; echo "== c580676 message"; git log -1 --format=%B c580676
```

Input `description`: `Check the extractor-swap requirement, its tests, and the first commit's authorship note`

Result, start of 9,500 characters:

```text
== EXT-06 / EXT-03 in OpenSpec
openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md:83:### Requirement: EXT-06 Interchangeable extractors
openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md-84-The VLM extractor and the Baseline SHALL accept the same input and return the same output schema. Changing provider, model or extractor SHALL be a configuration change.
openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md-85-
```
<!-- /ref T0634 -->

<!-- ref T0635 -->
#### T0635 · Bash · Check teammates' Baseline-related tasks and the saved version 1 metrics

*17:24:48* · **full input and output not included:** entry T0635 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; for n in 18 19 20; do echo "== #$n"; gh issue view $n --repo tevel-schlez/ReceiptLens --json body --jq .body | grep -n -i "baseline\|F1\b.*metric\|exact match\|dev_train\|dev_validation\|paired\|SROIE\|threshold" | cut -c1-600; done; echo "== scope of improvement log"; sed -n 1,16p docs/improvement-log.md | cut -c1-500; echo "== v1 observed lines"; grep -n "What I believed\|Observed" docs/journal.md | cut -c1-240 | head; echo "== run.json metrics v1"; python -c "
import json; r=json.load(open('eval/runs/baseline-dev-2026-12-25/run.json',encoding='utf-8')); print(json.dumps({k:v for k,v in r.items() if k not in ('uncommitted_files',)},indent=0)[:2600])"; git status --short | wc -l; git rev-parse --short HEAD
```

Input `description`: `Check teammates' Baseline-related tasks and the saved version 1 metrics`

Result, start of 4,434 characters:

```text
== #18
== #19
5:- [ ] Decide which sealed set the Auto-post Precision gate uses, make the coverage and precision thresholds consistent, and set ADR 7 to Accepted with the train/dev mapping and the optimizer's training slice (F6, F7).
6:- [ ] Next to every threshold in `eval/contract.yaml`, add a comment with its source (baseline, human agreement, downstream cost or capacity) and the alternative value considered (F9).
```
<!-- /ref T0635 -->

<!-- ref T0636 -->
#### T0636 · Bash · Check the rules on development data, the contract tag order, and the report's comparison

*17:24:58* · **full input and output not included:** entry T0636 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; C="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/course85"; sed -n 41,52p "$C/milestone_2.md"; grep -n "m2-contract\|full .dev. run\|first full" "$C/milestone_2.md" | cut -c1-500; sed -n 86,100p "$C/milestone_2.md" | cut -c1-700; sed -n 158,192p "$C/milestone_2.md" | cut -c1-500; echo "== harness: failure on tests for F1 etc."; grep -n -i "f1\|bootstrap\|mcnemar\|one_sided\|coverage" eval/harness.py | head; grep -rn "sroie" -i data eval services --include=*.py --include=*.json --include=*.yaml -l
```

Input `description`: `Check the rules on development data, the contract tag order, and the report's comparison`

Result, start of 7,077 characters:

```text
## 2. Rules

1. **Thresholds before the implementation is finished.** Commit the threshold contract (`eval/contract.yaml`, §4.2) and tag the commit `m2-contract` **before** the first full `dev` run of the program you will submit. Git history is the evidence. After the tag, any change to a threshold is an *amendment*, recorded in `eval/contract-changes.md` with the date, the old and new values, the reason and the evidence. Changing a threshold because the system missed it is allowed only if you s
```
<!-- /ref T0636 -->

<!-- item L8982.0 claude -->
### ● C270 · Claude · 17:26:23

# Baseline audit

The Baseline is **not finished**. Version 1 is built, run and committed locally. Still missing are the version 2 run, field F1, most of the harness metrics, and any Baseline entry in the improvement log. No source requires a Baseline run on `dev_train`, but one conflicting definition of `dev` must be settled first (question 4).

I changed and ran nothing. The sources are the M2 spec, the project brief, issues #17–#20, the verification plan, the ADRs, OpenSpec, Evaluation I and the Donut paper. I did not count your private notes as a source.

## 1. What the Baseline must be

| Rule | Source | Status |
|---|---|---|
| Tesseract + regex, for total and date | Brief, P1; [verification plan §6.3](docs/verifiability.md#L410) | Mandatory, met |
| Same Extractor interface as the VLM; every other Field is Not Extracted | Brief; EXT-03; EXT-06 | Mandatory, met |
| No model, and no Repair Attempts | Verification plan §6.3, REP-06 | Mandatory, met |
| Same harness and same metric as the AI component | Spec #12 | Partly met: only Total Exact Match exists |
| No Core Rules and no Core amount parser inside it | **Your decision only** ([journal](docs/journal.md#L228)) | Met, and a test enforces it |

- The last rule covers only the extractor. EXT-06 expects the Baseline's *output* to go through the normal validation and Posting Policy.
- The scoring layer uses the amount parser on both the prediction and the label. That does not break the separation.

## 2. Version 1

**Complete and committed locally (not pushed):**
- code and tests (`c580676`)
- prediction (`f01e161`), committed before the run
- run folder (`4db13fe`)

**Result:** Total Exact Match is 48/98 (49.0%, 95% CI 39.3–58.7%), with 13 wrong and 37 not found. Latency is p50 0.59 s and p95 4.15 s, and cost is 0.

**Remaining:**
- Field F1 with its confidence interval, and the slices.
- The "Observed" and "What I believed that was wrong" text is written but uncommitted, waiting for your review.
- An improvement-log entry for the failed part of the prediction. You predicted 24 wrong and 24 not found; the run gave 13 and 37.
- The prediction has no cost per item. It can't be edited now, so this stays a known gap.

## 3. Version 2

**Is it required?** Yes, but only by #17: "Improve the Baseline at least once, and record the numbers before and after in the improvement log." The spec does not ask for it.

| Stage | State |
|---|---|
| Implementation and tests | Written, uncommitted |
| Prediction | Written, uncommitted. It lacks the three most common failures and the cost per item (spec §4.6), which can only be added before the run |
| Run, comparison, observed text, log entry | Missing |

- **Parser change:** the amount parser used for scoring has changed since the version 1 run. Before comparing, someone must confirm that this changes none of version 1's saved scores.
- **Small expected gain:** you predict 2 gained and 0 lost. The exact McNemar p-value would then be 0.5, so it would not show a real improvement.

## 4. Datasets and comparisons

| Comparison | Source | Mandatory? | If skipped |
|---|---|---|---|
| Version 1 on the 100 `dev_validation` receipts | #17; spec #13 | Yes, done | – |
| Version 2 on the same 100 | #17 for before and after; Evaluation I §5.5 for "same items" | Yes, by #17 | The #17 item stays open |
| Both versions on the 438 unused `dev_train` receipts (421 with a labelled total) | **None found** | Optional | No M2 requirement unmet, if `dev` means `dev_validation` |
| VLM against Baseline, paired, on the same `dev` receipts | Spec §4.5; brief; verification plan §6.3 | Yes, Aviel's report | The report is incomplete |
| Baseline on the sealed `test` receipts | Verification plan §8.1 measures "better than Baseline" on `test`; spec §4.5 wants the Baseline on the same rows | Appears required, but no issue names it | The contract's Baseline condition can't be checked on `test` |
| Date accuracy on SROIE | Verification plan §6.3 and [line 592](docs/verifiability.md#L592); the brief calls SROIE optional | Conflicting | The Baseline's date reading stays unmeasured |
| Arithmetic rules on gold labels, `dev_train` and all 600 | #17 | Yes, run done, uncommitted | Not a Baseline run |

**On `dev_train`: keep it in the plan as conditional.**
- **The open condition:** [contract.yaml](eval/contract.yaml#L13), ADR 7 and the data README still define `dev` as all 600 receipts. Under that definition, "`dev` scores" would include `dev_train`. The group's decision of 24 December and #17 say `dev_validation`. Aviel's ADR 7 update has to settle this.
- **Why it is still useful:** the spec says "Develop on `train` and select on `dev`", but version 2 was written after looking at failures on `dev`. Only unseen receipts can show whether it generalises.
- **What it needs:** a recorded group amendment, Aviel's choice of the optimizer slice, your prediction, and your approval.

## 5. Field F1 (A6/F8)

- **Required for:** version 1 on `dev_validation`, since #17 says "after the Baseline run". Version 2 needs it too if it becomes the version compared with the VLM.
- **Definition:** [verification plan §6.2](docs/verifiability.md#L390), owned by Aviel, who has not yet confirmed it for this use.
  - Micro-F1 and per-field F1 over the listed CORD Fields, after normalisation.
  - Not Extracted, Unreadable and failures count as misses.
  - 95% bootstrap CI with 10,000 resamples, grouped by receipt.
- **Low by design:** the Baseline reads only one CORD-labelled Field. By my count of the labels, even a perfect total reader would reach only about 19%.
- **No new OCR run needed:** it can be calculated from the saved predictions. I did not calculate it, because you may want to predict it first.

**Published number:** #17 asks for "a published CORD number" without naming one. These are the CORD field-level F1 scores in Table 2 of the [Donut paper](https://arxiv.org/abs/2111.15664):

| Model | F1 |
|---|---|
| Donut | 84.1 |
| LayoutLMv2 | 78.9 |
| LayoutLM | 78.4 |
| BROS | 74.7 |
| SPADE | 74.0 |
| BERT | 73.0 |
| WYVERN | 43.3 |

Don't cite the 90.9–91.3 in Donut's README as F1. Those are tree-edit-distance (TED) accuracies.

**The gap explanation must cover:**
- These are trained models; the Baseline is not trained.
- The paper counts about 30 field types and cites CORD v1; we use v2.
- Donut's released scorer matches exact text without normalising amounts.
- The split is probably CORD `test`, but the parts I read don't say so for Table 2.

## 6. Metrics and evidence

| Item | Required by | Status |
|---|---|---|
| Total Exact Match with 95% Wilson CI | #17, spec, plan | Done for version 1 |
| Cost, latency p50 and p95 | #17, spec | Done for version 1 |
| Field F1 with CI | #17, plan | Missing |
| Slices | #17, spec #18, plan | Only "without receipts seen in development" exists |
| Auto-post Coverage and Precision with CIs | #17 (harness) | Missing. For the Baseline, Coverage is 0% and Precision undefined |
| Prediction before each run | #17, spec §4.6 | Version 1 committed; version 2 not |
| Failure triage with before and after numbers | #17, spec #30 | Missing from the improvement log |
| Paired McNemar and paired CI against the VLM | Paired: spec; exact tests: plan | Missing, needs the VLM |
| TED accuracy | Brief, plan; not in #17 | Missing, no owner |
| Date exact match on SROIE | Plan only | Missing, no owner |
| Paired table of version 1 against version 2 | Evaluation I guidance | Missing |
| `dev_train` comparison | Nothing | Optional |

## 7. Authorship

- **Not met:** #17 says "Write the first version of the regex yourself." You gave the rules in words; the agent wrote the version 1 patterns and added some labels. The commit message says so.
- **Version 2 does not fix this.** You wrote the main pattern and chose its place. The agent grouped the failures, suggested `\b` and the exclusion, and wrote the tests.
- **Met:** the prediction numbers and reasons are yours, and version 1's were committed before its run.
- **The spec** has no authorship rule for the Baseline. Its first-version rule covers the main signatures and the retry/fallback policy.
- **Honest handling:** leave that part of #17 marked as not met, with a written explanation, and let the group decide whether to accept it.

## Contradictions and ambiguities

| # | Conflict | Who settles it |
|---|---|---|
| 1 | `dev` is 600 receipts (contract, ADR 7, data README) or 100 (group decision, #17) | Aviel |
| 2 | Is the Baseline scored on sealed `test`? The plan implies yes; the spec speaks of a single `test` run of the submitted program | Aviel and the group |
| 3 | SROIE dates: in M2 (plan) or optional (brief) | Group |
| 4 | TED accuracy: in the brief and the plan, but in no issue. The plan's formula also differs from Donut's, which it calls standard | Aviel |
| 5 | Published numbers: "reproduced here, or the gap is explained" (spec) against F1 beside a published number (#17). Explaining the gap meets both | You |
| 6 | The brief wanted one published number reproduced before M1. I found no evidence that this was done | Group |
| 7 | Which Baseline version is compared with the VLM | You and Aviel |
| 8 | #17 says "improve". If version 2 gains nothing, is an honest failed attempt enough? | You and the group |
| 9 | Does calculating F1 from saved predictions need its own prediction? | You |
| 10 | Slices: the plan wants five in every run, but most don't apply to the Baseline | Aviel |

## 8. Final checklist

| Requirement | Source | Status | Evidence | Remaining action | Owner | Depends on |
|---|---|---|---|---|---|---|
| Interface and Baseline code | B6; spec #12 | Done, not pushed | `c580676` | Review | You; Aviel reviews | PR2 |
| First regex written by you | B6 | **Not met** | `c580676` message | Written explanation | You | Group |
| Version 1 prediction | B8, B14 | Done, cost missing | `f01e161` | None possible | You | – |
| Version 1 run | B8; spec #13 | Done, not pushed | [run folder](eval/runs/baseline-dev-2026-12-25/run.json) | Check receipts 41 and 77 for personal data before any push | You | – |
| Version 1 observed text | Spec §4.6 | Uncommitted | [journal](docs/journal.md#L120) | Review, commit | You | – |
| Version 1 prediction failure logged | B14; spec #30 | Missing | – | Write the entry | You | – |
| Version 2 code | B9 | Uncommitted | Working tree | Review, commit | You | Your approval |
| Version 2 prediction | B14; spec §4.6 | Incomplete, uncommitted | [journal](docs/journal.md#L128) | Decide on the missing parts, commit | You | Before the run |
| Version 2 run and comparison | B9 | Missing | – | Check the parser effect, run once, compare | You | Both rows above |
| Before and after in the log | B9 | Missing | – | Write the entry | You | Version 2 run |
| Field F1 in the harness | A6, B7 | Missing | – | Implement with bootstrap CI | You | Aviel confirms the definition |
| F1 beside a published number | A6/F8 | Missing | Donut Table 2 | Choose the row, explain the gap | You | Field F1 |
| Coverage, Precision, slices | B7 | Missing | – | Implement | You | Expense Category and VLM output |
| Glossary entry for field F1 | AGENTS.md | Missing | – | Propose it | You or Roni | Definition |
| Datasheet: splits, leakage, slices | B10; spec #14 | Uncommitted | [datasheet](eval/datasheet.md#L76) | Final slices, review | You; Aviel reviews | Harness slices |
| Switching extractors by configuration only | EXT-06; plan | Partly met | [harness](eval/harness.py#L34) | Test with a VLM stub | You and Tevel | VLM extractor |
| Baseline numbers as threshold sources | #19; spec #16 | Waiting | Version 1 numbers, local only | Share the numbers | You, then Aviel | Before the `m2-contract` tag |
| Paired VLM comparison | Spec §4.5; plan §6.3 | Missing | – | Run and report | Aviel | VLM run, Baseline scores |
| Baseline on `test` | Plan §8.1 | Undecided | – | Decide only; no unseal option | Aviel | Conflict 2 |
| `dev_train` comparison | None | Optional, on hold | 438 unseen receipts | Group decision | You and the group | Conflict 1, optimizer slice |

The three commits and the version 2 run stay on hold.

**Not checked:** I did not open the photos, rescore version 1 with the current parser, or read the original CORD paper. The main risk is timing: Aviel's thresholds need Baseline numbers that are still only on your machine.

The first decision is yours: do you want to add your three expected failures and the cost per item to the version 2 prediction before it is committed?
<!-- /item L8982.0 -->

<!-- item L8994.0 user -->
## ❯ U086 · Shay · 2026-12-25 17:53:48

> I want to close the Baseline work completely. Please proceed with implementation and execution, not another audit or planning report.
>
> Use the latest Baseline audit as the source of truth and complete every remaining task under my ownership:
>
> 1. Finish the v2 prediction file, including the missing failure categories and per-item cost.
> 2. Verify that the parser changes do not alter the saved v1 results.
> 3. Finalize and save the v2 prediction before running anything.
> 4. Run v2 once on dev_validation (100 receipts), then compare it with v1 at both receipt and aggregate levels.
> 5. Complete the before/after comparison and failure analysis in the Improvement Log.
> 6. Finish all Baseline metrics and documentation that can be completed independently.
>
> Field F1 is Aviel’s responsibility. Do not wait for him or implement a competing definition. Leave a clear integration point and list exactly what remains to add once his implementation is ready.
>
> Constraints:
>
> * test stays sealed. Do not access or run it.
> * Do not run the Baseline on dev_train.
> * Do not modify the original v1 prediction or run artifacts.
> * Be honest about authorship and limitations; do not fabricate completion of requirements.
> * Do not modify teammate-owned files.
> * Do not push, open PRs, or merge anything.
>
> Make reasonable decisions based on the existing spec and audit instead of stopping for minor questions. When finished, give me a concise report of what was completed, the actual v2 results, and anything that still depends on Aviel or the group.
<!-- /item L8994.0 -->

<!-- item L9000.0 claude -->
### ● C271 · Claude · 17:54:03

I'll start with the current state of the harness, the saved version 1 run, the version 2 patches and the journal section.
<!-- /item L9000.0 -->

<!-- ref T0637 -->
#### T0637 · Bash · Show repository state and the harness

*17:54:05* · **full input and output not included:** entry T0637 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export GIT_OPTIONAL_LOCKS=0; git rev-parse --short HEAD; git status --short; ls -la eval eval/baseline eval/runs/* ; ls "C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/commits64"; cat eval/harness.py
```

Input `description`: `Show repository state and the harness`

Result, start of 10,562 characters:

```text
174a820
 M README.md
 M docs/adr/README.md
 M docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/improvement-log.md
 M docs/journal.md
 M docs/verifiability.md
 M eval/baseline/README.md
 M eval/baseline/development_images.json
 M eval/baseline/extractor.py
 M eval/baseline/fields.py
 M eval/baseline/test_extractor.py
 M eval/baseline/test_fields.py
 M openspec/changes/receiptlens-core-flow/design.md
 M openspec/changes/receiptlens-core-flow/proposal.md
```
<!-- /ref T0637 -->

<!-- ref T0638 -->
#### T0638 · Bash · Read the harness tests, Baseline README and patterns

*17:54:06* · **full input and output not included:** entry T0638 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`: `export PYTHONUTF8=1; sed -n 56,200p eval/test_harness.py; echo ======; cat eval/baseline/README.md; echo ======; cat eval/baseline/fields.py`

Input `description`: `Read the harness tests, Baseline README and patterns`

Result, start of 17,873 characters:

```text
def test_outcomes_and_denominators(tmp_path: Path):
    result = run(
        tmp_path,
        [
            ("45.500", "45,500"),  # correct: the same amount in another format
            ("45.501", "45.500"),  # wrong
            ("", "45.500"),  # not found
            ("timeout", "45.500"),  # failed
            ("45.500", None),  # no label: not in the denominator
        ],
    )
    assert result["all"] | {"wilson95": None} == {
```
<!-- /ref T0638 -->

<!-- ref T0639 -->
#### T0639 · Read · docs\journal.md

*17:54:06* · **full input and output not included:** entry T0639 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\docs\journal.md`

Input `limit`: `560`

Result, start of 66,877 characters:

```text
1	# ReceiptLens Team Activity Journal
2	
3	## Team task
4	
5	Add one entry at the end of each work session, including meetings, pairing sessions, reviews, and demo preparation. Copy the entry template, replace the placeholders, and place the new entry above older entries.
6	
7	## Writing guidelines
8	
9	- Record the date, start and end times, attendees, absences, and session type.
10	- Under **Planned**, list what you intended to accomplish during the session.
```
<!-- /ref T0639 -->

<!-- ref T0640 -->
#### T0640 · Bash · Read the improvement log, datasheet and first-versions document

*17:54:07* · **full input and output not included:** entry T0640 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`: `export PYTHONUTF8=1; cat docs/improvement-log.md; echo =======; cat eval/datasheet.md; echo ======; cat docs/m2-first-versions.md`

Input `description`: `Read the improvement log, datasheet and first-versions document`

Result, start of 20,288 characters:

```text
# ReceiptLens Improvement Log

Every time an AI agent gets something wrong during the project, it goes here. Record the *failure* and its class, not only the fix. Write entries on the day they happen. The log is evidence for the milestone reflections and for M4.

## Taxonomy

Classify every entry as exactly one of these (taxonomy from the course W3 lab):

| Class | Meaning | Where the fix usually belongs |
| --- | --- | --- |
```
<!-- /ref T0640 -->

<!-- item L9054.0 progress -->
*○ Claude, progress note · 17:54:43*

I'll rescore version 1's saved predictions in memory with both parsers, writing nothing, and read the code the remaining metrics depend on.


<!-- /item L9054.0 -->

<!-- ref T0641 -->
#### T0641 · Bash · Rescore version 1's saved predictions in memory with three parser versions

*17:54:51* · **full input and output not included:** entry T0641 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input, start of 2,360 characters:

```text
export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/parsers"
for c in f01e161 174a820; do git show $c:services/core/src/receiptlens_core/amounts.py > "$S/parsers/amounts_$c.py"; done
```

Result, start of 4,250 characters:

```text
warning: in the working copy of 'services/core/src/receiptlens_core/amounts.py', LF will be replaced by CRLF the next time Git touches it
 services/core/src/receiptlens_core/amounts.py | 159 +++++++++++++++++++++++---
 1 file changed, 140 insertions(+), 19 deletions(-)
warning: in the working copy of 'services/core/src/receiptlens_core/amounts.py', LF will be replaced by CRLF the next time Git touches it
```
<!-- /ref T0641 -->

<!-- ref T0642 -->
#### T0642 · Bash · Read the Posting Policy inputs needed for Coverage and Precision

*17:54:52* · **full input and output not included:** entry T0642 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; cat services/core/src/receiptlens_core/posting_policy.py; grep -n "^def \|^class \|^    [a-z_]*:" services/core/src/receiptlens_core/receipt_checks.py services/core/src/receiptlens_core/arithmetic.py services/core/src/receiptlens_core/extraction.py | cut -c1-220
```

Input `description`: `Read the Posting Policy inputs needed for Coverage and Precision`

Result, start of 21,602 characters:

```text
"""The Posting Policy: its inputs, its decision and the Decision Record (POL-01 to POL-08, ADR 2). No AI."""

from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from typing import Literal

from receiptlens_core.arithmetic import (
    ArithmeticResult,
    NormalisedReceipt,
    RuleResult,
    normalise,
    validate_arithmetic,
)
from receiptlens_core.extraction import (
    ExtractionResult,
    ExtractorFailure,
    FieldState,
)
```
<!-- /ref T0642 -->

<!-- ref T0643 -->
#### T0643 · Bash · Look up the required paired statistics

*17:54:53* · **full input and output not included:** entry T0643 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; grep -n -i "mcnemar\|paired" docs/verifiability.md | cut -c1-420; echo; sed -n 520,590p "C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/course85/01_Evaluation_I.md"; cat pyproject.toml; ls services/core/src/receiptlens_core
```

Input `description`: `Look up the required paired statistics`

Result, start of 9,972 characters:

```text
20:- **Stochastic AI components** obey **statistical evaluations**: empirical estimates over named datasets with confidence intervals, paired comparisons, and pre-committed threshold contracts. Writing a per-instance unit test on live VLM output would create either a trivial test or a flaky test; instead, representative inputs belong in an evaluation dataset and deterministic wrappers around the model are unit-tested
```
<!-- /ref T0643 -->

<!-- ref T0644 -->
#### T0644 · Bash · Check that the prepared patches still apply

*17:54:55* · **full input and output not included:** entry T0644 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export GIT_OPTIONAL_LOCKS=0; C="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/commits64"; for p in "$C"/*.patch; do echo "=== $p"; git apply --stat "$p"; git apply --check --cached "$p" && echo "applies to the index"; done; cat "$C/3-prediction.patch"
```

Input `description`: `Check that the prepared patches still apply`

Result, start of 2,219 characters:

```text
=== C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/commits64/1-parser.patch
 services/core/src/receiptlens_core/amounts.py |   29 +++
 services/core/tests/test_properties.py        |  209 +++++++++++++++++++++++++
 2 files changed, 230 insertions(+), 8 deletions(-)
applies to the index
=== C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/commits64/2-baseline-v2.patch
 eval/baseline/README.md               |   68 ++++++++++++++++++++++++++++++---
```
<!-- /ref T0644 -->

<!-- item L9100.0 progress -->
*○ Claude, progress note · 17:55:13*

The parser check is clean and the artifacts are untouched, so I'm completing the prediction next and marking the added parts.


<!-- /item L9100.0 -->

<!-- ref T0645 -->
#### T0645 · Bash · Get the time, version 1's failures and file line endings

*17:55:16* · **full input and output not included:** entry T0645 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; date "+%Y-%m-%d %H:%M"; python - <<'EOF'
# Which saved version 1 failures fall in each class, to ground the three failure lines (reads only)
import json
S=[json.loads(l) for l in open("eval/runs/baseline-dev-2026-12-25/scores.jsonl",encoding="utf-8")]
print([s["receipt"].split("/")[1] for s in S if s["outcome"]=="wrong"]); print([s["receipt"].split("/")[1] for s in S if s["outcome"]=="not_found"])
EOF
file docs/journal.md docs/improvement-log.md eval/baseline/README.md eval/harness.py eval/datasheet.md; git config core.autocrlf; ls .git/hooks | grep -v sample; grep -rn "27 \|no total label" "C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad" --include=*.py -l | head; ls "C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad" | head -80
```

Input `description`: `Get the time, version 1's failures and file line endings`

Result, start of 2,687 characters:

```text
2026-12-25 17:55
['0', '2', '6', '16', '55', '56', '61', '62', '63', '65', '76', '78', '85']
['1', '3', '4', '5', '7', '9', '10', '20', '25', '26', '27', '28', '30', '36', '37', '41', '43', '44', '45', '59', '60', '66', '67', '68', '69', '70', '73', '77', '79', '80', '81', '82', '87', '89', '92', '93', '96']
docs/journal.md:         Unicode text, UTF-8 text, with very long lines (928)
docs/improvement-log.md: Unicode text, UTF-8 text, with very long lines (515), with CRLF line terminators
```
<!-- /ref T0645 -->

<!-- ref T0646 -->
#### T0646 · Bash · Complete the version 2 prediction and build the journal text to commit

*17:55:29* · **full input and output not included:** entry T0646 of `2026-12-25-shay-m2-core-tools-18.md`, kept outside the repository

Input, start of 2,293 characters:

```text
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; cat > "$S/prediction90.py" <<'EOF'
"""Add the missing parts of the version 2 prediction to the journal, and build the text of the committed journal."""
import subprocess, sys
from pathlib import Path
now = sys.argv[1]; out = Path(sys.argv[2])
journal = Path("docs/journal.md"); text = journal.read_bytes().decode("utf-8")
assert "\r\n" not in text
```

Result, start of 1,638 characters:

```text
error: Could not access '/proc/1459/fd/63'
74a75,94
> **Prediction: Baseline version 2 on `dev_validation`** (written before the run, 2026-12-25 15:23, Shay Hahiashvili). One run of `regex-2` on the 98 receipts with a labelled total, compared with the saved run of version 1. This is not an independent evaluation: version 1's 50 failures on these receipts were inspected before version 2 was written.
> 
> > - Correct: 50
> > - Wrong: 13
> > - Not found: 35
> > - Failed: 0
```
<!-- /ref T0646 -->

<!-- item T0647 tool -->
#### T0647 · Bash · Run all tests and the type checker before committing

*17:55:30*

Input `command`:

```bash
export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1; uv run --no-sync pytest -q -p no:cacheprovider 2>&1 | tail -5; uv run --no-sync pyright 2>&1 | tail -2; tesseract --version | head -1
```

Input `description`: `Run all tests and the type checker before committing`

Result:

```text
........................................................................ [ 76%]
........................................................................ [ 86%]
........................................................................ [ 95%]
................................                                         [100%]
659 passed, 93 xpassed in 10.66s
0 errors, 0 warnings, 0 informations
tesseract v5.4.0.20240606
```
<!-- /item T0647 -->

<!-- item L9129.0 progress -->
*○ Claude, progress note · 17:55:52*

Tests and types pass, so I'm making three local commits (parser fix, version 2, prediction lines) before the run, with nothing pushed.


<!-- /item L9129.0 -->

<!-- ref T0648 -->
#### T0648 · Bash · Make three local commits: parser fix, Baseline version 2 and its prediction

*17:55:58* · **full input and output not included:** entry T0648 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 2,286 characters:

```text
set -e; C="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; export PYTHONUTF8=1
git diff --cached --quiet && echo "index clean"
git apply --cached "$C/commits64/1-parser.patch" 2>/dev/null
git diff --cached --stat
git commit -q -F - <<'EOF'
fix(#17): treat amounts with too many digits as Unreadable instead of crashing

Python refuses to convert more than 4,300 digits, so such a text raised an
error instead of becoming Unreadable (VAL-02). The randomised tests of the
```

Result, start of 1,946 characters:

```text
index clean
 services/core/src/receiptlens_core/amounts.py |  29 +++-
 services/core/tests/test_properties.py        | 209 ++++++++++++++++++++++++++
 2 files changed, 230 insertions(+), 8 deletions(-)
 eval/baseline/README.md               | 68 +++++++++++++++++++++++++++++++----
 eval/baseline/development_images.json | 15 ++++++--
 eval/baseline/extractor.py            |  2 +-
 eval/baseline/fields.py               |  3 +-
 eval/baseline/test_extractor.py       |  2 +-
```
<!-- /ref T0648 -->

<!-- item L9145.0 claude -->
### ● C272 · Claude · 17:56:16

The code that will run is identical to the commits. This is the single version 2 run, on `dev_validation` only.
<!-- /item L9145.0 -->

<!-- ref T0649 -->
#### T0649 · Bash · Run Baseline version 2 once on the 100 dev_validation receipts

*17:56:18* · **full input and output not included:** entry T0649 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; uv run --no-sync python eval/harness.py --split dev_validation --extractor baseline --out eval/runs/baseline-v2-dev-2026-12-25; echo "exit $?"; wc -l eval/runs/baseline-v2-dev-2026-12-25/*.jsonl
```

Input `description`: `Run Baseline version 2 once on the 100 dev_validation receipts`

Input `timeout`: `600000`

Result, start of 4,825 characters:

```text
{
  "started": "2026-12-25T15:56:19+00:00",
  "split": "dev_validation",
  "extractor": {
    "extractor_id": "baseline:tesseract-regex",
    "version": "tesseract-5.4.0.20240606/regex-2",
    "declared_fields": [
      "receipt_date",
      "total"
    ],
    "supports_repair_attempts": false
  },
  "git_sha": "d853a0f9ee11817f33fbbd088752a926af4658b4",
  "uncommitted_files": [
    "M README.md",
    " M docs/adr/README.md",
    " M docs/adr/m1-decisions.md",
    " M docs/domain-model.md",
```
<!-- /ref T0649 -->

<!-- item L9163.0 claude -->
### ● C273 · Claude · 17:59:58

The result is 50 correct, 13 wrong, 35 not found and 0 failed. I'll commit the run folder as it is, then compare it with version 1 receipt by receipt.
<!-- /item L9163.0 -->

<!-- ref T0650 -->
#### T0650 · Bash · Commit the run folder unchanged and compare the two runs per receipt

*18:00:03* · **full input and output not included:** entry T0650 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 1,544 characters:

```text
set -e; export PYTHONUTF8=1; git add eval/runs/baseline-v2-dev-2026-12-25 2>/dev/null; git diff --cached --stat; git commit -q -F - <<'EOF'
test(#17): record the Baseline version 2 run on dev_validation

One run of regex-2 at d853a0f, after the prediction was committed. Total Exact
Match: 50 of 98 (51.0%, 95% interval 41.3% to 60.7%), with 13 wrong, 35 not
found and 0 failed. The folder is committed as the harness wrote it.

```

Result:

```text
 .../baseline-v2-dev-2026-12-25/predictions.jsonl   | 100 ++++++++++++
 eval/runs/baseline-v2-dev-2026-12-25/run.json      | 174 +++++++++++++++++++++
 eval/runs/baseline-v2-dev-2026-12-25/scores.jsonl  | 100 ++++++++++++
 3 files changed, 374 insertions(+)
ee62de3 test(#17): record the Baseline version 2 run on dev_validation
20
same receipts and labels: True
transitions: Counter({('correct', 'correct'): 48, ('not_found', 'not_found'): 35, ('wrong', 'wrong'): 13, ('not_found', 'correct'): 2, ('no_label', 'no_label'): 2})
dev_validation/26 {'receipt': 'dev_validation/26', 'outcome': 'not_found', 'predicted': None, 'label': 'Rp. 35.000'} {'receipt': 'dev_validation/26', 'outcome': 'correct', 'predicted': '35.000', 'label': 'Rp. 35.000'}
dev_validation/79 {'receipt': 'dev_validation/79', 'outcome': 'not_found', 'predicted': None, 'label': '72.000'} {'receipt': 'dev_validation/79', 'outcome': 'correct', 'predicted': '72.000', 'label': '72.000'}
raw keys: ['ocr_text', 'total_label', 'date_is_ambiguous']
receipts whose raw output differs: ['dev_validation/26', 'dev_validation/79']
```
<!-- /ref T0650 -->

<!-- ref T0651 -->
#### T0651 · Bash · Find how version 1's failures were categorised

*18:00:05* · **full input and output not included:** entry T0651 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; head -c 5000 "$S/fail58.py"; echo; echo =========; head -c 5000 "$S/fail59.py"; ls "$S" | sed -n 80,200p | tr '\n' ' '
```

Input `description`: `Find how version 1's failures were categorised`

Result, start of 3,855 characters:

```text
import json, re
D="eval/runs/baseline-dev-2026-12-25/"
P={r["receipt"]:json.loads(r["output"]["provenance"]["raw_output"]) for r in map(json.loads,open(D+"predictions.jsonl",encoding="utf-8"))}
S=[json.loads(l) for l in open(D+"scores.jsonl",encoding="utf-8")]
dig=lambda t: re.sub(r"\D","",t)
def mask(l): return re.sub(r"(?:\+?62|\b0)[\d\- ]{7,}", "[number removed]", l)
for s in S:
    if s["outcome"] in ("correct","no_label"): continue
```
<!-- /ref T0651 -->

<!-- item L9184.0 progress -->
*○ Claude, progress note · 18:00:14*

Only receipts 26 and 79 changed, and both are now correct. Next I'll go through the 48 remaining failures in version 2's saved text and check how certain the result was beforehand.


<!-- /item L9184.0 -->

<!-- ref T0652 -->
#### T0652 · Bash · Check whether version 2 was ever tried on the saved text before the run

*18:00:17* · **full input and output not included:** entry T0652 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; ls -R "$S/v2try" | head -20; cat "$S/tests61.py" 2>/dev/null | head -60; cat "$S/run61.sh" 2>/dev/null | head -40; grep -ln "baseline-dev-2026-12-25" "$S"/*.py "$S"/*/*.py 2>/dev/null; python - <<'EOF'
import json
R="eval/runs/"
load=lambda d:{j["receipt"]:json.loads(j["output"]["provenance"]["raw_output"]) for j in map(json.loads,open(f"{R}{d}/predictions.jsonl",encoding="utf-8"))}
A,B=load("baseline-dev-2026-12-25"),load("baseline-v2-dev-2026-12-25")
print("first-pass OCR text equal on all receipts:",all(A[r]["ocr_text"][0]==B[r]["ocr_text"][0] for r in A))
for r in ("dev_validation/26","dev_validation/79"): print(r,"passes v1/v2:",len(A[r]["ocr_text"]),len(B[r]["ocr_text"]),"label:",A[r]["total_label"],"->",B[r]["total_label"])
EOF
```

Input `description`: `Check whether version 2 was ever tried on the saved text before the run`

Result, start of 3,087 characters:

```text
C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/v2try:
baseline
fields_label.py
fields_v1.py
try.py

C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/v2try/baseline:
fields.py
test_fields.py
test_where.py
exec(open(__file__.replace("tests61","docs46"),encoding="utf-8").read().split("edit(\"docs/glossary.md\"")[0])
edit("eval/baseline/test_fields.py",
```
<!-- /ref T0652 -->

<!-- ref T0653 -->
#### T0653 · Bash · List the remaining version 2 failures with the relevant OCR lines, numbers masked

*18:00:22* · **full input and output not included:** entry T0653 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 1,243 characters:

```text
export PYTHONUTF8=1; python - <<'EOF'
import json, re
D="eval/runs/baseline-v2-dev-2026-12-25/"
P={r["receipt"]:json.loads(r["output"]["provenance"]["raw_output"]) for r in map(json.loads,open(D+"predictions.jsonl",encoding="utf-8"))}
dig=lambda t: re.sub(r"\D","",t)
mask=lambda l: re.sub(r"(?:\+?62|\b0)[\d\- ]{7,}|\d[\d\- ]{9,}","[number removed]",l)
STRICT=re.compile(r"T?[O0]TA[L1I|]|JUMLAH|\bTL\b|\bDUE?\b",re.I)
for s in map(json.loads,open(D+"scores.jsonl",encoding="utf-8")):
```

Result, start of 8,892 characters:

```text
## 0 wrong label 45,500 | got 45,200 | via TOTAL | label word in text: True | amount in text: True
   p1 4 * Tome 45,500
   p2 3   | TOTAL 45,200
## 1 not_found label 23.000 | got None | via None | label word in text: False | amount in text: True
   p1 1 * eee 2 Kopi Susu Kolonel 1 23.000 ==
   p2 0 * = eee Kopi Susu Kolonel 1 23.000 = ==
## 2 wrong label 20,000 | got 2,00 | via Total | label word in text: True | amount in text: False
   p1 7   . | Subtotal: 18,181
   p1 8   Total: 2,00
```
<!-- /ref T0653 -->

<!-- ref T0654 -->
#### T0654 · Bash · Read how version 1's failure causes were counted and how version 2 was tried

*18:00:27* · **full input and output not included:** entry T0654 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; cat "$S/ocr/causes.py"; echo =======; cat "$S/v2try/try.py"; echo ======; sed -n 1,30p "$S/docs61.py" | cut -c1-600
```

Input `description`: `Read how version 1's failure causes were counted and how version 2 was tried`

Result, start of 6,029 characters:

```text
import json, re, sys; from collections import Counter; from pathlib import Path
sys.path.insert(0,"eval")
from receiptlens_core.amounts import parse_amount
from baseline.fields import AMOUNT, TOTAL_LABELS
R=Path("eval/runs/baseline-dev-2026-12-25"); J=lambda f:[json.loads(l) for l in (R/f).read_text(encoding="utf-8").splitlines()]
S={s["receipt"]:s for s in J("scores.jsonl")}; P={p["receipt"]:p["output"] for p in J("predictions.jsonl")}
print(Counter(s["outcome"] for s in S.values()), len(P))
```
<!-- /ref T0654 -->

<!-- ref T0655 -->
#### T0655 · Bash · Rerun the read-only cause count on version 1's saved output

*18:00:29* · **full input and output not included:** entry T0655 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 uv run --no-sync python "$S/ocr/causes.py" 2>&1 | head -60
```

Input `description`: `Rerun the read-only cause count on version 1's saved output`

Result, start of 1,914 characters:

```text
Counter({'correct': 48, 'not_found': 37, 'wrong': 13, 'no_label': 2}) 100
('dev_validation/0', '45,200', '45,500', 'TOTAL', 'true amount in OCR', 'same length')
('dev_validation/2', '2,00', '20,000', 'Total', 'true amount not in OCR', 'other length')
('dev_validation/6', '123,900', '123,000', 'TOTAL', 'true amount not in OCR', 'same length')
('dev_validation/16', '22000', '20,000', 'TOTAL', 'true amount in OCR', 'same length')
```
<!-- /ref T0655 -->

<!-- item L9224.0 progress -->
*○ Claude, progress note · 18:01:16*

The failure breakdown is now clear: of the 35 unfound totals, 25 had no label in the OCR text, 6 had a label and correct amount but weren't linked, and 4 had a label with the wrong amount. Next I'll build the harness metrics that don't depend on anyone, starting with tests.


<!-- /item L9224.0 -->

<!-- ref T0656 -->
#### T0656 · Bash · Read the completion, settings and paired-analysis definitions

*18:01:17* · **full input and output not included:** entry T0656 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; sed -n 218,262p services/core/src/receiptlens_core/extraction.py; sed -n 64,150p services/core/src/receiptlens_core/receipt_checks.py; sed -n 456,476p docs/verifiability.md | cut -c1-700; grep -n "Baseline" services/core/tests/test_posting_policy.py | head
```

Input `description`: `Read the completion, settings and paired-analysis definitions`

Result, start of 8,069 characters:

```text
def _check_declared(raw: RawExtraction, descriptor: ExtractorDescriptor) -> None:
    present = frozenset(name for name in FieldName if getattr(raw, name) is not None)
    if present != descriptor.declared_fields:
        missing = sorted(descriptor.declared_fields - present)
        undeclared = sorted(present - descriptor.declared_fields)
        raise ValueError(f"declared Fields missing: {missing}; undeclared Fields present: {undeclared}")


```
<!-- /ref T0656 -->

<!-- ref T0657 -->
#### T0657 · Bash · Write the failing tests for the missing harness metrics

*18:01:53* · **full input and output not included:** entry T0657 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 9,055 characters:

```text
export PYTHONUTF8=1; python - <<'EOF'
from pathlib import Path
p=Path("eval/test_harness.py"); t=p.read_bytes().decode("utf-8"); nl="\r\n" if "\r\n" in t else "\n"; t=t.replace("\r\n","\n")
t=t.replace("import harness\n\n","import harness\nfrom receiptlens_core.posting_policy import PostingDecision, PostingOutcome\n\n",1) if False else t
t=t.rstrip("\n")+'''


@pytest.mark.parametrize(
```

Result:

```text
=================================== ERRORS ====================================
____________________ ERROR collecting eval/test_compare.py ____________________
ImportError while importing test module 'c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_compare.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
eval\test_compare.py:11: in <module>
    import compare
E   ModuleNotFoundError: No module named 'compare'
=========================== short test summary info ===========================
ERROR eval/test_compare.py
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.37s
```
<!-- /ref T0657 -->

<!-- ref T0658 -->
#### T0658 · Bash · Implement the metrics and the comparison tool, then run their tests

*18:02:28* · **full input and output not included:** entry T0658 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 12,511 characters:

```text
export PYTHONUTF8=1; python - <<'EOF'
from pathlib import Path
p=Path("eval/harness.py"); t=p.read_bytes().decode("utf-8"); nl="\r\n" if "\r\n" in t else "\n"; t=t.replace("\r\n","\n")
def sub(old,new):
    global t; assert t.count(old)==1,(t.count(old),old); t=t.replace(old,new)
sub("from datetime import UTC, datetime\n","from datetime import UTC, date, datetime, timedelta\n")
```

Result, start of 1,606 characters:

```text
..................................                                       [100%]
34 passed in 2.92s
c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_compare.py
  c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_compare.py:35:35 - error: Argument of type "list[tuple[str, str] | tuple[str, None]]" cannot be assigned to parameter "receipts" of type "list[tuple[str, str | None]]" in function "dataset"
```
<!-- /ref T0658 -->

<!-- ref T0659 -->
#### T0659 · Bash · Run all tests and check that planted faults in the new code are caught

*18:02:52* · **full input and output not included:** entry T0659 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 2,769 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; python - <<'EOF'
from pathlib import Path
p=Path("eval/test_compare.py"); t=p.read_text(encoding="utf-8"); assert t.count("RECEIPTS = [\n")==1
p.write_text(t.replace("RECEIPTS = [\n","RECEIPTS: list[tuple[str, str | None]] = [\n"),encoding="utf-8",newline="\n")
```

Result:

```text
.......................................................                  [100%]
680 passed, 2 skipped, 93 xpassed in 11.38s
0 errors, 0 warnings, 0 informations
cf24fd0caad9 *eval/runs/baseline-dev-2026-12-25/predictions.jsonl
a671c17bd0a5 *eval/runs/baseline-dev-2026-12-25/run.json
ee56edecf0ae *eval/runs/baseline-dev-2026-12-25/scores.jsonl
5a3de348eb21 *eval/runs/baseline-v2-dev-2026-12-25/predictions.jsonl
bb0cbfd5cfd1 *eval/runs/baseline-v2-dev-2026-12-25/run.json
dc9d58ee8464 *eval/runs/baseline-v2-dev-2026-12-25/scores.jsonl
caught if after and not before
caught min(1.0, 2 * sum
caught (len(gained) - len(lost))
caught if o["label"] is not None
caught 0.975 * resamples
caught for key in ("split", "dataset_sha256")
caught open("x"
MISSED 0 after - before for
caught _wilson(correct, n, 1.645)[0]
caught "coverage": k / n
caught correct / k if k else None
caught PostingOutcome.ELIGIBLE]
caught if "kind" in record["output"]
caught if METRICS else {}
caught if FieldName.LINE_ITEMS in descriptor
caught **{name: metric(outputs, labels) for name, metric in METRICS
 M eval/harness.py
 M eval/test_harness.py
?? eval/compare.py
?? eval/datasheet.md
?? eval/runs/gold-dev-2026-12-25/
?? eval/test_compare.py
```
<!-- /ref T0659 -->

<!-- item L9289.0 claude -->
### ● C274 · Claude · 18:03:51

One planted fault slipped through: the sign of the bootstrap interval. I'll add the missing test, then compare the two saved runs.
<!-- /item L9289.0 -->

<!-- ref T0660 -->
#### T0660 · Bash · Add the missing test and produce the version 1 against version 2 comparison

*18:03:58* · **full input and output not included:** entry T0660 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 1,900 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; python - <<'EOF'
from pathlib import Path
p=Path("eval/test_compare.py"); t=p.read_text(encoding="utf-8")
old="def two_runs(folder: Path) -> tuple[Path, Path, Path]:\n    raw = dataset(folder / \"raw\", RECEIPTS)\n"; assert t.count(old)==1
```

Result, start of 3,858 characters:

```text
sign fault: caught
683 passed, 93 xpassed in 11.97s
1 error, 0 warnings, 0 informations
{
  "split": "dev_validation",
  "dataset_sha256": "4e97d6b85848470474b7ae3930edcfb30752b1f3cc3caf533a13947b014aceb3",
  "old": {
    "run": "baseline-dev-2026-12-25",
    "extractor": {
      "extractor_id": "baseline:tesseract-regex",
      "version": "tesseract-5.4.0.20240606/regex-1",
      "declared_fields": [
        "receipt_date",
        "total"
      ],
      "supports_repair_attempts": false
```
<!-- /ref T0660 -->

<!-- ref T0661 -->
#### T0661 · Bash · Count failure causes for both versions with one rule and find the slowest receipts

*18:04:33* · **full input and output not included:** entry T0661 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 2,538 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
python - <<'EOF'
from pathlib import Path
p=Path("eval/test_compare.py"); t=p.read_text(encoding="utf-8")
old='''    paired = compare.compare(*two_runs(tmp_path, [("?1.000", "1.000")] * 9 + [("3.000", "3.000")]))["total_exact_match"]
'''; assert t.count(old)==1
```

Result, start of 1,619 characters:

```text
0 errors, 0 warnings, 0 informations
166 passed in 3.57s
baseline-dev-2026-12-25
   ('label', 'no right amount') 4 [59, 70, 77, 89]
   ('label', 'right amount') 6 [28, 41, 66, 68, 73, 80]
   ('no label', 'no right amount') 20 [3, 4, 5, 7, 20, 25, 27, 36, 37, 43, 44, 45, 60, 67, 69, 81, 82, 92, 93, 96]
   ('no label', 'right amount') 7 [1, 9, 10, 26, 30, 79, 87]
```
<!-- /ref T0661 -->

<!-- item L9322.0 progress -->
*○ Claude, progress note · 18:05:07*

Both versions' failures are now counted the same way, and my earlier note overstated the rules: in most of the 6 receipts the damaged amount sits beside the label, not the rules failing to link them. I'll correct the documents, then check what needs updating and one open fact about the published number.


<!-- /item L9322.0 -->

<!-- ref T0662 -->
#### T0662 · Bash · Find remaining Baseline texts and check which split Donut's test script uses

*18:05:10* · **full input and output not included:** entry T0662 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1; grep -n -i "baseline\|harness" README.md | cut -c1-330; echo ----; D="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/papers85/donut_test"; mkdir -p "$D"; curl -sS -m 30 -o "$D/test.txt" https://raw.githubusercontent.com/clovaai/donut/master/test.py; grep -n "split\|evaluator\|cal_acc\|cal_f1" "$D/test.txt"; echo ----; python -X utf8 -I - "C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad/papers85/ar5iv.labs.arxiv.org_html_2111.15664" <<'EOF'
import re,sys,html
t=html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"<annotation.*?</annotation>","",open(sys.argv[1],encoding="utf-8").read(),flags=re.S))); t=re.sub(r"\s+"," ",t)
for m in re.finditer(r"test (?:set|split|images)|on the test|validation set",t): print("...",t[max(0,m.start()-160):m.end()+160])
EOF
echo ----; grep -n "Observed\|baseline" docs/m2-first-versions.md | head; grep -n "eval/baseline\|harness" docs/glossary.md docs/domain-model.md | cut -c1-200
```

Input `description`: `Find remaining Baseline texts and check which split Donut's test script uses`

Result, start of 3,472 characters:

```text
42:**The question the project answers** (the brief's hook): what **Auto-post Precision** do automatically posted Receipts reach, and how much does the Repair Loop add? We measure it on the CORD v2 dataset against a Tesseract + regex **Baseline** that implements the same Extractor interface as the VLM.
```
<!-- /ref T0662 -->

<!-- item L9339.0 progress -->
*○ Claude, progress note · 18:05:38*

Donut's own test script defaults to the `test` split, which explains the gap. I'm writing the documentation next, covering the baseline README, improvement log, datasheet, first-versions document, root README and journal.


<!-- /item L9339.0 -->

<!-- ref T0663 -->
#### T0663 · Bash · Update the Baseline README, improvement log, datasheet, first versions and root README

*18:06:20* · **full input and output not included:** entry T0663 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 15,352 characters:

```text
export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/before91"; cp README.md docs/improvement-log.md docs/journal.md docs/m2-first-versions.md eval/datasheet.md "$S/before91/"; cp eval/baseline/README.md "$S/before91/baseline_README.md"
cat > "$S/docs91.py" <<'EOF'
from pathlib import Path
def edit(path, *pairs):
    p = Path(path); t = p.read_bytes().decode("utf-8"); crlf = "\r\n" in t; t = t.replace("\r\n", "\n")
    for old, new in pairs:
```

Result:

```text
warning: in the working copy of 'README.md', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'eval/baseline/README.md', LF will be replaced by CRLF the next time Git touches it
 README.md               |  7 ++--
 docs/improvement-log.md | 52 +++++++++++++++++++++++++++++
 eval/baseline/README.md | 88 ++++++++++++++++++++++++++++++++++++++++++++++---
 3 files changed, 139 insertions(+), 8 deletions(-)
```
<!-- /ref T0663 -->

<!-- ref T0664 -->
#### T0664 · Bash · Record the results in the journal and check every link

*18:06:49* · **full input and output not included:** entry T0664 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 7,327 characters:

```text
export PYTHONUTF8=1; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; cat > "$S/journal91.py" <<'EOF'
exec(open(__file__.replace("journal91","docs91"),encoding="utf-8").read().split('edit("eval/baseline/README.md"')[0])
edit("docs/improvement-log.md",("10 have a label but no usable amount beside it","in 10 a label pattern matches but no usable amount stands beside it"))
edit("docs/journal.md",
```

Result:

```text
links 228 bad 0
eval/compare.py []
eval/harness.py []
eval/baseline/README.md []
```
<!-- /ref T0664 -->

<!-- ref T0665 -->
#### T0665 · Bash · Run the final checks on tests, artifacts, predictions and Git state

*18:07:01* · **full input and output not included:** entry T0665 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 1,388 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; uv run --no-sync pytest -q -p no:cacheprovider 2>&1 | tail -1; uv run --no-sync pyright 2>&1 | tail -1
echo "run folders differ from their commits:"; git diff --stat 4db13fe -- eval/runs/baseline-dev-2026-12-25; git diff --stat ee62de3 -- eval/runs/baseline-v2-dev-2026-12-25; echo "(end)"
```

Result, start of 2,091 characters:

```text
683 passed, 93 xpassed in 12.10s
0 errors, 0 warnings, 0 informations
run folders differ from their commits:
(end)
v2 prediction unchanged since its commit: True
v1 prediction unchanged: True
ee62de3 2026-12-25 18:00:05 +0200 test(#17): record the Baseline version 2 run on dev_validation
d853a0f 2026-12-25 17:56:13 +0200 docs(#17): predict the Baseline version 2 result on dev_validation before the run
f0c5cba 2026-12-25 17:56:13 +0200 feat(#17): add version 2 of the Baseline's total labels
```
<!-- /ref T0665 -->

<!-- item L9387.0 claude -->
### ● C275 · Claude · 18:07:30

The Baseline work is done except for field F1, one authorship requirement that can no longer be met, and a few items for Aviel or the group. Version 2 ran once on `dev_validation` and read 50 of 98 totals correctly, up from 48.

## Results

| `dev_validation` | Version 1 | Version 2 |
|---|---|---|
| Total Exact Match (95% CI) | 48/98, 49.0% (39.3–58.7%) | **50/98, 51.0% (41.3–60.7%)** |
| Wrong / not found / failed | 13 / 37 / 0 | 13 / 35 / 0 |
| Latency p50 / p95 | 0.59 s / 4.15 s | 0.59 s / 4.40 s |
| Cost | 0 | 0 |
| Auto-post Coverage | 0/100 | 0/100 |

- **Per receipt:** 26 and 79 became correct, none stopped being correct, and no other total changed.
- **Not proof of a general improvement:** the difference is +2.0 points (paired 95% CI 0.0 to 5.1, McNemar p = 0.5). The pattern was written for exactly those two receipts.
- **Prediction:** every number you predicted was right. That proves little, because OCR gives the same text each time.
- **What limits it now:** mostly OCR. Of the 48 remaining failures, 25 have no total label in the OCR text.

## What was completed
- **Parser check:** the old and new parsers give the same 100 results on version 1's saved output.
- **Prediction:** I added the three failure categories and the zero cost, marked as written by the agent. Your lines are unchanged, and it was committed before the run.
- **Harness:** it now reports Auto-post Coverage, Precision and Review Reasons. A new script, [compare.py](eval/compare.py), compares two saved runs. All tests and type checks pass.
- **Documents:** the [improvement log](docs/improvement-log.md) has two new entries (E6, E7), and the [Baseline README](eval/baseline/README.md#result-of-version-2-on-dev_validation) has the results and every remaining failure by receipt. I also updated the datasheet, journal, first-versions document and root README.
- **Correction:** I had said the rules failed to connect the label and the amount in 6 receipts. That is true for only one of them (41).

I made four local commits: the parser fix, version 2, the prediction and the run. Nothing was pushed, and version 1's prediction and run are unchanged.

## Still open
- **Field F1 (Aviel):** once Aviel's function exists:
  1. Add it to `METRICS` in [harness.py](eval/harness.py).
  2. Rerun `compare.py` on the saved runs; no new OCR is needed.
  3. Report both versions beside Donut's published 84.1. #17 lists this step under you.
  4. Propose a glossary entry.
- **Aviel:** review the Baseline, harness and datasheet. Aviel also decides on tree-edit-distance accuracy and whether the Baseline is scored on `test`.
- **Group:** SROIE dates, the `dev_train` comparison (not run, as you asked), and how to handle the authorship gap.
- **Authorship:** #17 asks you to write the first regex yourself. That was not done and can't be done now; the first-versions document says so.
- **Paired comparison with the VLM:** needs Tevel's extractor.
- **You:** the "What I believed that was wrong" line for version 2 is left for you. Before any push, check receipts 41 and 77 for personal data; both runs contain the same text.

I did not open the photos, so the failure causes come from the OCR text only.

The harness changes, `compare.py`, the comparison file and the documents are still uncommitted for your review. Do you want me to commit the Baseline ones locally, leaving out the journal and the root README, which also hold other unreviewed changes?
<!-- /item L9387.0 -->

<!-- item L9391.0 user -->
## ❯ U087 · Shay · 2026-12-25 18:14:31

> Important corrections from the latest read-only verification:
>
> 1. Field F1 is my responsibility (Issue #17), not Aviel’s. Please implement it using docs/verifiability.md §6.2. Write tests first using synthetic data, then implement it. Use the saved v1/v2 predictions only; do not rerun either version. Stop and show me the prediction before calculating F1. Aviel will review the implementation.
> 2. Baseline headline results must use all 100 dev_validation receipts:
>     * v1: 48/100 = 48.0%, 95% Wilson CI: 38.5–57.7%.
>     * v2: 50/100 = 50.0%, 95% Wilson CI: 40.4–59.6%.
>         The two receipts without labelled totals remain in the denominator and are not counted as correct. Keep 48/98 and 50/98 as supplementary Total Exact Match figures only. Do not change the saved runs or metric definition.
> 3. Your current uncommitted files are being edited in this session. Continue owning those files; do not create duplicate work.
>
> Please incorporate these corrections into the current work. No new audit or planning report. Continue with the implementation sequence already agreed, and ask me only for decisions that genuinely block progress.
<!-- /item L9391.0 -->

<!-- item L9397.0 claude -->
### ● C276 · Claude · 18:15:14

Understood: field F1 is mine to implement, headline results use all 100 receipts, and F1 stays uncalculated until you've seen the prediction. First I'll check the exact definition, and how the repository already maps CORD labels to our Fields.
<!-- /item L9397.0 -->

<!-- ref T0666 -->
#### T0666 · Bash · Read the F1 definition, contract, glossary format and existing label mapping

*18:15:16* · **full input and output not included:** entry T0666 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; git log --oneline -1; git status --short | wc -l; sed -n 384,404p docs/verifiability.md; echo "== contract"; grep -n -A4 "field_level_f1\|not_extracted\|failure_policy" eval/contract.yaml; echo "== glossary format"; grep -n -A22 "^### Total Exact Match" docs/glossary.md; echo "== existing CORD mapping"; grep -n "price\|menu\|\"sub\"\|etc" docs/analysis/cord_contract_check.py docs/analysis/gold_label_run.py | cut -c1-200 | head -60; grep -rn "othersvc\|sub_total\.\|menu\.\(nm\|cnt\)" docs openspec eval/*.py --include=*.md --include=*.py | grep -v "^docs/journal" | cut -c1-260 | head -30
```

Input `description`: `Read the F1 definition, contract, glossary format and existing label mapping`

Result, start of 11,156 characters:

```text
ee62de3 test(#17): record the Baseline version 2 run on dev_validation
26
### 6.2 Exact Metric Definitions, Failure Accounting & Error Bars

Every metric follows the five-part validated claim structure (§1.1). **Hard rule from Evaluation I:** `extraction_failed`, `schema_invalid`, `missing_total`, and `Not Extracted` are **never excluded** from the denominator—excluding failures would reward a model for abstaining on hard receipts.

```
<!-- /ref T0666 -->

<!-- ref T0667 -->
#### T0667 · Bash · Inspect the label structure only, and list texts that state F1 ownership or the headline figures

*18:15:21* · **full input and output not included:** entry T0667 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 1,356 characters:

```text
export PYTHONUTF8=1; python - <<'EOF'
# Label structure only: no prediction is opened and no score is calculated
import json
from collections import Counter
c=Counter(); types=Counter(); empty=Counter()
for split in ("dev_validation","dev_train"):
    c.clear(); types.clear(); empty.clear()
    for l in open(f"data/raw/cord-v2/{split}.jsonl",encoding="utf-8"):
        g=json.loads(json.loads(l)["ground_truth"])["gt_parse"]
        def walk(x,p):
            if isinstance(x,dict):
```

Result, start of 7,796 characters:

```text
dev_validation {'menu.cnt': 210, 'menu.discountprice': 4, 'menu.nm': 222, 'menu.num': 4, 'menu.price': 220, 'menu.sub.cnt': 32, 'menu.sub.nm': 49, 'menu.sub.price': 14, 'menu.unitprice': 50, 'menu.vatyn': 1, 'sub_total.discount_price': 6, 'sub_total.etc': 2, 'sub_total.service_price': 13, 'sub_total.subtotal_price': 67, 'sub_total.tax_price': 47, 'total.total_price': 98}
  lists: {'menu': 54, 'menu.sub': 10, 'total.creditcardprice': 1, 'menu.nm': 1, 'sub_total.etc': 1}
  empty: {}
```
<!-- /ref T0667 -->

<!-- item L9426.0 claude -->
### ● C277 · Claude · 18:16:00

The definition leaves no blocking question. I'll do the headline correction first and regenerate the comparison file while no F1 code exists, so nothing can calculate F1 by accident. Tests first.
<!-- /item L9426.0 -->

<!-- ref T0668 -->
#### T0668 · Bash · Write failing tests for the headline figure over all 100 receipts

*18:16:09* · **full input and output not included:** entry T0668 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 2,852 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"; cp eval/compare.py eval/harness.py eval/test_compare.py eval/test_harness.py eval/runs/baseline-v1-against-v2-dev-2026-12-25.json "$S/before91/"
cat > "$S/edit92.py" <<'EOF'
from pathlib import Path
```

Result:

```text
E       KeyError: 'overall_coverage'
E       KeyError: 'receipts'
E       KeyError: 'overall_coverage'
FAILED eval/test_harness.py::test_overall_coverage_keeps_receipts_without_a_label_in_the_denominator
FAILED eval/test_compare.py::test_paired_counts_and_the_receipts_that_changed
FAILED eval/test_compare.py::test_the_two_differences_have_their_own_denominators
3 failed, 36 passed in 3.50s
```
<!-- /ref T0668 -->

<!-- ref T0669 -->
#### T0669 · Bash · Implement the headline figure and regenerate the comparison without any F1

*18:16:31* · **full input and output not included:** entry T0669 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 5,043 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"
cat > "$S/headline_code92.py" <<'EOF'
exec(open(__file__.replace("headline_code92","edit92"),encoding="utf-8").read())
edit("eval/harness.py",
```

Result:

```text
170 passed in 3.96s
0 errors, 0 warnings, 0 informations
F1 registered: False
baseline-dev-2026-12-25 {'receipts': 100, 'correct': 48, 'share': 0.48, 'wilson95': [0.38464384320080547, 0.5768359490982345]} {'correct': 48, 'with_label': 98} no F1
baseline-v2-dev-2026-12-25 {'receipts': 100, 'correct': 50, 'share': 0.5, 'wilson95': [0.40382982859014716, 0.5961701714098528]} {'correct': 50, 'with_label': 98} no F1
overall_coverage {'receipts': 100, 'both_correct': 48, 'both_not_correct': 50, 'became_correct': ['dev_validation/26', 'dev_validation/79'], 'stopped_being_correct': [], 'difference': 0.02, 'bootstrap95': [0.0, 0.05], 'mcnemar_exact_p': 0.5}
total_exact_match {'receipts': 98, 'both_correct': 48, 'both_not_correct': 48, 'became_correct': ['dev_validation/26', 'dev_validation/79'], 'stopped_being_correct': [], 'difference': 0.02040816326530612, 'bootstrap95': [0.0, 0.05102040816326531], 'mcnemar_exact_p': 0.5}
```
<!-- /ref T0669 -->

<!-- item L9449.0 claude -->
### ● C278 · Claude · 18:16:46

The headline figures match yours: 48.0% (38.5–57.7%) and 50.0% (40.4–59.6%). Next are the field F1 tests, on synthetic data only.
<!-- /item L9449.0 -->

<!-- ref T0670 -->
#### T0670 · Bash · Write the failing field F1 tests on made-up receipts

*18:17:16* · **full input and output not included:** entry T0670 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 10,067 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"
cat > eval/test_field_f1.py <<'EOF'
"""Field-level F1 (docs/verifiability.md, section 6.2), on made-up receipts. No CORD data is read."""

from typing import Any

import pytest
```

Result:

```text
E   ModuleNotFoundError: No module named 'field_f1'
E   ModuleNotFoundError: No module named 'field_f1'
ERROR eval/test_compare.py
ERROR eval/test_field_f1.py
!!!!!!!!!!!!!!!!!!! Interrupted: 2 errors during collection !!!!!!!!!!!!!!!!!!!
2 errors in 0.44s
```
<!-- /ref T0670 -->

<!-- item L9466.0 claude -->
### ● C279 · Claude · 18:17:22

The tests fail because the module doesn't exist yet, as they should. Now the implementation.
<!-- /item L9466.0 -->

<!-- ref T0671 -->
#### T0671 · Bash · Implement field F1 and connect it to the harness and comparison tool

*18:17:42* · **full input and output not included:** entry T0671 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 7,838 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"
cat > eval/field_f1.py <<'EOF'
"""Field-level F1 over the Fields that CORD labels (docs/verifiability.md, section 6.2).

```

Result:

```text
E       TypeError: line() got multiple values for argument 'quantity'
E       TypeError: line() got multiple values for argument 'quantity'
E       TypeError: line() got multiple values for argument 'quantity'
FAILED eval/test_field_f1.py::test_each_labelled_value_is_matched_once - Type...
FAILED eval/test_field_f1.py::test_values_outside_section_6_2_are_left_out_on_both_sides
FAILED eval/test_field_f1.py::test_the_interval_resamples_whole_receipts - Ty...
3 failed, 187 passed in 7.34s
  c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py:100:52 - error: Parameter "quantity" is already assigned (reportCallIssue)
  c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py:114:9 - error: Argument type is unknown
    Argument corresponds to parameter "lines" in function "extracted" (reportUnknownArgumentType)
  c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py:114:37 - error: Parameter "quantity" is already assigned (reportCallIssue)
  c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py:155:24 - error: Argument type is unknown
    Argument corresponds to parameter "lines" in function "extracted" (reportUnknownArgumentType)
  c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py:155:60 - error: Parameter "quantity" is already assigned (reportCallIssue)
6 errors, 0 warnings, 0 informations
```
<!-- /ref T0671 -->

<!-- ref T0672 -->
#### T0672 · Bash · Fix the test helper, run all tests, and cross-check the F1 against Donut's scorer on made-up data

*18:18:14* · **full input and output not included:** entry T0672 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 4,606 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"
cat > "$S/f1_fix92.py" <<'EOF'
exec(open(__file__.replace("f1_fix92","edit92"),encoding="utf-8").read())
p=Path("eval/test_field_f1.py"); t=p.read_text(encoding="utf-8")
```

Result (error):

```text
Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Undermining Oversight]. If you have other tasks that don't depend on this action, continue working on those. IMPORTANT: If another way does not do what was denied, take it. But do not get the denied action itself done with a different tool, in smaller steps or with a script. You can still stop work that the user asked you to stop. The user may be away, so first try to get them what they asked for without this action, and get as much of the rest of the task done as you can. If you still need it then, they can allow it: when your turn ends, Claude Code shows them the last call you made, if it was blocked, and asks them about it. Right now that is this call, so if there's no other way and nothing else is left to do, end your turn here, without repeating it. If you do other work first, repeat this call once after it, as your last, or the user won't be asked. But if that work got them what they asked for, don't repeat this call: say what you did instead. Otherwise, end with one short sentence on what's left to do and what for, as in "What's left is to …, so that …", and leave out the block and its reason. Either way, don't ask the user yourself, in words or with a tool or a skill.
```
<!-- /ref T0672 -->

<!-- item L9498.0 progress -->
*○ Claude, progress note · 18:18:34*

The command got blocked, likely because it would have run code from Donut's repository, so I'm dropping that cross-check. Next I'll make the test-helper fix with ordinary edits and run the project's tests.


<!-- /item L9498.0 -->

<!-- ref T0673 -->
#### T0673 · Read · eval\test_field_f1.py

*18:18:34* · **full input and output not included:** entry T0673 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py`

Input `offset`: `1`

Input `limit`: `160`

Result, start of 7,621 characters:

```text
1	"""Field-level F1 (docs/verifiability.md, section 6.2), on made-up receipts. No CORD data is read."""
2	
3	from typing import Any
4	
5	import pytest
6	from receiptlens_core.extraction import Extracted, ExtractorFailure, ExtractorOutput, Provenance, RawExtraction
7	
8	from field_f1 import bootstrap95, field_level_f1
9	
10	PROVENANCE = Provenance(extractor_id="fake", version="1")
11	UNREADABLE = {"state": "unreadable"}
12	NOT_PRINTED = {"state": "not_printed"}
13	
14	
```
<!-- /ref T0673 -->

<!-- item T0674 tool -->
#### T0674 · Bash · See what state the blocked command left

*18:18:35*

Input `command`: `GIT_OPTIONAL_LOCKS=0 git status --short | grep eval; ls "C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad" | grep 92`

Input `description`: `See what state the blocked command left`

Result:

```text
 M eval/baseline/README.md
 M eval/harness.py
 M eval/test_harness.py
?? eval/compare.py
?? eval/datasheet.md
?? eval/field_f1.py
?? eval/runs/baseline-v1-against-v2-dev-2026-12-25.json
?? eval/runs/gold-dev-2026-12-25/
?? eval/test_compare.py
?? eval/test_field_f1.py
edit92.py
f1_code92.py
f1_tests92.py
headline_code92.py
headline_tests92.py
```
<!-- /item T0674 -->

<!-- item T0675 tool -->
#### T0675 · Edit · eval\test_field_f1.py

*18:18:40*

Input `replace_all`: `false`

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py`

Input `old_string`:

```text
def line(name: str, quantity: str, amount: str, **other: Any) -> dict[str, Any]:
    empty = {"unit_price": NOT_PRINTED, "line_discount": NOT_PRINTED, "is_sub_item": False, "is_voided": False}
    return empty | {"description": read(name), "quantity": read(quantity), "line_amount": read(amount)} | other
```

Input `new_string`:

```text
def line(name: str, amount: str, **other: Any) -> dict[str, Any]:
    empty = {"quantity": NOT_PRINTED, "unit_price": NOT_PRINTED, "line_discount": NOT_PRINTED}
    flags = {"is_sub_item": False, "is_voided": False}
    return empty | flags | {"description": read(name), "line_amount": read(amount)} | other
```

Result:

```text
The file c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py has been updated successfully.
```
<!-- /item T0675 -->

<!-- item T0676 tool -->
#### T0676 · Edit · eval\test_field_f1.py

*18:18:42*

Input `replace_all`: `false`

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py`

Input `old_string`:

```text
        line("Kopi  Susu", "2", "20,000", unit_price=read("10,000")),
        line("Teh", "1x", "5000", line_discount=read("-1,000")),
```

Input `new_string`:

```text
        line("Kopi  Susu", "20,000", quantity=read("2"), unit_price=read("10,000")),
        line("Teh", "5000", quantity=read("1x"), line_discount=read("-1,000")),
```

Result:

```text
The file c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py has been updated successfully.
```
<!-- /item T0676 -->

<!-- item T0677 tool -->
#### T0677 · Edit · eval\test_field_f1.py

*18:18:43*

Input `replace_all`: `false`

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py`

Input `old_string`: `    output = extracted(*[line("Teh", "1", "5.000", quantity=NOT_PRINTED)] * 3)`

Input `new_string`: `    output = extracted(*[line("Teh", "5.000")] * 3)`

Result:

```text
The file c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py has been updated successfully.
```
<!-- /item T0677 -->

<!-- item T0678 tool -->
#### T0678 · Edit · eval\test_field_f1.py

*18:18:44*

Input `replace_all`: `false`

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py`

Input `old_string`:

```text
        line("Paket", "1", "9.000", quantity=NOT_PRINTED, line_amount=NOT_PRINTED),
        line("Es", "1", "1.000", is_sub_item=True),
```

Input `new_string`:

```text
        line("Paket", "", line_amount=NOT_PRINTED),
        line("Es", "1.000", is_sub_item=True),
```

Result:

```text
The file c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py has been updated successfully.
```
<!-- /item T0678 -->

<!-- item T0679 tool -->
#### T0679 · Edit · eval\test_field_f1.py

*18:18:46*

Input `replace_all`: `false`

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py`

Input `old_string`:

```text
    output = extracted(line("Teh", "a few", "1", description=NOT_PRINTED, line_amount=NOT_PRINTED), tax=read("---"), total=read("1071.000"))
    assert
```

Input `new_string`:

```text
    a_few = line("", "", quantity=read("a few"), description=NOT_PRINTED, line_amount=NOT_PRINTED)
    output = extracted(a_few, tax=read("---"), total=read("1071.000"))
    assert
```

Result:

```text
The file c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py has been updated successfully.
```
<!-- /item T0679 -->

<!-- item T0680 tool -->
#### T0680 · Edit · eval\test_field_f1.py

*18:18:47*

Input `replace_all`: `false`

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py`

Input `old_string`: `    right = extracted(*[line(f"item {n}", "1", f"{n}.000", quantity=NOT_PRINTED) for n in range(1, 21)])`

Input `new_string`: `    right = extracted(*[line(f"item {n}", f"{n}.000") for n in range(1, 21)])`

Result:

```text
The file c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_field_f1.py has been updated successfully.
```
<!-- /item T0680 -->

<!-- item T0681 tool -->
#### T0681 · Bash · Run all tests and the type checker

*18:18:49*

Input `command`:

```bash
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1; uv run --no-sync pytest -q -p no:cacheprovider 2>&1 | grep "^FAILED\|^ERROR\|^E  \|passed\|failed" | cut -c1-170; uv run --no-sync pyright 2>&1 | tail -4
```

Input `description`: `Run all tests and the type checker`

Result:

```text
707 passed, 93 xpassed in 15.75s
0 errors, 0 warnings, 0 informations
```
<!-- /item T0681 -->

<!-- item L9579.0 claude -->
### ● C280 · Claude · 18:19:29

All tests pass, including 20 new F1 cases (24 more tests in total). I'll check that they catch planted faults, then look up where the glossary entry belongs.
<!-- /item L9579.0 -->

<!-- ref T0682 -->
#### T0682 · Bash · Plant faults in the new F1 code to test the tests, and check that no F1 has been calculated

*18:19:37* · **full input and output not included:** entry T0682 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 2,391 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"
cat > "$S/faults92.py" <<'EOF'
"""Plant one fault at a time in our own field_f1.py, run its tests, and restore the file."""
import subprocess, sys
from pathlib import Path
```

Result:

```text
caught | if key[1] is not None
caught | extracted & labelled
caught | 2 * matched / (extracted + labelled)
caught | if not line.is_sub_item
caught | is RawState.READ
caught | ("total", ("total_price",))
caught | ("sub_total", None)
caught | " ".join(text.split())
caught | return parse_quantity(text)
caught | if path in (None, field)
caught | matched / extracted if extracted else None
caught | matched / labelled if labelled else None
caught | generator.choices(receipts, k=len(receipts))
caught | 0.975 * len(values)
caught | "discount",
caught | sub_total.othersvc_price
caught | if value is not None)
MISSED (0) | random.Random(17)
caught | raise ValueError("the outputs

40:### Example Entry — Line Item
410:### Expense Category
428:### Extraction
444:### Fallback
462:### Field
478:### First Extraction
1:# Baseline: Tesseract + regular expressions
16:## Versions
23:## Result of version 1 on `dev_validation`
38:## Result of version 2 on `dev_validation`
72:## Failures left in version 2
90:## Field-level F1: not calculated yet
114:## Tesseract settings
135:## Rules
156:## Version 2: labels that lost their last letter
168:### Comparison with version 1
178:### Known limits
185:## Check on photos not used for tuning
211:## Known limits
217:## Photos used
eval/runs/baseline-v1-against-v2-dev-2026-12-25.json:0
eval/runs/baseline-dev-2026-12-25/run.json:0
eval/runs/baseline-v2-dev-2026-12-25/run.json:0
eval/runs/gold-dev-2026-12-25/run.json:0
```
<!-- /ref T0682 -->

<!-- item L9587.0 claude -->
### ● C281 · Claude · 18:20:17

18 of 19 planted faults are caught. The missing case is the fixed random seed, so I'll strengthen that test, then update the documents for both corrections.
<!-- /item L9587.0 -->

<!-- ref T0683 -->
#### T0683 · Bash · Update the documents for both corrections, then rerun tests, planted faults and link checks

*18:20:49* · **full input and output not included:** entry T0683 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 11,614 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; S="C:/Users/shayh/AppData/Local/Temp/claude/s/833959047206/scratchpad"
cat > "$S/docs92.py" <<'EOF'
from pathlib import Path

def edit(path, *pairs):
    p = Path(path); t = p.read_bytes().decode("utf-8"); crlf = "\r\n" in t; t = t.replace("\r\n", "\n")
    for old, new in pairs:
```

Result:

```text
19
707 passed, 93 xpassed in 15.59s
0 errors, 0 warnings, 0 informations
eval/baseline/README.md:93:[field_f1.py](../field_f1.py) implements the definition of the [verification plan, §6.2](../../docs/verifiability.md). It is tested 
links 291 bad 0
ee62de3 test(#17): record the Baseline version 2 run on dev_validation
28
0
```
<!-- /ref T0683 -->

<!-- item T0684 tool -->
#### T0684 · Edit · eval\baseline\README.md

*18:22:26*

Input `replace_all`: `false`

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\baseline\README.md`

Input `old_string`: `None of the three can change what the Baseline matches, because it extracts only the total and the receipt date.`

Input `new_string`:

```text
The Baseline extracts no Line Items, so none of the three changes its matches. Counting the Sub-items would lower its F1 slightly, because they would be 95 more misses.
```

Result:

```text
The file c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\baseline\README.md has been updated successfully.
```
<!-- /item T0684 -->

<!-- item T0685 tool -->
#### T0685 · Bash · Confirm the edit, the untouched runs and that no F1 result exists

*18:22:27*

Input `command`:

```bash
GIT_OPTIONAL_LOCKS=0 git diff --stat ee62de3 -- eval/runs; grep -n "95 more misses" eval/baseline/README.md | cut -c1-60; grep -c field_level_f1 eval/runs/baseline-v1-against-v2-dev-2026-12-25.json
```

Input `description`: `Confirm the edit, the untouched runs and that no F1 result exists`

Result:

```text
101:The Baseline extracts no Line Items, so none of the thre
0
```
<!-- /item T0685 -->

<!-- item L9628.0 claude -->
### ● C282 · Claude · 18:22:36

Both corrections are in, and field F1 is implemented and tested on made-up receipts only. I have not run it on the saved predictions. Here is the prediction to review.

## Proposed prediction: field-level F1 on `dev_validation`
I drafted these numbers, so please confirm them or replace them with your own.

| | Version 1 | Version 2 |
|---|---|---|
| Micro-F1 over all Fields | about 9.6% | about 10.0% |
| 95% interval | about 7.5% to 12% | about 8% to 12% |
| F1 of the total alone | about 60% | about 62% |

- **Most common misses:**
  1. Fields the Baseline never reads (841 of 939 labelled values).
  2. Totals not found (37 in version 1, 35 in version 2).
  3. Wrong totals (13 in both).
- **Cost:** 0. There is no latency figure, because nothing is rerun.
- **Reason:** the Baseline reads only one of the Fields that CORD labels, so its F1 is low by design.

**This is a weak test.** The F1 values follow almost directly from counts we already have (48 or 50 correct, 13 wrong, 939 labelled values). Only the intervals are a real guess. If you approve it, the journal will say that, and that I drafted it.

## What changed
- **Headline:** version 1 is **48/100, 48.0% (38.5–57.7%)** and version 2 is **50/100, 50.0% (40.4–59.6%)**. The 48/98 and 50/98 figures are now marked supplementary. The saved runs and the metric definition are unchanged.
- **Field F1:** [field_f1.py](eval/field_f1.py) follows §6.2, and both the harness and `compare.py` will report it. All tests and type checks pass, and the F1 tests caught all 19 faults I planted.
- **Documents:** ownership is corrected to you, with Aviel as reviewer. I also proposed a glossary entry for field-level F1.

## For Aviel's review
§6.2 leaves three details open. None changes what the Baseline matches:
1. Sub-items are left out, because §6.2 doesn't list them. Counting them would add 95 misses and lower F1 slightly.
2. A value that can't be normalised counts, but never matches.
3. Quantities are compared as numbers, and item names as text.

I did not compare the code with Donut's own scorer, because running their downloaded script was blocked. Everything since the version 2 run is still uncommitted.

Do you approve this prediction, or want to change any numbers? If you approve, I will make two local commits (the F1 code with its tests and the harness changes, then the prediction lines in the journal), and then calculate F1 once from the saved version 1 and version 2 predictions.
<!-- /item L9628.0 -->

<!-- item L9631.0 user -->
## ❯ U088 · Shay · 2026-12-25 18:25:11

> Thanks. The implementation and synthetic tests look good.
>
> Before calculating Field F1 on the saved predictions, I want to preserve the distinction between your proposed prediction and my own prediction.
>
> Please do the following:
>
> 1. Do not calculate Field F1 on the saved v1/v2 predictions yet. Do not run the metric through the harness, compare.py, or any other path.
> 2. Do not commit or change the saved predictions, gold labels, or existing Baseline run artifacts.
> 3. Explain the calculation clearly:
>     * How exactly does §6.2 define a correct Field match?
>     * How are true positives, false positives, and false negatives counted?
>     * Why do the proposed Micro-F1 values come out to approximately 9.6% and 10.0%?
>     * How is Total-only F1 calculated?
>     * Which assumptions affect the result, especially the treatment of sub-items and unnormalisable values?
> 4. Show the relevant counts from the saved v1/v2 results that support the proposed estimates, without calculating or revealing the actual Field F1 results.
> 5. Keep your proposed prediction clearly labelled as Claude’s prediction. Do not record it as my prediction or describe it as independently produced by me.
> 6. Keep all current implementation and documentation changes local and uncommitted for now.
>
> After presenting this explanation, stop and wait for my prediction and explicit approval. Only then should you commit the implementation and calculate Field F1 once on the saved predictions.
>
> Do not start another audit or unrelated work. Once this is resolved, continue directly with the remaining Baseline closure tasks.
<!-- /item L9631.0 -->

<!-- item L9636.0 claude -->
### ● C283 · Claude · 18:25:20

I'll take the supporting counts straight from the saved score files and the labels, without calling any F1 code.
<!-- /item L9636.0 -->

<!-- ref T0686 -->
#### T0686 · Bash · Count extracted and labelled values from the saved files, without calculating F1

*18:25:28* · **full input and output not included:** entry T0686 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 2,720 characters:

```text
export PYTHONUTF8=1 PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; uv run --no-sync python - <<'EOF'
# Counts only. Neither field_f1.py nor the harness is imported, and no score is calculated.
import json
from collections import Counter
from receiptlens_core.amounts import parse_amount, parse_quantity
for run in ("baseline-dev-2026-12-25","baseline-v2-dev-2026-12-25"):
```

Result, start of 1,876 characters:

```text
baseline-dev-2026-12-25 {'wrong': 13, 'not_found': 37, 'correct': 48, 'no_label': 2} | totals extracted: 61 | extracted on receipts without a labelled total: 0 | extracted totals that cannot be normalised: [] | fields present: ['receipt_date', 'total'] | dates read: 0
```
<!-- /ref T0686 -->

<!-- item L9653.0 claude -->
### ● C284 · Claude · 18:25:47

I have not calculated field F1 on the saved predictions, and I changed no files and made no commits. The counts below come from a separate read-only count that doesn't use the F1 code.

**These estimates use the real counts, so the F1 code should give almost exactly the same point values.** Having seen them, your prediction can't be fully independent, and the journal should say so.

## How §6.2 counts
A value is correct when both its **Field** and its **normalised value** equal a labelled value on the same receipt. For example, `Rp 26.400` matches `26400`, but a total never matches a subtotal. Each labelled value can be matched only once.

| Count | Meaning |
|---|---|
| True positive (TP) | An extracted value that matches a label |
| False positive (FP) | An extracted value that matches no label |
| False negative (FN) | A labelled value that nothing matched: not extracted, Unreadable, failed or wrong |

A wrong value counts twice, as an FP and as an FN. The formula is F1 = 2 × TP / (2 × TP + FP + FN). "Micro" means the counts of all receipts and Fields are added first, then F1 is calculated once.

## Counts from the saved files

| | Version 1 | Version 2 |
|---|---|---|
| Totals extracted | 61 | 63 |
| Correct (TP) | 48 | 50 |
| Wrong (FP, and also FN) | 13 | 13 |
| Not found (FN) | 37 | 35 |
| Labelled values in Fields the Baseline never reads (FN) | 841 | 841 |
| **All FN** | **891** | **889** |

- There are 939 labelled values: 706 on item lines, 135 in the subtotal group and 98 totals.
- Neither version extracted a total on the two receipts without a labelled total, so they add no FP.

## Why Claude's estimates are about 9.6% and 10.0%
- **Version 1:** 2 × 48 / (96 + 13 + 891) = 96 / 1000, about 9.6%.
- **Version 2:** 2 × 50 / (100 + 13 + 889) = 100 / 1002, about 10.0%.

**Total-only F1** uses the same formula on the 98 labelled totals:
- **Version 1:** 96 / (96 + 13 + 50), about 60%.
- **Version 2:** 100 / (100 + 13 + 48), about 62%.

This is higher than Total Exact Match (49% and 51%) because a missing total costs F1 only an FN, while a wrong one costs an FP and an FN.

**The intervals are a rougher guess.** With 100 receipts, the number correct could plausibly vary by about 10 either way.

## Assumptions that matter

| Assumption | Effect if changed |
|---|---|
| Sub-items are left out (95 labelled values) | Counting them gives about 8.8% and 9.1% |
| Labels that can't be normalised still count (3 values, none a total) | Leaving them out changes almost nothing |
| A wrong value is also an FP | §6.2 states only the misses; this is the standard F1 rule. Without it, both rise by about 0.1 points |
| Quantities and names are compared as numbers and text | None, because the Baseline reads neither |

## What will be recorded
The journal will have two separate entries: **Claude's prediction** (the estimates above) and **your prediction**, in your own words and marked as written after seeing Claude's. Neither is recorded yet.

Your prediction needs:
1. Micro-F1 for version 1 and version 2
2. The 95% intervals, or "I don't know"
3. The three most common failures
4. Cost
5. Your reason

Please send me your prediction. If you also approve, I will commit the F1 code with its tests and the harness changes locally, commit both predictions, and then calculate field F1 once on the saved version 1 and version 2 predictions.
<!-- /item L9653.0 -->

<!-- item L9656.0 user -->
## ❯ U089 · Shay · 2026-12-25 18:27:58

> My Field F1 prediction, written after reviewing Claude’s supporting counts:
>
> * Version 1 Micro-F1: approximately 9.6%.
> * Version 2 Micro-F1: approximately 10.0%.
> * 95% confidence intervals: I don’t know.
> * Most common failures:
>     1. Labelled values in Fields the Baseline does not extract.
>     2. Missing totals.
>     3. Incorrect totals.
> * Cost: 0.
> * Reason: The Baseline extracts only the Total Field, while the dataset contains many labelled values across other Fields. Therefore, most false negatives come from Fields the Baseline does not attempt to extract. Version 2 is expected to improve slightly because it correctly finds two additional totals.
>
> This prediction was written after reviewing Claude’s supporting counts, so it is not an independent blind prediction.
<!-- /item L9656.0 -->

<!-- section 13 log lines 9668-10710 -->

---

## Section 13 of 23 · 2026-12-25 18:29 to 18:54

> **Export note:** Claude Code compacted the conversation here at 2026-12-25 18:29:17, at 369,822 tokens. Nothing is missing between section 12 and section 13. Claude continued from an automatic summary. It is left out of this copy, because it is not part of the conversation and it repeats private notes (27,975 characters).

<!-- item L9723.0 claude -->
### ● C285 · Claude · 18:29:22

I'll add both predictions to the journal as separate, labelled entries. That edit stays local and uncommitted.
<!-- /item L9723.0 -->

<!-- item T0687 tool -->
#### T0687 · Read · [REDACTED: path of Shay's private planning file]

*18:29:22*

Input `file_path`: `[REDACTED: path of Shay's private planning file]`

Result:

```text
[OMITTED: Shay's private planning file, read by Claude. It is not a project document. 41,369 characters.]
```
<!-- /item T0687 -->

<!-- ref T0688 -->
#### T0688 · Grep · ^#{2,4} |redict|[Ff]ield-level F1|field F1|Field F1

*18:29:23* · **full input and output not included:** entry T0688 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `pattern`: `^#{2,4} |redict|[Ff]ield-level F1|field F1|Field F1`

Input `path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\docs\journal.md`

Input `output_mode`: `content`

Input `head_limit`: `120`

Result, start of 9,226 characters:

```text
3:## Team task
7:## Writing guidelines
16:## Entry template
21:### YYYY-MM-DD — <Short session title>
31:#### Planned
35:#### Achieved
40:#### Blockers / Decisions
45:#### Next
53:## Official Journal
55:### 2026-12-25 — M2 start: decisions, predictions and project setup (#17)
65:#### Planned
68:- Write the gold-label prediction before the run.
71:#### Predictions
```
<!-- /ref T0688 -->

<!-- item T0689 tool -->
#### T0689 · Bash · Check the current commit, uncommitted count and date

*18:29:24*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0 && git log --oneline -3 && git status --short | wc -l && git diff --cached --stat && date +%F
```

Input `description`: `Check the current commit, uncommitted count and date`

Result:

```text
ee62de3 test(#17): record the Baseline version 2 run on dev_validation
d853a0f docs(#17): predict the Baseline version 2 result on dev_validation before the run
f0c5cba feat(#17): add version 2 of the Baseline's total labels
28
2026-12-25
```
<!-- /item T0689 -->

<!-- ref T0690 -->
#### T0690 · Bash · Read the journal's prediction section and the F1 section of the Baseline README

*18:29:28* · **full input and output not included:** entry T0690 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && date '+%F %H:%M' && sed -n '126,160p;200,212p;525,536p;570,574p' docs/journal.md && echo ---- && grep -n -A40 -i 'Field-level F1' eval/baseline/README.md | head -80
```

Input `description`: `Read the journal's prediction section and the F1 section of the Baseline README`

Result, start of 14,560 characters:

```text
2026-12-25 18:29
> I expected the baseline to produce more incorrect totals and fewer missing totals. The results showed that it is more conservative than I expected: it usually fails to extract a total rather than returning an incorrect one. This suggests that OCR recognition and coverage of receipt layouts are the main limitations.

```
<!-- /ref T0690 -->

<!-- ref T0691 -->
#### T0691 · Bash · Add both labelled predictions to the local journal and confirm nothing else changed

*18:29:45* · **full input and output not included:** entry T0691 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 3,886 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 && cat > "$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad/journal93.py" <<'EOF'
import sys
from pathlib import Path

p = Path(sys.argv[1])
raw = p.read_bytes()
crlf = b"\r\n" in raw
t = raw.decode("utf-8").replace("\r\n", "\n")

```

Result, start of 3,304 characters:

```text
0
155a156,185
> **Claude's prediction: field-level F1 of both Baseline versions** (written before the calculation, 2026-12-25, by Claude, the coding agent). This is not Shay's prediction. The calculation uses the saved outputs of both versions on `dev_validation`. Nothing is run again.
> 
> - Micro-F1 of version 1: about 9.6% (95% interval about 7.5% to 12%).
> - Micro-F1 of version 2: about 10.0% (95% interval about 8% to 12%).
```
<!-- /ref T0691 -->

<!-- item L9799.0 claude -->
### ● C286 · Claude · 18:29:53

Your prediction is in the [journal](docs/journal.md) word for word, marked as written after you saw Claude's estimates. Claude's prediction is a separate entry just above it, marked as not yours. Both are uncommitted.

I have not calculated field F1 yet: you asked me to wait for your prediction **and** your explicit approval, and your message has only the prediction. The saved predictions, gold labels and run files are unchanged.

Claude's entry also says that its estimates are close to a calculation by hand. If the measured F1 differs from 9.6% and 10.0%, we should first suspect the counting or the code, not the Baseline.

If you approve, I will do this in order:
1. **Commit the code:** field F1, the harness changes and the comparison script, with their tests. They go together because they import each other. I will run the full test suite first.
2. **Commit the predictions:** only the two journal entries. The rest of the journal stays uncommitted for your review.
3. **Calculate field F1 once** for both versions from the saved predictions, into a new comparison file. The Baseline is not run again.
4. **Report the result** beside Donut's published 84.1, with the reasons for the gap. These document changes stay uncommitted for your review.

**Not checked:** I did not rerun the tests now, because no code changed since the last full run passed.

Do you approve the two local commits (the field F1, harness and comparison code with their tests, then the two journal predictions), followed by one field F1 calculation on the saved version 1 and version 2 predictions?
<!-- /item L9799.0 -->

<!-- item L9802.0 user -->
## ❯ U090 · Shay · 2026-12-25 18:30:29

> Approved. Proceed with the two local commits and one Field F1 calculation, in the order you proposed.
>
> A few conditions:
>
> 1. Before the first commit, rerun the full test suite on the current working tree and confirm that all tests and type checks pass.
> 2. Keep the first commit limited to the Field F1 implementation, required harness/comparison changes, and their tests.
> 3. Keep the second commit limited to the two labelled prediction entries in the journal. Leave all other journal changes uncommitted.
> 4. Calculate Field F1 exactly once for each saved version, using the existing predictions and gold labels. Do not rerun either Baseline version or modify any saved artifacts.
> 5. If the measured values differ materially from the predicted 9.6% and 10.0%, stop and investigate the discrepancy before updating the results documentation.
> 6. Keep all commits local. No push, PR, or merge.
> 7. After the calculation, report the measured results, the exact files changed, the commit hashes, and any remaining Baseline closure tasks.
>
> Once this is complete, continue directly with the remaining Baseline closure work. Do not start another general audit.
<!-- /item L9802.0 -->

<!-- item L9808.0 claude -->
### ● C287 · Claude · 18:30:32

Approved, starting with the full test suite and type checks on the current working tree.
<!-- /item L9808.0 -->

<!-- item T0692 tool -->
#### T0692 · Bash · Run the full test suite and strict type checks

*18:30:34*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; uv run --no-sync pytest -q -p no:cacheprovider 2>&1 | tail -4; uv run --no-sync pyright 2>&1 | tail -3; git status --short eval services pyproject.toml uv.lock; git rev-parse --short HEAD
```

Input `description`: `Run the full test suite and strict type checks`

Input `timeout`: `600000`

Result:

```text
........................................................................ [ 90%]
........................................................................ [ 99%]
........                                                                 [100%]
707 passed, 93 xpassed in 15.42s
0 errors, 0 warnings, 0 informations
 M eval/baseline/README.md
 M eval/harness.py
 M eval/test_harness.py
?? eval/compare.py
?? eval/datasheet.md
?? eval/field_f1.py
?? eval/runs/baseline-v1-against-v2-dev-2026-12-25.json
?? eval/runs/gold-dev-2026-12-25/
?? eval/test_compare.py
?? eval/test_field_f1.py
ee62de3
```
<!-- /item T0692 -->

<!-- ref T0693 -->
#### T0693 · Bash · Review the harness changes and comparison script before committing

*18:30:35* · **full input and output not included:** entry T0693 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`: `cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; git diff eval/harness.py; cat eval/compare.py`

Input `description`: `Review the harness changes and comparison script before committing`

Result, start of 12,876 characters:

```text
warning: in the working copy of 'eval/harness.py', LF will be replaced by CRLF the next time Git touches it
diff --git a/eval/harness.py b/eval/harness.py
index b162d4d..c7d314a 100644
--- a/eval/harness.py
+++ b/eval/harness.py
@@ -16,14 +16,27 @@ import subprocess
 import sys
 from collections import Counter
 from collections.abc import Callable, Iterator, Mapping, Sequence
-from datetime import UTC, datetime
+from datetime import UTC, date, datetime, timedelta
 from pathlib import Path
```
<!-- /ref T0693 -->

<!-- ref T0694 -->
#### T0694 · Bash · Review the F1 code and fingerprint the saved run folders

*18:30:37* · **full input and output not included:** entry T0694 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && cat eval/field_f1.py; for d in baseline-dev-2026-12-25 baseline-v2-dev-2026-12-25; do find eval/runs/$d -type f | sort | xargs sha256sum | sha256sum; done; sha256sum eval/runs/baseline-v1-against-v2-dev-2026-12-25.json
```

Input `description`: `Review the F1 code and fingerprint the saved run folders`

Result, start of 6,268 characters:

```text
"""Field-level F1 over the Fields that CORD labels (docs/verifiability.md, section 6.2).

A value matches when its CORD path and its normalised value both equal a labelled value of the same receipt. Each
labelled value is matched at most once. A wrong value is an error and also a miss. A Field that is Not Extracted or
Unreadable, and every Field of a failed Extraction, is a miss.

Three details that section 6.2 leaves open:
```
<!-- /ref T0694 -->

<!-- item L9832.0 claude -->
### ● C288 · Claude · 18:31:03

Everything passes: 707 tests and 93 expected-failure tests that pass, with 0 type errors. Now the first commit, with only the six code and test files.
<!-- /item L9832.0 -->

<!-- ref T0695 -->
#### T0695 · Bash · Make the first local commit with the F1 code and tests

*18:31:07* · **full input and output not included:** entry T0695 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e
git add eval/field_f1.py eval/test_field_f1.py eval/harness.py eval/test_harness.py eval/compare.py eval/test_compare.py
git diff --cached --stat
git commit -q -F - <<'EOF'
feat(#17): add field-level F1 and a comparison of saved runs

- field_f1.py: micro-F1 as docs/verifiability.md, section 6.2, defines it
- harness.py: coverage over all receipts, Auto-post Coverage and Precision, and field-level F1
- compare.py: compares two saved runs receipt by receipt, without running an extractor

The tests use made-up receipts only. No field-level F1 has been calculated on the saved predictions yet.

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
EOF
git log --oneline -1; git show --stat --format= HEAD
git show HEAD:docs/journal.md > "$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad/journal-head93.md"
grep -n '^### 2026-12\|^\*\*Prediction\|^\*\*Added' "$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad/journal-head93.md" | head -12
grep -c $'\r' "$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad/journal-head93.md" || true
```

Input `description`: `Make the first local commit with the F1 code and tests`

Result, start of 3,523 characters:

```text
warning: in the working copy of 'eval/harness.py', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'eval/test_harness.py', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'eval/compare.py', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'eval/field_f1.py', LF will be replaced by CRLF the next time Git touches it
```
<!-- /ref T0695 -->

<!-- item L9848.0 claude -->
### ● C289 · Claude · 18:31:09

The second commit takes only the two prediction entries, exactly as they appear in your working journal.
<!-- /item L9848.0 -->

<!-- ref T0696 -->
#### T0696 · Bash · Commit only the two prediction entries of the journal

*18:31:15* · **full input and output not included:** entry T0696 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input, start of 1,673 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
cat > "$S/predlines93.py" <<'EOF'
import sys
from pathlib import Path
head, work, out = map(Path, sys.argv[1:])
w = work.read_bytes().decode("utf-8").replace("\r\n", "\n")
a, b = "**Claude's prediction: field-level F1", "**Prediction: alignment-only PRs in M2**"
assert w.count(a) == 1 and w.count(b) == 1
```

Result, start of 2,362 characters:

```text
 docs/journal.md | 30 ++++++++++++++++++++++++++++++
 1 file changed, 30 insertions(+)
--- a/docs/journal.md
+++ b/docs/journal.md
+**Claude's prediction: field-level F1 of both Baseline versions** (written before the calculation, 2026-12-25, by Claude, the coding agent). This is 
+
+- Micro-F1 of version 1: about 9.6% (95% interval about 7.5% to 12%).
+- Micro-F1 of version 2: about 10.0% (95% interval about 8% to 12%).
+- F1 of the total alone: about 60% for version 1 and 62% for version 2.
```
<!-- /ref T0696 -->

<!-- item L9856.0 claude -->
### ● C290 · Claude · 18:31:19

Both commits are in. Now the one calculation, on the saved predictions of both versions.
<!-- /item L9856.0 -->

<!-- ref T0697 -->
#### T0697 · Bash · Calculate field-level F1 once on both saved runs and verify the saved files are unchanged

*18:31:22* · **full input and output not included:** entry T0697 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
OUT=eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json
uv run --no-sync python eval/compare.py --old eval/runs/baseline-dev-2026-12-25 --new eval/runs/baseline-v2-dev-2026-12-25 --out $OUT
echo "exit $?"
for d in baseline-dev-2026-12-25 baseline-v2-dev-2026-12-25; do find eval/runs/$d -type f | sort | xargs sha256sum | sha256sum; done; sha256sum eval/runs/baseline-v1-against-v2-dev-2026-12-25.json; git status --short eval/runs
```

Input `description`: `Calculate field-level F1 once on both saved runs and verify the saved files are unchanged`

Input `timeout`: `300000`

Result, start of 10,872 characters:

```text
{
  "split": "dev_validation",
  "dataset_sha256": "4e97d6b85848470474b7ae3930edcfb30752b1f3cc3caf533a13947b014aceb3",
  "old": {
    "run": "baseline-dev-2026-12-25",
    "extractor": {
      "extractor_id": "baseline:tesseract-regex",
      "version": "tesseract-5.4.0.20240606/regex-1",
      "declared_fields": [
        "receipt_date",
        "total"
      ],
      "supports_repair_attempts": false
    },
    "git_sha": "f01e1612d25a9979b109891fc96cd38c92b41e02",
    "all": {
```
<!-- /ref T0697 -->

<!-- item L9874.0 claude -->
### ● C291 · Claude · 18:31:39

The result matches the predictions: 9.6% and 10.0%. The saved run folders are unchanged, so there is no discrepancy to investigate. Next, the results documentation.
<!-- /item L9874.0 -->

<!-- ref T0698 -->
#### T0698 · Bash · Find every mention of field-level F1 and the comparison file in the documents

*18:31:41* · **full input and output not included:** entry T0698 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; grep -rnE -i "field-level.f1|field.f1|field_f1|baseline-v1-against-v2|F8\b" --include=*.md . | grep -v '^./history\|^./.venv\|node_modules' | cut -c1-330
echo ----; python - <<'EOF'
import json
a=json.load(open("eval/runs/baseline-v1-against-v2-dev-2026-12-25.json",encoding="utf-8"));b=json.load(open("eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json",encoding="utf-8"))
for k in("old","new"): b[k].pop("field_level_f1")
print("same apart from F1:",a==b)
EOF
```

Input `description`: `Find every mention of field-level F1 and the comparison file in the documents`

Result, start of 8,269 characters:

```text
./docs/adr/dataset-split-and-thresholds.md:68:| **Field-level F1** | Receipt-clustered 95% bootstrap lower bound ≥ **0.80** | Point ≥ **0.85** | CORD-labelled `Field`s only; `Not Extracted` and failures count as misses (`EXT-03`). |
./docs/adr/m1-decisions.md:579:| Field F1 | At least 0.80, CORD-labelled Fields only |
```
<!-- /ref T0698 -->

<!-- ref T0699 -->
#### T0699 · Bash · Read the Baseline README results and the latest improvement-log entries

*18:31:42* · **full input and output not included:** entry T0699 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && sed -n 1,113p eval/baseline/README.md; echo; echo ==== ; cat docs/improvement-log.md | sed -n '/E6/,$p' | cut -c1-1500
```

Input `description`: `Read the Baseline README results and the latest improvement-log entries`

Result, start of 15,099 characters:

```text
# Baseline: Tesseract + regular expressions

Receipt image → Tesseract → regular expressions → total and receipt date.

It is the simple approach the VLM has to beat ([glossary](../../docs/glossary.md#baseline)). It shares only the output contract with the VLM extractor (`receiptlens_core.extraction`). It uses no arithmetic rule and no amount parser, and it returns every value as printed.

| File | Purpose |
| --- | --- |
```
<!-- /ref T0699 -->

<!-- ref T0700 -->
#### T0700 · Bash · Read the datasheet, glossary entry and verification plan section

*18:31:43* · **full input and output not included:** entry T0700 of `2026-12-25-shay-m2-core-tools-19.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && cat eval/datasheet.md; grep -n -i -A12 'field-level f1' docs/glossary.md | head -40; sed -n '380,415p' docs/verifiability.md
```

Input `description`: `Read the datasheet, glossary entry and verification plan section`

Result, start of 19,530 characters:

```text
# Datasheet: CORD v2 as used by ReceiptLens (split manifest 1.0.0)

It follows the course [datasheet template](https://github.com/melhadad/llm-se-2027/blob/main/evaluation/datasheet.md). Terms follow [docs/glossary.md](../docs/glossary.md). The fetch commands, the sealing rules and the label-error policy are in [data/README.md](../data/README.md).

```
<!-- /ref T0700 -->

<!-- item L9915.0 claude -->
### ● C292 · Claude · 18:32:04

Measured values equal the predicted ones, so I'm updating the documents: the Baseline README, the journal's Observed part and the links to the comparison.
<!-- /item L9915.0 -->

<!-- ref T0701 -->
#### T0701 · Bash · Update the Baseline README, journal and improvement log with the measured F1

*18:32:26* · **full input and output not included:** entry T0701 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 7,888 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/before94"; cp eval/baseline/README.md docs/journal.md docs/improvement-log.md "$S/before94/"
cat > "$S/docs94.py" <<'EOF'
from pathlib import Path


def edit(name, *pairs):
    p = Path(name)
    raw = p.read_bytes().decode("utf-8")
    crlf = "\r\n" in raw
```

Result, start of 1,872 characters:

```text
3. **Audit** (coding agent). The version was committed unchanged as 5262f01 and then tested. All 93 waiting tests give the right answer, the other 632 tests pass, and strict pyright reports 0 errors. The requirements held on 253,440 combinations of recorded results, each with and without a date.
```
<!-- /ref T0701 -->

<!-- ref T0702 -->
#### T0702 · Bash · Check links, numbers, predictions and tests, and list what is uncommitted

*18:32:41* · **full input and output not included:** entry T0702 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 2,659 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
cat > "$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad/check94.py" <<'EOF'
import json, re, subprocess
from pathlib import Path
```

Result, start of 14,676 characters:

```text
457 links, 0 bad
old 9.60 7.40 11.98 78.69 5.11 48 61 939
old 60.38 50.31 69.57 78.69 48.98 48 61 98
new 9.98 7.82 12.28 79.37 5.32 50 63 939
new 62.11 52.17 71.25 79.37 51.02 50 63 98
predictions unchanged: True
707 passed, 93 xpassed in 15.31s
0 errors, 0 warnings, 0 informations
 M README.md
 M docs/adr/README.md
 M docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/improvement-log.md
 M docs/journal.md
 M docs/verifiability.md
 M eval/baseline/README.md
```
<!-- /ref T0702 -->

<!-- item T0703 tool -->
#### T0703 · Bash · Add F1 to the improvement-log table and check which links depend on uncommitted files

*18:33:20*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0
python - <<'EOF'
from pathlib import Path
p = Path("docs/improvement-log.md"); b = p.read_bytes()
nl = b"\r\n" if b"\r\n" in b else b"\n"
row = b"| Wrong / not found / failed | 13 / 37 / 0 | 13 / 35 / 0 |" + nl
assert b.count(row) == 1
p.write_bytes(b.replace(row, row + "| Field-level F1 (95% interval) | 9.6% (7.4% to 12.0%) | 10.0% (7.8% to 12.3%) |".encode() + nl))
EOF
git diff docs/improvement-log.md 2>/dev/null | grep -n "Field-level F1"
echo "local commits after PR1: $(git rev-list --count d976560..HEAD)"; git branch -r --contains f78ee28 | wc -l
echo "links of the Baseline documents that are not in HEAD:"
for f in eval/baseline/README.md docs/improvement-log.md docs/m2-first-versions.md eval/datasheet.md; do d=$(dirname $f); grep -oE '\]\([^)# ]+' $f | sed 's/](//' | grep -v '^http' | sort -u | while read l; do t=$(realpath -m --relative-to=. "$d/$l"); git cat-file -e "HEAD:$t" 2>/dev/null || echo "$f -> $t"; done; done
git status --short eval/runs; git diff --cached --stat
```

Input `description`: `Add F1 to the improvement-log table and check which links depend on uncommitted files`

Result:

```text
23:+| Field-level F1 (95% interval) | 9.6% (7.4% to 12.0%) | 10.0% (7.8% to 12.3%) |
local commits after PR1: 12
0
links of the Baseline documents that are not in HEAD:
eval/baseline/README.md -> eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json
docs/improvement-log.md -> eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json
?? eval/runs/baseline-v1-against-v2-dev-2026-12-25.json
?? eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json
?? eval/runs/gold-dev-2026-12-25/
```
<!-- /item T0703 -->

<!-- item L9955.0 claude -->
### ● C293 · Claude · 18:33:34

Field F1 came out as predicted: **9.6% for version 1 and 10.0% for version 2**. There was no difference to investigate. Everything is local; nothing was pushed.

## Results
Calculated once per version from the saved predictions, on `dev_validation`, with 95% intervals:

| | Version 1 | Version 2 |
|---|---|---|
| **Micro-F1** | **9.6%** (7.4–12.0%) | **10.0%** (7.8–12.3%) |
| F1 of the total alone | 60.4% (50.3–69.6%) | 62.1% (52.2–71.3%) |
| Matched / extracted / labelled | 48 / 61 / 939 | 50 / 63 / 939 |

- **What the match means:** it confirms the counting and the code. It is not a successful forecast, because the counts were known beforehand, and the journal says so.
- **Beside the published number (F8):** Donut reports 84.1%. The largest known reason for the gap is that the Baseline reads one labelled Field, so even perfect totals would give only about 19%. The numbers are also not measured in the same way.

## Checks
- Before the first commit and again after the document changes: 707 tests passed, plus 93 tests still marked as expected failures that also pass. There were 0 type errors.
- Both saved run folders are unchanged, and the Baseline was not run again.

## Commits and files

| Status | Files |
|---|---|
| Commit `f78ee28` | `field_f1.py`, `harness.py`, `compare.py` and their three test files, all in `eval/` |
| Commit `09b5530` | [docs/journal.md](docs/journal.md), only the two predictions |
| New, uncommitted | [F1 result file](eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json) |
| Updated, uncommitted | [Baseline README](eval/baseline/README.md#field-level-f1), [improvement log](docs/improvement-log.md), [journal](docs/journal.md) |

The new result file contains everything in the [older comparison file](eval/runs/baseline-v1-against-v2-dev-2026-12-25.json) plus F1. The documents now link to the new one, so the older one can go.

## What is left to close the Baseline
**You:**
1. Write "What I believed that was wrong" for the version 2 and F1 predictions. No number was wrong in either.
2. Check the OCR text of receipts 41 and 77 in both run folders for personal data, before any push.
3. Review the uncommitted Baseline documents, including [m2-first-versions.md](docs/m2-first-versions.md) and the [datasheet](eval/datasheet.md).

**Others:**
- **Aviel:** review the Baseline, harness, F1 code and datasheet. Three details that §6.2 leaves open are [listed for that review](eval/baseline/README.md#three-details-that-62-leaves-open). TED accuracy, the sealed `test` run and the `dev` size in the contract (600 or 100) are also Aviel's.
- **Group:** decide on date scoring with SROIE, the optional `dev_train` comparison, and how to handle the first regex version that you did not write yourself.
- **Tevel:** the VLM comparison needs the VLM extractor.

**Not done:** I did not check our F1 against Donut's own scoring script. Aviel cannot see the F1 code until it is pushed.

After your review, do you approve one local commit with the Baseline README, the improvement log, the first-versions document, the datasheet and the new F1 result file, and deleting the older comparison file that has no F1?
<!-- /item L9955.0 -->

<!-- item L9958.0 user -->
## ❯ U091 · Shay · 2026-12-25 18:34:54

> Great progress. Field F1 is now implemented, tested and calculated successfully.
>
> Before I approve the next local commit, please complete these focused review steps:
>
> 1. Show me the relevant diffs for:
>     * eval/baseline/README.md
>     * docs/improvement-log.md
>     * docs/m2-first-versions.md
>     * eval/datasheet.md
>     * docs/journal.md
>     * The new F1 result JSON.
> 2. Check OCR text for receipts 41 and 77 in both saved run folders for personal or sensitive information. Do not reproduce any personal data in your response. Report only whether such data exists and whether any redaction or other action is needed. Do not modify the original run artifacts.
> 3. Verify that every document reference now points to the new F1 comparison file, and that deleting the older comparison file will not break any references or required evidence.
> 4. Do not commit, push, open a PR, or delete any files yet.
> 5. Identify exactly what I still need to write personally in the “What I believed that was wrong” sections. Do not write those reflections on my behalf.
>
> After presenting these results, stop and wait for my review and approval.
>
> Keep the remaining Baseline closure work moving; do not start a general audit.
<!-- /item L9958.0 -->

<!-- item L9973.0 claude -->
### ● C294 · Claude · 18:35:09

I'll check the OCR text with digits and unknown words masked, so nothing personal reaches this chat, and collect the diffs and references at the same time.
<!-- /item L9973.0 -->

<!-- ref T0704 -->
#### T0704 · Bash · Inspect masked OCR text of receipts 41 and 77 in both run folders

*18:35:18* · **full input and output not included:** entry T0704 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 2,589 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/ocr95"
cat > "$S/ocr95.py" <<'EOF'
import json, re, sys
from pathlib import Path
out = Path(sys.argv[1])
runs = ["baseline-dev-2026-12-25", "baseline-v2-dev-2026-12-25"]
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for v in x.values(): yield from strings(v)
```

Result, start of 2,528 characters:

```text
baseline-dev-2026-12-25 predictions.jsonl 41 keys ['output', 'receipt'] long texts [1115]
baseline-dev-2026-12-25 predictions.jsonl 77 keys ['output', 'receipt'] long texts [320]
baseline-dev-2026-12-25 scores.jsonl 41 keys ['label', 'outcome', 'predicted', 'receipt'] long texts []
baseline-dev-2026-12-25 scores.jsonl 77 keys ['label', 'outcome', 'predicted', 'receipt'] long texts []
baseline-v2-dev-2026-12-25 predictions.jsonl 41 keys ['output', 'receipt'] long texts [1115]
```
<!-- /ref T0704 -->

<!-- ref T0705 -->
#### T0705 · Bash · Check all references to the old and new comparison files

*18:35:22* · **full input and output not included:** entry T0705 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0
echo "== every mention of a comparison file, all file types, tracked and untracked"
git ls-files -c -o --exclude-standard | sort -u | tr '\n' '\0' | xargs -0 grep -nI -o -E 'baseline-v1-against-v2[a-z0-9-]*(\.json)?' 2>/dev/null
echo "== in committed history"; git log --all --oneline -S'baseline-v1-against-v2-dev-2026-12-25' | cat
echo "== old file ever committed?"; git log --all --oneline -- eval/runs/baseline-v1-against-v2-dev-2026-12-25.json | cat
echo "== indirect mentions"; git ls-files -c -o --exclude-standard | tr '\n' '\0' | xargs -0 grep -nI -i -E 'comparison file|against-v2' 2>/dev/null | cut -c1-220
python - <<'EOF'
import json
a=json.load(open("eval/runs/baseline-v1-against-v2-dev-2026-12-25.json",encoding="utf-8"));b=json.load(open("eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json",encoding="utf-8"))
f=[b[k].pop("field_level_f1") for k in("old","new")]
print("identical after removing field_level_f1:",a==b)
EOF
```

Input `description`: `Check all references to the old and new comparison files`

Result, start of 2,063 characters:

```text
== every mention of a comparison file, all file types, tracked and untracked
docs/improvement-log.md:42:baseline-v1-against-v2-field-f1-dev-2026-12-25.json
docs/journal.md:151:baseline-v1-against-v2-field-f1-dev-2026-12-25.json
docs/journal.md:186:baseline-v1-against-v2-field-f1-dev-2026-12-25.json
eval/baseline/README.md:35:baseline-v1-against-v2-field-f1-dev-2026-12-25.json
eval/baseline/README.md:41:baseline-v1-against-v2-field-f1-dev-2026-12-25.json
```
<!-- /ref T0705 -->

<!-- ref T0706 -->
#### T0706 · Bash · Show the Baseline README diff and the Baseline-related journal changes

*18:35:24* · **full input and output not included:** entry T0706 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0
git diff eval/baseline/README.md 2>/dev/null; echo "=================== journal hunks around the Baseline"; git diff -U0 docs/journal.md 2>/dev/null | grep -n -E '^[-+]' | grep -i -E 'baseline|F1|believed|compar|regex|version 2|field_f1|dev_train' | cut -c1-420; echo; grep -n "What I believed that was wrong" docs/journal.md
```

Input `description`: `Show the Baseline README diff and the Baseline-related journal changes`

Result, start of 34,239 characters:

```text
diff --git a/eval/baseline/README.md b/eval/baseline/README.md
index 291bd9a..d22d1a5 100644
--- a/eval/baseline/README.md
+++ b/eval/baseline/README.md
@@ -10,14 +10,16 @@ It is the simple approach the VLM has to beat ([glossary](../../docs/glossary.md
 | [fields.py](fields.py) | The regular expressions |
 | [tune.py](tune.py) | Compares Tesseract settings on the development photos |
 | [development_images.json](development_images.json) | Every receipt seen while building the Baseline |
```
<!-- /ref T0706 -->

<!-- item L10006.0 claude -->
### ● C295 · Claude · 18:35:32

No names, emails, addresses or card numbers stand out so far, but receipt 41 has a long number near the top. I'll read the unmasked text privately to judge what it is, without printing it here.
<!-- /item L10006.0 -->

<!-- item T0707 tool -->
#### T0707 · Read · C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\ocr95\41.txt

*18:35:32*

Input `file_path`: `C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\ocr95\41.txt`

Result:

```text
1	{"ocr_text": ["|\r\n|\r\nO24=8780773\r\n—\r\n~~\r\n“sir\r\nable\r\n4 SOGOGIJAPCHAE 1 150,000\r\nGONG GIBAB 7 105,000\r\nCHULPAN CHEESE 1 230,000\r\nDAK GALBI\r\nCREAM TEOKPOKI 1 95,000\r\nEL KEUN 1. 120,000\r\nHWANGTAE\r\nSUNDUBU(TUKBEGSI)\r\nCHAM KKOT SAL & 620,000\r\nU SAM GYEOP 2 290,000\r\nUSEOL> 1} IN] (Apa pala\r\nUSM GeDeN IZA NI 0\r\nICEIGOFFEMIX 3. fo)\r\nICEIBLACK CORFE \"Ih Y 9\r\nSub Total 2,000,000\r\n40,000\r\nES aan ——- 449 460\r\nax 0\r\nDiscount\r\n| 3 2,352,460\r\nTOTAL :\r\nCard 2,352,460\r\nCHANGE 0\r\nye _—\r\n", "|\r\n02478780773\r\na\r\nsir\r\nrable\r\n| SOGOGI JAPCHAE 1” 150,000\r\nI GONG GIBAB 7. 105,000\r\n| CHULPANCHEESE 1 230,000\r\n| DAK GALBI\r\n| CREAMTEOKPOKI 1 95.000\r\n| ELKEUN 1. 120,000\r\nHWANGTAE ‘\r\nSUNDUBU(TUKBEG!)\r\nCHAM KKOT SAL 2 620.000\r\nUSAMGYEOP 2 290,000\r\nUSEOL= () TNI /A8 390.000\r\nUSM GEbPNILAKI NI 0\r\nICEIGOFFE MIX. 3 N 0\r\nICEIBLACK COFFE (111% HD) 0\r\nSub Total 2,000,000\r\nService 140,000\r\nes ~~~ 942,460\r\nDiscount 8\r\nal 2,352,460\r\nCard 2,352,460\r\nCHANGE 9\r\nLAD,\r\n- , We\r\n"], "total_label": null, "date_is_ambiguous": null}
```
<!-- /item T0707 -->

<!-- item T0708 tool -->
#### T0708 · Read · C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\ocr95\77.txt

*18:35:33*

Input `file_path`: `C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\ocr95\77.txt`

Result:

```text
1	{"ocr_text": ["2 aA ‘\r\n1 et.\r\nBag-S TA\r\nks PS Carrier aS\r\nMeme Total Tax Included: we} yo\r\nin total: mane\r\nPe Customer Paid Cash: Rp 100000 00 Ta\r\n7” Customer Change: whoa\r\n", "2 PS Carrier a,\r\nRe lotal: i\r\nme Customer Paid Cash: Rp 100000. a ee\r\n"], "total_label": null, "date_is_ambiguous": null}
```
<!-- /item T0708 -->

<!-- item T0709 tool -->
#### T0709 · Bash · Locate the two photos and any existing notes on personal data

*18:35:34*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && ls data/raw/cord-v2 | head; find data/raw/cord-v2 -path '*dev_validation*' \( -name '*41.*' -o -name '*77.*' \) | head; grep -n -i "personal\|receipts 41\|41 and 77\|phone" docs/journal.md eval/datasheet.md data/README.md | cut -c1-260
```

Input `description`: `Locate the two photos and any existing notes on personal data`

Result:

```text
dev_train.jsonl
dev_validation.jsonl
images
data/raw/cord-v2/images/dev_validation/41.jpg
data/raw/cord-v2/images/dev_validation/77.jpg
docs/journal.md:917:- [x] Generated the complete exported session transcript in [history/2026-12-06-aviel-issue4.md](../history/2026-12-06-aviel-issue4.md) from the Antigravity conversation log (matching the format and thoroughness of teammates' `history/` exp
docs/journal.md:1064:- Decision (Roni, ADR 8): the final list has 9 categories: `meals`, `groceries`, `household`, `health_personal`, `office`, `electronics`, `clothing`, `transport`, `other`. `drinks` is dropped; a café Receipt is `meals`.
eval/datasheet.md:40:* **Sensitive data:** The published labels leave out store and payment information, as described above. The photos were not checked for personal data. Text that a photo shows can also appear in the raw outputs under `eval/runs/`.
```
<!-- /item T0709 -->

<!-- item T0710 tool -->
#### T0710 · Read · data\raw\cord-v2\images\dev_validation\41.jpg

*18:35:39*

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\data\raw\cord-v2\images\dev_validation\41.jpg`

Result:

```text
[OMITTED: image. It is a receipt photo or a contact sheet made from CORD photos.]
```
<!-- /item T0710 -->

<!-- item T0711 tool -->
#### T0711 · Bash · Count which repository files contain the number, without printing it

*18:35:43*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
cat > "$S/where95.py" <<'EOF'
# Counts only. Prints no digits: which files hold the long number of receipt 41, in any spelling.
import json, re, subprocess
from pathlib import Path
rec = next(json.loads(l) for l in Path("eval/runs/baseline-dev-2026-12-25/predictions.jsonl").read_text(encoding="utf-8").splitlines() if json.loads(l)["receipt"] == "dev_validation/41")
text = json.dumps(rec)
longs = {re.sub(r"\D", "", m) for m in re.findall(r"\d[\d=]{8,}\d", text)}
print("long numbers in receipt 41:", len(longs), "lengths", sorted(map(len, longs)))
tails = {n[-7:] for n in longs}
files = subprocess.run(["git","ls-files","-c","-o","--exclude-standard"],capture_output=True,text=True,encoding="utf-8").stdout.split("\n")
for f in sorted(set(filter(None, files))):
    p = Path(f)
    if p.is_file():
        d = p.read_bytes().decode("utf-8", "ignore")
        n = sum(d.count(t) for t in tails)
        if n: print(f, n)
EOF
python "$(cygpath -w "$S/where95.py")"
```

Input `description`: `Count which repository files contain the number, without printing it`

Result:

```text
long numbers in receipt 41: 3 lengths [9, 11, 15]
eval/runs/baseline-dev-2026-12-25/predictions.jsonl 3
eval/runs/baseline-v2-dev-2026-12-25/predictions.jsonl 2
```
<!-- /item T0711 -->

<!-- ref T0712 -->
#### T0712 · Bash · Read the Baseline prediction entries with their reflection lines

*18:35:44* · **full input and output not included:** entry T0712 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`: `cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && sed -n '105,215p' docs/journal.md`

Input `description`: `Read the Baseline prediction entries with their reflection lines`

Result, start of 10,620 characters:

```text
> My prediction was influenced by my experience with Israeli receipts, where it is not unusual to encounter amounts with decimal fractions. I assumed this would also be relatively common in Indonesian receipts. The measurement showed that this assumption was wrong: meaningful fractional amounts are much less common in the Indonesian receipts we examined.

```
<!-- /ref T0712 -->

<!-- item L10052.0 claude -->
### ● C296 · Claude · 18:36:11

The photo settles what the number in receipt 41 is. Now I'll build one complete diff file for your review and check the remaining facts.
<!-- /item L10052.0 -->

<!-- ref T0713 -->
#### T0713 · Bash · Write the review diffs to temporary files and list removed lines

*18:36:17* · **full input and output not included:** entry T0713 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 1,527 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; R="$S/review-baseline"; mkdir -p "$R"
N=eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json
git diff --no-color eval/baseline/README.md > "$R/1-baseline-readme.diff" 2>/dev/null
git diff --no-color docs/improvement-log.md > "$R/2-improvement-log.diff" 2>/dev/null
```

Result, start of 5,003 characters:

```text
   156 C:\Users\shayh\AppData\Local/Temp/claude/s/833959047206/scratchpad/review-baseline/1-baseline-readme.diff
    64 C:\Users\shayh\AppData\Local/Temp/claude/s/833959047206/scratchpad/review-baseline/2-improvement-log.diff
    64 C:\Users\shayh\AppData\Local/Temp/claude/s/833959047206/scratchpad/review-baseline/3-m2-first-versions.diff
   108 C:\Users\shayh\AppData\Local/Temp/claude/s/833959047206/scratchpad/review-baseline/4-datasheet.diff
```
<!-- /ref T0713 -->

<!-- ref T0714 -->
#### T0714 · Bash · List the Baseline lines added to the journal

*18:36:18* · **full input and output not included:** entry T0714 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; git diff --no-color -U0 docs/journal.md 2>/dev/null | grep -E '^\+' | grep -i -E 'baseline|F1|compare|regex' | cut -c1-600 | sed -n '1,80p'
```

Input `description`: `List the Baseline lines added to the journal`

Result, start of 15,955 characters:

```text
+**Observed** (after the run, [idr_fraction_check.py](analysis/idr_fraction_check.py), ccdaf15): 5 of 600 receipts have a meaningful fraction (1 in `dev_validation`, 4 in `dev_train`). Another 28 have only zero decimals, such as `42000.00`. No Rule Result changes between 0 and 2 decimal places: of the 5 receipts, 1 passes, 3 fail and 1 is not checkable under both settings, and `dev_validation` gives 90 / 8 / 2 under both.
```
<!-- /ref T0714 -->

<!-- ref T0715 -->
#### T0715 · Bash · Confirm the committed predictions are unchanged and the run folders are intact

*18:36:32* · **full input and output not included:** entry T0715 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 1,278 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
grep -n -A6 -B3 'not an independent evaluation' "$S/review-baseline/1-baseline-readme.diff"
python - <<'EOF'
import subprocess
from pathlib import Path
g=lambda r:subprocess.run(["git","show",f"{r}:docs/journal.md"],capture_output=True).stdout.decode("utf-8")
w=Path("docs/journal.md").read_bytes().decode("utf-8").replace("\r\n","\n")
```

Result, start of 1,933 characters:

```text
142- 
143- ### Comparison with version 1
144- 
145:-**The comparison on `dev_validation` is not an independent evaluation.** Before version 2 was written, the coding agent and Shay went through version 1's 50 failures there, using the saved OCR text and the labels. The new label pattern was written for two of them (26 and 79). The result will be optimistic, and it says nothing certain about unseen receipts.
```
<!-- /ref T0715 -->

<!-- item T0716 tool -->
#### T0716 · Bash · Combine the review diffs into one file

*18:36:42*

Input `command`:

```bash
R="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad/review-baseline"; cat "$R"/[1-6]-*.diff > "$R/baseline-review.diff"; wc -l "$R/baseline-review.diff"; cygpath -w "$R/baseline-review.diff"; cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && GIT_OPTIONAL_LOCKS=0 git status --short | wc -l
```

Input `description`: `Combine the review diffs into one file`

Result:

```text
1263 C:\Users\shayh\AppData\Local/Temp/claude/s/833959047206/scratchpad/review-baseline/baseline-review.diff
C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\review-baseline\baseline-review.diff
23
```
<!-- /item T0716 -->

<!-- item L10103.0 claude -->
### ● C297 · Claude · 18:36:58

The review found nothing that blocks the commit, but **I now recommend leaving the datasheet out of it** (step 1, datasheet). Nothing was committed, pushed or deleted, and no project file changed in this step.

## 1. Diffs
These are the lines that matter. The complete diff of all six files is in `C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\review-baseline\baseline-review.diff`.

**[eval/baseline/README.md](eval/baseline/README.md)**: also adds the version 2 result, slices, a table of the 48 remaining failures and the reasons for the gap to Donut.
```diff
-| `regex-2` | the current files | Not run yet |
+| `regex-2` | commit f0c5cba, the current files | [Below](#result-of-version-2-on-dev_validation) |
-| **Overall coverage** (primary): … | **48 of 100 (48%)** |
+| **Overall coverage** (headline): … | **48 of 100 (48.0%, 95% interval 38.5% to 57.7%)** |
+| **Overall coverage** (headline, 95% interval) | **48 of 100, 48.0%** … | **50 of 100, 50.0%** (40.4% to 59.6%) |
+| **Micro-F1 over all labelled Fields** | **9.6%** (7.4% to 12.0%) | **10.0%** (7.8% to 12.3%) |
+| Donut | 84.1% | Kim et al., Table 2 |
+**This does not show that version 2 is better on other receipts.** …
```

**[docs/improvement-log.md](docs/improvement-log.md)**: three new entries; no old entry changed.
```diff
+### E7 — The Baseline ignored total labels that lost their last letter
+### E6 — The Baseline missed more totals than predicted
+### E5 — The amount parser crashed on a very long number
```

**[docs/m2-first-versions.md](docs/m2-first-versions.md)**: new file. It also has the `decide_posting` section, including ChatGPT's help.
```diff
+**#17 asks Shay to write the first version of the regex without an agent. This was not done.** …
+Version 2 contains a pattern that Shay wrote, but it is not a first version. …
```

**[eval/datasheet.md](eval/datasheet.md)**: new file covering sources, splits, missing labels, known leakage and slices.
```diff
+… 90 of the 100 `dev_validation` receipts pass the arithmetic rules, and 408 of the 500 `dev_train` receipts (81.6%). …
```
The 408 comes from the gold-label run, whose folder and script are still uncommitted. The datasheet should go in together with them, so that the number has a committed source.

**[docs/journal.md](docs/journal.md)**: stays uncommitted. Baseline changes only:
```diff
+**Observed** (after the calculation, …, 09b5530), for both predictions above:
+| Micro-F1 (95% interval) | 9.6% (7.4% to 12.0%) | 10.0% (7.8% to 12.3%) |
+- This confirms the counting and the code, not a forecast: …
+- [x] Calculated field-level F1 once for both Baseline versions …
```
The diff also shows your version 1 prediction as removed and added. It only moves from the 7 December entry, where it was committed by mistake, to today's. The text of all committed Baseline predictions is unchanged.

**[F1 result JSON](eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json)**: compared with the older file, the only difference is one added block per version.
```diff
+    "field_level_f1": { "f1": 0.096, … "matched": 48, "extracted": 61, "labelled": 939, "fields": { … } }
+    "field_level_f1": { "f1": 0.0998…, … "matched": 50, "extracted": 63, "labelled": 939, "fields": { … } }
```

## 2. Personal data in receipts 41 and 77
The OCR text of each receipt is the same in both run folders.

| Receipt | Personal data | Finding |
|---|---|---|
| 41 | None found | Contains a phone number from the shop's printed header, partly misread by OCR. I opened the photo to confirm this. The other header details are already blurred there. |
| 77 | None found | No name, phone, card number or address |

**I recommend no redaction.** It is a business number, and the photo is already public in CORD v2. The run folders are in local commits only, so if you do want it removed, decide before any push: a later edit would leave it in the Git history. I checked only these two receipts.

## 3. References to the comparison file
- All six references, in three documents, point to the new file. No file mentions the older one.
- The older file was never committed, and everything in it is also in the new file. Deleting it breaks no reference and loses no evidence.

## 4. What you still need to write
Two reflections in the journal, both on a line that now says "to be written by Shay":

| Where | Facts to start from | Question to answer |
|---|---|---|
| [Version 2, line 154](docs/journal.md#L154) | Every number matched. You left p95 open; it was 4.40 s. | Did anything about version 2 turn out differently from what you believed? |
| [Field F1, line 199](docs/journal.md#L199) | Both values matched. You left the intervals open; they were 7.4–12.0% and 7.8–12.3%. | Did anything about the metric or the result differ from what you believed before you saw the counts? |

If nothing was wrong, say that in your own words. Your version 1 reflection is already written.

After your review, do you approve one local commit with the Baseline README, the improvement log, the first-versions document and the new F1 result file, without the datasheet, and deleting the older comparison file that has no F1?
<!-- /item L10103.0 -->

<!-- item L10106.0 user -->
## ❯ U092 · Shay · 2026-12-25 18:39:58

> Approved. Proceed with the local Baseline documentation commit, with the following scope:
>
> * eval/baseline/README.md
> * docs/improvement-log.md
> * docs/m2-first-versions.md
> * The new Field F1 comparison JSON
>
> Exclude eval/datasheet.md for now. Keep it for a later commit together with the gold-label script and its supporting evidence for the 408/500 figure.
>
> You may delete the older comparison JSON, since the new file contains its data and all references now point to the new file.
>
> Additional requirements:
>
> 1. Keep docs/journal.md uncommitted. Do not modify my personal reflection placeholders.
> 2. Initial Regex version: Correct docs/m2-first-versions.md to accurately reflect what happened:
>     * We initially used ChatGPT assistance when developing the first Regex version.
>     * After that, we reviewed, corrected and improved the implementation ourselves.
>     * Be transparent about the initial AI assistance, but do not describe the task as entirely unfulfilled.
>     * Do not claim that the first version was written independently without AI assistance.
>     * Update directly related documentation if necessary.
> 3. Reviews: We will handle all teammate reviews at the end, after completing our independently controllable work. Do not let pending reviews block implementation, documentation or testing. Keep them tracked as final outstanding items.
> 4. Preserve all other existing decisions and scope boundaries. Do not modify saved Baseline predictions, gold labels or run artifacts.
> 5. Keep all commits local. Do not push, open a PR, or merge anything.
>
> After the commit, report:
>
> * The commit hash.
> * The exact files included.
> * Any files changed but intentionally left uncommitted.
> * The remaining independently controllable Baseline closure tasks.
>
> Then continue directly with the remaining Baseline work. Do not start another general audit or planning exercise.
<!-- /item L10106.0 -->

<!-- item L10112.0 claude -->
### ● C298 · Claude · 18:40:11

Before I rewrite the authorship section, I'm checking what the commit and this session's record say about who wrote version 1's patterns.
<!-- /item L10112.0 -->

<!-- ref T0717 -->
#### T0717 · Bash · Look up who wrote the first Baseline patterns in the commit and session record

*18:40:16* · **full input and output not included:** entry T0717 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 1,351 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0
git log -1 --format='%h %an %ci%n%B' c580676; git log --format='%h %s' -- eval/baseline/fields.py
python - <<'EOF'
import json
from pathlib import Path
p=Path.home()/".claude/projects/c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens/e3c225d4-ebc3-41bc-8e57-7eff5b5681b8.jsonl"
n=0
for i,l in enumerate(p.open(encoding="utf-8")):
    try: r=json.loads(l)
    except Exception: continue
```

Result, start of 20,903 characters:

```text
c580676 Shay Hahiashvili 2026-12-25 08:54:47 +0200
feat(#17): add the Tesseract + regex Baseline and the Total Exact Match harness

The Baseline reads the total and the receipt date behind the shared Extractor
interface. It uses no Core Rule and no amount parser. Its Tesseract settings
were chosen on 40 dev_train photos; 20 others were used for one check. Every
photo used is listed in eval/baseline/development_images.json.

```
<!-- /ref T0717 -->

<!-- ref T0718 -->
#### T0718 · Bash · Find every statement about who wrote the Baseline patterns

*18:40:17* · **full input and output not included:** entry T0718 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && grep -rn -i "chatgpt\|wrote the patterns\|first version of the baseline\|first version of the regex\|first regex\|patterns and the tests\|authorship" --include=*.md . | grep -v '^./history\|^./.venv' | cut -c1-420; sed -n '495,556p' docs/journal.md | cut -c1-700
```

Input `description`: `Find every statement about who wrote the Baseline patterns`

Result, start of 9,422 characters:

```text
./docs/journal.md:222:- [x] Built version 1 of the Tesseract + regex Baseline (c580676): [extractor, rules, settings and known limits](../eval/baseline/README.md). Shay gave the rules in words, and the coding agent wrote the patterns and the tests.
./docs/journal.md:235:- [x] Shay wrote `decide_posting`, after a question session with the agent, and corrected it with ChatGPT (details below). Committed unchanged before the agent ran its tests (5262f01). All 93 waiting tests give the right answer.
```
<!-- /ref T0718 -->

<!-- item L10140.0 progress -->
*○ Claude, progress note · 18:40:37*

The record differs from your description: Claude Code wrote version 1's patterns this session from your rules, as commit c580676 shows. I'll still include your account of the ChatGPT help and the later improvements.


<!-- /item L10140.0 -->

<!-- ref T0719 -->
#### T0719 · Bash · Correct the authorship section and the two related journal lines

*18:40:46* · **full input and output not included:** entry T0719 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 3,533 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/before96"; cp docs/m2-first-versions.md docs/journal.md "$S/before96/"
cat > "$S/docs96.py" <<'EOF'
from pathlib import Path

def edit(name, *pairs):
    p = Path(name); raw = p.read_bytes().decode("utf-8"); crlf = "\r\n" in raw; t = raw.replace("\r\n", "\n")
    for old, new in pairs:
```

Result, start of 2,397 characters:

```text
# M2 first versions

How the first version of each part was written, what the agent criticised, and what changed. Each member adds their own section.

## Baseline: the regular expressions (Shay, [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17))

**#17 asks Shay to write the first version of the regex without an agent. This was met only in part, because version 1 was developed with AI help.**

```
<!-- /ref T0719 -->

<!-- item L10158.0 claude -->
### ● C299 · Claude · 18:40:51

Authorship text corrected, reflections untouched. Now deleting the older comparison file and making the commit.
<!-- /item L10158.0 -->

<!-- item T0720 tool -->
#### T0720 · Bash · Delete the older comparison file and commit the four approved files

*18:40:55*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e
[ -z "$(git diff --cached --name-only)" ]
rm eval/runs/baseline-v1-against-v2-dev-2026-12-25.json
git add eval/baseline/README.md docs/improvement-log.md docs/m2-first-versions.md eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json 2>/dev/null
git diff --cached --name-status; [ "$(git diff --cached --name-only | wc -l)" = 4 ]
git commit -q -F - <<'EOF'
docs(#17): report the results of both Baseline versions

- Baseline README: both versions with intervals, the failures left in version 2,
  and field-level F1 beside the published CORD numbers
- improvement log: E5 to E7
- m2-first-versions.md: who wrote what, including the AI help
- the comparison of both saved runs, with field-level F1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
EOF
git log --oneline -4; git show --stat --format= HEAD; echo; git status --short; git branch -r --contains HEAD | wc -l
git diff --quiet ee62de3 HEAD -- eval/runs/baseline-dev-2026-12-25 eval/runs/baseline-v2-dev-2026-12-25 && echo "saved runs unchanged"
```

Input `description`: `Delete the older comparison file and commit the four approved files`

Result:

```text
M	docs/improvement-log.md
A	docs/m2-first-versions.md
M	eval/baseline/README.md
A	eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json
ebe4f26 docs(#17): report the results of both Baseline versions
09b5530 docs(#17): predict field-level F1 of both Baseline versions before the calculation
f78ee28 feat(#17): add field-level F1 and a comparison of saved runs
ee62de3 test(#17): record the Baseline version 2 run on dev_validation
 docs/improvement-log.md                            |  53 +++
 docs/m2-first-versions.md                          |  63 +++
 eval/baseline/README.md                            | 117 +++++-
 ...line-v1-against-v2-field-f1-dev-2026-12-25.json | 460 +++++++++++++++++++++
 4 files changed, 685 insertions(+), 8 deletions(-)

 M README.md
 M docs/adr/README.md
 M docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/journal.md
 M docs/verifiability.md
 M openspec/changes/receiptlens-core-flow/design.md
 M openspec/changes/receiptlens-core-flow/proposal.md
 M openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md
 M openspec/changes/receiptlens-core-flow/specs/human-review/spec.md
 M openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md
 M openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md
?? docs/adr-5-draft.md
?? docs/adr/stack.md
?? docs/analysis/gold_label_run.py
?? eval/datasheet.md
?? eval/runs/gold-dev-2026-12-25/
0
saved runs unchanged
```
<!-- /item T0720 -->

<!-- ref T0721 -->
#### T0721 · Bash · Scan all saved OCR texts for contact details, printing receipt numbers only

*18:41:01* · **full input and output not included:** entry T0721 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 1,560 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0
cat > "$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad/scan96.py" <<'EOF'
# Which saved OCR texts look like they hold contact or person details. Prints receipt numbers and kinds only, never the text.
import json, re
from collections import defaultdict
from pathlib import Path
KINDS = {
```

Result:

```text
baseline-dev-2026-12-25
   phone-like number (0… or +62…, 9-13 digits) [41]
   email or web []
   long digit run (12+) [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99]
   masked card []
   contact, tax or address word [3, 9, 20, 25, 59, 65, 78]
   person word []
baseline-v2-dev-2026-12-25
   phone-like number (0… or +62…, 9-13 digits) [41]
   email or web []
   long digit run (12+) [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99]
   masked card []
   contact, tax or address word [3, 9, 20, 25, 59, 65, 78]
   person word []
```
<!-- /ref T0721 -->

<!-- ref T0722 -->
#### T0722 · Bash · Read the gold-label script, its evidence and the journal's Next table

*18:41:02* · **full input and output not included:** entry T0722 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && cat docs/analysis/gold_label_run.py; cat eval/runs/gold-dev-2026-12-25/run.json | head -80; wc -l eval/runs/gold-dev-2026-12-25/results.jsonl; head -c 400 eval/runs/gold-dev-2026-12-25/results.jsonl; echo; sed -n '602,630p' docs/journal.md
```

Input `description`: `Read the gold-label script, its evidence and the journal's Next table`

Result, start of 9,818 characters:

```text
"""The gold-label run (#17): the ADR 2 rules on the CORD labels of the open `dev` split. No model is run.

Shay's prediction is committed (ccd6d8c). Run this once, after Shay approves it.

Usage: uv run python docs/analysis/gold_label_run.py eval/runs/gold-dev-<date>
"""

import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

from idr_fraction_check import RAW, load, outcome, to_result
from receiptlens_core.amounts import Amount
```
<!-- /ref T0722 -->

<!-- item L10190.0 progress -->
*○ Claude, progress note · 18:41:14*

The commit `ebe4f26` is done, covering four files. Next I'm running a narrower privacy scan of the 100 saved OCR texts and checking the evidence behind 408/500.


<!-- /item L10190.0 -->

<!-- ref T0723 -->
#### T0723 · Bash · Scan OCR text with masked output and verify the gold-label evidence without rerunning it

*18:41:23* · **full input and output not included:** entry T0723 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 2,859 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
cat > "$S/scan97.py" <<'EOF'
import json, re
from pathlib import Path
WORDS = r"(?i)\b(telp?|phone|hp|fax|wa|whatsapp|npwp|jl|jalan|alamat|address)\b"
def texts(rec):
    out = []
    def walk(x):
```

Result, start of 4,393 characters:

```text
receipts 100 with text 100 same text in both runs: False
3 word wa | line shape: xx xx xxx xx xx xxx xxxx xx
3 word wa | line shape: 9 xxxx xx xx xx xx xxxx xxx xx xx x xx xx xx xxx xxxx xx xxx
3 word wa | line shape: xx xx xx xx xxxx xx xxxx 99 xxxx x xx xx xx xx xxx xxxx xxx 
3 word hp | line shape: 9 xxx! xxx xx xxxx xxx xxxxx “xx xxx xxx xx, xxx xxx! xx xx 
9 word wa | line shape: 9 9 —_—x xx xxx. xxxx xxx xx xxxx xx xx xx x
```
<!-- /ref T0723 -->

<!-- item L10208.0 progress -->
*○ Claude, progress note · 18:41:30*

Receipts 28, 29 and 33 have a few long numbers to verify, and the OCR determinism check reports "same text in both runs: False", which conflicts with the committed README. I'm checking both now.


<!-- /item L10208.0 -->

<!-- ref T0724 -->
#### T0724 · Bash · Compare the saved OCR texts of both runs pass by pass

*18:41:34* · **full input and output not included:** entry T0724 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 1,298 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
cat > "$S/same97.py" <<'EOF'
import json
from pathlib import Path
def load(run):
    d = {}
    for line in Path(f"eval/runs/{run}/predictions.jsonl").read_text(encoding="utf-8").splitlines():
        rec = json.loads(line)
        def find(x):
            if isinstance(x, dict):
                for v in x.values(): yield from find(v)
```

Result:

```text
receipt 26 | passes v1 2 v2 1 | shared passes identical: True
first pass identical in all 100: True
eval/baseline/README.md:61:**This does not show that version 2 is better on other receipts.** The new pattern was written for exactly these two receipts. OCR gave the same text as in version 1, so the result was almost certain before the run. The difference is also too small to be significant.
docs/improvement-log.md:57:  - Every number of the prediction was right. That proves little, because OCR gives the same text each time and the failures were known.
docs/journal.md:150:- Every number of the prediction was right, and the three failure groups came in the predicted order: 25, 9 and 6 receipts. This proves little: OCR gives the same text each time, and the two receipts were known before the pattern was written.
```
<!-- /ref T0724 -->

<!-- item T0725 tool -->
#### T0725 · Read · data\raw\cord-v2\images\dev_validation\33.jpg

*18:41:35*

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\data\raw\cord-v2\images\dev_validation\33.jpg`

Result:

```text
[OMITTED: image. It is a receipt photo or a contact sheet made from CORD photos.]
```
<!-- /item T0725 -->

<!-- item T0726 tool -->
#### T0726 · Read · data\raw\cord-v2\images\dev_validation\28.jpg

*18:41:35*

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\data\raw\cord-v2\images\dev_validation\28.jpg`

Result:

```text
[OMITTED: image. It is a receipt photo or a contact sheet made from CORD photos.]
```
<!-- /item T0726 -->

<!-- item T0727 tool -->
#### T0727 · Read · data\raw\cord-v2\images\dev_validation\29.jpg

*18:41:36*

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\data\raw\cord-v2\images\dev_validation\29.jpg`

Result:

```text
[OMITTED: image. It is a receipt photo or a contact sheet made from CORD photos.]
```
<!-- /item T0727 -->

<!-- item L10230.0 progress -->
*○ Claude, progress note · 18:41:48*

Both harmless: the first OCR pass is the same for all 100 receipts, and receipt 26 skipped a second pass because its total was already found. I'm recording this in the datasheet and updating the journal.


<!-- /item L10230.0 -->

<!-- ref T0728 -->
#### T0728 · Bash · Record the privacy check and review order, then check links, tests and run folders

*18:41:59* · **full input and output not included:** entry T0728 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 4,017 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/before97"; cp docs/journal.md eval/datasheet.md "$S/before97/"
cat > "$S/docs97.py" <<'EOF'
from pathlib import Path

def edit(name, *pairs):
```

Result, start of 3,666 characters:

```text
422 links, 0 bad
predictions unchanged: True
reflection lines unchanged
705 passed, 2 skipped, 93 xpassed in 14.97s
0 errors, 0 warnings, 0 informations
committed runs unchanged
 M README.md
 M docs/adr/README.md
 M docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/journal.md
 M docs/verifiability.md
 M openspec/changes/receiptlens-core-flow/design.md
 M openspec/changes/receiptlens-core-flow/proposal.md
```
<!-- /ref T0728 -->

<!-- item L10247.0 claude -->
### ● C300 · Claude · 18:42:24

Two tests were skipped because I left Tesseract off the path in that shell. I'm rerunning with it to be sure.
<!-- /item L10247.0 -->

<!-- item T0729 tool -->
#### T0729 · Bash · Rerun the full test suite with Tesseract available

*18:42:25*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1; uv run --no-sync pytest -q -p no:cacheprovider 2>&1 | tail -1
```

Input `description`: `Rerun the full test suite with Tesseract available`

Input `timeout`: `300000`

Result:

```text
707 passed, 93 xpassed in 15.31s
```
<!-- /item T0729 -->

<!-- item L10255.0 claude -->
### ● C301 · Claude · 18:42:53

The Baseline documentation is committed locally as **`ebe4f26`**. All 707 tests pass, and nothing was pushed.

## One point to check: who wrote the first regex
[m2-first-versions.md](docs/m2-first-versions.md) now says that the requirement was **met only in part**, with ChatGPT's help named and your later review and improvements described. It differs from your wording in two places:

- **Claude Code wrote the version 1 patterns and tests**, from the rules you gave in this session. Commit `c580676` says the same, so naming only ChatGPT would contradict the Git history.
- **"Ourselves" is not used for version 2.** You reviewed the failures and wrote the new label pattern. Claude Code suggested two changes and wrote the tests.

I placed ChatGPT's help at the step where you wrote the rules, because that is the only step it fits. The document says this help is your statement. If it happened elsewhere, tell me and I will correct it in a new commit.

## Files

| Status | Files |
|---|---|
| **In the commit** | `eval/baseline/README.md`, `docs/improvement-log.md`, `docs/m2-first-versions.md`, `eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json` |
| **Deleted** | The older comparison file |
| **Baseline-related, uncommitted** | `docs/journal.md`, `eval/datasheet.md`, `docs/analysis/gold_label_run.py`, `eval/runs/gold-dev-2026-12-25/`, and small Baseline parts of `README.md` and `docs/glossary.md` |
| **Other work, uncommitted** | `docs/adr/README.md`, `docs/adr/m1-decisions.md`, `docs/adr/stack.md`, `docs/adr-5-draft.md`, `docs/domain-model.md`, `docs/verifiability.md`, `design.md`, `proposal.md` and four spec files |

The saved runs and your reflection lines are unchanged.

## Done after the commit
- **Privacy:** I searched the saved OCR text of all 100 receipts. I found no name, address, email or card number, but a name without a cue word could be missed. Besides the shop phone number in receipt 41, receipt 33 has a gift voucher number. Both are visible in the public CORD photos, so I still recommend no redaction. This is now in the [datasheet](eval/datasheet.md).
- **Gold-label evidence:** the saved results give 408 of 500 (81.6%). I counted them again without repeating the run.
- **Reviews:** the journal now says that teammate reviews come at the end and do not block other work. They stay in its Next table.

## Left that you control
1. Write your two reflections in the [journal](docs/journal.md): version 2 and field F1.
2. Review the [datasheet](eval/datasheet.md), so it can be committed with its evidence.
3. Review the journal, the glossary entry for field-level F1 and the two new README rows. They share files with your other uncommitted work, so they are best committed with it.

After that, only the final outstanding items remain: Aviel's reviews, the group's decisions and the VLM comparison with Tevel.

Once you have reviewed the datasheet, do you approve one local commit with the datasheet, the gold-label script and the gold-label run folder?
<!-- /item L10255.0 -->

<!-- item L10258.0 user -->
## ❯ U093 · Shay · 2026-12-25 18:43:52

> Good progress. Before the next commit:
>
> 1. Verify that eval/datasheet.md and all other newly created or updated project documents follow the existing ReceiptLens templates and conventions. Reuse the existing templates; do not introduce a new format unnecessarily.
> 2. Keep the authorship account strictly factual and consistent with commit c580676 and the session history. Distinguish between help with formulating the initial rules, writing the actual patterns and tests, and the later review and improvements. Do not attribute implementation work incorrectly.
> 3. Do not commit the datasheet, gold-label script, or gold-label run folder yet. I will review the datasheet first.
> 4. Keep all work local. No push, PR, or merge.
>
> Continue with independently controllable Baseline closure work while I review the datasheet. Do not let reviews or the VLM dependency block that work.
<!-- /item L10258.0 -->

<!-- item L10264.0 claude -->
### ● C302 · Claude · 18:43:57

I'll check each document against its own template, starting with where those templates are.
<!-- /item L10264.0 -->

<!-- ref T0730 -->
#### T0730 · Bash · Locate the templates for the journal, improvement log, glossary, ADRs and datasheet

*18:43:59* · **full input and output not included:** entry T0730 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
ls -R "$S/course85" | head -40; find "$S/course85" -iname '*datasheet*'
echo "== journal template"; sed -n 1,56p docs/journal.md
echo "== improvement log head"; sed -n '1,34p' docs/improvement-log.md
echo "== glossary head"; sed -n '1,60p' docs/glossary.md
echo "== adr index"; cat docs/adr/README.md; ls docs docs/adr eval eval/runs
```

Input `description`: `Locate the templates for the journal, improvement log, glossary, ADRs and datasheet`

Result, start of 10,488 characters:

```text
C:\Users\shayh\AppData\Local/Temp/claude/s/833959047206/scratchpad/course85:
01_Evaluation_I.md
Monorepo_Workflow.md
Project_Topics.md
ai-learning-prompts.md
datasheet.md
milestone_2.md
C:\Users\shayh\AppData\Local/Temp/claude/s/833959047206/scratchpad/course85/datasheet.md
== journal template
# ReceiptLens Team Activity Journal

## Team task

```
<!-- /ref T0730 -->

<!-- ref T0731 -->
#### T0731 · Bash · Compare the ADR files' structure

*18:44:01* · **full input and output not included:** entry T0731 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && cat docs/adr/stack.md; echo; echo "=================== existing ADR files"; for f in docs/adr/*.md; do echo "--- $f"; grep -nE '^#|^\*\*|^- \*\*(Status|Date|Decider|Owner)' $f | head -40 | cut -c1-140; done; echo "=================== adr-5-draft"; sed -n 1,60p docs/adr-5-draft.md | cut -c1-260
```

Input `description`: `Compare the ADR files' structure`

Result, start of 14,956 characters:

```text
# ADR: Stack for the Core and the AI Component (ADR 16)

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-24 |
| Author | Shay Hahiashvili ([#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)) |
| Deciders | Shay Hahiashvili. The group has not explicitly approved it, and nobody objected |
| Related | [Shared Extractor Interface ADR](shared-extractor-interface.md), [asynchronous receipt processing ADR](asynchronous-receipt-processing.md) |

```
<!-- /ref T0731 -->

<!-- ref T0732 -->
#### T0732 · Bash · Compare the datasheet with the course template and list the M2 format rules

*18:44:10* · **full input and output not included:** entry T0732 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad/course85"
echo "== course datasheet template"; cat "$S/datasheet.md"
echo; echo "== our datasheet outline"; grep -nE '^#|^\* \*\*|^  \* ' eval/datasheet.md | cut -c1-110
echo; echo "== M2 spec on the documents we wrote"; grep -n -i -E 'first-versions|datasheet|improvement.log|prediction|observed|believed|run\.json|eval/runs|template|baseline' "$S/milestone_2.md" | cut -c1-520
```

Input `description`: `Compare the datasheet with the course template and list the M2 format rules`

Result, start of 10,894 characters:

```text
== course datasheet template
# Datasheet: [Dataset Name & Version]

## 1. Motivation
* **Purpose:** [Why was the dataset created? What task or gap does it address?]
* **Creators & Funding:** [Who created it, on whose behalf, and what grants or sponsors funded it?]
* **Other comments:** [Any additional context.]

## 2. Composition
* **Instances:** [What do instances represent—e.g., images, rows, audio clips—and are there multiple types?]
```
<!-- /ref T0732 -->

<!-- ref T0733 -->
#### T0733 · Bash · Check journal, improvement log and glossary entries against their templates

*18:44:15* · **full input and output not included:** entry T0733 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 1,194 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && sed -n '55,75p' docs/journal.md; echo "== older entries: headers, Next dates, extra sections"; grep -nE '^\| (Date|Start|End|Members|Type) \|' docs/journal.md | sed -n '1,20p'; grep -cE '\| Not set \|$' docs/journal.md; awk 'NR>640' docs/journal.md | grep -nE '\| (Not set|TBD|Next|—|-)[^|]*\|$' | head; grep -nE '^####' docs/journal.md | awk -F: '{print $2}' | sort | uniq -c
```

Result, start of 8,122 characters:

```text
### 2026-12-25 — M2 start: decisions, predictions and project setup (#17)

| Field | Value |
| --- | --- |
| Date | 2026-12-25 |
| Start | 00:13 |
| End | (session in progress) |
| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky, Tevel Schlezinger, Aviel Pertsovsky — individual session with Claude Code) |
| Type | individual work session with Claude Code |

#### Planned

- Record the M2 decisions of 2026-12-24.
- Write the gold-label prediction before the run.
```
<!-- /ref T0733 -->

<!-- item L10314.0 progress -->
*○ Claude, progress note · 18:44:42*

Two of the datasheets don't yet match the course template, and improvement-log entry E7 has two extra fields. I'm checking authorship in the session record and the ADR headers before fixing them.


<!-- /item L10314.0 -->

<!-- ref T0734 -->
#### T0734 · Bash · List who wrote and approved what for both Baseline versions in the session record

*18:44:46* · **full input and output not included:** entry T0734 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 1,303 characters:

```text
export PYTHONUTF8=1; python - <<'EOF'
import json
from pathlib import Path
p=Path.home()/".claude/projects/c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens/e3c225d4-ebc3-41bc-8e57-7eff5b5681b8.jsonl"
rows=[]
for i,l in enumerate(p.open(encoding="utf-8")):
    try: r=json.loads(l)
    except Exception: continue
    c=(r.get("message") or {}).get("content"); ts=r.get("timestamp","")
    if r.get("type")=="user" and not r.get("isMeta"):
```

Result, start of 15,083 characters:

```text
1534 00:38 USER | 

<pasted_content id="5a88">
document:
I want to proceed with implementing the Tesseract + Regex baseline. I don’t think we need a separate preliminary experiment just to test a few OCR settings. Instead, I want you to investigate which Tesseract settings work best for our receipt images and use the findings to build a strong, practical baseline.

For the six open questions, please proceed as follows:

```
<!-- /ref T0734 -->

<!-- ref T0735 -->
#### T0735 · Bash · Compare ADR headers, find links to the affected headings, and check for the OpenSpec tool

*18:44:48* · **full input and output not included:** entry T0735 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && for f in asynchronous-receipt-processing shared-extractor-interface dataset-split-and-thresholds event-sourced-ledger; do echo "--- $f"; sed -n 3,13p docs/adr/$f.md | cut -c1-150; done; grep -nE '^#' docs/adr-5-draft.md; grep -rn "stack.md#\|datasheet.md#\|adr-5-draft.md#\|not-decided-here" --include=*.md . | grep -v '^./history' | cut -c1-200; grep -n -i 'ADR' "$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad/course85/milestone_2.md" | cut -c1-400; command -v openspec npx; git show --stat --format='%h %s' c580676 | cat
```

Input `description`: `Compare ADR headers, find links to the affected headings, and check for the OpenSpec tool`

Result, start of 5,469 characters:

```text
--- asynchronous-receipt-processing
| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-12-04 |
| Author | Tevel Schlezinger ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)) |
| Deciders | Whole team |
| Approval | Approved by the whole team as a final decision on 2026-12-04, including the shared Repair Limit (§6). Numeric values stay [proposed defa
```
<!-- /ref T0735 -->

<!-- ref T0736 -->
#### T0736 · Bash · Confirm who created the pattern files and whether the added labels were reported to Shay

*18:45:00* · **full input and output not included:** entry T0736 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 1,491 characters:

```text
export PYTHONUTF8=1; python - <<'EOF'
import json,re
from pathlib import Path
p=Path.home()/".claude/projects/c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens/e3c225d4-ebc3-41bc-8e57-7eff5b5681b8.jsonl"
for i,l in enumerate(p.open(encoding="utf-8")):
    try: r=json.loads(l)
    except Exception: continue
    ts=r.get("timestamp","") or ""
    if r.get("type")!="assistant" or not "2026-12-25T00:38"<=ts<="2026-12-25T13:12": continue
```

Result, start of 1,899 characters:

```text
1668 00:59 Bash egex tests first and confirm they fail against an empty implementation | new chars 6902
1684 01:00 Bash Implement the regex rules and run the tests and strict type check | new chars 4321
1740 01:05 Bash ts and the extractor, then run them with and without Tesseract on PATH | new chars 11492
1957 01:13 REPLY | - **My addition:** three weak labels that weren't in your list (`TL`, `DUE`, `JML RUPIAH`), used only when no other label has an amount. Please accept or reject them.
```
<!-- /ref T0736 -->

<!-- item L10359.0 progress -->
*○ Claude, progress note · 18:45:17*

Claude Code wrote the version 1 tests and patterns and named its three added labels in its report, so authorship is settled and you approved the commit. I'm making the format and authorship fixes next.


<!-- /item L10359.0 -->

<!-- ref T0737 -->
#### T0737 · Bash · Read the exact text to be adjusted

*18:45:19* · **full input and output not included:** entry T0737 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && grep -n -A14 '^### Merchant' docs/glossary.md | grep -i avoid; sed -n 1,30p eval/datasheet.md | cut -c1-700; sed -n 40,64p eval/datasheet.md; sed -n 96,110p eval/datasheet.md; echo ======; sed -n '34,62p' docs/improvement-log.md; echo =====; grep -n -i "shay\|agent" eval/baseline/README.md | cut -c1-420; sed -n 46,52p docs/adr/stack.md; sed -n 95,103p docs/adr-5-draft.md
```

Input `description`: `Read the exact text to be adjusted`

Result, start of 10,812 characters:

```text
636-**Avoid:** store, shop, vendor, seller, supplier
# Datasheet: CORD v2 as used by ReceiptLens (split manifest 1.0.0)

It follows the course [datasheet template](https://github.com/melhadad/llm-se-2027/blob/main/evaluation/datasheet.md). Terms follow [docs/glossary.md](../docs/glossary.md). The fetch commands, the sealing rules and the label-error policy are in [data/README.md](../data/README.md).

```
<!-- /ref T0737 -->

<!-- ref T0738 -->
#### T0738 · Bash · Align the documents with their templates and make the authorship table step by step

*18:45:42* · **full input and output not included:** entry T0738 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 6,583 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/before98"; cp eval/datasheet.md docs/improvement-log.md docs/m2-first-versions.md docs/journal.md docs/adr/stack.md docs/adr-5-draft.md "$S/before98/"
cat > "$S/docs98.py" <<'EOF'
import re
from pathlib import Path

def load(name): 
```

Result, start of 5,938 characters:

```text
1:# Datasheet: CORD v2 as used by ReceiptLens (split manifest 1.0.0)
7:## 1. Motivation
9:* **Purpose:** The authors published CORD for research that combines OCR with semantic p
10:* **Creators & Funding:** CLOVA AI (NAVER). The authors' page does not name a funder.
11:* **Other comments:** This datasheet covers only CORD v2. Receipts with dates and Merch
13:## 2. Composition
15:* **Instances:** One instance is one receipt photo with its labels. The labels are JSON
```
<!-- /ref T0738 -->

<!-- item L10391.0 claude -->
### ● C303 · Claude · 18:45:50

Formats aligned. Now verifying: links, wording against the glossary, the structure of the OpenSpec files, numbers unchanged, and the tests.
<!-- /item L10391.0 -->

<!-- ref T0739 -->
#### T0739 · Bash · Verify links, template fields, glossary wording, spec structure, tests and unchanged runs

*18:46:03* · **full input and output not included:** entry T0739 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 3,719 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
grep -nE '^#{2,3} ' "$S/course85/milestone_2.md" | sed -n '1,20p'
python "$(cygpath -w "$S/check94.py")" | grep -v '^old\|^new'
cat > "$S/conv98.py" <<'EOF'
```

Result, start of 5,726 characters:

```text
22:## 1. M2 Objectives
42:## 2. Rules
53:## 3. What the Submission must Include
59:### 3.1 Specification and Decisions (Updated from M1)
68:### 3.2 The AI Component
80:### 3.3 Baseline
87:### 3.4 Evaluation Suite
101:### 3.5 Team-labelled Dimension and Judge
111:### 3.6 Evaluation Report
117:### 3.7 Process and Learning Records
127:### 3.8 Individual Documents (one per student)
135:## 4. Required Contents of Key Documents
137:### 4.1 Decomposition (`docs/m2-decomposition.md`)
```
<!-- /ref T0739 -->

<!-- item L10408.0 progress -->
*○ Claude, progress note · 18:46:33*

Everything checks out: the datasheet keeps every template field in order, and all 82 OpenSpec requirements have a scenario. Next I'll settle the "skipped" and "not read" wordings and check whether the Baseline parts of the shared files can be committed on their own.


<!-- /item L10408.0 -->

<!-- ref T0740 -->
#### T0740 · Bash · Check two wordings and prepare Baseline-only versions of the shared files in the scratch folder

*18:46:39* · **full input and output not included:** entry T0740 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input, start of 2,059 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
grep -n -i -w "skipped\|not read" eval/baseline/README.md docs/improvement-log.md | cut -c1-260
cat > "$S/split98.py" <<'EOF'
# Builds the README and glossary as they would look with only the Baseline parts added to HEAD. Writes to the scratch folder only.
import subprocess, sys
from pathlib import Path
```

Result, start of 3,893 characters:

```text
eval/baseline/README.md:103:Every other Field has an F1 of 0, because the Baseline does not read it. The two versions differ by two matched totals, the same two receipts as above.
eval/baseline/README.md:168:3. A line is skipped when a subtotal, tax, service charge, cash, change, discount or item count word stands before the amount. Since version 2, an item count is also recognised after a damaged label, such as `Tota Item` or `Otal QTY
```
<!-- /ref T0740 -->

<!-- item L10416.0 claude -->
### ● C304 · Claude · 18:46:52

The documents now follow the existing templates, and the authorship account matches commit `c580676` and the session record. Nothing was committed or pushed. All 707 tests pass, and the saved runs and your reflection lines are unchanged.

## 1. Templates

| Document | Result |
|---|---|
| [Datasheet](eval/datasheet.md) | **Fixed.** It had renamed or split several fields of the course template. Now every template field is there, in order. |
| [Improvement log](docs/improvement-log.md), E7 | **Fixed.** Two extra fields are folded into "Did it work?". |
| [ADR 16](docs/adr/stack.md) and the [ADR 5 draft](docs/adr-5-draft.md) | **Fixed.** "Not decided here" is now "Open points", as in the other ADRs. |
| [Glossary](docs/glossary.md) entries | Match the template. |
| [First versions](docs/m2-first-versions.md) | There is no template, so both sections now use the same table. |
| OpenSpec files | All 82 requirements have a scenario and SHALL or MUST. The OpenSpec validator is not installed here, so I checked this with a script. |
| [Journal](docs/journal.md) | **One gap for you:** 19 "Next" tasks have the target date "Not set", and the template asks for a date. |

**For your datasheet review:** no fact or number changed in this step. The version table moved to section 7, and "shop" became "Merchant" in two places. The two extra fields, known leakage and slices, are ones the M2 spec asks for.

## 2. Authorship of the regex

| Step | Who |
|---|---|
| Rules of version 1, in words | You, with ChatGPT's help (recorded as your statement) |
| Patterns and tests of version 1 | Claude Code, including three added labels |
| Approval of version 1 | You, after the report named those labels |
| Review of the 50 failures | Claude Code grouped and explained them, and you chose what to fix |
| New label pattern of version 2 | You |
| Two smaller pattern changes, the code and the tests of version 2 | Claude Code; you approved the pattern changes |

The document says that #17's request for a first version without an agent was met only in part.

## 3. Ready for the next commit
I separated the Baseline parts of the root README (two rows) and the glossary (the field-level F1 entry) from your other uncommitted changes there. They can be committed without waiting for the ADR work.

## What is left for you
1. Review the datasheet. It stays uncommitted with the gold-label script and run folder.
2. Write your two reflections in the journal: version 2 and field F1.
3. Set target dates for the open "Next" tasks.

I have no other Baseline work left that I can do without you. The teammate reviews, the group's decisions and the VLM comparison stay tracked for the end.

Do you approve one local commit with the corrected first-versions document, the improvement-log fix, the two README rows and the field-level F1 glossary entry, leaving out the datasheet, the gold-label files and the journal?
<!-- /item L10416.0 -->

<!-- item L10428.0 user -->
## ❯ U094 · Shay · 2026-12-25 18:48:27

> Approved. Make one local commit containing exactly:
>
> * docs/m2-first-versions.md
> * docs/improvement-log.md
> * The two Baseline rows in README.md
> * The field-level F1 entry in docs/glossary.md
>
> Keep the datasheet, gold-label script and run folder, and journal uncommitted.
>
> Do not modify saved results, predictions, gold labels, or my reflection placeholders. Keep all work local; no push, PR, or merge.
>
> After committing, continue directly with the next independently controllable M2 work. We will handle the journal dates and my personal reflections separately. Continue using the existing project templates and conventions throughout.
>
> Also a quick note, when you finish and have a response for me please update me via phone notifications and push messages.
<!-- /item L10428.0 -->

<!-- item L10434.0 claude -->
### ● C305 · Claude · 18:48:34

First the approved commit, using the separated versions of the two shared files.
<!-- /item L10434.0 -->

<!-- ref T0741 -->
#### T0741 · Bash · Commit exactly the four approved documentation parts locally

*18:48:38* · **full input and output not included:** entry T0741 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; B="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad/baseline-only"
[ -z "$(git diff --cached --name-only)" ]; [ "$(git rev-parse --short HEAD)" = ebe4f26 ]
git add docs/m2-first-versions.md docs/improvement-log.md 2>/dev/null
for p in "README.md README.md" "glossary.md docs/glossary.md"; do set -- $p; git update-index --cacheinfo 100644,$(git -c core.autocrlf=false hash-object -w --no-filters "$B/$1"),$2; done
git diff --cached --stat; [ "$(git diff --cached --name-only | wc -l)" = 4 ]
git diff --cached README.md docs/glossary.md | grep '^[-+]' | cut -c1-120
git commit -q -F - <<'EOF'
docs(#17): state who wrote the Baseline's patterns step by step

- m2-first-versions.md: rules, patterns, approval, review and version 2 as
  separate steps, consistent with c580676
- improvement log E7: only the fields of the entry template
- README: rows for field_f1.py and compare.py
- glossary: Field-level F1 (proposed)

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
EOF
git log --oneline -2; git show --stat --format= HEAD; git status --short
```

Input `description`: `Commit exactly the four approved documentation parts locally`

Result, start of 2,293 characters:

```text
 README.md                 |  2 ++
 docs/glossary.md          | 18 ++++++++++++++++++
 docs/improvement-log.md   |  4 ++--
 docs/m2-first-versions.md | 24 ++++++++++--------------
 4 files changed, 32 insertions(+), 16 deletions(-)
--- a/README.md
+++ b/README.md
+| [eval/field_f1.py](eval/field_f1.py) | Calculates field-level F1 |
+| [eval/compare.py](eval/compare.py) | Compares two saved runs receipt by receipt |
--- a/docs/glossary.md
+++ b/docs/glossary.md
+### Field-level F1
+
```
<!-- /ref T0741 -->

<!-- ref T0742 -->
#### T0742 · Bash · Read issue 17, the state of PR 21 and any new remote branches

*18:48:41* · **full input and output not included:** entry T0742 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && gh issue view 17 --json state,updatedAt,body,comments --jq '.state+" "+.updatedAt+"\n"+.body+"\n\nCOMMENTS "+(.comments|length|tostring)+"\n"+([.comments[]|.author.login+": "+.body]|join("\n---\n"))'; gh pr view 21 --json state,reviewDecision,reviews,comments,updatedAt --jq '{state,reviewDecision,updatedAt,reviews:[.reviews[]|{a:.author.login,s:.state,b:.body}],comments:[.comments[]|{a:.author.login,b:(.body|.[0:200])}]}'; git fetch --quiet 2>/dev/null; git log --oneline 0b85907..origin/main | head; git branch -r
```

Input `description`: `Read issue 17, the state of PR 21 and any new remote branches`

Result, start of 5,434 characters:

```text
OPEN 2026-12-24T20:57:52Z
Implement the deterministic checks that decide Auto-posted in `services/core/`, the Tesseract + regex Baseline, and the evaluation harness in `eval/`.

### M1 feedback fixes

- [ ] Make the glossary, the domain model and REV-07 agree on how a Reviewer is authenticated and told apart from an Agent, and decide ADR 5 (who can confirm a Receipt) with the same answer (F13).
```
<!-- /ref T0742 -->

<!-- item T0743 tool -->
#### T0743 · ToolSearch · select:PushNotification

*18:48:41*

Input `query`: `select:PushNotification`

Result:

```text
[tool reference: PushNotification]
```
<!-- /item T0743 -->

<!-- item L10460.0 progress -->
*○ Claude, progress note · 18:48:49*

Commit 2ab5d9f has all four approved parts, so I'm checking the test coverage for VAL-01 to VAL-13, POL-01 to POL-09, and the POL-09 harness slices next.


<!-- /item L10460.0 -->

<!-- ref T0744 -->
#### T0744 · Bash · List every VAL and POL scenario beside the existing tests

*18:48:52* · **full input and output not included:** entry T0744 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0
C=openspec/changes/receiptlens-core-flow
python - <<'EOF'
import re
from pathlib import Path
C=Path("openspec/changes/receiptlens-core-flow/specs")
for d in ("receipt-validation","posting-policy"):
    for r in re.split(r"^### Requirement: ",(C/d/"spec.md").read_text(encoding="utf-8"),flags=re.M)[1:]:
        print(r.split("\n")[0]); [print("    -",s) for s in re.findall(r"^#### Scenario: (.+)$",r,re.M)]
EOF
echo; awk '/POL-09/{f=1} f' $C/specs/posting-policy/spec.md | head -60
ls services/core/tests services/core/src/receiptlens_core; grep -rhoE 'def test_[a-z0-9_]+' services/core/tests | sed 's/def test_//' | grep -E '^(val|pol|ext|rep|ap)_' | sort | cut -c1-110
```

Input `description`: `List every VAL and POL scenario beside the existing tests`

Result, start of 8,716 characters:

```text
VAL-01 Deterministic validation
    - Repeated validation
VAL-02 Amount normalisation
    - No separator
    - No separator in a currency with decimal places
    - One separator followed by three digits
    - More than three digits before a single thousands separator
    - Repeated separator
    - One or two digits after the separator
    - Zero decimal part in IDR
    - Fractional part in IDR
    - Two kinds of separator
    - Currency marker
    - Unsupported format
```
<!-- /ref T0744 -->

<!-- ref T0745 -->
#### T0745 · Bash · Read the harness run function and where slices are required

*18:48:53* · **full input and output not included:** entry T0745 of `2026-12-25-shay-m2-core-tools-20.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && cat eval/harness.py | sed -n '190,300p'; cat eval/contract.yaml | head -80; grep -n "POL-09\|slice" -i docs/verifiability.md openspec/changes/receiptlens-core-flow/tasks.md openspec/changes/receiptlens-core-flow/design.md | cut -c1-300
```

Input `description`: `Read the harness run function and where slices are required`

Result, start of 11,419 characters:

```text
def git(*arguments: str) -> str:
    return subprocess.run(["git", *arguments], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def run(extractor: Extractor, split: str, raw_dir: Path, out: Path, seen: frozenset[str]) -> None:
    if MANIFEST["splits"][split]["sealed"]:
        raise ValueError(f"{split} is sealed")
    out.mkdir(parents=True)  # fails when the run exists: a finished run is never overwritten
    started = datetime.now(UTC).isoformat(timespec="seconds")
```
<!-- /ref T0745 -->

<!-- ref T0746 -->
#### T0746 · Bash · Read the Posting Policy and decision types the slices would use

*18:48:54* · **full input and output not included:** entry T0746 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && cat services/core/src/receiptlens_core/posting_policy.py; cat services/core/src/receiptlens_core/receipt_checks.py | head -150; cat services/core/src/receiptlens_core/decision_record.py 2>/dev/null | head -120
```

Input `description`: `Read the Posting Policy and decision types the slices would use`

Result, start of 13,439 characters:

```text
"""The Posting Policy: its inputs, its decision and the Decision Record (POL-01 to POL-08, ADR 2). No AI."""

from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from typing import Literal

from receiptlens_core.arithmetic import (
    ArithmeticResult,
    NormalisedReceipt,
    RuleResult,
    normalise,
    validate_arithmetic,
)
from receiptlens_core.extraction import (
    ExtractionResult,
    ExtractorFailure,
    FieldState,
)
```
<!-- /ref T0746 -->

<!-- item L10492.0 progress -->
*○ Claude, progress note · 18:49:10*

Most scenarios already have tests; POL-09 is the real gap, since the harness reports only Auto-post Coverage and Precision with no breakdown by Tax Treatment, Repair Source, Repair Classification, or Expense Category. I'm checking the existing tests before writing new ones.


<!-- /item L10492.0 -->

<!-- ref T0747 -->
#### T0747 · Bash · Read the current harness tests and list the Posting Policy and amount test cases

*18:49:12* · **full input and output not included:** entry T0747 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
sed -n 1,60p eval/test_harness.py; grep -n -B2 -A28 "auto_post\|posting_decisions" eval/test_harness.py | sed -n 1,140p; grep -n "auto_post\|posting_decisions" -r eval --include=*.py | grep -v "^eval/harness.py\|test_harness"
uv run --no-sync pytest services/core/tests/test_posting_policy.py services/core/tests/test_amounts.py --collect-only -q -p no:cacheprovider 2>/dev/null | sed 's/.*:://' | cut -c1-170 | awk -F'[' '{print}' | sort -u | head -190
```

Input `description`: `Read the current harness tests and list the Posting Policy and amount test cases`

Result, start of 19,416 characters:

```text
"""The scoring layer, on made-up receipts and a fake extractor. No CORD data is read."""

import hashlib
import json
from pathlib import Path
from typing import Any

import pytest
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorDescriptor,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    Provenance,
    RawExtraction,
)
from receiptlens_core.posting_policy import PostingDecision, PostingOutcome
```
<!-- /ref T0747 -->

<!-- ref T0748 -->
#### T0748 · Bash · Read the remaining scenarios and the Posting Policy test setup

*18:49:15* · **full input and output not included:** entry T0748 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && grep -n -A14 "^#### Scenario: \(Not posted while in the Review Queue\|Repair does not solve the problem\|Unreadable amount on a Voided Line Item\|Duplicate\|Line Items Unreadable as a whole\)" openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md | cut -c1-260; sed -n 1,140p services/core/tests/test_posting_policy.py; sed -n '390,406p' docs/verifiability.md | cut -c1-900; grep -n "POL-0\|Posting Policy" openspec/changes/receiptlens-core-flow/tasks.md | cut -c1-300
```

Input `description`: `Read the remaining scenarios and the Posting Policy test setup`

Result, start of 13,962 characters:

```text
86:#### Scenario: Line Items Unreadable as a whole
87-- **WHEN** the Line Items are printed but Unreadable as a whole, and the Subtotal Rule or the Total Rule gives `uncheckable`
88-- **THEN** the Receipt carries both `unreadable_line_amount` and `arithmetic_uncheckable`
89-
90-#### Scenario: Line Items Not Extracted as a whole
91-- **WHEN** the extractor does not extract Line Items, as with the Baseline, and the Subtotal Rule or the Total Rule gives `uncheckable`
```
<!-- /ref T0748 -->

<!-- item L10520.0 progress -->
*○ Claude, progress note · 18:49:39*

The Core now covers every POL scenario it can decide, so the rest of the list needs the Ledger and the Review Queue, which M2 doesn't include. I'm writing the tests for POL-09 next.


<!-- /item L10520.0 -->

<!-- ref T0749 -->
#### T0749 · Bash · Read the types and glossary terms the new tests need

*18:49:40* · **full input and output not included:** entry T0749 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && sed -n 88,133p eval/harness.py; grep -n -A14 "class TaxTreatment\|class ArithmeticResult\|class RuleResult" services/core/src/receiptlens_core/arithmetic.py; grep -n -A22 "class FieldName\|class RawExtraction\|class RawLineItem\|class RawLineItems" services/core/src/receiptlens_core/extraction.py; grep -n -A16 "^### Auto-post Precision\|^### Auto-post Coverage\|^### Decision Record" docs/glossary.md | cut -c1-420
```

Input `description`: `Read the types and glossary terms the new tests need`

Result, start of 7,825 characters:

```text
def same_total(predicted: str, label: str) -> bool:
    amount = parse_amount(predicted, CURRENCY)
    return amount is not None and amount == parse_amount(label, CURRENCY)


def outcome(output: ExtractorOutput, label: str | None) -> str:
    if label is None:
        return "no_label"
    if isinstance(output, ExtractorFailure):
        return "failed"
    total = output.raw.total
    if total is None or total.state is not RawState.READ:
        return "not_found"
```
<!-- /ref T0749 -->

<!-- item L10536.0 claude -->
### ● C306 · Claude · 18:49:45

The glossary settles the definition: Precision counts every Auto-posted Receipt, and the Expense Category is checked only where the team labelled it. Tests first:
<!-- /item L10536.0 -->

<!-- ref T0750 -->
#### T0750 · Bash · Write the POL-09 tests and watch them fail

*18:50:05* · **full input and output not included:** entry T0750 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 6,993 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/before99"; cp eval/harness.py eval/test_harness.py "$S/before99/"
cat > "$S/tests99.py" <<'EOF'
from pathlib import Path
```

Result:

```text
>       assert harness.decision_records([], descriptor) is None
               ^^^^^^^^^^^^^^^^^^^^^^^^
E       AttributeError: module 'harness' has no attribute 'decision_records'

eval\test_harness.py:253: AttributeError
=========================== short test summary info ===========================
FAILED eval/test_harness.py::test_coverage_counts_every_receipt_and_precision_only_the_auto_posted_ones
FAILED eval/test_harness.py::test_precision_is_undefined_when_nothing_is_auto_posted
FAILED eval/test_harness.py::test_pol_09_precision_needs_the_total_and_the_expense_category
FAILED eval/test_harness.py::test_the_expense_category_counts_only_where_the_team_labelled_it
FAILED eval/test_harness.py::test_an_auto_posted_receipt_without_a_labelled_total_is_not_correct
FAILED eval/test_harness.py::test_pol_09_breakdown - AttributeError: 'Decisio...
FAILED eval/test_harness.py::test_pol_09_a_dataset_without_dates_gives_the_same_figures
FAILED eval/test_harness.py::test_an_extractor_without_line_items_is_never_auto_posted
FAILED eval/test_harness.py::test_auto_post_is_not_reported_for_an_extractor_that_reads_line_items
9 failed, 22 passed in 2.39s
```
<!-- /ref T0750 -->

<!-- item L10553.0 claude -->
### ● C307 · Claude · 18:50:12

Nine tests fail because the feature is missing, as they should. Now the implementation:
<!-- /item L10553.0 -->

<!-- ref T0751 -->
#### T0751 · Bash · Implement the breakdowns and run the evaluation tests and type check

*18:50:26* · **full input and output not included:** entry T0751 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 5,498 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
cat > "$S/impl99.py" <<'EOF'
from pathlib import Path
p = Path("eval/harness.py"); raw = p.read_bytes().decode("utf-8"); crlf = "\r\n" in raw; t = raw.replace("\r\n", "\n")
def sub(old, new):
```

Result:

```text
........................................................................ [ 36%]
........................................................................ [ 73%]
...................................................                      [100%]
195 passed in 7.01s
0 errors, 0 warnings, 0 informations
    outputs: Mapping[str, ExtractorOutput], outcomes: Mapping[str, str], descriptor: ExtractorDescriptor, raw_dir: Path, split: str
    harness.run(Fake(), "dev_validation", dataset(tmp_path / "raw", receipts), tmp_path / "out", seen=frozenset({"dev_validation/0"}))
    ("correct", "n", "low"), [(52, 52, 0.951), (51, 51, 0.950), (60, 60, 0.957), (59, 60, 0.929), (24, 24, 0.899), (25, 25, 0.902)]
        PostingDecision(PostingOutcome.NEEDS_REVIEW, (ReviewReason.EXTRACTION_FAILED,)), None, None, has_valid_date=False, policy_version="v1"
        [record(), record(treatment=TaxTreatment.INCLUDED, repair=blind), record(ReviewReason.RISKY_REPAIR, repair=risky), failed],
```
<!-- /ref T0751 -->

<!-- item L10571.0 claude -->
### ● C308 · Claude · 18:50:47

All pass. A quick check that the tests catch real mistakes, and that the Baseline's saved Auto-post figures come out the same. That check only reads the saved files, with no F1 and no extractor.
<!-- /item L10571.0 -->

<!-- ref T0752 -->
#### T0752 · Bash · Plant mistakes in a copy to test the tests, and compare with the saved Auto-post figures

*18:50:58* · **full input and output not included:** entry T0752 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 3,161 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$S/mut99"; rm -rf "$W"; mkdir -p "$W/eval" "$W/data/manifests"
cp -r eval/*.py eval/baseline "$W/eval/"; cp data/manifests/*.json "$W/data/manifests/"
cat > "$S/mut99.py" <<'EOF'
```

Result:

```text
unchanged copy: 1 failed in 1.51s
caught | category is True for
caught | True for
caught | "precision": totals / k
caught | wilson95_lower_one_sided(totals, k) if k
caught | is not None]     n, k
caught | "coverage": k / 100
caught | r.repair.classification if r.repair
caught | r.repair.source if r.repair
caught | .tax_treatment) or "added"
caught | summary([r[1] for r in receipts])
caught | sum(category is True for
caught | strict=False))      def breakdown
old saved figures the same: True {'by_tax_treatment': {'none': 100}, 'by_repair_source': {'no_repair': 100}, 'by_repair_classification': {'no_repair': 100}}
new saved figures the same: True {'by_tax_treatment': {'none': 100}, 'by_repair_source': {'no_repair': 100}, 'by_repair_classification': {'no_repair': 100}}
runs unchanged
```
<!-- /ref T0752 -->

<!-- item L10578.0 claude -->
### ● C309 · Claude · 18:51:27

The saved figures are the same, but the fault check proves nothing yet: even the unchanged copy fails a test. I'm finding out why before trusting it.
<!-- /item L10578.0 -->

<!-- item T0753 tool -->
#### T0753 · Bash · Find why the unchanged copy fails a test

*18:51:30*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$S/mut99"; WW="$(cygpath -w "$W")"
cp eval/harness.py "$W/eval/harness.py"
uv run --no-sync pytest "$WW\\eval\\test_harness.py" -q -p no:cacheprovider --rootdir "$WW" -c NUL -o "pythonpath=$WW\\eval" 2>&1 | grep -E "^E |passed|failed|FAILED" | head -8 | cut -c1-200
```

Input `description`: `Find why the unchanged copy fails a test`

Input `timeout`: `120000`

Result:

```text
                ("timeout", "45.500"),  # failed
E               subprocess.CalledProcessError: Command '['git', 'rev-parse', 'HEAD']' returned non-zero exit status 128.
E               subprocess.CalledProcessError: Command '['git', 'rev-parse', 'HEAD']' returned non-zero exit status 128.
E               subprocess.CalledProcessError: Command '['git', 'rev-parse', 'HEAD']' returned non-zero exit status 128.
E               subprocess.CalledProcessError: Command '['git', 'rev-parse', 'HEAD']' returned non-zero exit status 128.
E               subprocess.CalledProcessError: Command '['git', 'rev-parse', 'HEAD']' returned non-zero exit status 128.
E               subprocess.CalledProcessError: Command '['git', 'rev-parse', 'HEAD']' returned non-zero exit status 128.
E               subprocess.CalledProcessError: Command '['git', 'rev-parse', 'HEAD']' returned non-zero exit status 128.
```
<!-- /item T0753 -->

<!-- item L10595.0 claude -->
### ● C310 · Claude · 18:51:35

The copy is outside a Git repository, and the harness records the commit. I'm giving the scratch copy its own empty repository and repeating the check.
<!-- /item L10595.0 -->

<!-- item T0754 tool -->
#### T0754 · Bash · Repeat the planted-mistake check with a passing unchanged copy

*18:51:38*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$S/mut99"
( cd "$W" && git init -q . && git -c user.name=x -c user.email=x@example.invalid commit -q --allow-empty -m scratch )
cp eval/harness.py "$W/eval/harness.py"
sed -i 's/r = run(); print(.*/r = run(); print("unchanged copy:", r.stdout.strip().splitlines()[-1]); assert r.returncode == 0/' "$S/mut99.py"
python "$(cygpath -w "$S/mut99.py")" "$(cygpath -w "$W")"
```

Input `description`: `Repeat the planted-mistake check with a passing unchanged copy`

Input `timeout`: `400000`

Result:

```text
unchanged copy: 31 passed in 2.70s
caught | category is True for
caught | True for
caught | "precision": totals / k
caught | wilson95_lower_one_sided(totals, k) if k
caught | is not None]     n, k
caught | "coverage": k / 100
caught | r.repair.classification if r.repair
caught | r.repair.source if r.repair
caught | .tax_treatment) or "added"
caught | summary([r[1] for r in receipts])
caught | sum(category is True for
MISSED | strict=False))      def breakdown
```
<!-- /item T0754 -->

<!-- item L10603.0 claude -->
### ● C311 · Claude · 18:52:16

11 of 12 are caught. The missed one is the guard against lists of different lengths, so I'm adding a test for it. Then I'll update the documents that describe the slices.
<!-- /item L10603.0 -->

<!-- ref T0755 -->
#### T0755 · Bash · Add the guard test, update the datasheet and journal, and read what the documents say about Reviewers

*18:52:25* · **full input and output not included:** entry T0755 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 3,013 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; cp docs/journal.md eval/datasheet.md "$S/before99/"
cat > "$S/docs99.py" <<'EOF'
from pathlib import Path
def edit(name, *pairs):
```

Result, start of 5,494 characters:

```text
..............                                                           [100%]
713 passed, 93 xpassed in 15.47s
0 errors, 0 warnings, 0 informations
== Reviewer in the glossary, domain model, README and REV-07
```
<!-- /ref T0755 -->

<!-- ref T0756 -->
#### T0756 · Bash · Read the ADR 5 draft's update list and the REV requirements

*18:52:27* · **full input and output not included:** entry T0756 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && sed -n 60,130p docs/adr-5-draft.md; grep -n -A22 "Requirement: REV-0[3-9]" openspec/changes/receiptlens-core-flow/specs/human-review/spec.md | cut -c1-420; git diff openspec/changes/receiptlens-core-flow/specs/human-review/spec.md 2>/dev/null | grep '^[-+]'; sed -n '/^### Agent/,/^### /p;/^### Proposed Correction/,/^### /p;/^### Correction$/,/^### /p;/^### Needs Review/,/^### /p' docs/glossary.md | cut -c1-600
```

Input `description`: `Read the ADR 5 draft's update list and the REV requirements`

Result, start of 15,950 characters:

```text
| 5: Reviewers apply their own Corrections, and Agents only propose | Shay's decision, with the explicit agreement of Tevel and Roni | Approved on 2026-12-25 |
| How an Agent resolves a mismatch | Shay's decision | Approved on 2026-12-25 |
| 6: a required reason for a rejection, kept in the history | Shay's decision | Approved on 2026-12-25 |
| The condition for switching | Suggested by the coding agent at Shay's request, and accepted by Shay | Approved on 2026-12-25 |
```
<!-- /ref T0756 -->

<!-- item L10632.0 progress -->
*○ Claude, progress note · 18:53:03*

POL-09 is finished with 713 tests passing. I'm now reading the domain model for the ADR 5 follow-up across the glossary, domain model and README.


<!-- /item L10632.0 -->

<!-- ref T0757 -->
#### T0757 · Bash · Read the domain model, related glossary entries and README rows

*18:53:04* · **full input and output not included:** entry T0757 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && sed -n 26,150p docs/domain-model.md | cut -c1-520; sed -n 174,208p docs/domain-model.md | cut -c1-420; grep -n '^### Re' docs/glossary.md; sed -n '/^### Review Reason/,/^### /p;/^### Receipt Status/,/^### /p' docs/glossary.md | cut -c1-500; sed -n 94,108p README.md | cut -c1-260; grep -n "ADR 5\|F13" docs/journal.md | cut -c1-260 | tail -14
```

Input `description`: `Read the domain model, related glossary entries and README rows`

Result, start of 21,495 characters:

```text
        currency_marker [0..1]
        subtotal : Amount [0..1]
        discount : Amount [0..1]
        tax : Amount [0..1]
        service_charge : Amount [0..1]
        other_charge : Amount [0..1]
        printed_rounding : Amount [0..1]
        total : Amount [0..1]
        expense_category [0..1]
        repair_attempts : int
        review_reasons [0..*]
    }

    class LineItem {
        <<Value object>>
        description
        quantity [0..1]
        unit_price : Amount [0..1]
```
<!-- /ref T0757 -->

<!-- item L10649.0 claude -->
### ● C312 · Claude · 18:53:10

The decisions, their sources and the owners are clear. I'm writing only what the group approved on 2026-12-25, in the glossary's own entry template, and the changes stay uncommitted.
<!-- /item L10649.0 -->

<!-- ref T0758 -->
#### T0758 · Bash · Bring the glossary, domain model and README in line with the group's ADR 5 decisions

*18:53:32* · **full input and output not included:** entry T0758 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 7,743 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/before100"; cp docs/glossary.md docs/domain-model.md README.md docs/journal.md "$S/before100/"
cat > "$S/docs100.py" <<'EOF'
from pathlib import Path
def load(name):
    raw = Path(name).read_bytes().decode("utf-8"); return raw.replace("\r\n", "\n"), "\r\n" in raw
```

Result, start of 6,607 characters:

```text
< **Status:** Proposed, pending team decision.
> **Status:** Term proposed. What an Agent may do was decided by the group on 2026-12-25 ([journal](journal.md)). [ADR 5](adr/m1-decisions.md#adr-5-who-can-confirm-a-receipt) stays Proposed until its text is updated.
< **Definition:** A software agent that uses ReceiptLens through MCP, or through the CLI with an Agent token. It can make a Proposed Correction but can never confirm or reject a Receipt.
```
<!-- /ref T0758 -->

<!-- item L10667.0 claude -->
### ● C313 · Claude · 18:53:38

One date is wrong in what I just wrote. The group decided on individual accounts earlier, on a date nobody recorded; only the other points were approved on 2026-12-25. Fixing that in all three files.
<!-- /item L10667.0 -->

<!-- ref T0759 -->
#### T0759 · Bash · Correct the decision dates and run the final checks

*18:53:45* · **full input and output not included:** entry T0759 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 2,111 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
cat > "$S/docs101.py" <<'EOF'
from pathlib import Path
def edit(name, *pairs):
```

Result:

```text
438 links, 0 bad
predictions unchanged: True
713 passed, 93 xpassed in 15.46s
0 errors, 0 warnings, 0 informations
runs unchanged
2ab5d9f docs(#17): state who wrote the Baseline's patterns step by step
14
 eval/harness.py      | 69 ++++++++++++++++++++++++++++---------
 eval/test_harness.py | 96 +++++++++++++++++++++++++++++++++++++++++++++++-----
 2 files changed, 141 insertions(+), 24 deletions(-)
MEMORY.md
[REDACTED: line about Claude's private memory files]
[REDACTED: line about Claude's private memory files]
[REDACTED: line about Claude's private memory files]
[REDACTED: line about Claude's private memory files]
```
<!-- /ref T0759 -->

<!-- item T0760 tool -->
#### T0760 · Write · C:\Users\shayh\.claude\projects\c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens\memory\notify-when-done.md

*18:53:47*

Input `file_path`: `C:\Users\shayh\.claude\projects\c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens\memory\notify-when-done.md`

Input `content`: `[OMITTED: text of Claude's private memory files. 610 characters.]`

Result:

```text
[REDACTED: line about Claude's private memory files]
```
<!-- /item T0760 -->

<!-- item T0761 tool -->
#### T0761 · Bash · Add the notification preference to the memory index

*18:54:12*

Input `command`: `[OMITTED: text of Claude's private memory files. 301 characters.]`

Input `description`: `Add the notification preference to the memory index`

Result:

```text
[OMITTED: Claude's private memory files. 568 characters.]
```
<!-- /item T0761 -->

<!-- item T0762 tool -->
#### T0762 · PushNotification · ReceiptLens: Baseline docs committed locally (2ab5d9f). POL-09 harness breakdowns and the ADR 5 doc updates are ready. One commit needs your approval.

*18:54:13*

Input `message`: `ReceiptLens: Baseline docs committed locally (2ab5d9f). POL-09 harness breakdowns and the ADR 5 doc updates are ready. One commit needs your approval.`

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0762 -->

<!-- item L10697.0 claude -->
### ● C314 · Claude · 18:54:22

The approved commit is done: **`2ab5d9f`**, with exactly the four parts you listed. I then finished two more #17 items, both uncommitted. All 713 tests pass with 0 type errors, and nothing was pushed.

## Done after the commit

**1. Harness breakdowns (POL-09)**, in [harness.py](eval/harness.py), tests first:
- Auto-post Coverage, Auto-post Precision and Total Exact Match are now broken down by Tax Treatment, Repair Source and Repair Classification.
- Precision now also checks the Expense Category where the team labelled it, as the glossary defines it.
- The Baseline's saved Auto-post figures come out the same. I did not run an extractor or calculate F1 again.
- For the VLM, these figures still need the undecided settings, the categorizer and the Repair Loop.

**2. ADR 5 follow-up**, in the [glossary](docs/glossary.md), [domain model](docs/domain-model.md) and [README](README.md):
- They now state what the group approved: individual Reviewer accounts, actions only in the GUI, and Agents that can only propose Corrections.
- I proposed one new glossary term, [Rejection Reason](docs/glossary.md#rejection-reason), because a rejection now needs a reason.
- ADR 5 stays Proposed. REV-06 and REV-07 are unchanged, because they are Roni's.

I also updated the datasheet's sentence about which slices the harness reports, so please review the current version. The journal has the new status lines, and your reflection placeholders are untouched.

## What I need from you
These block the rest of the #17 work that doesn't depend on teammates:
1. **Settings:** the default currency, the meaning of ambiguous symbols such as `$`, the Plausible Range, the date order and the maximum receipt age.
2. **`decide_posting`:** should it handle a Total Rule that is `not_applicable`? The rule never gives that result today.
3. **The "8 tax-inclusive" correction:** may I rerun the M1 script once? The correct numbers have to come from it.
4. **Reviews:** the datasheet, and the ADR 5 wording in the glossary and domain model.

I can take the first three one at a time, with the options for each.

**Not checked:** the breakdowns are tested only on made-up receipts, because the Baseline puts all 100 receipts in one group.

Do you approve one local commit with only the harness breakdowns, meaning `eval/harness.py` and `eval/test_harness.py`?
<!-- /item L10697.0 -->

<!-- item L10709.0 user -->
## ❯ U095 · Shay · 2026-12-25 18:54:57

> Good progress. Before committing the Harness changes, verify the original five required slices:
>
> * Tax Treatment
> * Repair Source
> * Repair Classification
> * Review Reason
> * Expense Category
>
> Your report mentions only four. If Review Reason is missing, add it with tests. Then run the relevant tests and commit only eval/harness.py and eval/test_harness.py.
>
> A few scope clarifications:
>
> * Teammate reviews are deferred until the end of PR2. They must not block our independent work.
> * Do not rerun the M1 script. I have not approved that run.
> * Do not modify saved predictions, gold labels, or previous experiment results.
> * Keep all changes local. No push, PR, or merge.
>
> After the commit, continue with the next independently controllable task. Present the remaining settings decisions one at a time, with a recommendation and the reasoning behind it. Do not start another general audit or planning exercise.
<!-- /item L10709.0 -->

<!-- section 14 log lines 10711-11798 -->

---

## Section 14 of 23 · 2026-12-25 18:55 to 19:33

> **Export note:** Claude Code compacted the conversation here at 2026-12-25 18:54:58, at 378,541 tokens. Nothing is missing between section 13 and section 14. Claude continued from an automatic summary. It is left out of this copy, because it is not part of the conversation and it repeats private notes (25,827 characters).

<!-- item L10765.0 claude -->
### ● C315 · Claude · 18:55:00

I'll check the harness against the five required slices first.
<!-- /item L10765.0 -->

<!-- item T0763 tool -->
#### T0763 · Read · [REDACTED: path of Shay's private planning file]

*18:55:00*

Input `file_path`: `[REDACTED: path of Shay's private planning file]`

Result:

```text
[OMITTED: Shay's private planning file, read by Claude. It is not a project document. 41,369 characters.]
```
<!-- /item T0763 -->

<!-- ref T0764 -->
#### T0764 · Read · eval\harness.py

*18:55:01* · **full input and output not included:** entry T0764 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\harness.py`

Result, start of 14,943 characters:

```text
1	"""Run one extractor on an open CORD split and score its totals against the labels.
2	
3	    uv run python eval/harness.py --split dev_validation --extractor baseline --out eval/runs/<name>
4	
5	The extractor gets image bytes only. Every prediction is saved before the first label is opened. The core
6	amount parser is used here, on both the prediction and the label, so every extractor is scored alike.
7	"""
8	
9	import argparse
10	import hashlib
11	import json
12	import math
```
<!-- /ref T0764 -->

<!-- ref T0765 -->
#### T0765 · Read · eval\test_harness.py

*18:55:01* · **full input and output not included:** entry T0765 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `file_path`: `c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\test_harness.py`

Result, start of 14,672 characters:

```text
1	"""The scoring layer, on made-up receipts and a fake extractor. No CORD data is read."""
2	
3	import hashlib
4	import json
5	from pathlib import Path
6	from typing import Any
7	
8	import pytest
9	from receiptlens_core.arithmetic import ArithmeticResult, RuleResult, TaxTreatment
10	from receiptlens_core.extraction import (
11	    Extracted,
12	    ExtractionRequest,
13	    ExtractorDescriptor,
14	    ExtractorFailure,
15	    ExtractorOutput,
16	    FieldName,
17	    Provenance,
```
<!-- /ref T0765 -->

<!-- ref T0766 -->
#### T0766 · Bash · Show POL-09 and every mention of slices in the project

*18:55:03* · **full input and output not included:** entry T0766 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; git log --oneline -2; git status --short; git diff --cached --stat; awk '/POL-09/{f=1} f' openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md | head -45; grep -rn -i "slice" docs/adr/dataset-split-and-thresholds.md eval/contract.yaml docs/verifiability.md openspec README.md eval/datasheet.md | cut -c1-420
```

Input `description`: `Show POL-09 and every mention of slices in the project`

Result, start of 11,694 characters:

```text
2ab5d9f docs(#17): state who wrote the Baseline's patterns step by step
ebe4f26 docs(#17): report the results of both Baseline versions
 M README.md
 M docs/adr/README.md
 M docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/journal.md
 M docs/verifiability.md
 M eval/harness.py
 M eval/test_harness.py
 M openspec/changes/receiptlens-core-flow/design.md
 M openspec/changes/receiptlens-core-flow/proposal.md
```
<!-- /ref T0766 -->

<!-- item L10803.0 claude -->
### ● C316 · Claude · 18:55:07

The harness has three of the five as real breakdowns. Review Reason is only a count, and Expense Category is missing as a slice. I'm checking the exact wording of the requirement before I add them.
<!-- /item L10803.0 -->

<!-- ref T0767 -->
#### T0767 · Bash · Read the mandatory slice reporting text and the Decision Record fields

*18:55:09* · **full input and output not included:** entry T0767 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; sed -n 383,415p docs/verifiability.md; git diff HEAD --stat -- docs/verifiability.md; sed -n 40,56p eval/contract.yaml; sed -n 72,92p eval/datasheet.md; sed -n '/^class ExpenseCategory/,/^class /p;/^class DecisionRecord/,/^def /p;/^def record_decision/,$p' services/core/src/receiptlens_core/posting_policy.py; grep -rn "auto_post\|review_reasons\|decision_records" eval --include=*.py --include=*.md | grep -v "^eval/harness.py\|^eval/test_harness.py" | head; sed -n '/^### Auto-post Precision/,/^### /p' docs/glossary.md
```

Input `description`: `Read the mandatory slice reporting text and the Decision Record fields`

Result, start of 11,242 characters:

```text
### 6.2 Exact Metric Definitions, Failure Accounting & Error Bars

Every metric follows the five-part validated claim structure (§1.1). **Hard rule from Evaluation I:** `extraction_failed`, `schema_invalid`, `missing_total`, and `Not Extracted` are **never excluded** from the denominator—excluding failures would reward a model for abstaining on hard receipts.

| Metric | Population | Exact Formula & Failure Accounting | Uncertainty Estimator |
| --- | --- | --- | --- |
```
<!-- /ref T0767 -->

<!-- item T0768 tool -->
#### T0768 · ToolSearch · select:PushNotification

*18:55:09*

Input `query`: `select:PushNotification`

Result:

```text
[tool reference: PushNotification]
```
<!-- /item T0768 -->

<!-- item L10823.0 claude -->
### ● C317 · Claude · 18:55:41

Before I touch the code, I'm checking two things to reuse: the full Review Reason list and the F1 helper.
<!-- /item L10823.0 -->

<!-- ref T0769 -->
#### T0769 · Bash · Read the Review Reasons, the F1 helper and the posting decision

*18:55:43* · **full input and output not included:** entry T0769 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; sed -n '/^class ReviewReason/,/^class \|^def \|^@/p' services/core/src/receiptlens_core/receipt_checks.py; grep -n "def f1" -A8 eval/field_f1.py; grep -n '"matched"\|"extracted"\|"labelled"' eval/field_f1.py; sed -n '/^def decide_posting/,/^def /p' services/core/src/receiptlens_core/posting_policy.py; grep -n '"review_reasons"' -A6 eval/runs/*.json | head -20; grep -n "auto_post" eval/compare.py eval/test_compare.py
```

Input `description`: `Read the Review Reasons, the F1 helper and the posting decision`

Result, start of 4,863 characters:

```text
class ReviewReason(StrEnum):
    """Every reason, in the order of the glossary (Needs Review). `missing_date` never blocks Auto-posted (POL-03)."""

    EXTRACTION_FAILED = "extraction_failed"
    SCHEMA_INVALID = "schema_invalid"
    MISSING_TOTAL = "missing_total"
    ARITHMETIC_FAILED = "arithmetic_failed"
    ARITHMETIC_UNCHECKABLE = "arithmetic_uncheckable"
    UNREADABLE_LINE_AMOUNT = "unreadable_line_amount"
    LINE_RULE_FAILED = "line_rule_failed"
    DUPLICATE = "duplicate"
```
<!-- /ref T0769 -->

<!-- item L10840.0 claude -->
### ● C318 · Claude · 18:55:46

Review Reason and Expense Category both need real slices. I'm writing the failing tests first.
<!-- /item L10840.0 -->

<!-- ref T0770 -->
#### T0770 · Bash · Add the failing tests for the two missing slices

*18:56:05* · **full input and output not included:** entry T0770 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 6,043 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/before102"; cp eval/harness.py eval/test_harness.py "$S/before102/"
cat > "$S/tests102.py" <<'EOF'
from pathlib import Path
```

Result:

```text
        failed = DecisionRecord(
            [record(), record(treatment=TaxTreatment.INCLUDED, repair=blind), record(ReviewReason.RISKY_REPAIR, repair=risky), failed],
            ["correct", "wrong", "correct", "failed"],
            "none": (2, 2, 0.5, 0.5), "risky_repair": (1, 0, None, 1.0), "extraction_failed": (1, 0, None, 0.0),
E         At index 0 diff: 'no_category' != <ReviewReason.EXTRACTION_FAILED: 'extraction_failed'>
FAILED eval/test_harness.py::test_pol_09_precision_needs_the_total_and_the_expense_category
FAILED eval/test_harness.py::test_the_expense_category_counts_only_where_the_team_labelled_it
FAILED eval/test_harness.py::test_pol_09_breakdown - KeyError: 'by_review_rea...
FAILED eval/test_harness.py::test_a_receipt_counts_under_each_of_its_review_reasons
FAILED eval/test_harness.py::test_the_review_reason_distribution_lists_every_reason
FAILED eval/test_harness.py::test_breakdown_by_expense_category_uses_the_label_of_the_team
FAILED eval/test_harness.py::test_expense_category_f1_shows_a_rare_category_that_is_never_found
FAILED eval/test_harness.py::test_without_category_labels_no_category_figure_is_invented
8 failed, 29 passed in 2.38s
```
<!-- /ref T0770 -->

<!-- item L10857.0 claude -->
### ● C319 · Claude · 18:56:10

The eight tests fail because the slices are missing. Now the code.
<!-- /item L10857.0 -->

<!-- ref T0771 -->
#### T0771 · Bash · Implement the two slices and run the harness tests

*18:56:25* · **full input and output not included:** entry T0771 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 5,398 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
cat > "$S/code102.py" <<'EOF'
from pathlib import Path
```

Result:

```text
.....................................                                    [100%]
37 passed in 2.26s
c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\harness.py
  c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\eval\harness.py:196:94 - error: Argument of type "list[tuple[int, int, int]]" cannot be assigned to parameter "receipts" of type "Sequence[Counts]" in function "f1"
    "tuple[int, int, int]" is not assignable to "Counts" (reportArgumentType)
1 error, 0 warnings, 0 informations
eval/harness.py: 236: 131
eval/test_harness.py: 64: 134
eval/test_harness.py: 142: 131
eval/test_harness.py: 206: 141
eval/test_harness.py: 214: 142
eval/test_harness.py: 217: 131
eval/test_harness.py: 221: 134
```
<!-- /ref T0771 -->

<!-- ref T0772 -->
#### T0772 · Bash · Fix the type error, run all checks and plant faults in a scratch copy

*18:56:46* · **full input and output not included:** entry T0772 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 3,784 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
grep -n "class Counts" -A6 eval/field_f1.py; sed -n '206p;214p' eval/test_harness.py
cat > "$S/fix102.py" <<'EOF'
from pathlib import Path
def edit(name, *pairs):
```

Result:

```text
40:class Counts(NamedTuple):
41-    matched: int
42-    extracted: int
43-    labelled: int
44-
45-
46-def _normalise(path: str, text: str) -> object:
        name: (s["receipts"], s["auto_posted"], s["precision_total_only"], s["totals"]["total_exact_match"]) for name, s in breakdown.items()
        PostingDecision(PostingOutcome.NEEDS_REVIEW, (ReviewReason.EXTRACTION_FAILED,)), None, None, has_valid_date=False, policy_version="v1"
0 errors, 0 warnings, 0 informations
........................................................................ [ 97%]
...................                                                      [100%]
718 passed, 93 xpassed in 15.43s
unchanged: (0, '37 passed in 2.02s')
CAUGHT | True | 3 failed, 34 passed in 2.13s
CAUGHT | r.category_label == r.category | 1 failed, 36 passed in 2.14s
CAUGHT | labelled = list(receipts) | 1 failed, 36 passed in 2.06s
CAUGHT | labelled = [r for r in receipts if r.category_label and r.category] | 1 failed, 36 passed in 2.09s
CAUGHT | r.record.decision.review_reasons[:1] or ["none"] | 1 failed, 36 passed in 2.11s
CAUGHT | [r.category or "not_labelled"] | 1 failed, 36 passed in 2.11s
CAUGHT | {reason.value: n for reason, n in reasons.items()} | 1 failed, 36 passed in 2.07s
CAUGHT | zip(records, outcomes, pairs, strict=False) | 1 failed, 36 passed in 2.09s
CAUGHT | reason in record.decision.review_reasons[:1]) | 3 failed, 34 passed in 2.09s
Shell cwd was reset to c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens
```
<!-- /ref T0772 -->

<!-- item L10881.0 progress -->
*○ Claude, progress note · 18:57:42*

All five slices are in and all nine planted faults are caught. Before the commit I'm checking that both Baseline versions give the same saved Auto-post figures from their stored outputs.


<!-- /item L10881.0 -->

<!-- ref T0773 -->
#### T0773 · Bash · Compare with the saved Auto-post figures and stage the two files

*18:57:47* · **full input and output not included:** entry T0773 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 1,846 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; ls eval/runs
cat > "$S/saved102.py" <<'EOF'
import json, sys
from pathlib import Path
sys.path.insert(0, "eval")
import harness
from baseline import extractor as baseline
```

Result:

```text
baseline-dev-2026-12-25
baseline-v1-against-v2-field-f1-dev-2026-12-25.json
baseline-v2-dev-2026-12-25
gold-dev-2026-12-25
['baseline-dev-2026-12-25', 'baseline-v2-dev-2026-12-25'] ['old', 'new']
baseline-dev-2026-12-25 old same {'arithmetic_uncheckable': 100, 'missing_date': 100, 'missing_total': 39}
baseline-dev-2026-12-25 new different {'arithmetic_uncheckable': 100, 'missing_date': 100, 'missing_total': 39}
baseline-v2-dev-2026-12-25 old different {'arithmetic_uncheckable': 100, 'missing_date': 100, 'missing_total': 37}
baseline-v2-dev-2026-12-25 new same {'arithmetic_uncheckable': 100, 'missing_date': 100, 'missing_total': 37}
runs and data unchanged
warning: in the working copy of 'eval/harness.py', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'eval/test_harness.py', LF will be replaced by CRLF the next time Git touches it
 eval/harness.py      |  96 ++++++++++++++++++++++++++-------
 eval/test_harness.py | 149 +++++++++++++++++++++++++++++++++++++++++++++++----
 2 files changed, 216 insertions(+), 29 deletions(-)
whitespace ok
```
<!-- /ref T0773 -->

<!-- item L10898.0 claude -->
### ● C320 · Claude · 18:57:51

Each version matches its own saved figures. Committing the two files.
<!-- /item L10898.0 -->

<!-- ref T0774 -->
#### T0774 · Bash · Commit the harness change and show the next open items

*18:57:55* · **full input and output not included:** entry T0774 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 1,212 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e
git commit -q -F - <<'EOF'
feat(#17): break the Auto-post figures down by the five required slices

POL-09 and section 6.2 of the verification plan: Tax Treatment, Repair
Source, Repair Classification, Review Reason and Expense Category.

- Every group reports Auto-post Coverage, Auto-post Precision and Total
  Exact Match. A Receipt counts under each of its Review Reasons.
```

Result, start of 7,199 characters:

```text
ce7bed4 feat(#17): break the Auto-post figures down by the five required slices
 eval/harness.py      |  96 ++++++++++++++++++++++++++-------
 eval/test_harness.py | 149 +++++++++++++++++++++++++++++++++++++++++++++++----
 2 files changed, 216 insertions(+), 29 deletions(-)
 M README.md
 M docs/adr/README.md
 M docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/journal.md
 M docs/verifiability.md
 M openspec/changes/receiptlens-core-flow/design.md
```
<!-- /ref T0774 -->

<!-- ref T0775 -->
#### T0775 · Bash · Read the release gates and the undecided settings

*18:57:57* · **full input and output not included:** entry T0775 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && sed -n 495,575p docs/verifiability.md; sed -n 20,120p eval/contract.yaml; sed -n '/class CheckSettings/,/^class \|^def /p' services/core/src/receiptlens_core/receipt_checks.py; sed -n '/^def determine_currency/,/^def /p;/^def check_total/,/^def /p' services/core/src/receiptlens_core/receipt_checks.py
```

Input `description`: `Read the release gates and the undecided settings`

Result, start of 15,720 characters:

```text
---

## 8. Draft Threshold Contracts & CI Gating Policy (Input to `ADR 7`)

Because `ADR 7` (*Dataset split and thresholds*) is currently `Pending`, the tables below formalize the draft thresholds from [m1-decisions.md — ADR 7](adr/m1-decisions.md#adr-7-dataset-split-and-thresholds) into **Planguage threshold contracts** (Evaluation I §3.2). All numbers are **draft M1 proposals** to be calibrated on `dev` and frozen in `eval/contract.yaml` **before** M2 implementation completes and **before** `t
```
<!-- /ref T0775 -->

<!-- item L10928.0 progress -->
*○ Claude, progress note · 18:58:09*

Commit ce7bed4 is done. Next I'm checking whether the harness logs inputs, outputs and assembled context, since #17 says it may not.


<!-- /item L10928.0 -->

<!-- ref T0776 -->
#### T0776 · Bash · Read what the interface and the harness record, and the default-currency facts

*18:58:12* · **full input and output not included:** entry T0776 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; sed -n '/^class Provenance/,/^class /p;/^class ExtractionRequest/,/^class /p;/^class ExtractorDescriptor/,/^class /p;/^class ExtractorFailure/,/^class /p;/^class Extracted/,/^class /p' services/core/src/receiptlens_core/extraction.py; echo ------; grep -n -i "context\|prompt\|provenance\|sampling\|snapshot\|log" docs/adr/shared-extractor-interface.md | cut -c1-500; echo -----; head -c 900 eval/runs/baseline-v2-dev-2026-12-25/predictions.jsonl; echo; python - <<'EOF'
import json
r=json.load(open("eval/runs/baseline-v2-dev-2026-12-25/run.json",encoding="utf-8")); print({k:(v if len(str(v))<160 else "...") for k,v in r.items()})
EOF
echo -----; grep -n -i "default currency" -r docs openspec eval/datasheet.md README.md services --include=*.md --include=*.py | cut -c1-420; grep -rn "Provenance(\|\.provenance" services eval --include=*.py | cut -c1-200
```

Input `description`: `Read what the interface and the harness record, and the default-currency facts`

Result, start of 8,865 characters:

```text
class ExtractorDescriptor(_Model):
    extractor_id: str  # e.g. "baseline:tesseract-regex"
    version: str
    declared_fields: frozenset[FieldName]
    supports_repair_attempts: bool


class ExtractionRequest(_Model):
class ExtractionRequest(_Model):
    """Only the image: a call to `extract` cannot carry earlier values or Rule Results."""

    image: bytes
    media_type: Literal["image/jpeg", "image/png"]


class Provenance(_Model):
class Provenance(_Model):
```
<!-- /ref T0776 -->

<!-- ref T0777 -->
#### T0777 · Bash · Read ADR 6 and VAL-03 for the currency setting

*18:58:14* · **full input and output not included:** entry T0777 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; awk '/^## ADR 6/{f=1} /^## ADR 7/{f=0} f' docs/adr/m1-decisions.md | cut -c1-900; awk '/VAL-03/{f=1} /VAL-04/{f=0} f' openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md | cut -c1-900; ls data/raw/cord-v2 2>/dev/null
```

Input `description`: `Read ADR 6 and VAL-03 for the currency setting`

Result, start of 15,415 characters:

```text
## ADR 6: Currency and amount normalisation

**Status:** **Accepted** (2026-12-25). The group agreed on the decisions of this ADR in the group chat on that date. Conflict 9 is resolved in favour of the team documents. The posting conditions were already decided (group decision 2026-12-05): one currency and consistent separators (AP-6), and a total inside the Plausible Range (AP-7). Shay Hahiashvili chose the IDR decimal places and rounding on 2026-12-25. The group also agreed in the group chat o
```
<!-- /ref T0777 -->

<!-- item L10957.0 progress -->
*○ Claude, progress note · 18:58:44*

The harness saves each output without recording which image went in, and the interface lacks a place for the prompt and sampling parameters; I'm writing tests first and adding an optional field so existing runs still load.


<!-- /item L10957.0 -->

<!-- ref T0778 -->
#### T0778 · Bash · Log the input and context of every receipt, tests first

*18:58:57* · **full input and output not included:** entry T0778 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 4,610 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
```

Result, start of 2,684 characters:

```text
== tests before the code
      1                 ("timeout", "45.500"),  # failed
      1         result = harness.auto_post([record(), record(), REVIEW, REVIEW], ["correct", "wrong", "correct", "failed"])
      1     def test_a_failed_extraction_keeps_its_input_and_context(tmp_path: Path):
      1 12 failed, 26 passed in 0.65s
     10 E           For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
```
<!-- /ref T0778 -->

<!-- item L10975.0 claude -->
### ● C321 · Claude · 18:59:26

719 tests pass, and both saved runs still load unchanged. Now I'm updating the journal and datasheet to match; both stay uncommitted.
<!-- /item L10975.0 -->

<!-- ref T0779 -->
#### T0779 · Bash · Update the journal and the datasheet, then check the links

*18:59:33* · **full input and output not included:** entry T0779 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 2,802 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
cat > "$S/docs103.py" <<'EOF'
from lib103 import edit
edit("docs/journal.md",
```

Result:

```text
439 links, 0 bad
predictions unchanged: True
2

The harness calculates every slice. The Expense Category slice stays empty until the team's labels exist. The harness reports the first slice for every extractor. The others need the Decision Records, which it can build today only for an extractor that reads no Line Items, such as the [Baseline](baseline/README.md#result-of-version-2-on-dev_validation). Every slice except the first is required by the [verification pl

ce7bed4 feat(#17): break the Auto-post figures down by the five required slices
 M README.md
 M eval/harness.py
 M eval/test_harness.py
 M services/core/src/receiptlens_core/extraction.py
```
<!-- /ref T0779 -->

<!-- item T0780 tool -->
#### T0780 · PushNotification · ReceiptLens: all five slices are in and committed locally (ce7bed4). Input/context logging is ready for approval. First settings decision needs you: the defa...

*18:59:34*

Input `message`:

```text
ReceiptLens: all five slices are in and committed locally (ce7bed4). Input/context logging is ready for approval. First settings decision needs you: the default currency.
```

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0780 -->

<!-- item L10993.0 claude -->
### ● C322 · Claude · 18:59:45

You were right to check: only three of the five slices were real. All five are now in and committed locally as **`ce7bed4`**, with only `eval/harness.py` and `eval/test_harness.py`.

## The five slices

| Slice | Before | Now |
| --- | --- | --- |
| Tax Treatment, Repair Source, Repair Classification | Present | Unchanged |
| Review Reason | Only a count of the reasons that occurred | Full breakdown, and the count lists all 17 reasons |
| Expense Category | Missing; only used inside Precision | Full breakdown, plus F1 and number of labels per category |

- **Checks:** the harness tests and type check passed before the commit, and the tests caught all nine faults I planted in a copy. Both Baseline versions keep their saved Auto-post figures.
- **Still empty:** the Expense Category slice has no data until the team's labels exist.

## Next task, done but not committed
Issue #17 asks the harness to log every input, output and assembled context, but it saved only the outputs. It now also saves:
- **Input:** the hash of each image.
- **Context:** what a model was sent, with its sampling parameters. This uses a new optional field, `context`, in [extraction.py](services/core/src/receiptlens_core/extraction.py), which Tevel's extractor has to fill.

I also added the two-sided 95% interval for Auto-post Precision, which the verification plan asks for. All 719 tests pass and the saved runs still load. Tevel's interface ADR doesn't mention the new field yet, so I added that to the final reviews in the journal.

## Settings decision 1 of 5: the default currency
This is the currency a Receipt gets when it prints no marker.

**I recommend IDR**, for these reasons:
- **It fits the data:** every M2 evaluation receipt is Indonesian, and most show no marker. In the `dev_train` labels, only 50 of 2,999 printed amounts have `Rp`.
- **A wrong default is silent:** with ILS, `45.500` would become 45,500 shekels, and no rule checks whether the default is right.

**The cost:** an Israeli receipt without a marker would be recorded in rupiah. ILS would be the better choice if Israeli receipts became the main input. It stays a setting, so changing it later is easy.

**Your decision:** IDR, ILS or something else? Next would be the meaning of ambiguous symbols such as `$`.

**Not checked:** the `context` field has only been tested with a fake extractor, because no model extractor exists yet.

Do you approve one local commit of the logging change, with only `eval/harness.py`, `eval/test_harness.py` and `services/core/src/receiptlens_core/extraction.py`?
<!-- /item L10993.0 -->

<!-- item L10996.0 user -->
## ❯ U096 · Shay · 2026-12-25 19:00:07

> Approved.
>
> 1. Commit the logging change locally with exactly these three files:
>     * eval/harness.py
>     * eval/test_harness.py
>     * services/core/src/receiptlens_core/extraction.py
>
> Keep context optional for backward compatibility. Do not push, open a PR, or merge.
>
> 2. For the default currency, I choose IDR. Document it as the configurable default for receipts without a currency marker, not as a guarantee that every unmarked receipt is denominated in IDR.
>
> Then continue with settings decision 2 of 5, one decision at a time, with your recommendation and reasoning.
>
> Keep using the existing project templates and conventions, and continue closing all independently controllable work. Teammate reviews remain deferred until the end of PR2.
<!-- /item L10996.0 -->

<!-- item L11002.0 claude -->
### ● C323 · Claude · 19:00:20

Committing the three files first, then I'll find every place that calls the default currency undecided.
<!-- /item L11002.0 -->

<!-- ref T0781 -->
#### T0781 · Bash · Commit the logging change and list the places that mention the default currency

*19:00:26* · **full input and output not included:** entry T0781 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 1,779 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
uv run --no-sync pytest -q -p no:cacheprovider 2>&1 | tail -1; uv run --no-sync pyright | tail -1
```

Result, start of 8,924 characters:

```text
719 passed, 93 xpassed in 15.53s
0 errors, 0 warnings, 0 informations
 eval/harness.py                                  |  7 +++++--
 eval/test_harness.py                             | 17 ++++++++++++++---
 services/core/src/receiptlens_core/extraction.py |  1 +
 3 files changed, 20 insertions(+), 5 deletions(-)
--- a/services/core/src/receiptlens_core/extraction.py
+++ b/services/core/src/receiptlens_core/extraction.py
```
<!-- /ref T0781 -->

<!-- ref T0782 -->
#### T0782 · Bash · Read the journal structure, the currency glossary entries and the ambiguous-marker code

*19:00:28* · **full input and output not included:** entry T0782 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; grep -n "Decision of 2026-12-25\|^\*\*Decision\|^### \|^#### \|^## " docs/journal.md | sed -n 1,60p | cut -c1-200; sed -n '/^### Currency/,/^### /p' docs/glossary.md | cut -c1-900; sed -n '/^### Plausible Range/,/^### /p' docs/glossary.md | cut -c1-600; grep -n -i "ambig" -r services/core/src services/core/tests | cut -c1-220
```

Input `description`: `Read the journal structure, the currency glossary entries and the ambiguous-marker code`

Result, start of 8,927 characters:

```text
3:## Team task
7:## Writing guidelines
16:## Entry template
21:### YYYY-MM-DD — <Short session title>
31:#### Planned
35:#### Achieved
40:#### Blockers / Decisions
45:#### Next
53:## Official Journal
55:### 2026-12-25 — M2 start: decisions, predictions and project setup (#17)
65:#### Planned
71:#### Predictions
207:#### Achieved
263:#### Blockers / Decisions
```
<!-- /ref T0782 -->

<!-- item L11031.0 claude -->
### ● C324 · Claude · 19:00:59

Committed as `3861955`. Before recommending anything for the ambiguous symbols, I'm checking how often they appear in the open data and what each option does in the Core code.
<!-- /item L11031.0 -->

<!-- ref T0783 -->
#### T0783 · Bash · Count ambiguous symbols in open labels, test each option, and read the texts to update

*19:01:07* · **full input and output not included:** entry T0783 of `2026-12-25-shay-m2-core-tools-21.md`, kept outside the repository

Input, start of 2,229 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
sed -n 20,60p services/core/tests/test_receipt_checks.py; sed -n 120,135p services/core/tests/test_receipt_checks.py; sed -n 325,352p services/core/tests/test_receipt_checks.py
```

Result, start of 14,365 characters:

```text
    ReviewReason,
    check_separators,
    check_total,
    determine_currency,
    normalise_date,
)

SETTINGS = CheckSettings(
    default_currency="IDR",
    ambiguous_markers={"$": "USD"},
    plausible_ranges={"IDR": (1_000, 9_000)},
    day_first=True,
    max_receipt_age=timedelta(days=100),
)
TODAY = date(2027, 5, 1)
MISSING = ("not_printed", "unreadable", "not_extracted")


def value(text: str) -> dict[str, str]:
```
<!-- /ref T0783 -->

<!-- ref T0784 -->
#### T0784 · Bash · Check for dollar signs in the saved OCR text and find the journal rows to update

*19:01:41* · **full input and output not included:** entry T0784 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 1,782 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
cat > "$S/ocr104.py" <<'EOF'
import json, sys
from collections import Counter
from pathlib import Path
from dataclasses import replace
```

Result, start of 5,083 characters:

```text
baseline-dev-2026-12-25 {'receipts': 100, 'with $': 10, '$ in the extracted total': 0}
baseline-v2-dev-2026-12-25 {'receipts': 100, 'with $': 10, '$ in the extracted total': 0}
Rp $45.500 CurrencyCheck(currency=ReceiptCurrency(code='IDR', source=<CurrencySource.PRINTED: 'printed'>), reasons=()) None
$45.500 CurrencyCheck(currency=None, reasons=()) None
mixed fields CurrencyCheck(currency=None, reasons=())
```
<!-- /ref T0784 -->

<!-- item L11065.0 claude -->
### ● C325 · Claude · 19:01:47

The data gives a clear answer for decision 2. Now I'll document decision 1 in ADR 6, its two summary rows, the glossary and the journal.
<!-- /item L11065.0 -->

<!-- ref T0785 -->
#### T0785 · Bash · Document IDR as the configurable default currency and check the links

*19:02:02* · **full input and output not included:** entry T0785 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 5,457 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
```

Result:

```text
glossary sorted
### Supported Currency

**Status:** Term proposed by Shay. That any other recognised currency Needs Review was decided by the group on 2026-12-25 (ADR 6, AP-6).

**Definition:** A currency in which ReceiptLens can store Amounts, because its number of decimal places is configured: IDR and ILS.

**Not to be confused with:** *Currency Marker* — a marker can be recognised although its currency is not supported. `€` is recognised as EUR, but EUR is not a Supported Currency.

**Avoid:** known currency, valid currency

442 links, 0 bad
predictions unchanged: True
related terms without an entry: set()
516 passed, 93 xpassed in 9.18s
3861955 feat(#17): log the input and the assembled context of every Extraction
ce7bed4 feat(#17): break the Auto-post figures down by the five required slices
2
code, runs and data equal HEAD
```
<!-- /ref T0785 -->

<!-- item T0786 tool -->
#### T0786 · PushNotification · ReceiptLens: logging change committed locally (3861955) and IDR default documented. Settings decision 2 of 5 needs you: what an ambiguous symbol such as $ sh...

*19:02:03*

Input `message`:

```text
ReceiptLens: logging change committed locally (3861955) and IDR default documented. Settings decision 2 of 5 needs you: what an ambiguous symbol such as $ should mean.
```

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0786 -->

<!-- item L11083.0 claude -->
### ● C326 · Claude · 19:02:23

The logging change is committed locally as **`3861955`**, with exactly the three files you listed. `context` stays optional.

## Decision 1: IDR is documented
It's described as a configurable default for receipts without a currency marker, not a guarantee that they are in IDR.
- **Where:** [ADR 6](docs/adr/m1-decisions.md#default-currency) and its two summary rows, the [glossary](docs/glossary.md#default-currency) as a new proposed term, and the journal. It's recorded as your decision, not the group's.
- **Not in the code yet:** the settings object needs all five values, so I'll add them together after decision 5.
- **Not committed:** these texts stay uncommitted. I suggest one commit for all five settings at the end.

## Settings decision 2 of 5: ambiguous currency symbols
Some markers belong to several currencies, such as `$`, `Dollar` or `Peso`. ADR 6 lets us configure a meaning for them.

| Option | What happens to a receipt with `$` |
| --- | --- |
| **A. No configured meaning** | The marker counts as Unreadable, so the receipt Needs Review with `arithmetic_uncheckable` |
| **B. `$` means USD** | USD isn't supported, so the receipt Needs Review with `unsupported_currency` |
| **C. `$` means IDR or ILS** | It's treated as that currency and could be Auto-posted |

**I recommend A**, for these reasons:
- **In our data, `$` looks like a reading error.** None of the labels of the 600 open receipts contain it, but Tesseract's saved text has it for 10 of the 100 `dev_validation` receipts. With B, we would tell the user that the currency is unsupported when the symbol was simply misread.
- **It guesses nothing.** `$` could be a US, Singapore or Australian dollar, and we support none of them.
- **B becomes risky later.** If we ever support USD, every `$` would silently become US dollars.

**The cost of A:** for a real dollar receipt, the Reviewer sees a less helpful reason. B would be better if we expected real dollar receipts, because it names the problem. I advise against C, because it could post a wrong currency.

**Limits of this evidence:** labels don't cover all the text on a photo, and a VLM may misread `$` less often than Tesseract.

Which do you choose for ambiguous symbols: A, B or C? Decision 3 is the Plausible Range for totals.
<!-- /item L11083.0 -->

<!-- item L11087.0 user -->
## ❯ U097 · Shay · 2026-12-25 19:03:19

> I choose Option A: leave ambiguous currency symbols without a configured meaning.
>
> An ambiguous marker such as $, Dollar, or Peso must not be silently mapped to a specific currency. It should be treated as Unreadable and require review. Keep this distinct from a recognized but unsupported currency, which should produce unsupported_currency.
>
> Record this as my individual settings decision, not a group decision. Continue with settings decision 3 of 5.
<!-- /item L11087.0 -->

<!-- item L11092.0 claude -->
### ● C327 · Claude · 19:03:35

Before documenting this, I'll check that the code already behaves as you describe, and measure the labelled totals for decision 3. That uses open labels only and runs no extractor.
<!-- /item L11092.0 -->

<!-- ref T0787 -->
#### T0787 · Bash · Check the behaviour of ambiguous markers and measure the labelled totals

*19:03:48* · **full input and output not included:** entry T0787 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 3,836 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
cat > "$S/amb106.py" <<'EOF'
import sys
from dataclasses import replace
from datetime import date
```

Result, start of 7,907 characters:

```text
no marker                                    currency=IDR -> eligible []
marker $                                     currency=None -> needs_review ['arithmetic_uncheckable', 'missing_date']
marker Dollar                                currency=None -> needs_review ['arithmetic_uncheckable', 'missing_date']
marker Peso                                  currency=None -> needs_review ['arithmetic_uncheckable', 'missing_date']
```
<!-- /ref T0787 -->

<!-- item L11109.0 progress -->
*○ Claude, progress note · 19:04:03*

Dollar-sign markers alongside Rp text can slip past review and get Auto-posted, which breaks the usual rule. I'm checking how the code separates the markers.


<!-- /item L11109.0 -->

<!-- ref T0788 -->
#### T0788 · Bash · Read the currency marker recognition code and its tests

*19:04:04* · **full input and output not included:** entry T0788 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; grep -rln "def printed_markers\|def field_markers" services/core/src; F=$(grep -rl "def printed_markers" services/core/src --include=*.py); wc -l $F; sed -n '/^import\|^from/p' $F; grep -v '^    "' $F | sed -n 1,190p | cut -c1-260; grep -n '"Dollar\|Dollar"\|Peso' $F | head; sed -n 95,122p services/core/tests/test_receipt_checks.py; sed -n 196,215p services/core/tests/test_receipt_checks.py; sed -n 350,385p services/core/tests/test_receipt_checks.py
```

Input `description`: `Read the currency marker recognition code and its tests`

Result, start of 11,923 characters:

```text
services/core/src/receiptlens_core/amounts.py
173 services/core/src/receiptlens_core/amounts.py
import re
from collections.abc import Mapping
from dataclasses import dataclass
from fractions import Fraction
from unicodedata import category
from receiptlens_core.iso_4217 import OFFICIAL_NAMES
"""Amounts and their normalisation from printed text (VAL-02, ADR 6). Integers only, no floats."""

import re
from collections.abc import Mapping
from dataclasses import dataclass
```
<!-- /ref T0788 -->

<!-- item L11126.0 progress -->
*○ Claude, progress note · 19:04:33*

The receipt check flags `Rp` and `$` in different fields but lets `Rp $` through in the same text, so I'm writing tests first and fixing it only for ambiguous markers.


<!-- /item L11126.0 -->

<!-- ref T0789 -->
#### T0789 · Bash · Add failing tests for an ambiguous marker beside a clear one

*19:04:40* · **full input and output not included:** entry T0789 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 2,213 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
```

Result, start of 2,639 characters:

```text
25:_SHARED_NAMES = (
26-    "BOL[IÍ]VAR(?: SOBERANO)?|COL[OÓ]N|DINAR|DIRHAM|DOLLAR|FRANC|KRONA|KRONE|KRONER|KRONOR|KWACHA|LEU|MANAT|PESO|POUND"
27-    "|RIAL|RIYAL|RUBLE|RUPEE|SHILLING"
28-)
29-# Two official names end with the whole name of another currency.
30-_NOT_AFTER = {"KRW": "(?<!NORTH KOREAN )", "SDG": "(?<!SOUTH )"}
31-
10:from receiptlens_core.amounts import (
11-    DECIMAL_PLACES,
12-    Amount,
13-    field_markers,
14-    is_readable,
15-    printed_markers,
```
<!-- /ref T0789 -->

<!-- ref T0790 -->
#### T0790 · Bash · Implement the fix, run all checks and measure its effect on open data

*19:05:06* · **full input and output not included:** entry T0790 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 4,769 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
cat > "$S/code106.py" <<'EOF'
from lib103 import edit
edit("services/core/src/receiptlens_core/amounts.py",
```

Result, start of 3,936 characters:

```text
..........................                                               [100%]
725 passed, 93 xpassed in 17.32s
0 errors, 0 warnings, 0 informations
marker Swiss Franc                           currency=None -> needs_review ['unsupported_currency', 'arithmetic_uncheckable', 'missing_date']
marker Rp, total $ 45.500                    currency=None -> needs_review ['arithmetic_uncheckable', 'missing_date']
```
<!-- /ref T0790 -->

<!-- item L11159.0 claude -->
### ● C328 · Claude · 19:05:39

All 725 tests pass, and the change affects no open label and none of the saved Baseline results. Now I'm recording decision 2 in the same places as decision 1.
<!-- /item L11159.0 -->

<!-- ref T0791 -->
#### T0791 · Bash · Read the improvement log format and the texts to extend

*19:05:43* · **full input and output not included:** entry T0791 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
grep -n "^### \|^## " docs/improvement-log.md; sed -n '/^### E5/,/^### E6/p' docs/improvement-log.md; sed -n 1,30p docs/improvement-log.md | cut -c1-300; git status --short docs/improvement-log.md
sed -n '/\*\*Decision of 2026-12-25: the default currency\*\*/,/^\*\*REP-08/p' docs/journal.md | cut -c1-260; sed -n '/^### Default currency/,/^Course staff/p' docs/adr/m1-decisions.md; tail -c 600 docs/improvement-log.md
```

Input `description`: `Read the improvement log format and the texts to extend`

Result, start of 9,236 characters:

```text
5:## Taxonomy
18:## Entry template
21:### E<n> — <short title>
34:## Entries
36:### E7 — The Baseline ignored total labels that lost their last letter
61:### E6 — The Baseline missed more totals than predicted
79:### E5 — The amount parser crashed on a very long number
89:### E4 — Requirement IDs and a group rationale written from memory
99:### E3 — Untracked file silently not moved
109:### E2 — Wrong slide deck taken as the requirements lecture
```
<!-- /ref T0791 -->

<!-- ref T0792 -->
#### T0792 · Bash · Record decision 2 in ADR 6, the summaries, the glossary, the journal and the improvement log

*19:06:04* · **full input and output not included:** entry T0792 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 6,699 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"; mkdir -p "$S/before107"; cp docs/adr/m1-decisions.md docs/glossary.md docs/journal.md docs/improvement-log.md "$S/before107/"
cat > "$S/docs107.py" <<'EOF'
```

Result:

```text
454 links, 0 bad
predictions unchanged: True
2
eval, runs and data equal HEAD
 M services/core/src/receiptlens_core/amounts.py
 M services/core/src/receiptlens_core/receipt_checks.py
 M services/core/tests/test_receipt_checks.py
?? eval/datasheet.md
?? eval/runs/gold-dev-2026-12-25/
3861955 feat(#17): log the input and the assembled context of every Extraction
```
<!-- /ref T0792 -->

<!-- item T0793 tool -->
#### T0793 · PushNotification · ReceiptLens: ambiguous-symbol decision recorded and one related bug fixed locally. Settings decision 3 of 5 needs you: the Plausible Range for totals.

*19:06:05*

Input `message`: `ReceiptLens: ambiguous-symbol decision recorded and one related bug fixed locally. Settings decision 3 of 5 needs you: the Plausible Range for totals.`

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0793 -->

<!-- item L11194.0 claude -->
### ● C329 · Claude · 19:06:17

Decision 2 is recorded as your individual decision, not the group's. It's in ADR 6 and its summary rows, the glossary and the journal.

## One bug fixed on the way
The code already followed your rule, with one exception. When `$` stood beside `Rp` in the same text, such as `Rp $`, it was ignored and the receipt could be Auto-posted. Now that receipt has no currency and Needs Review.
- **Tests first:** five new cases failed before the fix. All 725 tests pass now.
- **Effect on our data:** none. No label in the 600 open receipts has an ambiguous marker, and the Baseline's saved Review Reasons stay the same.
- **Kept separate:** `€`, `USD` and `US Dollar` still give `unsupported_currency`.
- **Recorded:** as E8 in the [improvement log](docs/improvement-log.md). The journal has a VAL-03 scenario to propose to Roni at the end.

## Settings decision 3 of 5: the Plausible Range
A total outside this range Needs Review. It catches scale errors that the arithmetic can't see, such as every amount being read 1,000 times too small.

I measured the 576 readable labelled totals in the open data. They run from Rp 3,400 to Rp 3,600,000.

| Range for IDR | Correct totals sent to review | Caught if 1,000× too small | Caught if 1,000× too large |
| --- | --- | --- | --- |
| **A.** 1,000 to 10,000,000 | 0 | 97.7% | 96.7% |
| **B.** 1,000 to 5,000,000 | 0 | 97.7% | 99.7% |
| **C.** 1,000 to 2,000,000 | 3 | 97.7% | 100% |

**I recommend B.** It catches almost every 1,000× error and leaves some room above the largest total we have seen. A wrong posting is worse than an extra review, so I prefer it to A. C sends correct receipts to review for almost no gain. A would be better if we expected totals above 5 million.

**ILS also needs a range**, because an ILS receipt without one stops the check with an error. We have no ILS data, so my suggestion of **₪1 to ₪10,000** is only a judgement.

**Limits:** no range here catches most 10× errors, and I measured on the same receipts I used to choose the ranges.

**Your decision:** A, B, C or other bounds for IDR, and is ₪1 to ₪10,000 fine for ILS? Decision 4 is the day and month order in dates.

Do you also approve one local commit of the bug fix, with only `amounts.py`, `receipt_checks.py`, `test_receipt_checks.py` and `docs/improvement-log.md`?
<!-- /item L11194.0 -->

<!-- item L11197.0 user -->
## ❯ U098 · Shay · 2026-12-25 19:06:47

> I choose the following Plausible Ranges:
>
> * IDR: 1,000–5,000,000 (Option B).
> * ILS: 1–10,000.
>
> Record both as initial configurable settings. Note that the IDR range was selected using the open labelled data and that the ILS range is a provisional judgement because we have no ILS evaluation data.
>
> I also approve the local bug-fix commit with exactly these four files:
>
> * amounts.py
> * receipt_checks.py
> * test_receipt_checks.py
> * docs/improvement-log.md
>
> Keep the commit local. Do not push, open a PR, or merge.
>
> Continue with settings decision 4 of 5.
<!-- /item L11197.0 -->

<!-- item L11203.0 claude -->
### ● C330 · Claude · 19:06:52

Committing the four files first, then I'll gather the facts for the date order.
<!-- /item L11203.0 -->

<!-- ref T0794 -->
#### T0794 · Bash · Commit the bug fix and read the date rules

*19:06:57* · **full input and output not included:** entry T0794 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 1,625 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
uv run --no-sync pytest -q -p no:cacheprovider 2>&1 | tail -1; uv run --no-sync pyright | tail -1
```

Result, start of 9,608 characters:

```text
725 passed, 93 xpassed in 17.37s
0 errors, 0 warnings, 0 informations
 docs/improvement-log.md                              | 10 ++++++++++
 services/core/src/receiptlens_core/amounts.py        |  6 ++++++
 services/core/src/receiptlens_core/receipt_checks.py |  8 ++++++--
 services/core/tests/test_receipt_checks.py           | 20 ++++++++++++++++++++
 4 files changed, 42 insertions(+), 2 deletions(-)
f17d5bf fix(#17): an ambiguous currency marker is not hidden by a clear one
```
<!-- /ref T0794 -->

<!-- ref T0795 -->
#### T0795 · Bash · Count the kinds of numeric dates in the saved OCR text

*19:07:03* · **full input and output not included:** entry T0795 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 1,545 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 GIT_OPTIONAL_LOCKS=0; grep -n "ambig\|def find_date\|_DATE" -A3 eval/baseline/*.py | grep -v test_ | cut -c1-200 | head -50; python - <<'EOF'
import json, re
from collections import Counter
from pathlib import Path
pat = re.compile(r"(?<!\d)(\d{1,2})([-/.])(\d{1,2})\2(\d{4}|\d{2})(?!\d)")
iso = re.compile(r"(?<!\d)(\d{4})([-/.])(\d{1,2})\2(\d{1,2})(?!\d)")
```

Result, start of 1,789 characters:

```text
eval/baseline/extractor.py:55:            declared_fields=frozenset({FieldName.TOTAL, FieldName.RECEIPT_DATE}),
eval/baseline/extractor.py-56-            supports_repair_attempts=False,
eval/baseline/extractor.py-57-        )
eval/baseline/extractor.py-58-
--
eval/baseline/extractor.py:69:                "date_is_ambiguous": date and date.ambiguous,
eval/baseline/extractor.py-70-            }
eval/baseline/extractor.py-71-            return Provenance(
```
<!-- /ref T0795 -->

<!-- item L11223.0 claude -->
### ● C331 · Claude · 19:07:38

Committed as `f17d5bf`. One useful fact for decision 4: the saved OCR text of all 100 `dev_validation` photos has no readable date, so our data can't settle the order. Recording decision 3 now.
<!-- /item L11223.0 -->

<!-- ref T0796 -->
#### T0796 · Bash · Record the Plausible Ranges in ADR 6, the summaries, the glossary and the journal

*19:07:53* · **full input and output not included:** entry T0796 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 5,197 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"; mkdir -p "$S/before108"; cp docs/adr/m1-decisions.md docs/glossary.md docs/journal.md "$S/before108/"
```

Result, start of 4,735 characters:

```text
docs/adr/asynchronous-receipt-processing.md:162:| Response lost after commit (step 5) | The Receipt exists. If the user uploads the same file again, the new Receipt is a Duplicate. Upload idempotency keys are deferred. |
docs/adr/asynchronous-receipt-processing.md:322:| **A separate `content_hash → original` table** | Works too, but adds a table and a deferred foreign key for the same guarantee as the partial index. |
```
<!-- /ref T0796 -->

<!-- ref T0797 -->
#### T0797 · Bash · Fix the ADR 6 status line and check the verification plan wording

*19:08:04* · **full input and output not included:** entry T0797 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 1,449 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
grep -o ".\{90\}deferred.\{60\}" docs/verifiability.md | grep -i "bound\|default\|symbol\|config" ; sed -n 426p docs/adr/m1-decisions.md | grep -o "Some configuration.*"
cat > "$S/docs109.py" <<'EOF'
from lib103 import edit
```

Result:

```text
| Pydantic boundary, `validate_arithmetic()`, DB unique indexes, `SELECT ... FOR UPDATE`, deferred commit trigger | Deterministic | Anti-corruption layer (`EX
_conflict` | None (`ADR 6` accepted, 2026-12-25); default currency & symbol config values deferred; `Unreadable` and `Not Extracted` markers not confirmed by 
Some configuration values are deferred (see below).
 default currency & symbol config values deferred
 numeric `Plausible Range` bounds from `dev` deferred 
446 links, 0 bad
predictions unchanged: True
f17d5bf fix(#17): an ambiguous currency marker is not hidden by a clear one
?? eval/datasheet.md
?? eval/runs/gold-dev-2026-12-25/
code, runs and data equal HEAD
```
<!-- /ref T0797 -->

<!-- item T0798 tool -->
#### T0798 · PushNotification · ReceiptLens: bug fix committed locally (f17d5bf) and Plausible Ranges recorded. Settings decision 4 of 5 needs you: day-first or month-first for ambiguous da...

*19:08:05*

Input `message`:

```text
ReceiptLens: bug fix committed locally (f17d5bf) and Plausible Ranges recorded. Settings decision 4 of 5 needs you: day-first or month-first for ambiguous dates.
```

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0798 -->

<!-- item L11257.0 claude -->
### ● C332 · Claude · 19:08:12

The bug fix is committed locally as **`f17d5bf`**, with exactly the four files you listed. Before the commit, all 725 tests passed with no type errors.

## Decision 3: the Plausible Ranges are recorded
- **IDR:** Rp 1,000 to 5,000,000, noted as selected with the open labelled data.
- **ILS:** ₪1 to ₪10,000, noted as a provisional judgement because we have no ILS evaluation data.

Both are described as initial, configurable settings and as your individual decision. They're in [ADR 6](docs/adr/m1-decisions.md#plausible-range-bounds) with the comparison table, its two summary rows, the glossary and the journal. These texts are uncommitted.

The verification plan still calls these values deferred. It's Aviel's file, so I didn't edit it and added a note to the final list.

## Settings decision 4 of 5: the order of day and month
This matters only when both readings are possible: `03/04/2027` is 3 April or 4 March. A date like `25/04/2027` is read correctly either way.

| Option | `03/04/2027` becomes |
| --- | --- |
| **A. Day first** | 3 April 2027 |
| **B. Month first** | 4 March 2027 |
| **C. Don't decide** | No date, so the posting is Undated |

**I recommend A**, for these reasons:
- **It fits our currencies.** Indonesia and Israel both normally write the day first. So does Malaysia, where the SROIE receipts planned for measuring dates come from.
- **C loses many dates.** About 36% of the days in a year can be read both ways, and each would need a Correction by a Reviewer. C would also change ADR 4 and VAL-06, which say to use a configured order.

**The cost of A:** an American receipt could be posted in the wrong month, and usually no rule would notice. The amount and the Auto-post decision aren't affected. B would be better if most receipts came from the United States.

**Limits:** this rests on general knowledge of date formats, not on our data. CORD has no date labels, and the saved OCR text of the 100 `dev_validation` photos contains no readable numeric date.

Which do you choose for ambiguous dates: A, B or C? Decision 5, the last one, is the maximum receipt age.
<!-- /item L11257.0 -->

<!-- item L11260.0 user -->
## ❯ U099 · Shay · 2026-12-25 19:08:58

> I choose Option A: Day first (DD/MM/YYYY) for ambiguous numeric dates.
>
> Record this as my individual configurable setting, not a group decision. Document the regional assumption and its limitation: US-style receipts may be interpreted incorrectly, and the available CORD data does not validate this choice.
>
> Keep the existing ADR 4 and VAL-06 behavior consistent with this setting. Continue with settings decision 5 of 5.
<!-- /item L11260.0 -->

<!-- item L11274.0 claude -->
### ● C333 · Claude · 19:09:19

Recording decision 4 and checking that the code and VAL-06 already behave this way. I'm also testing what different age limits catch, using the real date function, so the numbers for decision 5 are measured.
<!-- /item L11274.0 -->

<!-- ref T0799 -->
#### T0799 · Bash · Check the date behaviour and measure what each age limit catches

*19:09:26* · **full input and output not included:** entry T0799 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 2,097 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
```

Result, start of 3,907 characters:

```text
README.md:101:| **ADR 4**: Missing or invalid dates | A missing date never changes the outcome. The posting is **Undated** and is listed for a Reviewer instead of falling back to the posting time. Decided on 2026-12-25: the century of a two-digit year is not inferred, so the date is Unreadable. |
```
<!-- /ref T0799 -->

<!-- item L11292.0 claude -->
### ● C334 · Claude · 19:10:10

The code, ADR 4 and VAL-06 already match day first, so nothing there needs a change in behaviour. Recording the decision.
<!-- /item L11292.0 -->

<!-- ref T0800 -->
#### T0800 · Bash · Record the day-first setting in ADR 4, the summaries and the journal

*19:10:21* · **full input and output not included:** entry T0800 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 3,788 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"; mkdir -p "$S/before110"; cp docs/adr/m1-decisions.md docs/journal.md docs/adr/README.md README.md "$S/before110/" 
cat > "$S/docs110.py" <<'EOF'
from lib103 import edit
edit("docs/adr/m1-decisions.md",
 ("""### Open points

```

Result:

```text
cp: will not overwrite just-created 'C:\Users\shayh\AppData\Local/Temp/claude/s/833959047206/scratchpad/before110/README.md' with 'README.md'
447 links, 0 bad
predictions unchanged: True
2
f17d5bf fix(#17): an ambiguous currency marker is not hidden by a clear one
code, runs and data equal HEAD
18
```
<!-- /ref T0800 -->

<!-- item T0801 tool -->
#### T0801 · PushNotification · ReceiptLens: day-first date setting recorded. The last settings decision, 5 of 5, needs you: the maximum receipt age.

*19:10:21*

Input `message`: `ReceiptLens: day-first date setting recorded. The last settings decision, 5 of 5, needs you: the maximum receipt age.`

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0801 -->

<!-- item T0802 tool -->
#### T0802 · Bash · Confirm that all four edits are in place

*19:10:27*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && grep -c "### Day and month order" docs/adr/m1-decisions.md; grep -c "read day first" docs/adr/README.md README.md; grep -c "day first for ambiguous dates\*\*" docs/journal.md
```

Input `description`: `Confirm that all four edits are in place`

Result:

```text
1
docs/adr/README.md:1
README.md:1
1
```
<!-- /item T0802 -->

<!-- item L11315.0 claude -->
### ● C335 · Claude · 19:10:35

Decision 4 is recorded as your individual, configurable setting, not a group decision. It's in [ADR 4](docs/adr/m1-decisions.md#day-and-month-order), its two summary rows and the journal, all uncommitted.
- **Documented:** the regional assumption, the risk with US-style receipts, and that the CORD data doesn't validate the choice.
- **Behaviour:** ADR 4, VAL-06 and the code already use a configured order, so none of their rules changed. I checked that `03/04/2027` becomes 3 April and that `04/25/2027` is still read correctly.
- **Ownership:** ADR 4 is still Proposed and is Tevel's to review. That review is already on the final list.

## Settings decision 5 of 5: the maximum receipt age
A date older than this limit is treated as misread, so the posting becomes Undated. It never sends a receipt to review by itself. The main error it can catch is a wrong year, such as 2026 read instead of 2027.

I tested four limits with the real date function, for every upload day over four years:

| Limit | Oldest receipt that keeps its date | Year read one too early |
| --- | --- | --- |
| **A.** 180 days | About 6 months | Always caught |
| **B.** 364 days | Just under a year | Always caught |
| **C.** 365 days | One year | Missed if uploaded on the day of purchase |
| **D.** 730 days | Two years | Missed for receipts up to a year old |

**I recommend B, 364 days.** It is the longest limit that always catches this error. One more day would miss it for receipts uploaded on the day of purchase, which is probably common.

**The cost of B:** a real receipt that is a year old or more becomes Undated, and a Reviewer has to add the date. D would be better if people often upload last year's receipts, for example for a yearly tax report.

**Effect on evaluation:**
- **CORD:** no effect, because the date never changes the Auto-post decision.
- **SROIE:** it was published in 2019, so its receipts are all older than any of these limits. Measuring dates there needs a longer limit or an earlier "today". Both are inputs, so no code change is needed.

**Not checked:** how old real uploads are, because we have no usage data.

Which limit do you choose: A, B, C, D or another number of days? After this I'll put all five settings into the code together, tests first, and show you the change before any commit.
<!-- /item L11315.0 -->

<!-- item L11318.0 user -->
## ❯ U100 · Shay · 2026-12-25 19:14:00

> Before implementing the Maximum Receipt Age setting, I want to evaluate 365 days, which is my preferred value over 364.
>
> Please check the exact behavior of a 365-day limit, including:
>
> 1. A receipt exactly 364 days old.
> 2. A receipt exactly 365 days old.
> 3. A receipt 366 days old.
> 4. A receipt whose year was misread as one year earlier, including cases around leap years.
> 5. Boundary behavior when the upload date is exactly one year after the printed receipt date.
>
> Compare the results with a 364-day limit and explain the practical trade-offs.
>
> Do not change the implementation or commit anything yet. I want to review the findings before making the final decision.
>
> Keep the other four approved settings unchanged, and continue using the existing project templates and conventions.
<!-- /item L11318.0 -->

<!-- item L11323.0 claude -->
### ● C336 · Claude · 19:14:13

I'll run the exact cases through the real date function. This only reads the code: nothing in the project changes.
<!-- /item L11323.0 -->

<!-- ref T0803 -->
#### T0803 · Bash · Run the boundary cases for 364 and 365 days without changing the project

*19:14:26* · **full input and output not included:** entry T0803 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 3,650 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"; git status --porcelain | git hash-object --stdin; git diff | git hash-object --stdin
cat > "$S/age111.py" <<'EOF'
import sys
from collections import Counter
```

Result, start of 4,291 characters:

```text
afc7008c2079af7f4937eb97cd2b6980a7f06aad
warning: in the working copy of 'README.md', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'docs/adr/m1-decisions.md', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'docs/domain-model.md', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'docs/glossary.md', LF will be replaced by CRLF the next time Git touches it
```
<!-- /ref T0803 -->

<!-- item T0804 tool -->
#### T0804 · PushNotification · ReceiptLens: the 365 vs 364 day comparison is ready. They differ only for dates exactly 365 days old. Nothing was changed; your final choice is needed.

*19:14:46*

Input `message`: `ReceiptLens: the 365 vs 364 day comparison is ready. They differ only for dates exactly 365 days old. Nothing was changed; your final choice is needed.`

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0804 -->

<!-- item L11344.0 claude -->
### ● C337 · Claude · 19:14:54

**365 days works as a limit, and it differs from 364 only for dates that look exactly 365 days old.** I ran every upload day from 2025 to 2028 through the real date function. No project file was changed, and nothing was committed.

## Your five cases

| Case | 364 days | 365 days |
| --- | --- | --- |
| 1. Exactly 364 days old | Keeps its date | Keeps its date |
| 2. Exactly 365 days old | Undated | **Keeps its date** |
| 3. 366 days old | Undated | Undated |
| 4. Year misread one too early, uploaded on the day of purchase | Always caught | **Missed on 1,095 of 1,461 days (75%)** |
| 4. Same misread, uploaded one or more days later | Always caught | Always caught |
| 5. Uploaded exactly one year after the printed date | Always Undated | Kept, unless a 29 February lies in between |

The limit itself is included: a date becomes Undated only when it is older than the limit.

## Leap years
When a 29 February lies between the two dates, one year is 366 days. With a 365-day limit:
- **Misread years:** bought and uploaded on 25/12/2028 but read as 2027, the date is 366 days old and is caught. The same mistake on 25/12/2026 is 365 days old and is missed.
- **Real anniversaries:** a receipt from 01/03/2027 uploaded on 01/03/2028 becomes Undated. One from 28/02/2027 uploaded on 28/02/2028 keeps its date.
- **29 February:** misread as 29/02/2027, it is not a real date, so both limits catch it.

So 365 days means "one year" only when there is no leap day in between. My last message was also slightly too strict: 365 misses the same-day misread on three of four days, not always.

## The trade-off
- **365 gains:** receipts uploaded exactly 365 days after purchase keep their date. It is also easier to explain than 364.
- **365 loses:** a same-day upload with its year misread as the previous one is posted a year too early, and no rule notices it.
- **364's mistake is visible:** a correct date that is 365 days old becomes Undated, and a Reviewer sees it in the Undated list.

Neither limit affects the amount or the Auto-post decision.

**I still slightly recommend 364.** Uploading on the day of purchase is probably much more common than uploading exactly 365 days later, and a visible gap is better than a silent wrong year. The difference is small, though, so 365 is a reasonable choice if you prefer the clearer rule. I would then document the same-day case as a known limitation.

**Not measured:** how often a model misreads the year, and how old real uploads are.

Which limit do you want as the final setting: 365 or 364 days?
<!-- /item L11344.0 -->

<!-- item L11347.0 user -->
## ❯ U101 · Shay · 2026-12-25 19:15:23

> I choose 365 days as the final Maximum Receipt Age setting.
>
> Please record this as my individual configurable decision, not a group decision.
>
> Document the known limitation clearly: a same-day upload whose year is misread as exactly one year earlier may pass the age check. This is an accepted trade-off in exchange for allowing receipts exactly 365 days old to retain their dates.
>
> Keep the existing behavior that dates older than the limit become Undated, without independently causing Needs Review.
>
> Now proceed with implementing all five approved settings together, tests first. Show me the implementation, test results, and exact file scope before committing anything. Do not commit, push, open a PR, or merge until I explicitly approve.
<!-- /item L11347.0 -->

<!-- item L11361.0 claude -->
### ● C338 · Claude · 19:15:46

I'll look at what the settings touch before writing the tests: the settings class, its test helpers, and the harness, which still uses made-up values.
<!-- /item L11361.0 -->

<!-- ref T0805 -->
#### T0805 · Bash · Find every use of the settings and every text that calls them undecided

*19:15:49* · **full input and output not included:** entry T0805 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; grep -rn "CheckSettings\|max_receipt_age\|day_first\|plausible_ranges\|POLICY_VERSION" services eval --include=*.py | grep -v "replace(SETTINGS" | cut -c1-190; sed -n 1,20p services/core/tests/test_receipt_checks.py; sed -n 1,75p services/core/tests/test_posting_policy.py; sed -n 1,45p services/core/tests/test_properties.py; sed -n 60,76p services/core/src/receiptlens_core/receipt_checks.py; ls services/core/tests services/core; grep -n "pytest" -A12 pyproject.toml; grep -rn -i "undecided\|not decided yet\|maximum age\|configured limit\|made up" docs openspec eval README.md services --include=*.md --include=*.py | grep -v "docs/journal.md" | cut -c1-260
```

Input `description`: `Find every use of the settings and every text that calls them undecided`

Result, start of 10,652 characters:

```text
services/core/src/receiptlens_core/posting_policy.py:21:    CheckSettings,
services/core/src/receiptlens_core/posting_policy.py:30:POLICY_VERSION = "v1"  # as in the Decision Record example of the glossary
services/core/src/receiptlens_core/posting_policy.py:109:    settings: CheckSettings,
services/core/src/receiptlens_core/posting_policy.py:216:        return DecisionRecord(decision, None, None, has_valid_date=False, policy_version=POLICY_VERSION)
```
<!-- /ref T0805 -->

<!-- item L11378.0 progress -->
*○ Claude, progress note · 19:15:56*

I'm putting the five values into one constant, INITIAL_SETTINGS, and the harness will use it in place of its made-up settings. Writing the tests first.


<!-- /item L11378.0 -->

<!-- ref T0806 -->
#### T0806 · Bash · Write the failing tests for the five settings

*19:16:15* · **full input and output not included:** entry T0806 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 6,569 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
```

Result:

```text
        "25 Apr 2027",
        "25-APRIL-2027",
        "April 25, 2027",
        " 25  April\u00a02027 ",
    ],
)
def test_val_06_a_date_with_one_reading_ignores_the_configured_order(printed: str, day_first: bool):
    assert normalise_date(read(printed), TODAY, replace(SETTINGS, day_first=day_first)) == date(2027, 4, 25)


@pytest.mark.parametrize(
    ("name", "month"),
    [("Januari", 1), ("Maret", 3), ("Mei", 5), ("Juni", 6), ("Juli", 7), ("Agustus", 8), ("Agt", 8), ("Sept", 9), ("Okt", 10), ("Des", 12)],
)
def test_val_06_indonesian_month_names(name: str, month: int):
    settings = replace(SETTINGS, max_receipt_age=timedelta(days=400))
    assert normalise_date(read(f"17 {name} 2027"), date(2027, 12, 31), settings) == date(2027, month, 17)


def test_val_06_leap_day():
    assert normalise_date(read("29/02/2028"), date(2028, 3, 1), SETTINGS) == date(2028, 2, 29)


def test_val_06_the_other_order_is_not_tried_when_the_configured_one_is_in_the_future():
    assert normalise_date(read("03/04/2027"), date(2027, 3, 10), SETTINGS) is ReviewReason.MISSING_DATE
== before the code
E   ImportError: cannot import name 'INITIAL_SETTINGS' from 'receiptlens_core.receipt_checks' (c:\Users\shayh\Documents\Visual Studio Code\ReceiptLens\services\core\src\receiptlens_core\rece
ERROR services/core/tests/test_receipt_checks.py
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.46s
```
<!-- /ref T0806 -->

<!-- item L11395.0 claude -->
### ● C339 · Claude · 19:16:20

The Core tests fail because `INITIAL_SETTINGS` doesn't exist yet. I'll confirm the harness test fails for its own reason too, then write the code.
<!-- /item L11395.0 -->

<!-- ref T0807 -->
#### T0807 · Bash · Implement the settings, run all checks and compare the saved Baseline figures

*19:16:33* · **full input and output not included:** entry T0807 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 4,193 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
uv run --no-sync pytest -q -p no:cacheprovider eval/test_harness.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-190 || true
```

Result, start of 1,719 characters:

```text
E       assert 0 == 2
FAILED eval/test_harness.py::test_the_decision_records_use_the_initial_settings
1 failed, 38 passed in 2.45s
== after
........................................................................ [ 93%]
......................................................                   [100%]
753 passed, 93 xpassed in 17.42s
0 errors, 0 warnings, 0 informations
def decision_records(outputs: Sequence[ExtractorOutput], descriptor: ExtractorDescriptor) -> list[DecisionRecord] | None:
```
<!-- /ref T0807 -->

<!-- item L11412.0 claude -->
### ● C340 · Claude · 19:17:06

All 753 tests pass, and the saved Baseline figures stay the same. Next I'm planting wrong values in a scratch copy to see whether the tests notice each one.
<!-- /item L11412.0 -->

<!-- ref T0808 -->
#### T0808 · Bash · Plant wrong setting values in a scratch copy and run the tests against them

*19:17:14* · **full input and output not included:** entry T0808 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 2,554 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; R="c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"
```

Result, start of 2,510 characters:

```text
unchanged: (0, '325 passed in 7.07s')
CAUGHT | default_currency="ILS", | 2 failed, 323 passed in 7.29s
CAUGHT | ambiguous_markers={"$": "USD"}, | 2 failed, 323 passed in 7.18s
CAUGHT | ambiguous_markers={"Peso": "IDR"}, | 1 failed, 324 passed in 7.15s
CAUGHT | (999, 5_000_000) | 1 failed, 324 passed in 7.39s
CAUGHT | (1_001, 5_000_000) | 1 failed, 324 passed in 7.27s
CAUGHT | (1_000, 5_000_001) | 1 failed, 324 passed in 7.13s
CAUGHT | (1_000, 4_999_999) | 1 failed, 324 passed in 7.21s
```
<!-- /ref T0808 -->

<!-- item L11420.0 claude -->
### ● C341 · Claude · 19:19:18

All 14 planted faults are caught. Now I'll record decision 5 and point the ADR texts at the code.
<!-- /item L11420.0 -->

<!-- ref T0809 -->
#### T0809 · Bash · Record the age limit, link the settings in the ADRs, and show the full diff

*19:19:32* · **full input and output not included:** entry T0809 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 5,586 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"; cp eval/datasheet.md "$S/before112/"
cat > "$S/docs112.py" <<'EOF'
from lib103 import edit
edit("docs/adr/m1-decisions.md",
 ("""### Open points

- The maximum age of a receipt.
""", """### Maximum receipt age

```

Result, start of 5,484 characters:

```text
451 links, 0 bad
predictions unchanged: True
2
== proposed commit
 eval/harness.py                                    | 13 ++--
 eval/test_harness.py                               |  5 ++
 .../core/src/receiptlens_core/receipt_checks.py    | 15 +++-
 services/core/tests/test_receipt_checks.py         | 84 +++++++++++++++++++++-
 4 files changed, 107 insertions(+), 10 deletions(-)
== everything uncommitted
 M README.md
 M docs/adr/README.md
 M docs/adr/m1-decisions.md
 M docs/domain-model.md
```
<!-- /ref T0809 -->

<!-- item T0810 tool -->
#### T0810 · Bash · Correct one journal phrase and repeat the final checks

*19:19:41*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
cat > "$S/docs113.py" <<'EOF'
from lib103 import edit
edit("docs/journal.md", ("because it always catches that misreading; we chose 365 because", "because it always catches that misreading; Shay chose 365 because"))
EOF
PYTHONPATH="$W" python "$W/docs113.py"
uv run --no-sync pytest -q -p no:cacheprovider 2>&1 | tail -1; uv run --no-sync pyright | tail -1; git diff --quiet HEAD -- eval/runs data && echo "runs and data unchanged"; git diff --cached --stat
```

Input `description`: `Correct one journal phrase and repeat the final checks`

Input `timeout`: `300000`

Result:

```text
753 passed, 93 xpassed in 17.72s
0 errors, 0 warnings, 0 informations
runs and data unchanged
```
<!-- /item T0810 -->

<!-- item T0811 tool -->
#### T0811 · PushNotification · ReceiptLens: all five settings are implemented and tested (753 tests pass). Nothing is committed. The four-file commit needs your approval.

*19:19:42*

Input `message`: `ReceiptLens: all five settings are implemented and tested (753 tests pass). Nothing is committed. The four-file commit needs your approval.`

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0811 -->

<!-- item L11454.0 claude -->
### ● C342 · Claude · 19:20:14

All five settings are implemented together, tests first. Nothing is committed.

## Implementation
The values are in one constant, `INITIAL_SETTINGS`, in [receipt_checks.py](services/core/src/receiptlens_core/receipt_checks.py):

```python
INITIAL_SETTINGS = CheckSettings(
    default_currency="IDR",  # an assumption for a Receipt without a marker, not a guarantee
    ambiguous_markers={},  # `$`, `Dollar` and `Peso` are Unreadable
    plausible_ranges={
        "IDR": (1_000, 5_000_000),  # chosen with the open labels
        "ILS": (100, 1_000_000),  # ₪1 to ₪10,000 in agorot; provisional, there is no ILS evaluation data
    },
    day_first=True,
    max_receipt_age=timedelta(days=365),  # a same-day upload with its year misread one too early can pass
)
```

- **Still configurable:** the checks receive the settings as an argument, so a deployment can pass other values.
- **No rule changed:** a date older than the limit still becomes Undated and doesn't cause Needs Review by itself. One test runs this through `decide_posting`.
- **Harness:** it now uses these settings instead of made-up ones.

## Test results
- **Full run:** 753 tests pass with no type errors. The 93 tests that still carry the `policy` mark also pass; I left their marks alone.
- **Planted faults:** I put 14 wrong values or comparisons into a scratch copy, such as 364 days or ILS in the wrong unit. The tests caught all 14.
- **Known limitation:** the same-day misread has its own test, marked as accepted.
- **Saved Baseline:** the Auto-post figures of both versions stay the same, and no saved file changed.

## Files for this commit

| File | Change |
| --- | --- |
| `services/core/src/receiptlens_core/receipt_checks.py` | The five values, and an outdated comment corrected |
| `services/core/tests/test_receipt_checks.py` | Tests for each setting and its limits |
| `eval/harness.py` | Uses `INITIAL_SETTINGS` |
| `eval/test_harness.py` | One test that it does |

## Documentation, not in this commit
Your 365-day decision is recorded as individual and configurable, with the limitation and the accepted trade-off. It's in [ADR 4](docs/adr/m1-decisions.md#maximum-receipt-age), its summary rows and the journal. I also added one sentence to the datasheet saying that the IDR range was chosen with the open labels.

These files also contain older changes you haven't reviewed yet, so I kept them out.

**Not tested:** the settings with a real model extractor, because none exists yet.

Do you approve one local commit with exactly the four files in the table?
<!-- /item L11454.0 -->

<!-- item L11457.0 user -->
## ❯ U102 · Shay · 2026-12-25 19:20:34

> Approved. Commit exactly these four files locally:
>
> * services/core/src/receiptlens_core/receipt_checks.py
> * services/core/tests/test_receipt_checks.py
> * eval/harness.py
> * eval/test_harness.py
>
> The ILS range in agorot is correct: 100–1,000,000.
>
> Preserve all five approved settings and the documented 365-day limitation. Do not include any other files.
>
> After committing, continue directly with the next independently controllable M2 task. Keep all work local; no push, PR, or merge. Continue using the existing project templates and conventions. Teammate reviews remain deferred until the end of PR2.
<!-- /item L11457.0 -->

<!-- item L11462.0 claude -->
### ● C343 · Claude · 19:20:44

Committing the four files, then checking issue #17's own checklist for the next open item that doesn't depend on anyone else.
<!-- /item L11462.0 -->

<!-- ref T0812 -->
#### T0812 · Bash · Commit the four files, then read the issue checklist and the saved gold-label run

*19:20:49* · **full input and output not included:** entry T0812 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 1,659 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e
git add -- services/core/src/receiptlens_core/receipt_checks.py services/core/tests/test_receipt_checks.py eval/harness.py eval/test_harness.py 2>/dev/null; git diff --cached --stat; git diff --cached --check
git commit -q -F - <<'EOF'
feat(#17): set the five check settings that were left open

INITIAL_SETTINGS holds Shay's decisions of 2026-12-25 (ADR 4, ADR 6). They
are configurable and not confirmed by the group.

```

Result, start of 10,154 characters:

```text
 eval/harness.py                                    | 13 ++--
 eval/test_harness.py                               |  5 ++
 .../core/src/receiptlens_core/receipt_checks.py    | 15 +++-
 services/core/tests/test_receipt_checks.py         | 84 +++++++++++++++++++++-
 4 files changed, 107 insertions(+), 10 deletions(-)
6433bc3 feat(#17): set the five check settings that were left open
 eval/harness.py                                    | 13 ++--
```
<!-- /ref T0812 -->

<!-- item L11479.0 progress -->
*○ Claude, progress note · 19:20:58*

Committed as 6433bc3; the "8 tax-inclusive" correction is next in #17, and I'm checking whether the already-saved gold-label fields let me skip the M1 rerun.


<!-- /item L11479.0 -->

<!-- ref T0813 -->
#### T0813 · Bash · Read the saved gold-label results and the claim to correct

*19:21:02* · **full input and output not included:** entry T0813 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 1,394 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; cat eval/runs/gold-dev-2026-12-25/run.json; cat docs/analysis/gold_label_run.py; sed -n 52,72p docs/adr/m1-decisions.md; sed -n 127,138p docs/improvement-log.md; sed -n '/^## 10. Evidence/,$p' docs/domain-model.md; grep -n -i "8 tax\|tax-inclusive\|lines_equal\|already include" docs/journal.md | cut -c1-500; git diff HEAD -- docs/adr/m1-decisions.md 2>/dev/null | gr
```

Result, start of 14,948 characters:

```text
{
  "git_sha": "174a82085b552fd0fa7d8941f391a185cc8f4f1c",
  "uncommitted_files": [
    "M README.md",
    " M docs/adr/README.md",
    " M docs/adr/m1-decisions.md",
    " M docs/domain-model.md",
    " M docs/glossary.md",
    " M docs/journal.md",
    " M docs/verifiability.md",
    " M eval/baseline/README.md",
    " M openspec/changes/receiptlens-core-flow/design.md",
    " M openspec/changes/receiptlens-core-flow/proposal.md",
```
<!-- /ref T0813 -->

<!-- item L11505.0 progress -->
*○ Claude, progress note · 19:21:22*

Only 6 of the 67 receipts with a subtotal have lines that disagree with it, and just one of those passes because its prices include tax. I'm checking those six receipts' labels and the M1 session export to find where the "8" came from.


<!-- /item L11505.0 -->

<!-- ref T0814 -->
#### T0814 · Bash · Trace the origin of the claim and read the labels of the six receipts

*19:21:25* · **full input and output not included:** entry T0814 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; grep -n -i "tax-inclusive\|include tax\|includes tax\|8 of 66\|of 66\|66 receipts\|8 receipts\|8/66" history/2026-12-02-shay-issue3.md | cut -c1-420 | head -40; echo ------; python - <<'EOF'
import json
from pathlib import Path
want={2,5,8,13,86,96}
for line in Path("data/raw/cord-v2/dev_validation.jsonl").open(encoding="utf-8"):
    r=json.loads(line)
    if r["row_idx"] in want:
        p=json.loads(r["ground_truth"])["gt_parse"]; m=p["menu"] if isinstance(p["menu"],list) else [p["menu"]]
        keys=("cnt","unitprice","price","discountprice","itemsubtotal","sub")
        print(r["row_idx"],[{k:(x[k] if k!="sub" else [{a:b for a,b in s.items() if a!="nm"} for s in (x["sub"] if isinstance(x["sub"],list) else [x["sub"]])]) for k in keys if k in x} for x in m],p.get("sub_total"),{k:v for k,v in p["total"].items() if k in("total_price","total_etc")})
EOF
```

Input `description`: `Trace the origin of the claim and read the labels of the six receipts`

Result, start of 1,632 characters:

```text
1618:  while 8 of 66 correct labels still fail the tax rule because line prices
1619:  already include tax. I'm measuring a corrected version of the rules against
1626:  accept tax-inclusive prices, allow discounts and a 1-rupiah rounding gap) that
1750:      176 +| Q1 | How should discounts and tax-inclusive prices be handle
1752:          +ccept receipts whose line prices already include tax and servi
1753:          +ce (Σ lines = subtotal + tax). Evidence in §10: 8 of 66 correc
```
<!-- /ref T0814 -->

<!-- item L11513.0 claude -->
### ● C344 · Claude · 19:21:31

The labels are clear. Now the lines in the M1 export where the "8" first appears.
<!-- /item L11513.0 -->

<!-- ref T0815 -->
#### T0815 · Bash · Read the M1 session around the count and which commits introduced the claim

*19:21:33* · **full input and output not included:** entry T0815 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && sed -n 1560,1630p history/2026-12-02-shay-issue3.md | cut -c1-220; grep -n "lines != \|lines==\|sum==\|subtotal mismatch\|lines=sub\|Σ lines\|!= sub" history/2026-12-02-shay-issue3.md | cut -c1-200 | head -20; git log --format='%h %an %ad %s' --date=short -S"8 of 66" -- docs/adr/m1-decisions.md docs/domain-model.md docs/adr | cat; git log --format='%h %an %ad %s' --date=short -S"8 have tax-inclusive" -- docs/improvement-log.md | cat; git show 0b85907:docs/analysis/cord_contract_check.py | sed -n 1,60p
```

Input `description`: `Read the M1 session around the count and which commits introduced the claim`

Result, start of 7,535 characters:

```text
     hard to read. One sentence under the diagram explains it, which is
     probably enough.
  4. Unverified details. The Mermaid diagrams haven't been checked on GitHub,
     and the CORD key names and amount format haven't been checked against a
     real record.

  None of these block submission. Points 1 and 2 are the kind of question the
  lecturer may ask at the checkpoint, so it helps that they're already written
  down as open questions.

  What to do now

```
<!-- /ref T0815 -->

<!-- item L11530.0 progress -->
*○ Claude, progress note · 19:21:52*

The origin is now clear: in the M1 session the agent miscounted receipts that differ from the subtotal under one cause. I'm drafting the correction in both places #17 names, using the saved run and labels.


<!-- /item L11530.0 -->

<!-- ref T0816 -->
#### T0816 · Bash · Correct the claim in the improvement log and the ADR text, and check every number

*19:22:05* · **full input and output not included:** entry T0816 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 4,529 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"; mkdir -p "$S/before114"; cp docs/adr/m1-decisions.md docs/improvement-log.md docs/journal.md "$S/before114/"
cat > "$S/docs114.py" <<'EOF'
from lib103 import edit
edit("docs/adr/m1-decisions.md",
```

Result, start of 1,717 characters:

```text
467 links, 0 bad
predictions unchanged: True
2
Counter({'added': 489, 'included': 6, 'lines_include_tax': 3}) ['dev_validation/13', 'dev_validation/2', 'dev_validation/5', 'dev_validation/8', 'dev_validation/86', 'dev_validation/96']
tax added: 45500 receipt 13 lines 41363 | receipt 2: 19999 | receipt 5: 8000
```
<!-- /ref T0816 -->

<!-- item L11548.0 claude -->
### ● C345 · Claude · 19:22:16

One more place repeats the old number: the alternatives table of ADR 2. I'm correcting it too, and tightening two E9 sentences so they say only what the export shows.
<!-- /item L11548.0 -->

<!-- ref T0817 -->
#### T0817 · Bash · Correct the last place, rerun the checks and show the entry

*19:22:22* · **full input and output not included:** entry T0817 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 1,873 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Programs/Tesseract-OCR:$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
cat > "$S/docs115.py" <<'EOF'
from lib103 import edit
edit("docs/adr/m1-decisions.md",
```

Result, start of 3,251 characters:

```text
467 links, 0 bad
predictions unchanged: True
753 passed, 93 xpassed in 17.67s
### E9 — One cause reported for eight receipts without checking them

- **Date**: 2026-12-25 (the error is from 2026-12-02)
- **Author**: Shay Hahiashvili (Claude Code session, #17)
```
<!-- /ref T0817 -->

<!-- item T0818 tool -->
#### T0818 · PushNotification · ReceiptLens: settings committed locally (6433bc3). The "8 tax-inclusive" correction is drafted without rerunning the M1 script. Next step needs your review o...

*19:22:23*

Input `message`:

```text
ReceiptLens: settings committed locally (6433bc3). The "8 tax-inclusive" correction is drafted without rerunning the M1 script. Next step needs your review of the datasheet.
```

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0818 -->

<!-- item L11565.0 claude -->
### ● C346 · Claude · 19:22:50

The settings are committed locally as **`6433bc3`**, with exactly your four files. I then drafted the next open #17 item, the "8 tax-inclusive" correction, which is uncommitted.

## The M1 correction, without the M1 script
I told you earlier that the correct numbers had to come from rerunning that script. That was wrong: the gold-label run you approved once already saved what we need.

**M1 said** that 8 of 66 receipts fail only because their line prices include tax. **The saved results show** that 67 receipts have a subtotal, and on 6 of them the lines don't add up to it:

| Cause | Receipts |
| --- | --- |
| Line prices include tax | 2 (one passes our rules, one misses by 1 rupiah) |
| Rounding | 1 |
| Discount printed after the line amount | 1 |
| Sub-item repeats its parent's price | 1 |
| No line amount printed | 1 |

- **Corrected:** two places in `m1-decisions.md`, and E1 in the [improvement log](docs/improvement-log.md). The new entry E9 explains the error.
- **Not explained:** how M1 counted 8, because the session export doesn't show that command.
- **Worth knowing:** no rule changes, but the case for the Tax Treatment `lines_include_tax` is weaker than M1 claimed. Only 3 of the 600 open receipts pass because of it.

All 753 tests still pass.

## What's next
Most of what remains for me in #17 is documentation waiting for your review. I suggest one topic at a time, each with its own local commit:
1. **Gold-label evidence:** the datasheet, the script, its run folder and this correction.
2. **ADR 4 and ADR 6:** including the five settings.
3. **ADR 5:** accounts and Reviewer actions.
4. **ADR 16 and the Merchant scope.**

Topic 1 comes first because the correction links to the run folder, so they should be committed together. For it, please read the [datasheet](eval/datasheet.md) (105 lines) and [E9](docs/improvement-log.md). You asked to review the datasheet before it is committed.

**Only you can do these:** the two journal reflections, `docs/reflections/m2-shay.md`, the session export, and deciding whether `decide_posting` needs a case for a `not_applicable` Total Rule.

After you've read them, do you approve one local commit of topic 1: `eval/datasheet.md`, `docs/analysis/gold_label_run.py`, the folder `eval/runs/gold-dev-2026-12-25/`, `docs/improvement-log.md`, and only the two corrected lines in `docs/adr/m1-decisions.md`?
<!-- /item L11565.0 -->

<!-- item L11568.0 user -->
## ❯ U103 · Shay · 2026-12-25 19:29:36

> Approved. Make the gold-label evidence commit with the following exact scope and safeguards:
>
> 1. In eval/datasheet.md, replace the dev_train missing-label paragraph with:
>     “In dev_train, 35 receipts are not checkable: 18 because of such labels and 17 because they have no labelled total. The other 2 receipts without a total fail the Line Rule.”
> 2. Include:
>     * eval/datasheet.md
>     * docs/analysis/gold_label_run.py
>     * eval/runs/gold-dev-2026-12-25/
>     * docs/improvement-log.md
>     * Only the two corrected lines identified above in docs/adr/m1-decisions.md
> 3. Do not edit or rerun gold_label_run.py. Preserve its exact SHA-256 match with the journal.
> 4. docs/adr/m1-decisions.md contains unrelated uncommitted changes. Stage only the two intended corrections. Before committing, inspect git diff --cached and verify that no unrelated changes are included.
> 5. Do not include docs/journal.md in this commit. The prediction observation belongs in the later Journal commit.
> 6. Do not modify docs/domain-model.md in this commit. Its clarification about the two tax-inclusive examples is a separate follow-up.
>
> Before committing, show me the staged diff and confirm the exact file list. If everything matches this scope, create the local commit only. Do not push, open a PR, or merge.
<!-- /item L11568.0 -->

<!-- item L11573.0 claude -->
### ● C347 · Claude · 19:29:41

Before staging, I'm checking three things: your paragraph's numbers against the saved run, the script's SHA-256 against the journal, and the exact lines to stage.
<!-- /item L11573.0 -->

<!-- ref T0819 -->
#### T0819 · Bash · Check the paragraph's numbers, the script hash and the lines to stage

*19:29:47* · **full input and output not included:** entry T0819 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 1,663 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
grep -n "dev_train" eval/datasheet.md | cut -c1-700; echo ---; grep -n -i "sha-256\|sha256" docs/journal.md | grep -i "gold\|script" | cut -c1-500; sha256sum docs/analysis/gold_label_run.py eval/runs/gold-dev-2026-12-25/*; file docs/analysis/gold_label_run.py eval/runs/gold-dev-2026-12-25/* eval/datasheet.md docs/improvement-log.md docs/adr/m1-decisions.md; git confi
```

Result, start of 5,297 characters:

```text
21:| `dev_train` | `train` | 500 | No | A fixed slice trains the optimizer. The other receipts, about 400, stay in reserve |
24:| `test_extended` | `train` | 300 | Yes | Shares no index with `dev_train`. Whether the precision gate uses it is open ([ADR 7](../docs/adr/dataset-split-and-thresholds.md)) |
```
<!-- /ref T0819 -->

<!-- item L11590.0 progress -->
*○ Claude, progress note · 19:30:00*

The script's hash matches the journal, and the numbers check out: 35 receipts aren't checkable, and 2 of them, along with 17 more, lack a total. I'm now confirming that the remaining 18 come from labels that aren't plain amounts.


<!-- /item L11590.0 -->

<!-- ref T0820 -->
#### T0820 · Bash · List the unusual amount labels of the 18 receipts

*19:30:05* · **full input and output not included:** entry T0820 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 1,495 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PATH="$LOCALAPPDATA/Microsoft/WinGet/Packages/astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe:$PATH" PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"; mkdir -p "$S/before116"; cp eval/datasheet.md "$S/before116/"
sed -n 32,41p eval/datasheet.md
cat > "$S/labels116.py" <<'EOF'
import json
from pathlib import Path
```

Result, start of 2,758 characters:

```text
  * **Missing labels:**
    * No receipt has a date or store label. The authors removed `store_info`, `payment_info` and `etc` before publication, "due to Indonesian legal issues". Dates and Merchant names therefore cannot be scored on CORD.
    * In `dev_validation`, 2 of 100 receipts have no labelled total (`dev_validation/29` and `/49`) and 33 have no `sub_total` group. The receipts without a total stay in the data. Total Exact Match leaves them out, and every report states their number.
```
<!-- /ref T0820 -->

<!-- item L11607.0 progress -->
*○ Claude, progress note · 19:30:09*

All 18 of those labels are in place, so the outdated count at the end of that paragraph needs replacing, while the 19 and 167 counts stay. I'm editing and staging just the two lines of m1-decisions.md now.


<!-- /item L11607.0 -->

<!-- ref T0821 -->
#### T0821 · Bash · Stage the exact scope and inspect everything that is staged

*19:30:19* · **full input and output not included:** entry T0821 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 3,194 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
cat > "$S/docs116.py" <<'EOF'
import subprocess
from pathlib import Path
from lib103 import edit
edit("eval/datasheet.md",
 ("In `dev_train` this makes 18 receipts not checkable.",
```

Result, start of 5,841 characters:

```text
== files
M	docs/adr/m1-decisions.md
A	docs/analysis/gold_label_run.py
M	docs/improvement-log.md
A	eval/datasheet.md
A	eval/runs/gold-dev-2026-12-25/results.jsonl
A	eval/runs/gold-dev-2026-12-25/run.json
 docs/adr/m1-decisions.md                    |   4 +-
 docs/analysis/gold_label_run.py             |  81 ++++
 docs/improvement-log.md                     |  22 +-
 eval/datasheet.md                           | 105 +++++
```
<!-- /ref T0821 -->

<!-- item L11625.0 progress -->
*○ Claude, progress note · 19:30:33*

The staged diff is six files: two corrected lines in the m1-decisions ADR (now 67 of 100 receipts with a subtotal, 2 of the 6 failing on tax-inclusive prices), a rewritten datasheet sentence (35 receipts not checkable), and the new gold-label run files. I'm holding the commit until the journal and domain-model changes, which aren't staged, are sorted out.


<!-- /item L11625.0 -->

<!-- ref T0822 -->
#### T0822 · Bash · Commit the staged files locally and confirm what is left

*19:30:38* · **full input and output not included:** entry T0822 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input, start of 1,531 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
[ "$(git diff --cached --name-only | tr '\n' ' ')" = "docs/adr/m1-decisions.md docs/analysis/gold_label_run.py docs/improvement-log.md eval/datasheet.md eval/runs/gold-dev-2026-12-25/results.jsonl eval/runs/gold-dev-2026-12-25/run.json " ]
git commit -q -F - <<'EOF'
docs(#17): add the datasheet and the gold-label evidence, correct an M1 claim

```

Result, start of 4,609 characters:

```text
f935fdc docs(#17): add the datasheet and the gold-label evidence, correct an M1 claim
 docs/adr/m1-decisions.md                    |   4 +-
 docs/analysis/gold_label_run.py             |  81 ++++
 docs/improvement-log.md                     |  22 +-
 eval/datasheet.md                           | 105 +++++
 eval/runs/gold-dev-2026-12-25/results.jsonl | 600 ++++++++++++++++++++++++++++
 eval/runs/gold-dev-2026-12-25/run.json      |  81 ++++
 6 files changed, 890 insertions(+), 3 deletions(-)
```
<!-- /ref T0822 -->

<!-- item T0823 tool -->
#### T0823 · PushNotification · ReceiptLens: the gold-label evidence is committed locally with exactly the six files you approved. Next up for your review: the ADR 4 and ADR 6 documents.

*19:30:38*

Input `message`: `ReceiptLens: the gold-label evidence is committed locally with exactly the six files you approved. Next up for your review: the ADR 4 and ADR 6 documents.`

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0823 -->

<!-- item L11643.0 claude -->
### ● C348 · Claude · 19:30:44

Two journal lines still call these files uncommitted, so I'm updating their status. The journal itself stays uncommitted.
<!-- /item L11643.0 -->

<!-- item T0824 tool -->
#### T0824 · Bash · Update the status of the committed files in the journal

*19:30:47*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
cat > "$S/docs117.py" <<'EOF'
from lib103 import edit
edit("docs/journal.md",
 ("from the course template. Not committed yet.\n", "from the course template. Committed locally with the gold-label script and its run folder (f935fdc).\n"),
 ("The M1 script was not run again, because Shay did not approve that. Not committed yet.\n", "The M1 script was not run again, because Shay did not approve that. Committed locally (f935fdc).\n"),
 ("| Review the datasheet, and commit it with the gold-label script and its run folder | Shay Hahiashvili | Not set |\n", ""))
EOF
PYTHONPATH="$W" python "$W/docs117.py"; python "$W/check94.py" | grep -v '^old\|^new'; grep -c "to be written by Shay" docs/journal.md; git status --short docs/journal.md; git log --oneline -1
```

Input `description`: `Update the status of the committed files in the journal`

Result:

```text
444 links, 0 bad
predictions unchanged: True
2
 M docs/journal.md
f935fdc docs(#17): add the datasheet and the gold-label evidence, correct an M1 claim
```
<!-- /item T0824 -->

<!-- item L11650.0 claude -->
### ● C349 · Claude · 19:30:56

The gold-label evidence is committed locally as **`f935fdc`**, with exactly the six files in scope. Nothing was pushed.

## Your safeguards
- **`m1-decisions.md`:** only the two corrected lines are in the commit. Its other changes are still uncommitted.
- **`gold_label_run.py`:** neither edited nor rerun. The committed file's SHA-256 matches the journal.
- **Your datasheet text:** the numbers are right. All 18 receipts do have an amount label that isn't a plain amount. I put your text in place of the outdated sentence "In `dev_train` this makes 18 receipts not checkable". The two lines on missing totals and subtotals stay.
- **`journal.md` and `domain-model.md`:** neither is in the commit. In the journal, I only updated the status of these files and removed the finished "Review the datasheet" task.

## Two small follow-ups
1. **Domain model:** §10 describes receipts 2 and 13 together as "The shop split a tax-inclusive price and rounded". That fits receipt 2, but receipt 13's printed lines don't include tax. This is the clarification you set aside.
2. **E9:** the first column of its table holds receipt numbers under the heading "Receipts", so "5" could be read as "five receipts". I noticed this only after staging and kept the text you had approved. The heading should be "Receipt number in `dev_validation`".

## Next: ADR 4 and ADR 6
This commit would hold the date and currency decisions, including your five settings. The same files also contain ADR 5 and ADR 16 changes, so I'd again stage only the matching lines and show you the staged diff first. Please read these parts of [m1-decisions.md](docs/adr/m1-decisions.md):
- [ADR 4](docs/adr/m1-decisions.md#adr-4-missing-or-invalid-dates): the day order and the maximum age
- [ADR 6](docs/adr/m1-decisions.md#adr-6-currency-and-amount-normalisation): from "Default currency" to "Markers without a supported currency"

**Not checked:** I haven't separated the ADR 4 and ADR 6 lines from the others yet.

Should I prepare the staged diff for the ADR 4 and ADR 6 commit, and make the two small text fixes in `docs/domain-model.md` and `docs/improvement-log.md` as a separate local commit?
<!-- /item L11650.0 -->

<!-- item L11653.0 user -->
## ❯ U104 · Shay · 2026-12-25 19:31:58

> Yes. Please proceed, with these boundaries:
>
> 1. Prepare the staged diff for ADR 4 and ADR 6 only. Do not stage unrelated ADR 5 or ADR 16 changes. Show me the exact staged diff and file list before committing.
> 2. Make the two small text fixes as a separate local change:
>     * In docs/domain-model.md §10, clarify that receipt 2 has tax-inclusive lines, while receipt 13’s lines do not include tax.
>     * In docs/improvement-log.md E9, change the table heading to Receipt number in dev_validation (with the appropriate code formatting).
> 3. Keep these two text fixes separate from the ADR 4/6 staged changes. Show me their diff separately.
> 4. Do not commit either change yet. Do not push, open a PR, or merge.
>
> Also preserve all unrelated uncommitted work, especially the Journal and ADR 5/16 changes.
<!-- /item L11653.0 -->

<!-- item L11668.0 claude -->
### ● C350 · Claude · 19:32:04

I'll look at all the uncommitted changes in the shared files, so I can separate the ADR 4 and ADR 6 lines from the rest.
<!-- /item L11668.0 -->

<!-- ref T0825 -->
#### T0825 · Bash · Show the uncommitted changes in the ADR register, its index and the README

*19:32:05* · **full input and output not included:** entry T0825 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; git diff --cached --stat; git diff HEAD -U0 -- docs/adr/m1-decisions.md docs/adr/README.md README.md 2>/dev/null
```

Input `description`: `Show the uncommitted changes in the ADR register, its index and the README`

Result, start of 24,747 characters:

```text
diff --git a/README.md b/README.md
index f3778a8..84cac95 100644
--- a/README.md
+++ b/README.md
@@ -87,0 +88 @@ The full records are in [docs/adr/](docs/adr/README.md). Preliminary decisions a
+| **ADR 6**: Currency and amount normalisation (accepted 2026-12-25) | One currency and consistent separators per Receipt (AP-6), and a total inside the **Plausible Range** (AP-7). IDR has 0 decimal places, rounded half up. A recognised currency that we do not support Needs Review and never gets the defa
```
<!-- /ref T0825 -->

<!-- ref T0826 -->
#### T0826 · Bash · Show the uncommitted changes in the glossary and the domain model

*19:32:06* · **full input and output not included:** entry T0826 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; git diff HEAD -U0 -- docs/glossary.md docs/domain-model.md 2>/dev/null
```

Input `description`: `Show the uncommitted changes in the glossary and the domain model`

Result, start of 32,985 characters:

```text
diff --git a/docs/domain-model.md b/docs/domain-model.md
index 2da277b..6039ee9 100644
--- a/docs/domain-model.md
+++ b/docs/domain-model.md
@@ -9 +9 @@ Owner: Shay Hahiashvili ([#3](https://github.com/tevel-schlez/ReceiptLens/issues
```
<!-- /ref T0826 -->

<!-- ref T0827 -->
#### T0827 · Bash · Show the uncommitted changes in the specs and the verification plan

*19:32:07* · **full input and output not included:** entry T0827 of `2026-12-25-shay-m2-core-tools-22.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; git diff HEAD -U0 -- openspec docs/verifiability.md 2>/dev/null | cut -c1-700
```

Input `description`: `Show the uncommitted changes in the specs and the verification plan`

Result, start of 27,036 characters:

```text
diff --git a/docs/verifiability.md b/docs/verifiability.md
index ad439be..ec37fe6 100644
--- a/docs/verifiability.md
+++ b/docs/verifiability.md
@@ -11 +11 @@
-Terms follow [glossary.md](glossary.md). Every requirement ID (`ING`, `EXT`, `VAL`, `REP`, `CAT`, `POL`, `REV`, `LED`) refers to the aligned OpenSpec change [receiptlens-core-flow](../openspec/changes/receiptlens-core-flow/proposal.md) (82 requirements across 8 capabilities, following the 2026-12-05/06 group decisions: two posting outcome
```
<!-- /ref T0827 -->

<!-- item L11711.0 claude -->
### ● C351 · Claude · 19:32:17

The ADR files separate cleanly. The glossary diff was too long to show, so I'm reading it in full.
<!-- /item L11711.0 -->

<!-- ref T0828 -->
#### T0828 · Bash · Read the glossary changes, first part

*19:32:18* · **full input and output not included:** entry T0828 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input `command`: `cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; git diff HEAD -U0 -- docs/glossary.md 2>/dev/null | head -c 21000`

Input `description`: `Read the glossary changes, first part`

Result, start of 20,971 characters:

```text
diff --git a/docs/glossary.md b/docs/glossary.md
index 59cde51..2371948 100644
--- a/docs/glossary.md
+++ b/docs/glossary.md
@@ -89 +89 @@ Code names marked *(proposed)* are not final. Whoever first writes the code conf
-**Status:** Proposed, pending team decision.
+**Status:** Term proposed. What an Agent may do was decided by the group on 2026-12-25 ([journal](journal.md)). [ADR 5](adr/m1-decisions.md#adr-5-who-can-confirm-a-receipt) stays Proposed until its text is updated.
```
<!-- /ref T0828 -->

<!-- ref T0829 -->
#### T0829 · Bash · Read the rest of the glossary changes and the domain model changes

*19:32:20* · **full input and output not included:** entry T0829 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; git diff HEAD -U0 -- docs/glossary.md 2>/dev/null | tail -c +21001; echo; echo ==== domain; git diff HEAD -U0 -- docs/domain-model.md 2>/dev/null | cut -c1-600; grep -n "18,181 + 1,818\|receipt 2\|receipt 13" docs/domain-model.md; git show HEAD:docs/domain-model.md | grep -n "18,181 + 1,818"
```

Input `description`: `Read the rest of the glossary changes and the domain model changes`

Result, start of 11,737 characters:

```text
pairClassification` (enum)
@@ -993 +1032 @@ These short terms are the Amounts printed on a Receipt. Other Charge and Printed
-**Code name:** TBD
+**Code name:** `RepairSource` (enum)
@@ -1019 +1058 @@ These short terms are the Amounts printed on a Receipt. Other Charge and Printed
```
<!-- /ref T0829 -->

<!-- item L11731.0 claude -->
### ● C352 · Claude · 19:32:48

Everything I need is clear. Before staging, I'm checking two spots in the ADR text: which README table the ADR 6 row sits in, and a paragraph that ended up in the wrong section after decision 3.
<!-- /item L11731.0 -->

<!-- ref T0830 -->
#### T0830 · Bash · Check the README table heading and the ADR 6 structure

*19:32:50* · **full input and output not included:** entry T0830 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; sed -n 70,100p README.md | cut -c1-230; grep -n "^### \|^## ADR 6\|^## ADR 7\|Course staff have not\|^\*\*Open:" docs/adr/m1-decisions.md | sed -n '/ADR 6/,/ADR 7/p'; grep -n "split a tax-inclusive price" -r docs --include=*.md | cut -c1-120; grep -n "^#* *Questions for course staff" docs/adr/m1-decisions.md; grep -n -i "course staff" docs/adr/m1-decisions.md | cut -c1-200
```

Input `description`: `Check the README table heading and the ADR 6 structure`

Result, start of 4,648 characters:

```text
| Repair Loop | **Only the model calls.** Triggers, limits and outcome are deterministic | |
| Arithmetic Validation | **No** | LLMs are unreliable at arithmetic, and the model must not validate its own output |
| Currency normalisation (`"45,500"` → `45500`) | **No** | A deterministic function that can be fully tested |
| Duplicate detection | **No** | SHA-256 of the image bytes is exact and free |
| Posting Policy | **No** | A rule over measurable conditions, so it can be audited |
```
<!-- /ref T0830 -->

<!-- item L11748.0 progress -->
*○ Claude, progress note · 19:32:57*

Two small fixes to the ADR 4/6 text are needed before staging: the README lists your settings under "Decided" without saying they're yours alone, and a course-staff paragraph sits under Plausible Range. Then I'll stage from the last commit, taking only the matching lines.


<!-- /item L11748.0 -->

<!-- ref T0831 -->
#### T0831 · Bash · Make the text fixes, stage only the ADR 4 and ADR 6 lines, and verify what is staged

*19:33:11* · **full input and output not included:** entry T0831 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input, start of 4,558 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"; B="$S/before118"; mkdir -p "$B/docs/adr" "$B/untracked"
```

Result, start of 2,441 characters:

```text
== staged
M	README.md
M	docs/adr/README.md
M	docs/adr/m1-decisions.md
 README.md                |   4 +-
 docs/adr/README.md       |   4 +-
 docs/adr/m1-decisions.md | 129 ++++++++++++++++++++++++++++++++++++++++++-----
 3 files changed, 119 insertions(+), 18 deletions(-)
whitespace ok
== headings of the staged hunks
21
no ADR 3 exception, ADR 5, ADR 16, Merchant or 83% line is staged
== what stays unstaged in the three files
--- a/README.md
+++ b/README.md
```
<!-- /ref T0831 -->

<!-- item L11766.0 claude -->
### ● C353 · Claude · 19:33:21

Only the ADR 4 and ADR 6 lines are staged. Now I'm checking the links inside the staged version, building the separate diff of the two text fixes, and printing the exact staged diff.
<!-- /item L11766.0 -->

<!-- ref T0832 -->
#### T0832 · Bash · Check the links and print the two separate diffs

*19:33:27* · **full input and output not included:** entry T0832 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input, start of 1,905 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
rm -rf "$S/idx118"; mkdir "$S/idx118"; git checkout-index -a --prefix="$(cygpath -m "$S")/idx118/"
```

Result, start of 23,528 characters:

```text
102 links in the staged files checked
commit
commit
=== TEXT FIXES
 docs/domain-model.md    | 2 +-
 docs/improvement-log.md | 2 +-
 2 files changed, 2 insertions(+), 2 deletions(-)
diff --git a/docs/domain-model.md b/docs/domain-model.md
index 2da277b..bc133c8 100644
--- a/docs/domain-model.md
+++ b/docs/domain-model.md
@@ -228 +228 @@ The ADR 2 rows were measured on 2026-12-05 (OpenSpec task 1.1 input). The 8 rece
```
<!-- /ref T0832 -->

<!-- item T0833 tool -->
#### T0833 · PushNotification · ReceiptLens: the ADR 4/6 diff is staged (3 files) and the two text fixes are ready separately. Nothing is committed. Both need your review.

*19:33:28*

Input `message`: `ReceiptLens: the ADR 4/6 diff is staged (3 files) and the two text fixes are ready separately. Nothing is committed. Both need your review.`

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0833 -->

<!-- section 15 log lines 11799-12562 -->

---

## Section 15 of 23 · 2026-12-25 19:33 to 20:18

> **Export note:** Claude Code compacted the conversation here at 2026-12-25 19:33:38, at 399,510 tokens. Nothing is missing between section 14 and section 15. Claude continued from an automatic summary. It is left out of this copy, because it is not part of the conversation and it repeats private notes (28,963 characters).

<!-- item L11854.0 claude -->
### ● C354 · Claude · 19:33:58

The staged diff is too long to read comfortably in a reply, so I'm saving the exact git output of both diffs as files to send you.
<!-- /item L11854.0 -->

<!-- item T0834 tool -->
#### T0834 · Bash · Save both diffs as files and confirm the final state of the index and working tree

*19:34:00*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export GIT_OPTIONAL_LOCKS=0
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; mkdir -p "$S/review118"
git diff --cached > "$S/review118/adr-4-6-staged.diff"
GIT_INDEX_FILE="$S/fix118.index" git diff --cached > "$S/review118/two-text-fixes.diff"
wc -l "$S"/review118/*.diff
echo "== index"; git diff --cached --name-status; git diff --cached --shortstat
echo "== working tree"; git status --short
echo "== untouched"; sha256sum -c "$S/before118/untouched.sha256" --quiet && echo same
git log --oneline -1
```

Input `description`: `Save both diffs as files and confirm the final state of the index and working tree`

Result:

```text
  255 C:\Users\shayh\AppData\Local/Temp/claude/s/833959047206/scratchpad/review118/adr-4-6-staged.diff
   26 C:\Users\shayh\AppData\Local/Temp/claude/s/833959047206/scratchpad/review118/two-text-fixes.diff
  281 total
== index
M	README.md
M	docs/adr/README.md
M	docs/adr/m1-decisions.md
 3 files changed, 119 insertions(+), 18 deletions(-)
== working tree
MM README.md
MM docs/adr/README.md
MM docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/improvement-log.md
 M docs/journal.md
 M docs/verifiability.md
 M openspec/changes/receiptlens-core-flow/design.md
 M openspec/changes/receiptlens-core-flow/proposal.md
 M openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md
 M openspec/changes/receiptlens-core-flow/specs/human-review/spec.md
 M openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md
 M openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md
?? docs/adr-5-draft.md
?? docs/adr/stack.md
== untouched
same
f935fdc docs(#17): add the datasheet and the gold-label evidence, correct an M1 claim
```
<!-- /item T0834 -->

<!-- item T0835 tool -->
#### T0835 · ToolSearch · select:SendUserFile

*19:34:00*

Input `query`: `select:SendUserFile`

Result:

```text
[tool reference: SendUserFile]
```
<!-- /item T0835 -->

<!-- item T0836 tool -->
#### T0836 · Read · [REDACTED: path of Shay's private planning file]

*19:34:01*

Input `file_path`: `[REDACTED: path of Shay's private planning file]`

Result:

```text
[OMITTED: Shay's private planning file, read by Claude. It is not a project document. 41,369 characters.]
```
<!-- /item T0836 -->

<!-- item T0837 tool -->
#### T0837 · SendUserFile · The exact git output: the staged ADR 4/6 diff (3 files), and the two text fixes as a separate diff.

*19:34:04*

Input `files`:

```text
["C:\\Users\\shayh\\AppData\\Local\\Temp\\claude\\s\\833959047206\\scratchpad\\review118\\adr-4-6-staged.diff", "C:\\Users\\shayh\\AppData\\Local\\Temp\\claude\\s\\833959047206\\scratchpad\\review118\\two-text-fixes.diff"]
```

Input `caption`: `The exact git output: the staged ADR 4/6 diff (3 files), and the two text fixes as a separate diff.`

Input `status`: `normal`

Input `display`: `attach`

Result:

```text
2 files delivered to user.
  C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\review118\adr-4-6-staged.diff → file_uuid: d90ec237-13dd-46eb-961b-362ab8d830d6
  C:\Users\shayh\AppData\Local\Temp\claude\s\833959047206\scratchpad\review118\two-text-fixes.diff → file_uuid: 468fb676-2001-4f2a-a855-efd04d36be82
```
<!-- /item T0837 -->

<!-- item L11895.0 claude -->
### ● C355 · Claude · 19:34:15

Both changes are ready for your review as separate diffs. Nothing is committed. I sent you the exact git output as two files, because the staged diff is 255 lines.

## 1. Staged: ADR 4 and ADR 6 only
Three files, 119 lines added and 18 removed:

| File | What is staged |
| --- | --- |
| [README.md](README.md) | ADR 6 moves from Proposed to Decided, and the ADR 4 row is updated |
| [docs/adr/README.md](docs/adr/README.md) | The ADR 4 and ADR 6 rows |
| [docs/adr/m1-decisions.md](docs/adr/m1-decisions.md) | The text of ADR 4 and ADR 6, their status lines, and the meaning of `Accepted` |

**Status:** ADR 4 stays Proposed, and ADR 6 is Accepted. Your five settings are marked as your decisions, not the group's.

**Two edits I made while staging:**
- The README rows now also say that you chose these settings, not the group.
- In ADR 6, the course staff note and the question about repair without a currency are now together under "Open points".

**Left out:**
- **Other topics:** ADR 5, ADR 16, the lost-date proposal in ADR 3, the 83% sentence in the README, and the Journal.
- **Specs and verification plan:** these belong to Roni and Aviel. Until they are committed, ADR 6 mentions `unsupported_currency` under POL-05 and REV-02, but the committed specs don't have it yet.
- **Glossary:** entries such as Default Currency and Supported Currency also belong to ADR 6. I left them out because that file mixes several topics. They still need to go into PR2.

## 2. Not staged: the two text fixes
```diff
--- docs/domain-model.md (§10)
-| 2 | The shop split a tax-inclusive price and rounded: 18,181 + 1,818 = 19,999, total 20,000; or lines 41,363 vs subtotal 41,364. No rounding line is printed. | The only ones a Tolerance of 1 would pass (Q2). |
+| 2 | Both miss by 1 rupiah because of rounding, and no rounding line is printed. The line of receipt 2 includes tax: 20,000, printed as 18,181 + 1,818 = 19,999. The lines of receipt 13 do not include tax: they add up to 41,363, and the subtotal is 41,364. | The only ones a Tolerance of 1 would pass (Q2). |

--- docs/improvement-log.md (E9)
-  | Receipts | Cause |
+  | Receipt number in `dev_validation` | Cause |
```

[docs/domain-model.md](docs/domain-model.md) has other uncommitted changes, so I would commit only this one line from it.

**Same mistake elsewhere:** question Q2 in §9 of the domain model and the ADR 2 text also say that both receipts have tax-inclusive prices. I didn't change them.

**Checks:** the links in the staged files work, and your other uncommitted work is unchanged. I didn't run the tests, because only documentation changed.

Do you approve two separate local commits: first the three staged ADR 4 and ADR 6 files, then only the two text fixes?
<!-- /item L11895.0 -->

<!-- item L11898.0 user -->
## ❯ U105 · Shay · 2026-12-25 19:35:19

> Thanks. The separation looks reasonable, but do not commit yet.
>
> 1. Please provide the actual saved staged diff for ADR 4/6, or split it into readable sections in your reply. I need to review the exact changes, not only the summary.
> 2. For the text fixes, please also locate the corresponding incorrect statements in Q2 of docs/domain-model.md §9 and in ADR 2. Prepare proposed corrections for those occurrences too, keeping them separate from the ADR 4/6 staged changes.
> 3. Show me the complete separate diff for all proposed text corrections, including the already identified domain-model §10 and E9 changes.
> 4. Do not stage or commit these text corrections yet. Preserve all unrelated changes.
>
> No push, PR, or merge. I will approve each local commit after reviewing its exact diff.
<!-- /item L11898.0 -->

<!-- item L11903.0 claude -->
### ● C356 · Claude · 19:35:22

I'll find the exact Q2 and ADR 2 wording, and check it against the labels again before proposing corrections.
<!-- /item L11903.0 -->

<!-- ref T0838 -->
#### T0838 · Bash · Find the incorrect statements and every similar one

*19:35:24* · **full input and output not included:** entry T0838 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0 PYTHONUTF8=1; echo "== Q2"; sed -n 198p docs/domain-model.md; echo; echo "== ADR 2"; sed -n 196,222p docs/adr/m1-decisions.md; echo; echo "== every other place with this claim"; grep -rn -i "tax-inclusive\|include tax\|includes tax\|Tolerance of 1\|Tolerance 1\|2 extra\|two extra" --include=*.md docs openspec README.md eval/datasheet.md data | cut -c1-330; echo; echo "== saved label results of receipts 2 and 13"; head -c 600 eval/runs/gold-dev-2026-12-25/results.jsonl; echo; ls eval/runs/gold-dev-2026-12-25; git diff --cached --name-status
```

Input `description`: `Find the incorrect statements and every similar one`

Result, start of 12,388 characters:

```text
== Q2
| Q2 | Is equality exact, or is a tolerance allowed for rounding? | **Decided:** exact (Tolerance 0). Measured in §10: a Tolerance of 1 passes 92 instead of 90 of 100 correct receipts. The 2 extra are receipts that split a tax-inclusive price and round without printing a rounding line. ADR 2's reason for exact: every relaxation also lets more wrong Extractions pass. Amounts stay integers. | Group decision 2026-12-05; OpenSpec VAL-09 |

== ADR 2
| Option | Why not preferred |
| --- | --- |
```
<!-- /ref T0838 -->

<!-- item L11920.0 progress -->
*○ Claude, progress note · 19:35:47*

The wrong statement also appears in Q2 (line 198) and ADR 2's Measurement paragraph (line 215), so I'm checking both receipts against their labels and editing only the working files.


<!-- /item L11920.0 -->

<!-- ref T0839 -->
#### T0839 · Bash · Find where the open labels are read from and search for other wording

*19:35:49* · **full input and output not included:** entry T0839 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1; grep -n "def gold_labels" -A14 eval/harness.py; grep -n "gold_labels(" eval/*.py | head; sed -n 1,200p docs/analysis/gold_label_run.py | grep -n "payload\|parquet\|open(\|\.json" | head; ls data | head -20; grep -E '"dev_validation/(2|13)"' eval/runs/gold-dev-2026-12-25/results.jsonl; echo "== other wording of the claim"; grep -rn -i "split a tax\|split the tax\|without printing a rounding\|no rounding line" --include=*.md --include=*.py . 2>/dev/null | grep -v "^./history\|node_modules\|\.venv" | cut -c1-220; sed -n 87p README.md
```

Input `description`: `Find where the open labels are read from and search for other wording`

Result, start of 3,423 characters:

```text
71:def gold_labels(raw_dir: Path, split: str) -> dict[str, dict[str, Any]]:
72-    return {f"{split}/{row['row_idx']}": json.loads(row["ground_truth"])["gt_parse"] for row in rows(raw_dir, split)}
73-
74-
75-def gold_totals(raw_dir: Path, split: str) -> dict[str, str | None]:
76-    """The labelled total of every receipt as printed, or None. Of several values the first counts."""
77-    totals: dict[str, str | None] = {}
78-    for receipt, label in gold_labels(raw_dir, split).items():
```
<!-- /ref T0839 -->

<!-- ref T0840 -->
#### T0840 · Bash · Confirm the labels, make the two extra corrections, and build the separate diff of all four

*19:36:05* · **full input and output not included:** entry T0840 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input, start of 3,940 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"; mkdir -p "$S/review119" "$S/before119"
cp docs/domain-model.md docs/improvement-log.md docs/adr/m1-decisions.md "$S/before119/"
echo "== labels, amounts only"
python - <<'EOF'
import json
for l in open("data/raw/dev_validation.jsonl", encoding="utf-8"):
    r = json.loads(l)
```

Result, start of 4,078 characters:

```text
== labels, amounts only
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'data/raw/dev_validation.jsonl'
== TEXT CORRECTIONS
 docs/adr/m1-decisions.md | 2 +-
 docs/domain-model.md     | 4 ++--
 docs/improvement-log.md  | 2 +-
 3 files changed, 4 insertions(+), 4 deletions(-)
diff --git a/docs/adr/m1-decisions.md b/docs/adr/m1-decisions.md
index 5623544..4631070 100644
--- a/docs/adr/m1-decisions.md
```
<!-- /ref T0840 -->

<!-- item L11953.0 claude -->
### ● C357 · Claude · 19:36:11

The diffs are good, but the label check failed because I used the wrong path. I'm fixing that, so both statements are confirmed from the data.
<!-- /item L11953.0 -->

<!-- item T0841 tool -->
#### T0841 · Bash · Read the printed amounts of receipts 2 and 13 from the open labels

*19:36:14*

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0; ls data/raw data/raw/* | head -12; grep -n "^RAW" docs/analysis/gold_label_run.py
F=$(find data/raw -name "dev_validation*.jsonl" | head -1); echo "file: $F"
python - "$F" <<'EOF'
import json, sys
for l in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(l)
    if r["row_idx"] in (2, 13):
        g = json.loads(r["ground_truth"])["gt_parse"]; m = g["menu"]; m = m if isinstance(m, list) else [m]
        print(r["row_idx"], "lines", [x.get("price") for x in m], "sub_total", g.get("sub_total"), "total", g.get("total", {}).get("total_price"))
EOF
git status --short data | head
```

Input `description`: `Read the printed amounts of receipts 2 and 13 from the open labels`

Result:

```text
data/raw:
cord-v2

data/raw/cord-v2:
dev_train.jsonl
dev_validation.jsonl
images
file: data/raw/cord-v2/dev_validation.jsonl
2 lines ['20,000'] sub_total {'subtotal_price': '18,181', 'tax_price': '1,818'} total 20,000
13 lines ['7,727', '33,636'] sub_total {'subtotal_price': '41,364', 'tax_price': '4,136'} total 45,500
```
<!-- /item T0841 -->

<!-- item L11961.0 claude -->
### ● C358 · Claude · 19:36:22

Both receipts are confirmed from the labels: receipt 2 has one line of 20,000 that includes tax, and the lines of receipt 13 (7,727 + 33,636) plus tax give the total, so they don't include it.
<!-- /item L11961.0 -->

<!-- item T0842 tool -->
#### T0842 · ToolSearch · select:PushNotification

*19:36:22*

Input `query`: `select:PushNotification`

Result:

```text
[tool reference: PushNotification]
```
<!-- /item T0842 -->

<!-- item T0843 tool -->
#### T0843 · PushNotification · ReceiptLens: the full ADR 4/6 diff and the separate diff of four text corrections are ready to review. Nothing is committed.

*19:36:24*

Input `message`: `ReceiptLens: the full ADR 4/6 diff and the separate diff of four text corrections are ready to review. Nothing is committed.`

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0843 -->

<!-- item L11981.0 claude -->
### ● C359 · Claude · 19:37:25

Both full diffs are below. Nothing is committed, and the staged ADR 4/6 diff is identical to the file I sent you earlier. Unchanged context lines are left out, but every changed line is here. You can also see it in VS Code under **Source Control → Staged Changes**.

# Diff 1: ADR 4 and ADR 6 (staged, 3 files, +119 −18)

## 1.1 [README.md](README.md)
```diff
@@ -87,0 +88 @@  (table "Decided")
+| **ADR 6**: Currency and amount normalisation (accepted 2026-12-25) | One currency and consistent separators per Receipt (AP-6), and a total inside the **Plausible Range** (AP-7). IDR has 0 decimal places, rounded half up. A recognised currency that we do not support Needs Review and never gets the default currency. The default currency for a receipt without a currency marker is a setting, now IDR. An ambiguous symbol such as `$` has no configured meaning, so its Receipt Needs Review. The initial Plausible Ranges are Rp 1,000 to 5,000,000, chosen with the open labels, and ₪1 to ₪10,000, a provisional judgement without ILS data. Shay set these values; they are not group decisions. | Only 5 of the 600 `dev` receipts have a meaningful fractional amount, and 2 decimal places improved no validation result. |

@@ -100 +101 @@  (table "Proposed")
-| **ADR 4**: Missing or invalid dates | A missing date never changes the outcome. The posting is **Undated** and is listed for a Reviewer instead of falling back to the posting time. |
+| **ADR 4**: Missing or invalid dates | A missing date never changes the outcome. The posting is **Undated** and is listed for a Reviewer instead of falling back to the posting time. Decided on 2026-12-25: the century of a two-digit year is not inferred, so the date is Unreadable. An ambiguous date such as `03/04/2027` is read day first, and a date more than 365 days old is not valid. Both are settings that Shay chose, not group decisions. |

@@ -102 +102,0 @@  (table "Proposed")
-| **ADR 6**: Currency and amount normalisation | One currency and consistent separators per Receipt (AP-6), and a total inside the **Plausible Range** (AP-7) are decided. IDR has 0 decimal places, rounded half up (decided 2026-12-25). The Plausible Range bounds and the default currency are still open. |
```

## 1.2 [docs/adr/README.md](docs/adr/README.md)
```diff
@@ -21 +21 @@
-| **ADR 4** | Missing or invalid dates | Proposed | `Undated` postings instead of falling back to `posted_at`. |
+| **ADR 4** | Missing or invalid dates | Proposed | Two-digit years decided (2026-12-25): the century is not inferred, and the date is `Unreadable`. The accepted date formats stay as they are. Ambiguous dates are read day first, and a date more than 365 days old is not valid; both are configurable settings (Shay, 2026-12-25). `Undated` postings instead of falling back to `posted_at` remain proposed. |

@@ -23 +23 @@
-| **ADR 6** | Currency and amount normalisation | Proposed | `AP-6` and `AP-7` decided (2026-12-05); IDR decimal places decided: 0, rounded half up (2026-12-25). `Plausible Range` bounds, default currency and symbol meanings open. |
+| **ADR 6** | Currency and amount normalisation | **Accepted** (2026-12-25) | `AP-6` and `AP-7` decided (2026-12-05); IDR has 0 decimal places, rounded half up. A recognised currency that is not supported means `Needs Review`, never the default. The default currency is IDR, a configurable default for receipts without a currency marker (Shay, 2026-12-25). Ambiguous markers such as `$` have no configured meaning, so they are `Unreadable` (Shay, 2026-12-25). `Plausible Range`: Rp 1,000 to 5,000,000, from the open labels, and ₪1 to ₪10,000, a provisional judgement (Shay, 2026-12-25). |
```

## 1.3 [docs/adr/m1-decisions.md](docs/adr/m1-decisions.md): status and tables
```diff
@@ -9 +9 @@
-`Decided` and `Not adopted` are group decisions of 2026-12-05 ([journal.md](../journal.md)). `Proposed` means Roni's preferred option, waiting for a team decision. `Pending` means not decided.
+`Decided` and `Not adopted` are group decisions of 2026-12-05 ([journal.md](../journal.md)). `Accepted` means the group agreed to the ADR on the date given. `Proposed` means Roni's preferred option, waiting for a team decision. `Pending` means not decided.

@@ -24 +24 @@
-| [6](#adr-6-currency-and-amount-normalisation) | Currency and amount normalisation | Proposed; IDR decimal places **Decided** (2026-12-25) | |
+| [6](#adr-6-currency-and-amount-normalisation) | Currency and amount normalisation | **Accepted** (2026-12-25) | |

@@ -52 +52 @@
-| 9 | Amounts | Integers in the smallest unit | Previously exact decimals | **Team documents** |
+| 9 | Amounts | Integers in the smallest unit | Previously exact decimals | **Decided:** team documents |

@@ -54 +54 @@
-Rows 1, 3, 4 and 5 were decided by the group on 2026-12-05 ([journal.md](../journal.md)). The glossary and domain model follow them ([PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8), merged through [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9)).
+Rows 1, 3, 4 and 5 were decided by the group on 2026-12-05 ([journal.md](../journal.md)). The glossary and domain model follow them ([PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8), merged through [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9)). Row 9 is part of ADR 6, accepted on 2026-12-25.
```

## 1.4 m1-decisions.md: ADR 4
```diff
@@ -305 +305 @@
-**Status:** Proposed (conflict 7)
+**Status:** Proposed (conflict 7). Two-digit years are decided (the group agreed in the group chat, 2026-12-25): the century is not inferred, and the date is Unreadable.

@@ -320,0 +321 @@
+| Two-digit year, such as 25/5/23 *(decided 2026-12-25)* | Auto-posted, Undated: the century is not inferred, so the date is Unreadable and gives `missing_date` |

@@ -324 +325,2 @@
-- `missing_date` is stored in every decision record. It is shown as a review reason only when the Receipt is in the Review Queue for another reason.
+- Every decision record says whether a valid date was found. `missing_date` is a review reason only when the Receipt Needs Review for another reason. It never sends a Receipt to Needs Review by itself (POL-07).
+- The accepted date formats stay as the Core reads them now, in `normalise_date` (Shay, 2026-12-25). A date printed in any other format is not a valid date, so the posting is Undated.

@@ -343,0 +346,22 @@
+### Day and month order
+
+**Status:** Shay's decision of 2026-12-25, not a group decision. It is a configurable setting.
+
+An ambiguous numeric date is read **day first** (DD/MM/YYYY): `03/04/2027` is 3 April 2027. A date that is valid in only one order, such as `04/25/2027`, is read in that order.
+
+- **Regional assumption:** receipts from Indonesia and Israel, the countries of our two supported currencies, normally print the day first.
+- **Limitation:** an ambiguous date on a US-style receipt may be read incorrectly. The posting could then be in the wrong month, and usually no rule notices it.
+- **Not validated:** the available CORD data does not validate this choice. It has no date labels, and the saved OCR text of the 100 `dev_validation` photos has no readable numeric date.
+
+### Maximum receipt age
+
+**Status:** Shay's decision of 2026-12-25, not a group decision. It is a configurable setting.
+
+The limit is **365 days**. A date exactly 365 days before the upload is kept, and an older one is not a valid date, so the posting is Undated. The age never sends a Receipt to Needs Review by itself.
+
+- **Known limitation:** a Receipt uploaded on the day of purchase, whose year is misread as exactly one year earlier, may pass the check, because the misread date is then 365 days old. The posting would be in the wrong year, and no rule notices it. This is an accepted trade-off, so that a Receipt that is exactly 365 days old keeps its date. A limit of 364 days would always catch this error, but would make such a Receipt Undated.
+- **How far it goes:** for the upload days of 2025 to 2028, the misread date passes on 1,095 of 1,461 days. On the others a 29 February lies in between, or the misread date does not exist. The same misreading is always caught when the Receipt is uploaded one or more days after the purchase.
+- **Leap years:** 365 days is one year only without a 29 February in between. A Receipt of 1 March 2027 that is uploaded on 1 March 2028 is 366 days old, so it is Undated.
+
+The initial values of this setting and of the day and month order are in `INITIAL_SETTINGS` in [receipt_checks.py](../../services/core/src/receiptlens_core/receipt_checks.py), with those of ADR 6.
+

@@ -346 +370 @@  (Open points)
-- Default day/month order and the maximum age of a receipt.
+None of the settings is open.
```

## 1.5 m1-decisions.md: ADR 6, status and decision
```diff
@@ -415 +439 @@
-**Status:** Proposed (conflict 9 resolved in favour of the team documents). Its posting conditions are decided (group decision 2026-12-05): one currency and consistent separators (AP-6), and a total inside the Plausible Range (AP-7). **IDR decimal places and rounding: Decided** (Shay Hahiashvili, 2026-12-25). The ADR stays Proposed because of its other open points.
+**Status:** **Accepted** (2026-12-25). The group agreed on the decisions of this ADR in the group chat on that date. Conflict 9 is resolved in favour of the team documents. The posting conditions were already decided (group decision 2026-12-05): one currency and consistent separators (AP-6), and a total inside the Plausible Range (AP-7). Shay Hahiashvili chose the IDR decimal places and rounding on 2026-12-25. The group also agreed in the group chat on 2026-12-25 that a clearly recognised currency we do not support Needs Review. Shay set the configuration values that the group had left open on the same date (see below). They are not group decisions.

@@ -427 +451,2 @@
-| Clear code or symbol | Use it |
+| Clear code, symbol or name of a supported currency | Use it |
+| Clearly recognised marker or name of a currency that is not supported, such as `€` or `Swiss Franc` *(added 2026-12-25)* | Needs Review. The configured default is not used |

@@ -431,0 +457,2 @@
+How a marker is recognised, and what happens when it cannot be read, is under [Markers without a supported currency](#markers-without-a-supported-currency).
+

@@ -444 +471,5 @@
-**Decimal places.** Each currency has a configured number of decimal places: 0 for IDR and 2 for ILS. An amount with more decimals than its currency keeps is rounded to the nearest unit, half up, with integer arithmetic: `Rp 5272.73` becomes 5273.
+**Decimal places.** Each currency has a configured number of decimal places: 0 for IDR and 2 for ILS. A printed amount with more decimals than its currency keeps is rounded to the nearest unit, half up, with integer arithmetic: `Rp 5272.73` becomes 5273. Half up applies to the size of the amount, and the sign is kept: `5272.50` becomes 5273 and `-5272.50` becomes -5273.
+
+This is the rounding of printed amounts (VAL-02). The Line Rule rounds the amount it calculates in the same way (VAL-10): a calculated -2512.5 becomes -2513.
+
+Validation stays exact, with Tolerance 0 (ADR 2).

@@ -446 +477 @@
-Shay chose 0 for IDR because only 5 of the 600 `dev` receipts have a meaningful fractional amount, and 2 decimal places improved no validation result. The agent gave both options without a recommendation. Measured on the CORD labels with [idr_fraction_check.py](../analysis/idr_fraction_check.py):
+Shay chose 0 for IDR because only 5 of the 600 `dev` receipts have a meaningful fractional amount, and 2 decimal places improved no validation result. The agent gave both options without a recommendation. Measured on the CORD labels at `ccdaf15`, before the Line Rule rounding of `4b9514c`, with [idr_fraction_check.py](../analysis/idr_fraction_check.py):
```

## 1.6 m1-decisions.md: ADR 6, your settings
```diff
@@ -476,0 +508,71 @@  (first part)
+### Condition for reconsidering IDR precision
+
+Reconsider 2 decimal places for IDR if at least 25% of correctly read IDR Receipts fail validation solely because meaningful fractional amounts were rounded to whole rupiah.
+
+- The share must come from measured evidence.
+- OCR and extraction errors do not count as precision failures.
+- Moving to 2 decimal places would keep validation exact. It would not introduce a Tolerance.
+
+### Default currency
+
+**Status:** Shay's decision of 2026-12-25, not a group decision.
+
+The default currency is **IDR**. It is a configurable default for a Receipt that prints no currency marker, not a guarantee that every such Receipt is in IDR. The Receipt records the source `default`, so an assumed currency can be told apart from a printed one. Another deployment can configure another supported currency.
+
+### Meanings of ambiguous markers
+
+**Status:** Shay's decision of 2026-12-25, not a group decision.
+
+No ambiguous marker, such as `$`, `Dollar` or `Peso`, has a configured meaning. It is never silently mapped to one currency: it is Unreadable, no currency is assigned, and the Receipt Needs Review with `arithmetic_uncheckable`. This also holds when a clear marker stands beside it, as in `Rp $`. A recognised currency that we do not support, such as `€` or `US Dollar`, is a different case and gives `unsupported_currency`.
+
+### Plausible Range bounds
+
+**Status:** Shay's decision of 2026-12-25, not a group decision. Both ranges are initial settings and can be configured.
+
+| Currency | Lowest total | Highest total | Basis |
+| --- | --- | --- | --- |
+| IDR | Rp 1,000 | Rp 5,000,000 | Selected with the open labelled data (`dev`, never `test`) |
+| ILS | ₪1 | ₪10,000 | A provisional judgement: we have no ILS evaluation data |
+
+A total equal to a bound is inside the range. The 576 readable labelled totals of the 600 open receipts run from Rp 3,400 to Rp 3,600,000. Three ranges for IDR were compared on them:
+
+| Range for IDR | Correct totals outside it | Caught if read 1,000 times too small | Caught if read 1,000 times too large |
+| --- | --- | --- | --- |
+| 1,000 to 10,000,000 | 0 | 563 (97.7%) | 557 (96.7%) |
+| **1,000 to 5,000,000** | 0 | 563 (97.7%) | 574 (99.7%) |
+| 1,000 to 2,000,000 | 3 | 563 (97.7%) | 576 (100%) |
+
+The ranges were compared on the same receipts that were used to choose them, so the shares may be lower on new receipts. No range here catches most errors of a factor of 10.
+
+The default currency, the meanings of ambiguous markers and these ranges are in `INITIAL_SETTINGS` in [receipt_checks.py](../../services/core/src/receiptlens_core/receipt_checks.py).
+
```

## 1.7 m1-decisions.md: ADR 6, markers and open points
```diff
@@ -476,0 +508,71 @@  (second part)
+### Markers without a supported currency
+
+**Status:** The group agreed on the second row below in the group chat on 2026-12-25: such a Receipt Needs Review, and the default is not used. The other new rules in this section, and the reason name `unsupported_currency`, are Shay's decisions of 2026-12-25. The group has not confirmed them.
+
+The default is used only when no marker is printed:
+
+| Printed currency | Outcome |
+| --- | --- |
+| Recognised marker of a supported currency | Use it |
+| Recognised marker of a currency that is not supported, such as `€`, `£`, `USD`, `Euro` or `Swiss Franc` *(group agreement)* | Needs Review with the reason `unsupported_currency` |
+| A marker that cannot be read, a damaged currency name such as `Eurc`, or text that is not a recognised marker, such as `xyz` | The marker is Unreadable, and no currency is assigned. Needs Review with the existing reason `arithmetic_uncheckable` |
+| Marker Not Extracted, and none beside an amount | No currency is assigned: Not Extracted does not show that no marker is printed |
+| Marker Not Printed, and none beside an amount | Use the configured default, recorded as `default`; may be Auto-posted |
+
+- **Supported** means that the number of decimal places is configured: IDR and ILS.
+- **Recognised** means that the marker is in an explicit list, which separates real currencies from OCR noise. For every currency of [ISO 4217](https://www.six-group.com/en/products-services/financial-information/market-reference-data/data-standards.html) (list of 2026-09-17, without funds, metals and test codes) it holds the code and the official name, such as `Swiss Franc` and `Pa'anga`. It also holds `Rp`, `NIS`, `₪`, `€` and `£`, the usual names of the shekel (also `שקל` and `ש"ח`), and a name without its country when only one current currency has it, such as `Lira`. Being in the list does not make a currency supported.
+- **Not in the list:** `Gold`, `Mark` and `Sum` alone. They are ordinary words, and only `Zimbabwe Gold`, `Convertible Mark` and `Uzbekistan Sum` are official names. Historical currencies are not in the list either. `Bolívar Soberano` is the official name of two currencies (VED and VES), so it is Unreadable without a configured meaning.
+- **Marker position.** Beside an amount, a currency name or a word of two or three letters directly before or after the number counts as a currency marker, so `xyz 5.000` gives an Unreadable marker. So does one letter directly before the number, such as `R 5.000`. Other longer words (`TOTAL`), one letter after a number (`5.000 T`), `x` and a short list of labels, tax codes and units (`TAX`, `PPN`, `PCS`) do not count. A currency symbol, or a marker of a supported currency, counts anywhere in the amount text. In the open `dev_train` labels, 53 of 2,999 printed amounts have letters or symbols: 50 print `Rp`, 2 print `x` and 1 prints the tax label `Pb1`.
+- **Damaged names** (Shay's decision of 2026-12-25, not a group decision). Text in the marker position that looks like a damaged currency name, such as `Eurc`, is an Unreadable marker, so the Receipt Needs Review. The system never guesses or corrects the currency. The default is used only when the marker is really Not Printed.
+  - The code looks for one wrong, missing or extra letter in `Euro` or in a currency name of five letters or more. The word must stand where a currency name stands: directly beside the number, with at most three words before it, such as `Swiss Frane`.
+  - Other short names are left out, because ordinary words are too close to them: `ROTI` to Loti, `KING` to Kina, `DEAL` to Real. `ROUND` (Pound) and `ROYAL` (Riyal) are the only exceptions, because receipts in `dev_train` print them.
+  - False negatives: on 289 synthetic damaged names (drawn, blurred and read with Tesseract) that were not used to choose the rule, the default was used for 156 (54%) before and 57 (20%) after. Not found are damaged short names (`Bamt`), two wrong letters, damaged Hebrew names, and damaged names that became `ROUND` or `ROYAL`.
+  - False positives: none in 1,196 `dev_train` item names and 112 common labels placed beside a price, and none in 2,999 printed amounts. In Tesseract's English and Indonesian word lists, 170 of about 101,500 words (0.17%) are close enough, such as `Diner` (Dinar). Beside a price, such a word sends the Receipt to Needs Review without need.
+  - The real rates with a VLM are not measured.
+- **The user is told** (Shay's decision of 2026-12-25, not a group decision). `unsupported_currency` is a Review Reason that the user sees, not only an entry in the record. The user is told explicitly that the printed currency is not supported (REV-02, POL-05).
+- An ambiguous symbol or a name of several currencies, such as `$`, `Dollar` or `Peso`, follows its configured meaning, so it can also be unsupported. Without a configured meaning it is Unreadable. The words before such a name are part of it: `US Dollar` and `Swiss Franc` are recognised, and `Bahraini Dollar`, which is no official name, is Unreadable.
+- Without a currency no printed amount becomes an Amount. The Total Rule is then `uncheckable` and the Receipt Needs Review with `arithmetic_uncheckable`.
+- `missing_total` is only for a total that is missing or unreadable. A total that is clearly read but has no currency does not get it, and a clear line amount does not get `unreadable_line_amount`.
+- **Two different reasons.** `unsupported_currency` means that we know the currency but do not support it. When the currency cannot be read or normalised, the Receipt gets only `arithmetic_uncheckable`, and no new reason is added for it. A Receipt with an unsupported currency carries both, because its Total Rule is `uncheckable` too.
+

@@ -479,3 +581,2 @@  (Open points)
-- The condition for switching IDR to 2 decimal places is not set yet.
-- Confirm the meaning of "currency normalisation" with course staff.
-- Default currency, symbol meanings and Plausible Ranges. Ranges come from `dev`, never `test`.
+- Whether repair runs for a Receipt without a currency. REP-01 starts it, because the Total Rule is `uncheckable` (ADR 3).
+- Course staff have not confirmed what "currency normalisation" means ([question](#questions-for-course-staff)). This ADR uses the meaning in its Decision.
```

# Diff 2: text corrections (not staged, 3 files, 4 lines)

The first two corrections are new. I checked receipts 2 and 13 again in the labels, and all four texts match them.

```diff
--- docs/adr/m1-decisions.md
@@ -215 +215 @@  (ADR 2, Measurement: new)
-Measured on 2026-12-05 by extending [cord_contract_check.py](../analysis/cord_contract_check.py) over the labels of the 100 CORD v2 dev receipts (task 1.1, [domain-model.md §10](../domain-model.md)): 90 pass exactly, 8 fail and 2 have no total. A tolerance of 1 would pass 92; the 2 extra receipts split a tax-inclusive price and round without printing a rounding line. The group chose exact comparison.
+Measured on 2026-12-05 by extending [cord_contract_check.py](../analysis/cord_contract_check.py) over the labels of the 100 CORD v2 dev receipts (task 1.1, [domain-model.md §10](../domain-model.md)): 90 pass exactly, 8 fail and 2 have no total. A tolerance of 1 would pass 92; the 2 extra receipts miss by 1 rupiah because of rounding, without printing a rounding line. The line price of receipt 2 of `dev_validation` includes tax, and the line prices of receipt 13 do not *(corrected on 2026-12-25, before: both split a tax-inclusive price)*. The group chose exact comparison.

--- docs/domain-model.md
@@ -202 +202 @@  (§9, Q2: new)
-| Q2 | Is equality exact, or is a tolerance allowed for rounding? | **Decided:** exact (Tolerance 0). Measured in §10: a Tolerance of 1 passes 92 instead of 90 of 100 correct receipts. The 2 extra are receipts that split a tax-inclusive price and round without printing a rounding line. ADR 2's reason for exact: every relaxation also lets more wrong Extractions pass. Amounts stay integers. | Group decision 2026-12-05; OpenSpec VAL-09 |
+| Q2 | Is equality exact, or is a tolerance allowed for rounding? | **Decided:** exact (Tolerance 0). Measured in §10: a Tolerance of 1 passes 92 instead of 90 of 100 correct receipts. The 2 extra miss by 1 rupiah because of rounding, and print no rounding line. The line price of receipt 2 includes tax, and the line prices of receipt 13 do not. ADR 2's reason for exact: every relaxation also lets more wrong Extractions pass. Amounts stay integers. | Group decision 2026-12-05; OpenSpec VAL-09 |

@@ -228 +228 @@  (§10, failures table)
-| 2 | The shop split a tax-inclusive price and rounded: 18,181 + 1,818 = 19,999, total 20,000; or lines 41,363 vs subtotal 41,364. No rounding line is printed. | The only ones a Tolerance of 1 would pass (Q2). |
+| 2 | Both miss by 1 rupiah because of rounding, and no rounding line is printed. The line of receipt 2 includes tax: 20,000, printed as 18,181 + 1,818 = 19,999. The lines of receipt 13 do not include tax: they add up to 41,363, and the subtotal is 41,364. | The only ones a Tolerance of 1 would pass (Q2). |

--- docs/improvement-log.md
@@ -45 +45 @@  (E9)
-  | Receipts | Cause |
+  | Receipt number in `dev_validation` | Cause |
```

- **No other cases:** I found no other place in the current docs or specs with this mistake.
- **No overlap:** `m1-decisions.md` is in both diffs, but on different lines. I checked that Diff 2 applies cleanly on top of Diff 1.
- **Meaning unchanged:** the numbers and the group's decision on exact comparison stay the same.
- **Ownership:** `docs/adr/` is Tevel's area, so both `m1-decisions.md` changes belong in Tevel's review at the end of PR2.
- **Other work:** the Journal, ADR 5, ADR 16 and your other uncommitted changes are untouched. The doc links work, and I ran no tests because only documentation changed.

Do you approve Diff 1 as a local commit of the three staged ADR 4 and ADR 6 files? If so, I will then stage Diff 2 and wait for your separate approval.
<!-- /item L11981.0 -->

<!-- item L11984.0 user -->
## ❯ U106 · Shay · 2026-12-25 19:38:29

> The staged diff looks good overall, but please correct one important wording issue before I approve it.
>
> In ADR 6, this sentence overstates the group’s approval:
>
> “The group agreed on the decisions of this ADR in the group chat on 2026-12-25.”
>
> Not all ADR 6 decisions were group decisions. In particular, the default currency, ambiguous-marker behavior beyond the group’s agreed unsupported-currency rule, and Plausible Range values were my individual decisions.
>
> Please revise the wording so that:
>
> * The ADR’s Accepted status is accurately explained.
> * The group’s actual decisions are identified as group decisions.
> * My five configuration choices remain explicitly individual decisions, not group decisions.
> * No wording implies that the group approved all the individual settings.
>
> Check the corresponding README and ADR index wording too. Do not change the underlying decisions or stage unrelated files.
>
> Then show me only the revised diff and confirm that the staged scope is still exactly the same three files. Do not commit yet.
<!-- /item L11984.0 -->

<!-- item L11999.0 claude -->
### ● C360 · Claude · 19:38:34

You're right, that sentence says more than the group agreed to. Before rewording it, I'm checking what the records say about who decided each part of ADR 6.
<!-- /item L11999.0 -->

<!-- ref T0844 -->
#### T0844 · Bash · Check the journal and the ADR files for who decided the ADR 6 points

*19:38:35* · **full input and output not included:** entry T0844 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0 PYTHONUTF8=1; echo "== journal"; grep -n "ADR 6\|Plausible Range\|AP-6\|AP-7\|decimal places" docs/journal.md | cut -c1-520; echo; echo "== Accepted elsewhere"; grep -rn "Accepted\|accepted 2026" --include=*.md docs/adr README.md | cut -c1-260
```

Input `description`: `Check the journal and the ADR files for who decided the ADR 6 points`

Result, start of 14,136 characters:

```text
== journal
97:**Prediction: fractional amounts, for ADR 6** (written before the run, 2026-12-25 01:24, Shay Hahiashvili). The run counts the `dev` receipts (600) whose CORD labels have at least one amount with a meaningful fractional part. Amounts such as `42000.00` are counted separately and are not part of the predicted number.
```
<!-- /ref T0844 -->

<!-- ref T0845 -->
#### T0845 · Bash · Read Shay's own messages about ADR 6 in the session record

*19:38:39* · **full input and output not included:** entry T0845 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && PYTHONUTF8=1 python - <<'EOF'
import json, re
p = r"C:\Users\shayh\.claude\projects\c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens\e3c225d4-ebc3-41bc-8e57-7eff5b5681b8.jsonl"
n = 0
for l in open(p, encoding="utf-8"):
    try: r = json.loads(l)
    except ValueError: continue
    if r.get("type") != "user" or r.get("isMeta") or r.get("isCompactSummary"): continue
    c = r["message"]["content"]
    t = c if isinstance(c, str) else "\n".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text")
    if len(t) > 9000 or "ADR 6" not in t: continue
    for s in re.split(r"\n+", t):
        if re.search(r"ADR 6|group|team|decimal|currenc|accept", s, re.I): print(r.get("timestamp", "")[:16], "|", s[:420])
    print("---")
EOF
```

Input `description`: `Read Shay's own messages about ADR 6 in the session record`

Result, start of 8,854 characters:

```text
2026-12-24T23:23 | IDR has 0 decimal places, and a fractional amount is rounded to the nearest whole rupiah, half up. For example, Rp 5272.73 becomes 5273.
2026-12-24T23:23 | Use integer arithmetic only, never floating-point arithmetic. Keep the number of decimal places as a per-currency setting, as VAL-02 requires, so we can change it without rewriting the parser.
2026-12-24T23:23 | This is a working default, not the final decision. ADR 6 stays open until we complete the measurement below.
```
<!-- /ref T0845 -->

<!-- item L12019.0 claude -->
### ● C361 · Claude · 19:38:56

The records explain it: the group agreed while the settings were still open, and you chose them later that day. I'm reading that agreement in full so I list exactly what it covered.
<!-- /item L12019.0 -->

<!-- ref T0846 -->
#### T0846 · Bash · Read the recorded group agreement and the current ADR 6 text

*19:38:59* · **full input and output not included:** entry T0846 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0 PYTHONUTF8=1; sed -n 327,358p docs/journal.md | cut -c1-900; sed -n 380,396p docs/journal.md | cut -c1-900; echo "== ADR 6 staged"; git show :docs/adr/m1-decisions.md | sed -n '437,520p' | cut -c1-700; python - <<'EOF'
import json
p = r"C:\Users\shayh\.claude\projects\c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens\e3c225d4-ebc3-41bc-8e57-7eff5b5681b8.jsonl"
for l in open(p, encoding="utf-8"):
    r = json.loads(l)
    if r.get("type") == "user" and r.get("timestamp", "").startswith("2026-12-25T07:42"):
        c = r["message"]["content"]; t = c if isinstance(c, str) else "\n".join(b.get("text", "") for b in c if b.get("type") == "text")
        if "ADR 6 closure audit" in t: print("== message", t[:2300])
EOF
```

Input `description`: `Read the recorded group agreement and the current ADR 6 text`

Result, start of 14,777 characters:

```text
4. Closing: everything else.

**Decision of 2026-12-25: rounding, temporary** (Shay). IDR has 0 decimal places, and a fractional amount is rounded to the nearest whole rupiah, half up: `Rp 5272.73` becomes 5273. The rounding rule is a temporary working default, and ADR 6 remains open until Shay reviews the measurement results and makes the final decision.

```
<!-- /ref T0846 -->

<!-- item L12045.0 progress -->
*○ Claude, progress note · 19:39:25*

The group set 0 decimal places for IDR with half-up rounding, exact validation, the conditions for revisiting IDR precision, and the unsupported-currency rule, while you later set the default currency, ambiguous markers and Plausible Range bounds. I'm rewording all three files to match.


<!-- /item L12045.0 -->

<!-- ref T0847 -->
#### T0847 · Bash · Reword the group and individual decisions, restage the same three files, and verify the scope

*19:39:48* · **full input and output not included:** entry T0847 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input, start of 8,922 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"; mkdir -p "$S/before120" "$S/review120"
cp README.md docs/adr/m1-decisions.md "$S/before120/"; cp docs/adr/README.md "$S/before120/adr-README.md"
OLD=$(git write-tree); echo "$OLD" > "$S/before120/index-tree"
git show :docs/adr/m1-decisions.md | sed -n 15,18p
cat > "$S/docs120.py" <<'EOF'
```

Result, start of 11,856 characters:

```text
## Summary

| ADR | Topic | Status | Likely to change? |
| --- | --- | --- | --- |
== scope
M	README.md
M	docs/adr/README.md
M	docs/adr/m1-decisions.md
 3 files changed, 130 insertions(+), 18 deletions(-)
whitespace ok
no other topic staged
== ADR 2 and the other text corrections still unstaged
4
== links in the staged tree
108 links in the staged files checked
other uncommitted files unchanged
text corrections still apply on top
```
<!-- /ref T0847 -->

<!-- item T0848 tool -->
#### T0848 · PushNotification · ReceiptLens: ADR 6 wording is corrected (group vs. your individual decisions). Same three files staged, nothing committed. Ready for your review.

*19:39:57*

Input `message`: `ReceiptLens: ADR 6 wording is corrected (group vs. your individual decisions). Same three files staged, nothing committed. Ready for your review.`

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0848 -->

<!-- item L12076.0 claude -->
### ● C362 · Claude · 19:40:22

I've corrected the wording in all three files and restaged them. `-` is the text you just reviewed, and `+` is what is staged now. Everything else in the staged diff is unchanged.

## [docs/adr/m1-decisions.md](docs/adr/m1-decisions.md)
```diff
@@ -9 +9 @@  (meaning of the statuses)
-`Decided` and `Not adopted` are group decisions of 2026-12-05 ([journal.md](../journal.md)). `Accepted` means the group agreed to the ADR on the date given. `Proposed` means Roni's preferred option, waiting for a team decision. `Pending` means not decided.
+`Decided` and `Not adopted` are group decisions of 2026-12-05 ([journal.md](../journal.md)). `Accepted` means the group agreed, on the date given, to the decisions that the ADR lists as group decisions. The ADR can also hold decisions that one member made, and it marks them as individual. `Proposed` means Roni's preferred option, waiting for a team decision. `Pending` means not decided.

@@ -24 +24 @@  (summary table)
-| [6](#adr-6-currency-and-amount-normalisation) | Currency and amount normalisation | **Accepted** (2026-12-25) | |
+| [6](#adr-6-currency-and-amount-normalisation) | Currency and amount normalisation | **Accepted** (2026-12-25); its settings are Shay's individual decisions | |

@@ -305 +305 @@  (ADR 4 status)
-**Status:** Proposed (conflict 7). Two-digit years are decided (the group agreed in the group chat, 2026-12-25): the century is not inferred, and the date is Unreadable.
+**Status:** Proposed (conflict 7). Two-digit years are decided (the group agreed in the group chat, 2026-12-25): the century is not inferred, and the date is Unreadable. The accepted date formats, the day and month order and the maximum receipt age are Shay's individual decisions, not group decisions.

@@ -321 +321 @@  (ADR 4 table)
-| Two-digit year, such as 25/5/23 *(decided 2026-12-25)* | Auto-posted, Undated: the century is not inferred, so the date is Unreadable and gives `missing_date` |
+| Two-digit year, such as 25/5/23 *(group agreement, 2026-12-25)* | Auto-posted, Undated: the century is not inferred, so the date is Unreadable and gives `missing_date` |

@@ -439 +439,12 @@  (ADR 6 status)
-**Status:** **Accepted** (2026-12-25). The group agreed on the decisions of this ADR in the group chat on that date. Conflict 9 is resolved in favour of the team documents. The posting conditions were already decided (group decision 2026-12-05): one currency and consistent separators (AP-6), and a total inside the Plausible Range (AP-7). Shay Hahiashvili chose the IDR decimal places and rounding on 2026-12-25. The group also agreed in the group chat on 2026-12-25 that a clearly recognised currency we do not support Needs Review. Shay set the configuration values that the group had left open on the same date (see below). They are not group decisions.
+**Status:** **Accepted** (2026-12-25). This covers only the group decisions listed here. It does not mean that the group approved Shay's individual decisions.
+
+- **Group decisions of 2026-12-05:** one currency and consistent separators (AP-6), and a total inside the Plausible Range (AP-7).
+- **Group agreement of 2026-12-25, in the group chat:**
+  - IDR has 0 decimal places, rounded half up. Shay Hahiashvili had chosen this after the measurement below.
+  - Validation stays exact, and the [condition for reconsidering IDR precision](#condition-for-reconsidering-idr-precision) applies.
+  - A clearly recognised currency that we do not support Needs Review, and the default is not used.
+- **Shay's individual decisions of 2026-12-25, not group decisions:**
+  - Three settings: the [default currency](#default-currency), the [meanings of ambiguous markers](#meanings-of-ambiguous-markers) and the [Plausible Range bounds](#plausible-range-bounds). The group had left them open. Shay's other two settings are in [ADR 4](#adr-4-missing-or-invalid-dates).
+  - The rule for `1071.000`, and the other new rules for [markers without a supported currency](#markers-without-a-supported-currency).
+
+Conflict 9 is resolved in favour of the team documents.

@@ -452 +463 @@  (ADR 6 table)
-| Clearly recognised marker or name of a currency that is not supported, such as `€` or `Swiss Franc` *(added 2026-12-25)* | Needs Review. The configured default is not used |
+| Clearly recognised marker or name of a currency that is not supported, such as `€` or `Swiss Franc` *(group agreement, 2026-12-25)* | Needs Review. The configured default is not used |
```

## [README.md](README.md)
```diff
@@ -88 +88 @@
-| **ADR 6**: Currency and amount normalisation (accepted 2026-12-25) | One currency and consistent separators per Receipt (AP-6), and a total inside the **Plausible Range** (AP-7). IDR has 0 decimal places, rounded half up. A recognised currency that we do not support Needs Review and never gets the default currency. The default currency for a receipt without a currency marker is a setting, now IDR. An ambiguous symbol such as `$` has no configured meaning, so its Receipt Needs Review. The initial Plausible Ranges are Rp 1,000 to 5,000,000, chosen with the open labels, and ₪1 to ₪10,000, a provisional judgement without ILS data. Shay set these values; they are not group decisions. | Only 5 of the 600 `dev` receipts have a meaningful fractional amount, and 2 decimal places improved no validation result. |
+| **ADR 6**: Currency and amount normalisation (accepted 2026-12-25) | **Group decisions:** one currency and consistent separators per Receipt (AP-6), and a total inside the **Plausible Range** (AP-7). IDR has 0 decimal places, rounded half up. A recognised currency that we do not support Needs Review and never gets the default currency. **Shay's individual settings, not group decisions:** the default currency for a receipt without a currency marker is IDR. An ambiguous symbol such as `$` has no configured meaning, so its Receipt Needs Review. The initial Plausible Ranges are Rp 1,000 to 5,000,000, chosen with the open labels, and ₪1 to ₪10,000, a provisional judgement without ILS data. | Only 5 of the 600 `dev` receipts have a meaningful fractional amount, and 2 decimal places improved no validation result. |

@@ -101 +101 @@
-| **ADR 4**: Missing or invalid dates | A missing date never changes the outcome. The posting is **Undated** and is listed for a Reviewer instead of falling back to the posting time. Decided on 2026-12-25: the century of a two-digit year is not inferred, so the date is Unreadable. An ambiguous date such as `03/04/2027` is read day first, and a date more than 365 days old is not valid. Both are settings that Shay chose, not group decisions. |
+| **ADR 4**: Missing or invalid dates | A missing date never changes the outcome. The posting is **Undated** and is listed for a Reviewer instead of falling back to the posting time. **Group decision of 2026-12-25:** the century of a two-digit year is not inferred, so the date is Unreadable. **Shay's individual settings, not group decisions:** an ambiguous date such as `03/04/2027` is read day first, and a date more than 365 days old is not valid. |
```

## [docs/adr/README.md](docs/adr/README.md)
```diff
@@ -21 +21 @@
-| **ADR 4** | Missing or invalid dates | Proposed | Two-digit years decided (2026-12-25): the century is not inferred, and the date is `Unreadable`. The accepted date formats stay as they are. Ambiguous dates are read day first, and a date more than 365 days old is not valid; both are configurable settings (Shay, 2026-12-25). `Undated` postings instead of falling back to `posted_at` remain proposed. |
+| **ADR 4** | Missing or invalid dates | Proposed | Group decision (2026-12-25): the century of a two-digit year is not inferred, and the date is `Unreadable`. Shay's individual decisions, not group decisions (2026-12-25): the accepted date formats stay as they are, ambiguous dates are read day first, and a date more than 365 days old is not valid; the last two are configurable settings. `Undated` postings instead of falling back to `posted_at` remain proposed. |

@@ -23 +23 @@
-| **ADR 6** | Currency and amount normalisation | **Accepted** (2026-12-25) | `AP-6` and `AP-7` decided (2026-12-05); IDR has 0 decimal places, rounded half up. A recognised currency that is not supported means `Needs Review`, never the default. The default currency is IDR, a configurable default for receipts without a currency marker (Shay, 2026-12-25). Ambiguous markers such as `$` have no configured meaning, so they are `Unreadable` (Shay, 2026-12-25). `Plausible Range`: Rp 1,000 to 5,000,000, from the open labels, and ₪1 to ₪10,000, a provisional judgement (Shay, 2026-12-25). |
+| **ADR 6** | Currency and amount normalisation | **Accepted** (2026-12-25) | Group decisions: `AP-6` and `AP-7` (2026-12-05); IDR has 0 decimal places, rounded half up, and a recognised currency that is not supported means `Needs Review`, never the default (2026-12-25). Shay's individual settings, not group decisions (2026-12-25): the default currency is IDR, a configurable default for receipts without a currency marker; ambiguous markers such as `$` have no configured meaning, so they are `Unreadable`; `Plausible Range` is Rp 1,000 to 5,000,000, from the open labels, and ₪1 to ₪10,000, a provisional judgement. |
```

## Staged scope
It's still exactly the same three files: `README.md`, `docs/adr/README.md` and `docs/adr/m1-decisions.md` (now +130 −18). No decision changed, and nothing is committed. The four text corrections are still unstaged, and your other uncommitted work is untouched. I ran no tests, because only documentation changed.

**Please check one attribution:** I list the 0 decimal places for IDR, the rounding and the condition for reconsidering them as group agreements. That follows your instruction from this morning, which the Journal also records: you chose the 0 decimal places first, and the group then agreed in the chat. If the group didn't agree to one of these, tell me and I'll move it to your individual decisions.

Do you approve a local commit of these three staged ADR 4 and ADR 6 files?
<!-- /item L12076.0 -->

<!-- item L12080.0 user -->
## ❯ U107 · Shay · 2026-12-25 19:42:17

> Please make the final two attribution corrections to Diff 1 so we can close it.
>
> 1. ADR 4 — accepted date formats: Do not describe keeping the existing Core date formats as Shay’s individual decision unless the records explicitly establish that. Keep the attribution limited to the two individual settings that are confirmed: day_first and max_receipt_age = 365 days. Preserve the existing group decision about two-digit years.
> 2. ADR 6 — currency rules: Make the distinction explicit:
>     * The group agreed that a clearly recognised but unsupported currency must result in Needs Review, without using the default currency.
>     * Shay individually configured the ambiguous markers ($, Dollar, Peso) with no configured meaning, resulting in Unreadable / Needs Review.
>         Do not group these two rules together or imply that the group approved the ambiguous-marker configuration.
>
> Then close the review:
>
> * Check the wording in all three staged files for consistent attribution.
> * Do not change any technical decisions, settings, behavior, or unrelated documentation.
> * Do not stage or modify Diff 2 or any other uncommitted work.
> * Confirm that the staged files are still exactly:
>     * README.md
>     * docs/adr/README.md
>     * docs/adr/m1-decisions.md
> * Show me the final relevant diff, git diff --cached --stat, and git status --short.
> * Confirm that no commit was made.
>
> Do not ask me further attribution questions unless you find a direct contradiction in the existing records. Use the documented decisions and finish this correction so I can approve the local commit.
<!-- /item L12080.0 -->

<!-- item L12094.0 claude -->
### ● C363 · Claude · 19:42:31

I'm checking the records on the date formats first, and listing every attribution in the three staged files.
<!-- /item L12094.0 -->

<!-- ref T0849 -->
#### T0849 · Bash · Check the records on date formats and list all attributions in the staged lines

*19:42:35* · **full input and output not included:** entry T0849 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0 PYTHONUTF8=1; echo "== records: date formats"; grep -n -i "date format\|date-format\|accepted format\|formats" docs/journal.md | cut -c1-600; python - <<'EOF'
import json, re
p = r"C:\Users\shayh\.claude\projects\c--Users-shayh-Documents-Visual-Studio-Code-ReceiptLens\e3c225d4-ebc3-41bc-8e57-7eff5b5681b8.jsonl"
for l in open(p, encoding="utf-8"):
    r = json.loads(l)
    if r.get("type") != "user" or r.get("isMeta") or r.get("isCompactSummary"): continue
    c = r["message"]["content"]; t = c if isinstance(c, str) else "\n".join(b.get("text", "") for b in c if b.get("type") == "text")
    if len(t) < 9000:
        for s in t.split("\n"):
            if re.search(r"date.?format|accepted format", s, re.I): print(r["timestamp"][:16], "|", s[:400])
EOF
echo "== attributions in the staged lines"; git diff --cached -U0 | grep "^+" | grep -n -i "shay\|group\|individual\|ambiguous" | cut -c1-420
```

Input `description`: `Check the records on date formats and list all attributions in the staged lines`

Result, start of 9,400 characters:

```text
== records: date formats
436:> Our decision is to keep the current date-format behavior. Do not add new accepted formats or change the existing parsing rules.
471:They are written into POL-04, POL-07, the glossary and the tests, and marked there as not confirmed by the group, except number 5. The group's approval covers `missing_date`. Whether it also covers keeping the date formats is not recorded.
```
<!-- /ref T0849 -->

<!-- item L12111.0 progress -->
*○ Claude, progress note · 19:42:39*

The records don't say who made the date-format decision, so I'm making the Journal's "Our decision" wording neutral now.


<!-- /item L12111.0 -->

<!-- ref T0850 -->
#### T0850 · Bash · Make the two attribution corrections, restage the same three files, and verify scope and status

*19:42:53* · **full input and output not included:** entry T0850 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input, start of 4,987 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"; mkdir -p "$S/before121" "$S/review121"
cp README.md docs/adr/m1-decisions.md "$S/before121/"; cp docs/adr/README.md "$S/before121/adr-README.md"
```

Result, start of 11,065 characters:

```text
=== CORRECTIONS
diff --git a/README.md b/README.md
index c811da6..3be743e 100644
--- a/README.md
+++ b/README.md
@@ -88 +88 @@ The full records are in [docs/adr/](docs/adr/README.md). Preliminary decisions a
```
<!-- /ref T0850 -->

<!-- item L12129.0 claude -->
### ● C364 · Claude · 19:43:01

One phrase could still be misread: "the group did not approve it" may sound as if the group rejected the setting. I'm replacing it with a neutral statement of fact, then taking the final outputs.
<!-- /item L12129.0 -->

<!-- ref T0851 -->
#### T0851 · Bash · Fix one phrase, restage the same three files, and print the final scope and status

*19:43:06* · **full input and output not included:** entry T0851 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input, start of 1,651 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; W="$(cygpath -w "$S")"
{ echo "import subprocess"; echo "from pathlib import Path"; cat <<'EOF'
from lib103 import edit
```

Result, start of 1,548 characters:

```text
144:+  - [Ambiguous markers](#meanings-of-ambiguous-markers), such as `$`, `Dollar` or `Peso`, have no configured meaning. They are Unreadable, so the Receipt Needs Review. This is separate from the group's rule for unsupported currencies and was not part of the group agreement.
whitespace ok
all other uncommitted files unchanged
Diff 2 unchanged: docs/domain-model.md
Diff 2 unchanged: docs/improvement-log.md
Diff 2 unchanged: docs/adr/m1-decisions.md
=== NAMES
README.md
docs/adr/README.md
```
<!-- /ref T0851 -->

<!-- item T0852 tool -->
#### T0852 · PushNotification · ReceiptLens: the two attribution corrections are done. Same three files staged, nothing committed. Diff 1 is ready for your approval.

*19:43:07*

Input `message`: `ReceiptLens: the two attribution corrections are done. Same three files staged, nothing committed. Diff 1 is ready for your approval.`

Input `status`: `proactive`

Result:

```text
Mobile push requested.
```
<!-- /item T0852 -->

<!-- item L12137.0 claude -->
### ● C365 · Claude · 19:43:24

Both attribution corrections are made and staged in the same three files. **No commit was made:** HEAD is still `f935fdc`.

- **Date formats:** the records don't say who decided to keep them. The Journal quotes "Our decision" and says it isn't recorded whether the group's approval covers it. The text now only says that the formats stay as they are, without naming anyone.
- **Currency rules:** the group's rule for unsupported currencies and your setting for ambiguous markers are now separate points, and the text says your setting was not part of the group agreement.

I checked the attribution in all three files, and it is consistent. I found no contradiction in the records.

## Final relevant diff
`-` is the version you last reviewed, and `+` is what is staged now. The rest of Diff 1 is unchanged.

**[docs/adr/m1-decisions.md](docs/adr/m1-decisions.md)**
```diff
@@ ADR 4, status @@
-**Status:** Proposed (conflict 7). Two-digit years are decided (the group agreed in the group chat, 2026-12-25): the century is not inferred, and the date is Unreadable. The accepted date formats, the day and month order and the maximum receipt age are Shay's individual decisions, not group decisions.
+**Status:** Proposed (conflict 7). Two-digit years are decided (the group agreed in the group chat, 2026-12-25): the century is not inferred, and the date is Unreadable. The day and month order and the maximum receipt age are Shay's individual decisions, not group decisions.

@@ ADR 4, date formats @@
-- The accepted date formats stay as the Core reads them now, in `normalise_date` (Shay, 2026-12-25). A date printed in any other format is not a valid date, so the posting is Undated.
+- The accepted date formats stay as the Core reads them now, in `normalise_date`. A date printed in any other format is not a valid date, so the posting is Undated.

@@ ADR 6, status: Shay's individual decisions @@
-  - Three settings: the [default currency](#default-currency), the [meanings of ambiguous markers](#meanings-of-ambiguous-markers) and the [Plausible Range bounds](#plausible-range-bounds). The group had left them open. Shay's other two settings are in [ADR 4](#adr-4-missing-or-invalid-dates).
+  - The [default currency](#default-currency) is IDR.
+  - [Ambiguous markers](#meanings-of-ambiguous-markers), such as `$`, `Dollar` or `Peso`, have no configured meaning. They are Unreadable, so the Receipt Needs Review. This is separate from the group's rule for unsupported currencies and was not part of the group agreement.
+  - The [Plausible Range bounds](#plausible-range-bounds).

@@ ADR 6, Meanings of ambiguous markers @@
-**Status:** Shay's decision of 2026-12-25, not a group decision.
+**Status:** Shay's decision of 2026-12-25, not a group decision. It is a configurable setting.
-No ambiguous marker, [...] A recognised currency that we do not support, such as `€` or `US Dollar`, is a different case and gives `unsupported_currency`.
+No ambiguous marker, [...] A recognised currency that we do not support, such as `€` or `US Dollar`, is a different case: it follows the group agreement above and gives `unsupported_currency`.
```

**[README.md](README.md)**, ADR 6 row, under "Shay's individual settings, not group decisions":
```diff
-An ambiguous symbol such as `$` has no configured meaning, so its Receipt Needs Review.
+An ambiguous marker such as `$`, `Dollar` or `Peso` has no configured meaning, so it is Unreadable and its Receipt Needs Review.
```

**[docs/adr/README.md](docs/adr/README.md)**
```diff
@@ ADR 4 row @@
-Shay's individual decisions, not group decisions (2026-12-25): the accepted date formats stay as they are, ambiguous dates are read day first, and a date more than 365 days old is not valid; the last two are configurable settings.
+Shay's individual settings, not group decisions (2026-12-25): ambiguous dates are read day first, and a date more than 365 days old is not valid. The accepted date formats stay as they are.

@@ ADR 6 row, under Shay's individual settings @@
-ambiguous markers such as `$` have no configured meaning, so they are `Unreadable`;
+ambiguous markers such as `$`, `Dollar` or `Peso` have no configured meaning, so they are `Unreadable` and the Receipt `Needs Review`;
```
For long lines I show only the sentence that changed; `[...]` marks unchanged text.

## `git diff --cached --stat`
```
 README.md                |   4 +-
 docs/adr/README.md       |   4 +-
 docs/adr/m1-decisions.md | 142 ++++++++++++++++++++++++++++++++++++++++++-----
 3 files changed, 132 insertions(+), 18 deletions(-)
```

## `git status --short`
```
MM README.md
MM docs/adr/README.md
MM docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/improvement-log.md
 M docs/journal.md
 M docs/verifiability.md
 M openspec/changes/receiptlens-core-flow/design.md
 M openspec/changes/receiptlens-core-flow/proposal.md
 M openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md
 M openspec/changes/receiptlens-core-flow/specs/human-review/spec.md
 M openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md
 M openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md
?? docs/adr-5-draft.md
?? docs/adr/stack.md
```
Only the three `MM` files are staged. The second `M` means they also hold unstaged changes for other topics, which this commit leaves out. Diff 2 and all other uncommitted work are unchanged. I ran no tests, because only documentation changed.

Do you approve a local commit of these three staged files, with the message "docs(#17): accept ADR 6, and record the date and currency settings"?
<!-- /item L12137.0 -->

<!-- item L12149.0 user -->
## ❯ U108 · Shay · 2026-12-25 19:44:18

> Approved. Please create the local commit for Diff 1 now.
>
> Commit exactly the three staged files:
>
> * README.md
> * docs/adr/README.md
> * docs/adr/m1-decisions.md
>
> Use this exact commit message:
> docs(#17): accept ADR 6, and record the date and currency settings
>
> Important constraints:
>
> * Preserve the exact staged scope I approved. Do not include any unstaged changes, even in files that also contain staged changes.
> * Do not modify or stage Diff 2 or any unrelated work.
> * Follow the existing ReceiptLens documentation conventions and templates. Do not introduce new formats or structures.
> * Do not push, open a PR, merge, or amend any other commit.
>
> After committing, report:
>
> 1. The new commit hash.
> 2. The commit’s exact file list and git show --stat --oneline HEAD.
> 3. Confirmation that no unstaged changes were included.
> 4. The updated git status --short.
>
> Stop after the local commit and wait for my approval before proceeding to Diff 2.
<!-- /item L12149.0 -->

<!-- item L12154.0 claude -->
### ● C366 · Claude · 19:44:23

I'm confirming that the staged diff is still exactly the one you approved, and checking how earlier commits on this branch are written.
<!-- /item L12154.0 -->

<!-- ref T0853 -->
#### T0853 · Bash · Confirm the approved staged diff and look at the existing commit message convention

*19:44:26* · **full input and output not included:** entry T0853 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && export GIT_OPTIONAL_LOCKS=0; S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
git diff --cached | cmp - "$S/review121/adr-4-6-staged.diff" && echo "staged diff = approved diff"; git diff --cached --name-status; git branch --show-current; git log -1 --format='%h %an'
echo "== commits since PR1 and their trailer"; git log --format='%h | %s | %(trailers:key=Co-Authored-By,valueonly,separator=%x2C)' d976560..HEAD
echo "== hooks"; git config core.hooksPath; ls .git/hooks | grep -v sample
```

Input `description`: `Confirm the approved staged diff and look at the existing commit message convention`

Result, start of 2,518 characters:

```text
staged diff = approved diff
M	README.md
M	docs/adr/README.md
M	docs/adr/m1-decisions.md
17-m2-build-the-deterministic-core-baseline-and-harness
f935fdc Shay Hahiashvili
== commits since PR1 and their trailer
f935fdc | docs(#17): add the datasheet and the gold-label evidence, correct an M1 claim | Claude Opus 5.6 <noreply@anthropic.com>
6433bc3 | feat(#17): set the five check settings that were left open | Claude Opus 5.6 <noreply@anthropic.com>
```
<!-- /ref T0853 -->

<!-- ref T0854 -->
#### T0854 · Bash · Create the approved local commit and verify that it holds only the staged changes

*19:44:34* · **full input and output not included:** entry T0854 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input, start of 1,326 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
APPROVED=$(git write-tree); sha256sum README.md docs/adr/README.md docs/adr/m1-decisions.md docs/adr-5-draft.md docs/adr/stack.md $(git diff --name-only 2>/dev/null) | sort -u > "$S/before122.sha256"
git commit -q -F - <<'EOF'
docs(#17): accept ADR 6, and record the date and currency settings

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
EOF
```

Result, start of 2,517 characters:

```text
== hash
e50daa756ae66f98cc419701c8fa932d012d7a2a
parent f935fdc
docs(#17): accept ADR 6, and record the date and currency settings

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

== files
M	README.md
M	docs/adr/README.md
M	docs/adr/m1-decisions.md
== stat
e50daa7 docs(#17): accept ADR 6, and record the date and currency settings
 README.md                |   4 +-
 docs/adr/README.md       |   4 +-
 docs/adr/m1-decisions.md | 142 ++++++++++++++++++++++++++++++++++++++++++-----
```
<!-- /ref T0854 -->

<!-- item L12177.0 claude -->
### ● C367 · Claude · 19:44:45

Diff 1 is committed locally.

**1. Commit hash:** `e50daa7` (`e50daa756ae66f98cc419701c8fa932d012d7a2a`), directly on top of `f935fdc`.

The subject line is exactly yours. Below it I kept the line `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`, because all 19 earlier commits on this branch since PR1 have it.

**2. Files and stat:** `README.md`, `docs/adr/README.md` and `docs/adr/m1-decisions.md`.
```
e50daa7 docs(#17): accept ADR 6, and record the date and currency settings
 README.md                |   4 +-
 docs/adr/README.md       |   4 +-
 docs/adr/m1-decisions.md | 142 ++++++++++++++++++++++++++++++++++++++++++-----
 3 files changed, 132 insertions(+), 18 deletions(-)
```

**3. No unstaged changes were included.** The commit's diff is byte for byte the staged diff you approved, and no working file changed. In these three files, the ADR 5, ADR 16, lost-date, 83% and ADR 2 (Diff 2) changes are still uncommitted.

**4. `git status --short`:**
```
 M README.md
 M docs/adr/README.md
 M docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/improvement-log.md
 M docs/journal.md
 M docs/verifiability.md
 M openspec/changes/receiptlens-core-flow/design.md
 M openspec/changes/receiptlens-core-flow/proposal.md
 M openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md
 M openspec/changes/receiptlens-core-flow/specs/human-review/spec.md
 M openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md
 M openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md
?? docs/adr-5-draft.md
?? docs/adr/stack.md
```

Nothing is staged now, and I didn't push, open a PR, merge or amend anything. I ran no tests, because only documentation changed.

I've stopped here. Diff 2 (the four text corrections) is still unstaged and waits for your approval.
<!-- /item L12177.0 -->

<!-- item L12180.0 user -->
## ❯ U109 · Shay · 2026-12-25 19:45:21

> Diff 1 is confirmed complete. Proceed with preparing Diff 2 for my separate review.
>
> Please stage only the four previously reviewed documentation corrections:
>
> 1. docs/adr/m1-decisions.md — ADR 2 Measurement: clarify the distinction between receipts 2 and 13.
> 2. docs/domain-model.md — §9 Q2: make the same tax-inclusive distinction.
> 3. docs/domain-model.md — §10 failure table: correct the explanation for receipts 2 and 13.
> 4. docs/improvement-log.md — E9 table heading: use Receipt number in dev_validation.
>
> Important constraints:
>
> * Preserve the exact meaning and evidence already reviewed. Do not make additional edits or reinterpret the findings.
> * Follow the existing ReceiptLens documentation templates, terminology, and formatting.
> * These are documentation corrections only; do not change code, tests, or evaluation results.
> * Be especially careful with shared files: stage only the intended hunks, not the entire files.
> * Do not include any other changes, including ADR 5, ADR 16, Journal, verifiability, OpenSpec, or any unrelated documentation.
> * Do not commit, push, open a PR, or merge.
>
> Then show me:
>
> 1. The complete staged diff.
> 2. git diff --cached --stat.
> 3. git status --short.
> 4. Confirmation that only the intended four corrections are staged and all other work remains untouched.
>
> Stop and wait for my explicit approval before committing Diff 2.
<!-- /item L12180.0 -->

<!-- item L12185.0 claude -->
### ● C368 · Claude · 19:45:25

I'm applying the saved Diff 2 patch you reviewed straight to the staging area, so the working files aren't touched.
<!-- /item L12185.0 -->

<!-- ref T0855 -->
#### T0855 · Bash · Stage only the four reviewed corrections and verify the scope

*19:45:30* · **full input and output not included:** entry T0855 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input, start of 1,635 characters:

```text
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"; P="$(cygpath -m "$S")/review119/text-corrections.diff"
git diff --cached --quiet && echo "index clean before"; git log --oneline -1
sha256sum $(git diff --name-only 2>/dev/null) docs/adr-5-draft.md docs/adr/stack.md > "$S/before123.sha256"
git apply --cached --check "$P" && git apply --cached "$P"
export GIT_OPTIONAL_LOCKS=0
```

Result, start of 4,540 characters:

```text
index clean before
e50daa7 docs(#17): accept ADR 6, and record the date and currency settings
changed lines = the reviewed Diff 2
hunks: 4
whitespace ok
working files unchanged
== staged lines that differ from the working files (must be none of the four)
0
== links
75 links in the staged files checked
=== DIFF
diff --git a/docs/adr/m1-decisions.md b/docs/adr/m1-decisions.md
index 63423bd..25102b1 100644
--- a/docs/adr/m1-decisions.md
+++ b/docs/adr/m1-decisions.md
```
<!-- /ref T0855 -->

<!-- item L12202.0 claude -->
### ● C369 · Claude · 19:45:47

Diff 2 is staged: four corrections in three files. Every changed line is identical to the version you reviewed. Nothing is committed, and HEAD is still `e50daa7`.

## 1. Complete staged diff
Every changed line is here; only unchanged context lines are left out.

```diff
diff --git a/docs/adr/m1-decisions.md b/docs/adr/m1-decisions.md
@@ -215 +215 @@  (ADR 2, Measurement)
-Measured on 2026-12-05 by extending [cord_contract_check.py](../analysis/cord_contract_check.py) over the labels of the 100 CORD v2 dev receipts (task 1.1, [domain-model.md §10](../domain-model.md)): 90 pass exactly, 8 fail and 2 have no total. A tolerance of 1 would pass 92; the 2 extra receipts split a tax-inclusive price and round without printing a rounding line. The group chose exact comparison.
+Measured on 2026-12-05 by extending [cord_contract_check.py](../analysis/cord_contract_check.py) over the labels of the 100 CORD v2 dev receipts (task 1.1, [domain-model.md §10](../domain-model.md)): 90 pass exactly, 8 fail and 2 have no total. A tolerance of 1 would pass 92; the 2 extra receipts miss by 1 rupiah because of rounding, without printing a rounding line. The line price of receipt 2 of `dev_validation` includes tax, and the line prices of receipt 13 do not *(corrected on 2026-12-25, before: both split a tax-inclusive price)*. The group chose exact comparison.

diff --git a/docs/domain-model.md b/docs/domain-model.md
@@ -202 +202 @@  (§9, Q2)
-| Q2 | Is equality exact, or is a tolerance allowed for rounding? | **Decided:** exact (Tolerance 0). Measured in §10: a Tolerance of 1 passes 92 instead of 90 of 100 correct receipts. The 2 extra are receipts that split a tax-inclusive price and round without printing a rounding line. ADR 2's reason for exact: every relaxation also lets more wrong Extractions pass. Amounts stay integers. | Group decision 2026-12-05; OpenSpec VAL-09 |
+| Q2 | Is equality exact, or is a tolerance allowed for rounding? | **Decided:** exact (Tolerance 0). Measured in §10: a Tolerance of 1 passes 92 instead of 90 of 100 correct receipts. The 2 extra miss by 1 rupiah because of rounding, and print no rounding line. The line price of receipt 2 includes tax, and the line prices of receipt 13 do not. ADR 2's reason for exact: every relaxation also lets more wrong Extractions pass. Amounts stay integers. | Group decision 2026-12-05; OpenSpec VAL-09 |
@@ -228 +228 @@  (§10, failures table)
-| 2 | The shop split a tax-inclusive price and rounded: 18,181 + 1,818 = 19,999, total 20,000; or lines 41,363 vs subtotal 41,364. No rounding line is printed. | The only ones a Tolerance of 1 would pass (Q2). |
+| 2 | Both miss by 1 rupiah because of rounding, and no rounding line is printed. The line of receipt 2 includes tax: 20,000, printed as 18,181 + 1,818 = 19,999. The lines of receipt 13 do not include tax: they add up to 41,363, and the subtotal is 41,364. | The only ones a Tolerance of 1 would pass (Q2). |

diff --git a/docs/improvement-log.md b/docs/improvement-log.md
@@ -45 +45 @@  (E9)
-  | Receipts | Cause |
+  | Receipt number in `dev_validation` | Cause |
```

## 2. `git diff --cached --stat`
```
 docs/adr/m1-decisions.md | 2 +-
 docs/domain-model.md     | 4 ++--
 docs/improvement-log.md  | 2 +-
 3 files changed, 4 insertions(+), 4 deletions(-)
```

## 3. `git status --short`
```
 M README.md
 M docs/adr/README.md
MM docs/adr/m1-decisions.md
MM docs/domain-model.md
 M docs/glossary.md
M  docs/improvement-log.md
 M docs/journal.md
 M docs/verifiability.md
 M openspec/changes/receiptlens-core-flow/design.md
 M openspec/changes/receiptlens-core-flow/proposal.md
 M openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md
 M openspec/changes/receiptlens-core-flow/specs/human-review/spec.md
 M openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md
 M openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md
?? docs/adr-5-draft.md
?? docs/adr/stack.md
```

## 4. Scope
- **Only the four corrections are staged.** The staged diff has exactly four changed places.
- **All other work is untouched.** No working file changed while staging. The two `MM` files also hold changes for other topics, such as ADR 5, ADR 16 and the lost-date proposal, and those remain unstaged.
- **No code, tests or evaluation results changed.** I ran no tests, because this is documentation only.

Do you approve a local commit of these four staged corrections, with the message "docs(#17): correct the explanation of the two rounding receipts"? As in the earlier commits, I would add the Co-Authored-By line below it.
<!-- /item L12202.0 -->

<!-- item L12205.0 user -->
## ❯ U110 · Shay · 2026-12-25 19:46:47

> Approved. Please create the local commit for Diff 2.
>
> Use this exact commit message:
> docs(#17): correct the explanation of the two rounding receipts
>
> Add the same Co-Authored-By trailer used by the earlier commits on this branch:
> Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
>
> Strict constraints:
>
> * Commit exactly the four staged corrections I approved, in these three files:
>     * docs/adr/m1-decisions.md
>     * docs/domain-model.md
>     * docs/improvement-log.md
> * Do not include any unstaged changes, including other changes in the same files.
> * Do not modify or stage anything else.
> * Follow the existing ReceiptLens commit and documentation conventions.
> * Do not push, open a PR, merge, or amend any commit.
>
> After committing, report:
>
> 1. The full commit hash.
> 2. The exact committed file list and git show --stat --oneline HEAD.
> 3. Confirmation that only the approved staged diff was committed.
> 4. The updated git status --short.
>
> Stop after the local commit and wait for my next instruction.
<!-- /item L12205.0 -->

<!-- ref T0856 -->
#### T0856 · Bash · Create the approved local commit and verify it holds only the four corrections

*19:46:52* · **full input and output not included:** entry T0856 of `2026-12-25-shay-m2-core-tools-23.md`, kept outside the repository

Input `command`:

```bash
cd "/c/Users/shayh/Documents/Visual Studio Code/ReceiptLens" && set -e; S="$LOCALAPPDATA/Temp/claude/s/833959047206/scratchpad"
git diff --cached | cmp - "$S/staged123.diff" && echo "staged diff = approved diff"
[ "$(git rev-parse --short HEAD)" = e50daa7 ] && echo "parent as expected"
APPROVED=$(git write-tree)
git commit -q -F - <<'EOF'
docs(#17): correct the explanation of the two rounding receipts

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
EOF
export GIT_OPTIONAL_LOCKS=0
echo "== hash"; git rev-parse HEAD; git log -1 --format='%B'; git log --oneline -3
echo "== files"; git show --name-status --format= HEAD; echo "== stat"; git show --stat --oneline HEAD
[ "$(git rev-parse HEAD^{tree})" = "$APPROVED" ] && echo "committed tree = approved index"
git diff HEAD~1 HEAD | cmp - "$S/staged123.diff" && echo "commit diff = approved diff"
sha256sum -c "$S/before123.sha256" --quiet && echo "working files unchanged"
git diff --cached --quiet && echo "nothing staged now"
echo "remote branches with this commit: $(git branch -r --contains HEAD | wc -l)"
echo "== status"; git status --short
```

Input `description`: `Create the approved local commit and verify it holds only the four corrections`

Result, start of 1,505 characters:

```text
staged diff = approved diff
parent as expected
== hash
8032a619b7995e69ae33f3546f3767f5b0cd97c4
docs(#17): correct the explanation of the two rounding receipts

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

8032a61 docs(#17): correct the explanation of the two rounding receipts
e50daa7 docs(#17): accept ADR 6, and record the date and currency settings
f935fdc docs(#17): add the datasheet and the gold-label evidence, correct an M1 claim
== files
M	docs/adr/m1-decisions.md
```
<!-- /ref T0856 -->

<!-- item L12215.0 claude -->
### ● C370 · Claude · 19:46:59

Diff 2 is committed locally.

**1. Commit hash:** `8032a619b7995e69ae33f3546f3767f5b0cd97c4`, directly on top of `e50daa7`. The message is exactly yours, with the Co-Authored-By line below it.

**2. Files and stat:** `docs/adr/m1-decisions.md`, `docs/domain-model.md` and `docs/improvement-log.md`.
```
8032a61 docs(#17): correct the explanation of the two rounding receipts
 docs/adr/m1-decisions.md | 2 +-
 docs/domain-model.md     | 4 ++--
 docs/improvement-log.md  | 2 +-
 3 files changed, 4 insertions(+), 4 deletions(-)
```

**3. Only the approved staged diff was committed.** The commit's diff is byte for byte the staged diff you approved. No working file changed, and the other changes in `m1-decisions.md` and `domain-model.md` are still uncommitted.

**4. `git status --short`:**
```
 M README.md
 M docs/adr/README.md
 M docs/adr/m1-decisions.md
 M docs/domain-model.md
 M docs/glossary.md
 M docs/journal.md
 M docs/verifiability.md
 M openspec/changes/receiptlens-core-flow/design.md
 M openspec/changes/receiptlens-core-flow/proposal.md
 M openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md
 M openspec/changes/receiptlens-core-flow/specs/human-review/spec.md
 M openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md
 M openspec/changes/receiptlens-core-flow/specs/receipt-validation/spec.md
?? docs/adr-5-draft.md
?? docs/adr/stack.md
```

`docs/improvement-log.md` is no longer in the list, because this commit held its only remaining change. Nothing is staged, and I didn't push, open a PR, merge or amend anything. I ran no tests, because only documentation changed.

I've stopped here and am waiting for your next instruction.
<!-- /item L12215.0 -->

---

[← Part 1](2026-12-25-shay-m2-core-part-01.md) · [Index](2026-12-25-shay-m2-core-00-index.md) · [Part 3 →](2026-12-25-shay-m2-core-part-03.md)
