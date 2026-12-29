# M2 first versions

How the first version of each part was written, what the agent criticised, and what changed. Each member adds their own section.

## Signatures and Retry & Fallback Policy (Tevel, [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18))

Tevel wrote the first versions, with some AI assistance. Claude Code gave the critiques and wrote the revised text, following Tevel's decisions.

| Item | First version | Critique delivered | Revised version |
| --- | --- | --- | --- |
| Extraction Signature | [`5f87223`](https://github.com/tevel-schlez/ReceiptLens/commit/5f8722396b782ec3f05d7d8506bf4de9c4587911), 13:12:00 | 13:10:49 | [`c4f9aaa`](https://github.com/tevel-schlez/ReceiptLens/commit/c4f9aaa714ea7a77319e5901b94627ded7e7b9af), 13:18:19 |
| Repair Signature | [`5325255`](https://github.com/tevel-schlez/ReceiptLens/commit/53252554f0c45f5fe1d7885892df314abb954acf), 13:46:13 | 13:45:54 | [`ef99634`](https://github.com/tevel-schlez/ReceiptLens/commit/ef9963444060d5a9aaed263e89aea979e753224f), 13:51:37 |
| Retry & Fallback Policy | [`66415be`](https://github.com/tevel-schlez/ReceiptLens/commit/66415be9bc8bd33134b143590302315f575a45da), 14:47:18 | 14:56:13 (first report) | [`18b7b97`](https://github.com/tevel-schlez/ReceiptLens/commit/18b7b97dace86c11d23198b6e1e53efa6b85088b), 17:10:23 |

All times are on 2026-12-29 (+02:00).

**Signatures:** The commit messages say "before review", but both commits were created after the reviews were delivered. Their contents match the versions submitted for review.

**Policy:** the partial draft was committed before Claude Code worked on it.

### Extraction Signature

**First version:** takes only the image and returns `RawExtraction`. It says to copy the text as printed, and not to infer, guess or convert.

**Critique:** the structure is right, but the instructions are too thin.

- Major: they do not require every Field, forbid calculating a value, define the three states, cover Line Items, explain ambiguous Fields, or treat receipt text as untrusted.
- Major: pyright gives 4 errors.
- Minor: the currency marker rule is incomplete, and there are typos.

**Decision:** Tevel asked for a suggested fix and approved it as written. No finding was rejected.

**Changes:** the instructions now cover every point above, and the file passes pyright.

### Repair Signature

**First version:** takes the image and the `RepairTrigger`. It asks for a complete extraction, uses the trigger only to guide attention, and says not to force arithmetic consistency.

**Critique:**

- Blocking: `raw_extraction` is an `InputField`, so the call returns nothing and could carry earlier values (REP-06).
- Major: calculating a value is not forbidden, and "Repair the faulty field" assumes that a Field is wrong.
- Major: the copying, state, Line Item and Field rules are missing, and the trigger is not explained.
- Major: the two Signatures can drift apart.
- Minor: some wording assumes earlier values, and there are typos and repetition.
- Suggestion: add offline tests.

**Decision:** Tevel approved all findings, and chose one shared constant for the common rules, as the agent recommended.

**Changes:** `raw_extraction` is an `OutputField` (changed by Tevel). The instructions were rewritten, both Signatures use the shared rules, and offline tests were added.

### Retry & Fallback Policy

**First version:** a partial draft with the purpose, the configuration table and the failure classification. The other sections hold only headings and guiding questions.

**Critique:** there was no separate review. Tevel asked Claude Code to complete the draft from Tevel's decisions, and its reports raised the points below.

| Point raised | Tevel's decision |
| --- | --- |
| The attempt limits also count repair calls, against Tevel's own decision | Repair calls are excluded |
| `max_attempts` is already used in ADR 11 for Delivery Attempts | Renamed to `max_extraction_attempts` and `max_primary_attempts`; after Shay's review, to `max_extraction_tries` and `max_primary_tries` |
| Where the policy runs is open | A separate component around a single-call Extractor, as the agent recommended |
| The handling of permanent errors, unclassified errors and a wrong API key is open | Classified per failure. The last two give neither Retry nor Fallback |
| The handling of a wait longer than allowed is open | No retry; consider an eligible fallback |
| Backoff growth and jitter are open | Growth factor of 2, no jitter |
| EXT-04 does not cover early termination | EXT-04 changed, pending team approval and Roni's review |

**Changes:** the [policy](retry-fallback-policy.md) was completed according to these decisions. It is proposed, pending team approval.
