# Spec Delta

## Purpose

Deterministically normalises extracted amounts, currencies and dates, and checks every Receipt against the Arithmetic Contract. It never uses AI.

## ADDED Requirements

### Requirement: Deterministic validation
Normalisation and Arithmetic Validation SHALL NOT call a model and SHALL return the same result for the same extracted Fields and configuration.

#### Scenario: Repeated validation
- **WHEN** the same extracted Fields are validated twice with the same configuration
- **THEN** both results are identical

### Requirement: Amount normalisation
The system SHALL convert printed amount text to an Amount, an integer in the smallest currency unit, without floating-point arithmetic. Text that fits no supported format SHALL make the Field Unreadable.

#### Scenario: No separator
- **WHEN** the printed amount is `100`
- **THEN** it is read as 100 and is not scaled

#### Scenario: One separator followed by three digits
- **WHEN** the printed amount is `25.000`, `25,000` or `25 000`
- **THEN** it is read as 25000

#### Scenario: Repeated separator
- **WHEN** the printed amount is `1.234.567`
- **THEN** it is read as 1234567

#### Scenario: One or two digits after the separator
- **WHEN** the printed amount is `25.50` or `25,50`
- **THEN** it is read as twenty-five and fifty hundredths

#### Scenario: Two kinds of separator
- **WHEN** the printed amount is `1,234.50` or `1.234,50`
- **THEN** the last separator is read as the decimal separator

#### Scenario: Currency marker
- **WHEN** the printed amount is `Rp 12.000` or `@ 12.000`
- **THEN** the marker is removed and it is read as 12000

#### Scenario: Unsupported format
- **WHEN** the printed amount is `12.34.5`
- **THEN** the Field is Unreadable

### Requirement: Currency is determined without conversion
The system SHALL assign one currency to a Receipt from its printed marker, the configured meaning of an ambiguous marker, or the configured default, and SHALL record which source was used. It SHALL NOT convert between currencies.

#### Scenario: Clear marker
- **WHEN** the receipt prints `Rp`
- **THEN** its currency is IDR with source `printed`

#### Scenario: No marker
- **WHEN** the receipt prints no currency marker
- **THEN** its currency is the configured default with source `default`

#### Scenario: Conflicting markers
- **WHEN** the receipt prints markers of two different currencies
- **THEN** the review reason `currency_conflict` is reported

### Requirement: Consistent separators
The system SHALL report the review reason `inconsistent_separators` when amounts on one Receipt use the same separator with different meanings, or different separators with the same meaning. An amount without a separator is consistent with any.

#### Scenario: Mixed thousands separators
- **WHEN** one Receipt prints `25.000` and `10,000`
- **THEN** `inconsistent_separators` is reported

#### Scenario: Plain number beside a separated one
- **WHEN** one Receipt prints `100` and `1.000`
- **THEN** `inconsistent_separators` is not reported

### Requirement: Plausible Range
The system SHALL report the review reason `total_out_of_range` when the total is zero, negative, or outside the configured Plausible Range of its currency.

#### Scenario: Scale error
- **WHEN** every amount of an IDR receipt is read 1,000 times too small and its total is below the Plausible Range
- **THEN** `total_out_of_range` is reported even though the arithmetic rules pass

#### Scenario: Zero total
- **WHEN** the printed total is 0
- **THEN** `total_out_of_range` is reported

### Requirement: Date normalisation
The system SHALL convert the printed date to a calendar date. It SHALL use the configured day and month order for ambiguous dates, and SHALL report `missing_date` when there is no valid date.

#### Scenario: Ambiguous date
- **WHEN** the printed date is `03/04/2027` and the configured order is day first
- **THEN** the receipt date is 3 April 2027

#### Scenario: No valid date
- **WHEN** the date is Not Printed, Unreadable, invalid, in the future, or older than the configured limit
- **THEN** the Receipt has no receipt date and `missing_date` is reported

### Requirement: Rule Results
Every arithmetic rule SHALL give one Rule Result: `pass` or `fail` when it can be computed, `not_applicable` when the receipt does not print what it needs, or `uncheckable` when a needed value is Unreadable or depends on an earlier failure.

#### Scenario: Contradiction
- **WHEN** a line prints quantity 3, unit price 12.000 and line amount 24.000
- **THEN** the Line Rule gives `fail` for that line

#### Scenario: Nothing to compare
- **WHEN** a line prints only a description and a line amount
- **THEN** the Line Rule gives `not_applicable` for that line

#### Scenario: Unreadable unit price
- **WHEN** a line's unit price is Unreadable and its line amount is readable
- **THEN** the Line Rule gives `uncheckable` for that line

