# Spec Delta

## Purpose

Tries to repair a Receipt that does not pass Arithmetic Validation, within fixed limits, and records how strong the evidence for each repair is.

The Repair Loop of the brief is the Repair Attempt: a re-prompt that names the violated rule. Blind Extractions are an additional step, measured as a separate experiment. Repair follows ADR 3 (conflict 6) and leads to one of the two outcomes of ADR 2 (group decision 2026-12-05).

## ADDED Requirements

### Requirement: REP-01 Repair trigger
The system SHALL start repair only when the arithmetic results of a schema-valid Receipt do not make it eligible for Auto-posted. A `not_applicable` result SHALL NOT start repair. Repair SHALL NOT start for a Receipt without a currency (VAL-03).

**Type:** functional.

**Priority:** Must.

#### Scenario: Failing rule
- **WHEN** the Subtotal Rule gives `fail`
- **THEN** repair starts

#### Scenario: No unit prices printed
- **WHEN** the Line Rule gives `not_applicable` and the other rules pass
- **THEN** repair does not start

#### Scenario: No currency
- **WHEN** the first Extraction reads the ambiguous marker `$`, so the Receipt has no currency
- **THEN** no Blind Extraction and no Repair Attempt is made, and no call is consumed from the Repair Limit

#### Scenario: Default Currency
- **WHEN** the receipt prints no Currency Marker, so the Default Currency is used, and the Subtotal Rule gives `fail`
- **THEN** repair starts

### Requirement: REP-02 Repair is bounded
Each Receipt SHALL have exactly one shared Repair Limit. Every Repair Attempt, and every Blind Extraction if adopted, SHALL consume one call from it, and together they SHALL NOT exceed it. The first Extraction SHALL NOT count. There SHALL be no separate Blind Extraction limit. Each step SHALL be possible to switch off, and a Repair Limit of 0 SHALL turn repair off.

**Type:** constraint (course brief).

**Priority:** Must.

#### Scenario: Limit reached
- **GIVEN** an extractor that supports Repair Attempts, and a Repair Limit of 2, with Blind Extractions switched off
- **WHEN** a Receipt still fails after 2 Repair Attempts
- **THEN** no further model call is made for repair and the Posting Policy uses the current Rule Results

#### Scenario: First Extraction is not counted
- **GIVEN** a Repair Limit of 2, and a first Extraction that times out once and succeeds on its second try
- **WHEN** the Receipt fails every rule after every Extraction
- **THEN** at most 2 repair calls are made after the first Extraction, and neither try of the first Extraction is counted

#### Scenario: Shared limit
- **GIVEN** a VLM extractor that supports Repair Attempts, and a Repair Limit of 4, with both steps switched on
- **WHEN** a Receipt still fails after 3 Blind Extractions
- **THEN** it gets at most 1 Repair Attempt

#### Scenario: Repair off
- **GIVEN** a Repair Limit of 0
- **WHEN** a Receipt fails a rule
- **THEN** it reaches the Posting Policy without further Extractions

#### Scenario: Repair Attempts only
- **GIVEN** an extractor that supports Repair Attempts, and a Repair Limit greater than 0, with Blind Extractions switched off
- **WHEN** a Receipt fails a rule
- **THEN** it gets Repair Attempts and no Blind Extraction

#### Scenario: Blind Extractions only
- **GIVEN** the VLM extractor, not the Baseline (REP-03), and a Repair Limit greater than 0, with Repair Attempts switched off
- **WHEN** a Receipt fails a rule
- **THEN** it gets Blind Extractions and no Repair Attempt

### Requirement: REP-03 Blind Extractions come before Repair Attempts
When Blind Extractions are configured, the system SHALL make them before any Repair Attempt. A Blind Extraction SHALL NOT tell the model which rule failed or what it returned before. No Blind Extraction SHALL be made with the Baseline, because it is deterministic and would return the same output.

**Type:** functional.

**Priority:** Should.

