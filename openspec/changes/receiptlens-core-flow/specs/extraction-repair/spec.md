# Spec Delta

## Purpose

Tries to repair a Receipt that does not pass Arithmetic Validation, within fixed limits, and records how strong the evidence for each repair is.

## ADDED Requirements

### Requirement: Repair trigger
The system SHALL start repair only when the arithmetic outcome of a schema-valid Receipt is not Auto-posted. A `not_applicable` result SHALL NOT start repair.

#### Scenario: Failing rule
- **WHEN** the Subtotal Rule gives `fail`
- **THEN** repair starts

#### Scenario: No unit prices printed
- **WHEN** the Line Rule gives `not_applicable` and the other rules pass
- **THEN** repair does not start

### Requirement: Repair is bounded
The system SHALL NOT exceed the configured number of Blind Extractions or the Repair Limit for one Receipt. Setting both to 0 SHALL turn repair off.

#### Scenario: Limit reached
- **WHEN** the Repair Limit is reached and the arithmetic outcome is unchanged
- **THEN** no further model call is made for repair and the Posting Policy uses the current Rule Results

#### Scenario: Repair off
- **WHEN** both limits are 0
- **THEN** a failing Receipt reaches the Posting Policy without further Extractions

### Requirement: Blind Extractions come first
The system SHALL make Blind Extractions before any Repair Attempt. A Blind Extraction SHALL NOT tell the model which rule failed or what it returned before.

#### Scenario: Blind request
- **WHEN** a Blind Extraction is made
- **THEN** its request contains no Rule Result and no earlier extracted value

### Requirement: Candidate Values are read, not calculated
The system SHALL only apply a Candidate Value that was read from the image in at least the configured number of Extractions. It SHALL limit the number of Candidate Values per Field, and SHALL NOT apply a calculated value.

#### Scenario: Value never read
- **WHEN** only a value that appeared in no Extraction would make the rules pass
- **THEN** that value is not applied and may be shown to a Reviewer as calculated

#### Scenario: Not enough agreement
- **WHEN** a value appears in fewer Extractions than configured
- **THEN** it is not used as a Candidate Value

### Requirement: A unique single-Field fix
From Blind Extractions, the system SHALL apply a fix only when exactly one change of one Field makes the arithmetic outcome Auto-posted. The choice SHALL be deterministic.

#### Scenario: One fix
- **WHEN** exactly one Candidate Value for one line amount makes all needed rules pass
- **THEN** the system applies it

#### Scenario: Several fixes
- **WHEN** two different single-Field changes would each make the needed rules pass
- **THEN** neither is applied and repair continues with a Repair Attempt, if the limit allows

### Requirement: Repair Attempt
A Repair Attempt SHALL give the model the image and the violated rule, or the Unreadable Field, and SHALL NOT state the number that would make the rule pass.

#### Scenario: Target is withheld
- **WHEN** a Repair Attempt is made because the subtotal and the line amounts differ
- **THEN** the request names the rule and the Fields involved, and contains neither the required value nor the difference

### Requirement: Changes are found deterministically
The system SHALL determine what a repair changed by comparing it with the first Extraction, and SHALL NOT rely on the model's description of the change.

#### Scenario: Unreported change
- **WHEN** a Repair Attempt also changes a tax Amount
- **THEN** the change is recorded even if the model does not mention it

### Requirement: Evidence of a repair
The system SHALL classify every repair that makes the needed rules pass as `non_posted_field`, `two_rules`, `one_rule`, `re_prompted` or `risky`. If several apply, the strictest SHALL be used.

#### Scenario: Quantity only
- **WHEN** a repair changes only a quantity or unit price and the Subtotal Rule and Total Rule results are unchanged
- **THEN** it is classified `non_posted_field`

#### Scenario: Two independent rules
- **WHEN** a Candidate Value changes a line amount and then both the Line Rule for that line and the Subtotal Rule give `pass`
- **THEN** it is classified `two_rules`

#### Scenario: Subtotal change
- **WHEN** a Candidate Value changes the subtotal and then both the Subtotal Rule and the Total Rule give `pass`
- **THEN** it is classified `two_rules`

#### Scenario: One rule
- **WHEN** a Candidate Value changes the tax Amount and only the Total Rule supports it
- **THEN** it is classified `one_rule`

#### Scenario: Repair Attempt changes an Amount
- **WHEN** an Amount comes from a Repair Attempt, with one or more Fields changed
- **THEN** it is classified `re_prompted`

#### Scenario: Evidence removed or total changed
- **WHEN** a repair changes the total, removes a line, or changes a Field to Not Printed
- **THEN** it is classified `risky`

### Requirement: Every attempt is kept
The system SHALL store every Blind Extraction and Repair Attempt with its output, Rule Results, model, prompt version, tokens, cost and the change applied.

#### Scenario: Measure the Repair Loop
- **WHEN** an evaluation runs with repair off, with Blind Extractions only, and with both steps
- **THEN** total exact match, Auto-post Precision, tokens and cost can be reported for each