### Requirement: Not Printed counts as zero
In arithmetic rules, a Not Printed discount, tax, service charge, other charge, printed rounding or line amount SHALL count as 0. The total SHALL never count as 0 and SHALL never be replaced by a calculated value.

#### Scenario: No tax printed
- **WHEN** tax is Not Printed, the subtotal is 24.000 and the total is 24.000
- **THEN** the Total Rule gives `pass` and the total remains 24.000

#### Scenario: Unreadable tax
- **WHEN** tax is Unreadable
- **THEN** the Total Rule gives `uncheckable`

#### Scenario: Missing total
- **WHEN** the total is Not Printed or Unreadable
- **THEN** the Total Rule gives `uncheckable` and `missing_total` is reported

### Requirement: Exact comparison
Arithmetic rules SHALL compare Amounts exactly, with no tolerance.

#### Scenario: Difference of one
- **WHEN** the two sides of a rule differ by one smallest unit
- **THEN** the rule gives `fail`

### Requirement: Line Rule
For each Line Item with a printed quantity, unit price and line amount, the system SHALL check that quantity x unit price - line discount equals the line amount. The receipt-level result SHALL be `fail` if any line fails, otherwise `uncheckable` if any line is uncheckable, otherwise `pass` if any line passes, otherwise `not_applicable`.

#### Scenario: One failing line
- **WHEN** one line fails and all other lines pass
- **THEN** the receipt-level Line Rule result is `fail`

#### Scenario: Lines that do not apply are ignored
- **WHEN** one line passes and the others are `not_applicable`
- **THEN** the receipt-level Line Rule result is `pass`

### Requirement: Subtotal Rule
The system SHALL check that line amounts, including priced sub-items and excluding voided items, equal the printed subtotal, the subtotal plus tax, or the subtotal plus tax and service charge.

#### Scenario: Lines equal subtotal
- **WHEN** line amounts are 10.000 and 14.000 and the subtotal is 24.000
- **THEN** the Subtotal Rule gives `pass`

#### Scenario: Line prices include tax
- **WHEN** line amounts add up to 26.400, the subtotal is 24.000, tax is 2.400 and the total is 26.400
- **THEN** the Subtotal Rule gives `pass`

#### Scenario: No subtotal printed
- **WHEN** the subtotal is Not Printed
- **THEN** the Subtotal Rule gives `not_applicable`

#### Scenario: Unreadable line amount
- **WHEN** a line amount is Unreadable and the subtotal is printed
- **THEN** the Subtotal Rule gives `uncheckable`

### Requirement: Total Rule
The system SHALL check that subtotal - discount + service charge + other charge + printed rounding, plus tax when tax is not already included, equals the printed total. When no subtotal is printed, it SHALL use the sum of line amounts and add only what the line prices do not already include.

#### Scenario: Tax added
- **WHEN** the subtotal is 24.000, tax is 2.400 and the total is 26.400
- **THEN** the Total Rule gives `pass`

#### Scenario: Tax already included
- **WHEN** the subtotal is 24.000, tax is 2.400 and the total is 24.000
- **THEN** the Total Rule gives `pass`

#### Scenario: No subtotal printed
- **WHEN** the subtotal is Not Printed, readable line amounts add up to 24.000 and the total is 24.000
- **THEN** the Total Rule gives `pass`

#### Scenario: Neither treatment fits
- **WHEN** the subtotal is 24.000, tax is 2.400 and the total is 28.000
- **THEN** the Total Rule gives `fail`

#### Scenario: Line failure without a subtotal
- **WHEN** the subtotal is Not Printed and the Line Rule gives `fail`
- **THEN** the Total Rule gives `uncheckable`

#### Scenario: Unreadable subtotal
- **WHEN** the subtotal is Unreadable
- **THEN** the Total Rule gives `uncheckable`

### Requirement: One Tax Treatment
The same Tax Treatment SHALL satisfy both the Subtotal Rule and the Total Rule when both can be computed, and SHALL be recorded. If several treatments satisfy them, the system SHALL record the first in the order `added`, `included`, `lines_include_tax`, `lines_include_tax_and_service`.

#### Scenario: Rules need different treatments
- **WHEN** line amounts are 26.400, the subtotal is 24.000, tax is 2.400 and the total is 24.000
- **THEN** no single treatment satisfies both rules, and the Total Rule gives `fail`

#### Scenario: Tax drops out of the equation
- **WHEN** the rules pass without using the tax Amount
- **THEN** the tax Amount is marked unverified