#### Scenario: Blind request
- **WHEN** a Blind Extraction is made
- **THEN** its request contains no Rule Result and no earlier extracted value

#### Scenario: Baseline makes no Blind Extraction
- **GIVEN** the configured extractor is the Baseline, with Blind Extractions switched on and a Repair Limit greater than 0
- **WHEN** a Receipt fails a rule
- **THEN** no Blind Extraction is made and no call is consumed from the Repair Limit

### Requirement: REP-04 Candidate Values are read, not calculated
The system SHALL only apply a Candidate Value from Blind Extractions that was read from the image in at least the configured number of Extractions. It SHALL limit the number of Candidate Values per Field. No repair step SHALL apply a calculated value.

**Type:** functional.

**Priority:** Should.

#### Scenario: Value never read
- **WHEN** only a value that appeared in no Extraction would make the rules pass
- **THEN** that value is not applied and may be shown to a Reviewer as calculated

#### Scenario: Not enough agreement
- **WHEN** a value appears in fewer Extractions than configured
- **THEN** it is not used as a Candidate Value

### Requirement: REP-05 A unique single-Field change
From Blind Extractions, the system SHALL apply a change only when exactly one change of one Field makes the Receipt eligible for Auto-posted by its arithmetic results. The choice SHALL be deterministic.

**Type:** functional.

**Priority:** Should.

#### Scenario: One possible change
- **WHEN** exactly one Candidate Value for one line amount makes all needed rules pass
- **THEN** the system applies it

#### Scenario: Several possible changes
- **WHEN** two different single-Field changes would each make the needed rules pass
- **THEN** neither is applied and repair continues with a Repair Attempt, if the limit allows

### Requirement: REP-06 Repair Attempt
A Repair Attempt SHALL give the model the image and one trigger: a violated rule or Unreadable Field. It SHALL NOT give an earlier value, the number that would make the rule pass, or the difference. A round SHALL name each trigger once: Line Rule by line index, Subtotal Rule, Total Rule. After an accepted repair, Arithmetic Validation SHALL run and a new round start. Without a trigger, none SHALL be made.

**Type:** functional.

**Priority:** Must.

#### Scenario: Target is withheld
- **WHEN** a Repair Attempt is made because the subtotal and the line amounts differ
- **THEN** the request names the rule and the Fields involved, and contains neither the required value nor the difference

#### Scenario: Unreadable Field is named
- **WHEN** a Repair Attempt is made because the subtotal is Unreadable and the Subtotal Rule is `uncheckable`
- **THEN** the request names the subtotal and contains no extracted value

#### Scenario: Several rules are violated
- **WHEN** a Repair Attempt is made, no Field is Unreadable, and the Line Rule for one line, the Subtotal Rule and the Total Rule give `fail`
- **THEN** the request names the Line Rule and that line

#### Scenario: Several lines fail the Line Rule
- **WHEN** a Repair Attempt is made, no Field is Unreadable, and the lines with index 1 and 3 fail the Line Rule
- **THEN** the request names the line with index 1

#### Scenario: Validation before the next trigger
- **GIVEN** the Line Rule and the Subtotal Rule gave `fail`
- **WHEN** a repair is accepted and Arithmetic Validation then gives `pass` for both rules
- **THEN** no Repair Attempt names the Subtotal Rule because of its earlier result

#### Scenario: Same trigger fails again
- **GIVEN** the Line Rule for one line and the Subtotal Rule give `fail`, and the Repair Limit is not used up
- **WHEN** a Repair Attempt that names the Line Rule fails or is not accepted (REP-15)
- **THEN** the next Repair Attempt names the Subtotal Rule
- **AND** if that one is not accepted either, a new round starts and the Line Rule is named again, if the Repair Limit permits

#### Scenario: No trigger
- **WHEN** a Receipt is not eligible for Auto-posted by its arithmetic results, but no rule is violated and no Unreadable Field can be named (REP-14)
- **THEN** no Repair Attempt is made, no call is consumed from the Repair Limit, and the Posting Policy uses the current Rule Results

