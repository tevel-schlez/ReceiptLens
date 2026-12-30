# ADR 9: Provider, model and fallback

| Field | Value |
| --- | --- |
| Status | **Proposed. Not decided.** Everything below is a recommendation unless [Approved team decisions](#approved-team-decisions) lists it |
| Date | Question 2026-12-02 (M1 register, proposed by Roni). Proposal prepared 2026-12-30 |
| Owner | Tevel Schlezinger ([#18](https://github.com/tevel-schlez/ReceiptLens/issues/18)) |
| Deciders | Whole team |
| Prepared by | Claude Code, from the provider documentation of 2026-12-30. Claude Code is made by Anthropic, the provider of one finalist, so check that comparison with extra care |
| Related | [ADR 7](0007-dataset-split-and-thresholds.md), [ADR 10](0010-repair-limit.md), [ADR 14](0014-image-retention-and-privacy.md), [ADR 17](0017-shared-extractor-interface.md), EXT-06, EXT-08 to EXT-10, [experiment plan](../../eval/experiments/adr-0009/README.md) |

Terms follow [glossary.md](../glossary.md).

**Postponed on 2026-12-30.** The decision waits for three things: the answer of the course staff on the ID of Gemini 3.1 Flash-Lite, a check of the student credits, and the approval of the team. The comparison below is finished and is kept as it is. The [tools for the experiment](../../eval/experiments/README.md) are ready, and refuse to start until the chosen model is recorded in ADR 14.

## Question

Which provider and model make the First Extraction, and which model, if any, is the Fallback?

## Approved team decisions

These were decided earlier and limit the choice. This ADR does not change them.

- The choice is made on `dev_validation` (ADR 7).
- Receipt data goes only to a provider and model that ADR 14 records, with terms that exclude training on inputs and state the retention (EXT-09, ADR 14).
- Changing the provider or model is a configuration change (EXT-06).

The course requires a dated model snapshot, not an alias (M2, rule 4). The evaluation contract sets temperature 0.0, a mean cost of at most 0.02 USD per Receipt, and a 95th percentile latency of at most 30 s. It is frozen as version 1.0.0 (tag `m2-contract`).

**Nothing about the provider, the model or the Fallback is approved.**

## Recommendation (not approved)

1. **Finalists:** compare `gpt-5.4-mini-2026-03-17` (OpenAI) and `claude-haiku-4-5-20251001` (Anthropic) with the [prepared experiment](../../eval/experiments/adr-0009/README.md), and choose by its decision rule.
2. **Fallback:** the other finalist, if it is not excluded by that rule. It is at another provider, so one outage does not stop both. Fallback stays off in evaluation runs.
3. **Until the run,** no finalist is preferred. There is no measurement of either model on our receipts.

## Candidates

Checked in the official documentation on 2026-12-30.

| | GPT-5.4 mini | Claude Haiku 4.5 | Mistral Small 4 |
| --- | --- | --- | --- |
| Model ID | `gpt-5.4-mini-2026-03-17` | `claude-haiku-4-5-20251001` | `mistral-small-2603` |
| Dated version | Yes | Yes | Yes, year and month |
| Image input | Yes | Yes | Yes |
| Structured output | Yes | Yes, with a limit of 16 union types that our schema may exceed | Yes |
| DSPy 3.5.1, as installed | Works without a new dependency | Works without a new dependency | **No.** Needs LiteLLM, or a provider that we register in code |
| Temperature 0 | Documented for GPT-5.4 at reasoning effort `none`, the default of the mini model. Not stated for the mini model itself | Yes, with API version `2023-06-01`, which DSPy sends. Removed in version `2026-10-21` | Not stated on the model page |
| Price per million tokens, input / output | $0.75 / $4.50 | $1.00 / $5.00 | $0.15 / $0.60 |
| Estimated cost per Receipt, one call | $0.008 to $0.015 | $0.009 to $0.016 | Not estimated |
| Trains on API inputs | No, unless we opt in | No (commercial terms) | Possible until an administrator opts out |
| Retention | Abuse logs up to 30 days. The Responses API would also store the response for 30 days, but our requests send `store: false` | Deleted within 30 days. Up to 2 years if flagged as a violation of the usage policy | 30 days for abuse monitoring |
| End of life | None announced | Legacy. Its guaranteed period ended on 2026-10-15. No date is set, and at least 60 days' notice is promised | None announced |
| Latency | Not published. Measured in the experiment | Not published. Measured in the experiment | Not published |
| **Result** | **Finalist** | **Finalist** | Not a finalist |

"DSPy" was checked offline: the request that our extractor builds was captured on a local fake server. Both finalists get the image, the JSON schema and temperature 0. Whether the providers accept these requests is not known before the smoke test.

**Main risk of a finalist:** Anthropic may reject our output schema, and may retire Haiku 4.5 during the project. The smoke test settles the first.

## Alternatives considered

| Alternative | Why it is not recommended |
| --- | --- |
| Mistral Small 4 | About five times cheaper on input, but it needs a new dependency or our own provider code, and an opt-out from training. **It would win** if both finalists miss the cost budget once repair is on. |
| Claude Haiku 5.5 ($0.10 / $0.50) | Newer and about ten times cheaper. It rejects temperature 0, and its ID has no date, although Anthropic states that every ID is a pinned snapshot. **It would win** if the team accepts such an ID and changes the temperature in the contract. |
| GPT-6 Luna ($0.10 / $0.50), GPT-6.1 Terra ($1 / $5) | OpenAI lists no dated snapshot for either, and both reason by default. |
| Google Gemini, free or paid | No dated ID, and the free tier trains on inputs. See [Gemini as a zero-cost option](#gemini-as-a-zero-cost-option). |
| GPT-4.1 mini, GPT-4o mini | Dated, but shut down on 2027-01-14. |
| Claude Sonnet 5.6 ($2 / $10) | About twice the price of the finalists, so little of the cost budget is left for repair. It has the same ID and temperature limits as Haiku 5.5. |
| Choose now, without a run | The issue asks for the `dev` measurement that decides, and public benchmarks do not cover our schema or Indonesian receipts. |

## Gemini as a zero-cost option

Checked on 2026-12-30, because the project should avoid personal expenses. **Result: under the current rules, Gemini cannot replace a finalist, because no Gemini model has a dated ID.** If the course staff accept its ID, Gemini 3.1 Flash-Lite on the paid tier becomes the cheapest suitable model.

| | Gemini 3.5 Flash-Lite | Gemini 3.1 Flash-Lite |
| --- | --- | --- |
| Model ID | `gemini-3.5-flash-lite` | `gemini-3.1-flash-lite` |
| Free API tier, with image input | Yes | Yes |
| **Dated version** | **No** | **No** |
| Temperature 0 | **No.** The value is ignored | Yes. Google documents 0.0 to 2.0 |
| Structured output | Yes. Very complex schemas can be rejected | Same |
| DSPy 3.5.1, as installed | The request is built with the image, the schema and temperature 0, without a new dependency | Same |
| Price if paid, input / output | $0.30 / $2.50, about $0.004 per Receipt | $0.25 / $1.50, about $0.0025 per Receipt |
| Earliest shutdown | None announced | 2027-05-07 |

Gemini 3.6 Flash, 3.8 Flash, Hydrogen and Helium also have a free tier. They have no dated ID either. Google deprecates the temperature for all of them except Helium, where this was not checked.

**What blocks it**

1. **No dated snapshot (M2, rule 4), free or paid.** Google says that stable models "usually don't change". It routes requests for some deprecated models to a newer model, so a later run could use another model under the same ID.
2. **The free tier trains on inputs.** Google uses the images and answers to improve its products, and human reviewers may read them. EXT-09 and ADR 14 forbid this for every Receipt, so also for CORD v2. The exception for the EEA, Switzerland and the UK does not name Israel. The paid tier does not train on inputs.
3. **The free quota is probably too small for the deadline.** Google shows the quota only in the account. Users report about 500 requests a day for Flash-Lite and 20 for Flash. The planned runs need about 1,450 requests, and up to 2,600, so 3 to 6 days with Flash-Lite. A rate limit also counts as a failed Extraction, because the experiments make one try.

Retention is not a blocker: Google keeps prompts and answers for 55 days for abuse monitoring.

**Developer credits of Google AI Pro**

A team member has a student subscription. Google gives AI Pro subscribers $10 a month in developer credits, which can pay for the Gemini API.

| Question | Answer |
| --- | --- |
| Does the student plan qualify? | **Probably, not confirmed.** Google promises the credits to AI Pro subscribers and names no exception for students. The student page lists what student plans lack, and the credits are not on that list. The free student plan outside the United States is now Google AI *Plus*, which has no such credits. The member's [benefits page](https://developers.google.com/profile/help/benefits) shows what the account gets |
| How is it activated? | The member joins the Google Developer Program with the same account, opens the benefits page, and applies the credit to a Cloud Billing account that has a payment method. The Google Cloud project with the API key has to use that billing account |
| Is it free of charge? | **Not completely.** New accounts are on the Prepay plan. They have to buy credits first, usually for $5, and Google may ask for more. This is not refundable. The developer credits are then used first, and stop if the prepaid balance reaches 0 |
| Do the privacy terms of the paid tier apply? | **Yes,** if the project has an active billing account. The terms depend on that and not on who pays. A billing account that is still in the Google Cloud free trial stays on the free tier, where Google trains on the inputs |
| Do the costs fit? | **Yes, with Gemini 3.1 Flash-Lite.** All planned runs need about 1,450 calls: about $3.60, or $7.20 with long answers. If every Receipt used the whole Repair Limit, it would be about $13, which needs the $5 as well. Gemini 3.5 Flash-Lite would cost about $5.40 to $11.20 |

Credits start when they are first claimed, and are not granted for earlier months. In a new project Google also keeps the project's own logs for up to 55 days by default. They can be switched off, and must not be shared with Google as a dataset.

**Dated ID:** none is available. The last dated Gemini models with image input, such as `gemini-2.5-flash-lite-preview-09-2025`, were shut down by 2026-03-31. For `gemini-3.1-flash-lite`, Google publishes a release date (2026-05-07) and support for at least 12 months, and no routing to another model is announced. Our runs would also record the date, the ID and the model that the provider reports. This is an argument for the course staff, not proof that the model does not change.

**Other credits:** the $300 free trial cannot pay for the Gemini API in AI Studio. Google Cloud teaching credits are available in Israel, but are applied for per course. Research credits are not for students below the PhD level.

**What would make Gemini possible**

1. The course staff confirm in writing that `gemini-3.1-flash-lite` satisfies rule 4. The condition on dated IDs in the evaluation contract then has to be reworded **before** the tag `m2-contract`.
2. The member's benefits page shows the $10 credit, and someone accepts the prepayment.
3. The team approves this row for ADR 14, for CORD v2 only:

| Provider | Model | Trains on inputs | How long the provider keeps inputs | Source of the terms |
| --- | --- | --- | --- | --- |
| Google | `gemini/gemini-3.1-flash-lite` | No, on the paid tier only | 55 days for abuse monitoring. The project's own logs: switched off | [Terms](https://aistudio.google.com/docs/terms), [abuse monitoring](https://aistudio.google.com/docs/usage-policies) |

Its [configuration](../../eval/experiments/adr-0009/gemini-3.1-flash-lite.json) is ready, with the same settings as the two finalists.

**Recommendation then:** measure Gemini 3.1 Flash-Lite first, against the Baseline. If it passes the gates of the experiment, choose it and do not pay for the two finalists. If it fails, the finalists remain. Gemini 3.5 Flash-Lite is not suitable, because it ignores temperature 0.

## When to switch (proposed)

- The provider announces the retirement of the chosen model, or changes its training or retention terms.
- On a full `dev` run, the mean cost exceeds 0.02 USD or the 95th percentile latency exceeds 30 s, with the chosen Repair Limit.
- Another recorded model is better in a paired `dev` run, by the same decision rule.
- The team accepts undated IDs or drops temperature 0. The newer and cheaper models, and Gemini, then have to be compared.

## Proposed rows for ADR 14

Not added to ADR 14. Roni owns it, and the whole team approves the terms.

| Provider | Model | Trains on inputs | How long the provider keeps inputs | Source of the terms |
| --- | --- | --- | --- | --- |
| OpenAI | `openai/gpt-5.4-mini-2026-03-17` | No | Abuse monitoring logs up to 30 days, longer if the law or the protection from harm requires it. An image flagged as possible child abuse material is kept for review. No further storage, because our requests send `store: false` | [Your data](https://developers.openai.com/api/docs/guides/your-data) |
| Anthropic | `anthropic/claude-haiku-4-5-20251001` | No | Deleted within 30 days. Up to 2 years if flagged as a violation of the usage policy | [Retention](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data), [Commercial terms](https://www.anthropic.com/legal/commercial-terms) |

**Two conflicts with ADR 14 to settle**

1. ADR 14 adds a row "when ADR 9 chooses a provider and model". The experiment that makes the choice needs both rows before it, as rows for evaluation only. The row of the model that is not chosen is removed afterwards, unless it becomes the Fallback.
2. ADR 14 says that redaction is reconsidered "when a provider's recorded terms allow it to keep inputs". Both finalists keep inputs for up to 30 days by default, and so does Mistral. Google keeps them for 55 days. Recording either one meets that condition. For this experiment the risk is low, because CORD v2 is a public dataset. Real users' receipts need a separate decision.

The approval also covers [optimize.py](../../eval/optimize.py). To improve the instructions, it sends a few receipts of the optimizer slice with their labelled totals in one request. EXT-08 forbids this for a request made for a Receipt, and the pipeline never does it.

## Approvals needed before the experiment

| # | Decision | Who | Recommendation |
| --- | --- | --- | --- |
| 1 | The two finalists, and the decision rule of the experiment | Whole team | Approve |
| 2 | Recording both in ADR 14 before the choice, for the evaluation on CORD v2, without redaction although both keep inputs for up to 30 days | Whole team; Roni for ADR 14 | Approve for CORD v2 only |
| 3 | Two API keys, and a proposed budget for all M2 runs of the VLM, not approved yet: 30 USD, of which this experiment needs about 2 to 4 USD ([estimate](../../eval/experiments/README.md)) | Whole team | Approve |
| 4 | Freezing the contract and setting the tag `m2-contract`, with temperature 0.0 kept | Aviel | Before the first run |

## Decision

*Empty until the team decides after the run. Record here: the chosen model, the Fallback, the date, who approved, and the link to the run. If the team departs from the recommendation, add: "The agent proposed X; we chose Y because Z."*

## Consequences, if the recommendation is accepted

- The judge has to use another model than the chosen one, or its ADR explains why not (M2, document 26).
- The categorizer needs its own recorded model, or uses the same one (EXT-09).
- ADR 10 is measured on the chosen model.
- The provider-specific part of the [Retry and Fallback Policy](../retry-fallback-policy.md) can be completed.

## Sources

Read on 2026-12-30.

- **OpenAI:** [GPT-5.4 mini](https://developers.openai.com/api/docs/models/gpt-5.4-mini), [parameters of GPT-5.4](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.4), [image tokens](https://developers.openai.com/api/docs/guides/images-vision), [data](https://developers.openai.com/api/docs/guides/your-data), [deprecations](https://developers.openai.com/api/docs/deprecations), [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna), [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra)
- **Anthropic:** [Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview), [models](https://platform.claude.com/docs/en/models/overview), [limits of structured output](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/earlier-models), [image tokens](https://platform.claude.com/docs/en/build-with-claude/vision), [deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations), [retention](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)
- **Mistral** (retention and training from search results of these pages): [Small 4](https://docs.mistral.ai/models/mistral-small-4-0-26-03), [training opt-out](https://help.mistral.ai/en/articles/455207-can-i-opt-out-of-my-input-or-output-data-being-used-for-training), [privacy policy](https://legal.mistral.ai/terms/privacy-policy/)
- **Google:** [models and version names](https://aistudio.google.com/docs/models), [Gemini 3.5 Flash-Lite](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite), [prices and free tier](https://aistudio.google.com/docs/pricing), [quotas](https://aistudio.google.com/docs/rate-limits), [terms](https://aistudio.google.com/docs/terms), [retention](https://aistudio.google.com/docs/usage-policies), [deprecations and routing](https://aistudio.google.com/docs/deprecations), [temperature](https://aistudio.google.com/docs/whats-new-gemini-3.6#api-changes-and-parameter-updates), [structured output](https://aistudio.google.com/docs/structured-output), [developer credits](https://developers.google.com/profile/help/benefits), [student plans](https://support.google.com/googleone/answer/17422238?hl=en), [billing and prepayment](https://aistudio.google.com/docs/billing), [logs](https://aistudio.google.com/docs/logs-policy), [temperature of 3.1 Flash-Lite](https://docs.cloud.google.com/gemini/platform/models/gemini/3-1-flash-lite), [free trial](https://docs.cloud.google.com/free/docs/free-cloud-features), [teaching credits](https://support.google.com/google-cloud-higher-ed/answer/10723190?hl=en), [research credits](https://support.google.com/google-cloud-higher-ed/answer/10324705?hl=en)
- **Free quotas of Gemini, reported by users and not by Google:** [measurement](https://dev.to/romeroyang/geminis-free-tier-measured-20-requests-a-day-and-google-no-longer-publishes-the-number-4gf2), [readings from AI Studio](https://github.com/mnfst/awesome-free-llm-apis/pull/176)

## Related records

- [ADR 17](0017-shared-extractor-interface.md): the Extractor interface that providers implement, with open questions 6 (the Baseline as Fallback, Fallback during repair) and 7.