#### Scenario: Extractor without Repair Attempts
- **GIVEN** the configured extractor is the Baseline, which does not support Repair Attempts
- **WHEN** a Receipt fails a rule
- **THEN** no Repair Attempt is made, and the Posting Policy uses the current Rule Results

### Requirement: REP-07 Changes are found deterministically
The system SHALL determine what a repair changed by comparing it with the first Extraction, and SHALL NOT rely on the model's description of the change.

**Type:** constraint (model output is untrusted, AGENTS.md).

**Priority:** Must.

#### Scenario: Unreported change
- **WHEN** a Repair Attempt also changes a tax Amount
- **THEN** the change is recorded even if the model does not mention it

### Requirement: REP-08 Evidence of a repair
The system SHALL classify every repair that makes the needed rules pass by the evidence for what it changed, whichever step produced the new value: `non_posted_field`, `two_rules`, `one_rule`, `several_fields` or `risky`. If several apply, the strictest SHALL be used, in the order `risky`, `several_fields`, `one_rule`, `two_rules`, `non_posted_field`. A repair that fits none of the others SHALL be `risky`.

**Type:** functional.

**Priority:** Must.

#### Scenario: Quantity only
- **WHEN** a repair changes only a quantity or unit price and the Subtotal Rule and Total Rule results are unchanged
- **THEN** it is classified `non_posted_field`

#### Scenario: Two independent rules
- **WHEN** a Candidate Value changes a line amount and then both the Line Rule for that line and the Subtotal Rule give `pass`
- **THEN** it is classified `two_rules` with source `blind_extraction`

#### Scenario: Subtotal change
- **WHEN** a Candidate Value changes the subtotal and then both the Subtotal Rule and the Total Rule give `pass`
- **THEN** it is classified `two_rules`

#### Scenario: Repair Attempt supported by two rules
- **WHEN** a Repair Attempt changes only the subtotal and then both the Subtotal Rule and the Total Rule give `pass`
- **THEN** it is classified `two_rules` with source `repair_attempt`

#### Scenario: One rule
- **WHEN** a repair changes the tax Amount and only the Total Rule supports it
- **THEN** it is classified `one_rule`

#### Scenario: Several Amounts changed
- **WHEN** a repair changes more than one Amount Field
- **THEN** it is classified `several_fields`

#### Scenario: Amount and quantity changed
- **WHEN** a repair changes one line amount together with a quantity
- **THEN** it is classified `several_fields`

#### Scenario: Unit price and quantity changed
- **WHEN** a repair changes a unit price together with a quantity
- **THEN** it is classified `several_fields`, because a unit price is an Amount

#### Scenario: Evidence removed or total changed
- **WHEN** a repair changes the total, or changes an Unreadable Field to Not Printed
- **THEN** it is classified `risky` (a repair that removes a line or changes a read Field to Not Printed is not accepted, REP-15)

#### Scenario: Voided status changed
- **WHEN** a repair makes a line a Voided Line Item, or makes a Voided Line Item a normal line
- **THEN** it is classified `risky`

#### Scenario: Line Items recovered
- **GIVEN** the Line Items were Unreadable as a whole in the first Extraction
- **WHEN** a repair reads them and the needed rules pass
- **THEN** it is classified `risky`

#### Scenario: No other classification fits
- **WHEN** a repair changes only a quantity, and the result of the Total Rule changes with it, for example on a receipt without a printed subtotal
- **THEN** it is classified `risky`

### Requirement: REP-09 Repair source
The system SHALL record the repair source of every repair: `blind_extraction` or `repair_attempt`. The source SHALL NOT change the repair classification or the Posting Policy decision.

**Type:** functional.

**Priority:** Must.

#### Scenario: Same evidence, different source
- **WHEN** one Receipt is repaired by a Blind Extraction and another by a Repair Attempt, and both repairs are classified `two_rules`
- **THEN** both are eligible for Auto-posted, and their stored repair sources differ

### Requirement: REP-10 Every attempt is kept
The system SHALL store every Blind Extraction and Repair Attempt with its output, Rule Results, model, prompt version, tokens, cost and the change applied.

**Type:** quality attribute (auditability, measurability).

**Priority:** Must.

#### Scenario: Measure the Repair Loop
- **WHEN** an evaluation runs with repair off, with Repair Attempts only, with Blind Extractions only, and with both steps
- **THEN** total exact match, Auto-post Precision, Auto-post Coverage, tokens and cost can be reported for each, and Auto-post Precision can be broken down by repair source and repair classification

### Requirement: REP-11 The repair count survives restarts
The count of Blind Extractions and Repair Attempts SHALL hold for the Receipt across processing restarts. A repair call that was started SHALL count even if processing stopped before its result was saved, and processing the Receipt again SHALL NOT reset the count.

**Type:** constraint (course brief: bounded budget).

**Priority:** Must.

#### Scenario: Processing restarts during repair
- **GIVEN** a Repair Limit of 4, and a Receipt whose processing stopped after 3 repair calls were started
- **WHEN** the Receipt is processed again
- **THEN** at most 1 more repair call is made for it, and the first Extraction is not counted

### Requirement: REP-12 Every repair call counts
Every Repair Attempt and Blind Extraction, including a repeat, SHALL consume one Repair Limit call, even after an error, timeout or schema failure. First Extraction tries SHALL NOT. A failed repair call SHALL leave the current result and Rule Results unchanged. Its Fields SHALL NOT be used, and alone it SHALL NOT give a review reason or fail the Delivery Attempt.

**Type:** constraint (course brief: bounded budget).

**Priority:** Must.

#### Scenario: Failed repair calls still count
- **GIVEN** a Repair Limit of 2, with Blind Extractions switched off
- **WHEN** the first Repair Attempt times out and the second fails schema validation
- **THEN** no further repair call is made, both calls are stored, and no Field from either is used
- **AND** the Posting Policy uses the Rule Results from before the two calls, and the Receipt carries neither `extraction_failed` nor `schema_invalid`

#### Scenario: Further repair call after a failure
- **GIVEN** a Repair Limit of 2, with Blind Extractions switched off
- **WHEN** the first Repair Attempt fails schema validation
- **THEN** its typed failure `schema_invalid` is stored, the current extraction result is unchanged, and at most 1 more repair call may be made

#### Scenario: Unapplied Extraction does not become the result
- **GIVEN** the VLM extractor, a Repair Limit of at least 2 with Blind Extractions switched on, and a schema-valid Blind Extraction that led to no applied change
- **WHEN** the next repair call times out
- **THEN** the current extraction result and Rule Results are still the ones from before the Blind Extraction

### Requirement: REP-13 The Repair Loop stops early after a permanent error
After a repair call fails with an error that permits no Retry, even if it permits Fallback, the Repair Loop SHALL make no further repair call.

**Type:** functional.

**Priority:** Must.

#### Scenario: Permanent error during repair
- **GIVEN** a Repair Limit that is not used up
- **WHEN** a repair call fails with an error that permits no Retry, such as a rejected API key or an unsupported model
- **THEN** the call is stored and counts against the Repair Limit, and no further repair call is made
- **AND** the current extraction result and Rule Results are unchanged, the Posting Policy decides from them, and the failure alone gives no review reason (REP-12)

### Requirement: REP-14 Unreadable Fields as triggers
An Unreadable Field SHALL take the place of the rule it blocks. If several block one rule, the order SHALL be:

- Subtotal Rule: Line Items, line amounts by index, subtotal, tax, service charge
- Total Rule: subtotal (Line Items if none is printed), discount, tax, service charge, Other Charge, Printed Rounding, total

An Unreadable quantity, unit price or line discount SHALL NOT be named.

**Type:** functional.

**Priority:** Must.

#### Scenario: Unreadable Field before a later rule
- **WHEN** a Repair Attempt is made, the subtotal is Unreadable so that the Subtotal Rule is `uncheckable`, and the Total Rule gives `fail`
- **THEN** the request names the subtotal

#### Scenario: Violated rule before an Unreadable Field
- **WHEN** a Repair Attempt is made, the Line Rule for one line gives `fail`, and the subtotal is Unreadable
- **THEN** the request names the Line Rule and that line

#### Scenario: Several Unreadable Fields block one rule
- **WHEN** a Repair Attempt is made, no rule is violated, and the subtotal and the tax are Unreadable
- **THEN** the request names the subtotal

#### Scenario: Unreadable line discount
- **WHEN** repair starts for another reason and a line discount is Unreadable
- **THEN** no Repair Attempt names the line discount

### Requirement: REP-15 Acceptance of a Repair Attempt
A Repair Attempt SHALL be accepted only if its output is schema-valid, its trigger is resolved, every rule that gave `pass` still does, and every read Field is still read. One that adds or removes a Line Item SHALL NOT be accepted. The comparison SHALL be with the current extraction result, which SHALL stay unchanged if the Repair Attempt is not accepted.

**Type:** functional.

**Priority:** Must.

#### Scenario: Unreadable Field is read
- **WHEN** a Repair Attempt names the Unreadable subtotal, reads it, meets the other conditions, and the Subtotal Rule still does not give `pass`
- **THEN** its trigger is resolved and it is accepted

#### Scenario: Rule no longer passes
- **WHEN** a Repair Attempt resolves its trigger, but a rule changes from `pass` to `fail`, `uncheckable` or `not_applicable`
- **THEN** it is not accepted, and its call still counts against the Repair Limit (REP-12)

#### Scenario: Read Field changed to Not Printed
- **WHEN** a Repair Attempt makes the needed rules pass by changing a read tax Amount to Not Printed
- **THEN** it is not accepted, and the tax Amount keeps its value

#### Scenario: Line Items were Unreadable as a whole
- **WHEN** a Repair Attempt reads Line Items that were Unreadable as a whole
- **THEN** they do not count as added Line Items

#### Scenario: Two accepted Repair Attempts
- **WHEN** a second Repair Attempt is made after an accepted one
- **THEN** its acceptance is decided against the result of the first one, and the Repair Classification compares with the first Extraction (REP-07)

### Requirement: REP-16 What a repair may change
Fields used by Arithmetic Validation SHALL be compared by normalised value. If it is equal, the first Extraction's text SHALL be kept; an ambiguous value SHALL NOT count as equal. Other Fields SHALL keep the first Extraction's value. No value SHALL be applied from a repair call whose currency differs from the first Extraction or becomes ambiguous.

**Type:** functional.

**Priority:** Must.

#### Scenario: Same value, different text
- **WHEN** a Repair Attempt corrects only the subtotal, writes the unchanged total as `38,500` instead of `38.500`, and the Subtotal Rule and Total Rule then give `pass`
- **THEN** the total does not count as changed and keeps the text `38.500`, and the repair is classified `two_rules`

#### Scenario: Different text outside the arithmetic
- **WHEN** a Repair Attempt corrects the subtotal and also returns another Merchant name, receipt date, description or sub-item flag
- **THEN** the values of the first Extraction are kept, the repair is classified by the subtotal alone, and the full output is still stored (REP-10)

#### Scenario: Different currency
- **GIVEN** the first Extraction found no Currency Marker, so the Default Currency IDR is used
- **WHEN** a Repair Attempt or a Blind Extraction reads the marker `$`
- **THEN** none of its values is applied, and none counts as a Candidate Value

#### Scenario: Candidate Values with different text
- **GIVEN** a Candidate Value must appear in at least 2 Extractions
- **WHEN** one Blind Extraction reads a line amount as `18.500` and another reads it as `18,500`, with a different description for that line
- **THEN** both count as the same Candidate Value (REP-04)
