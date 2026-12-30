# Spec Delta

## Purpose

Deterministically normalises extracted amounts, currencies and dates, and checks every Receipt against the Arithmetic Contract. It never uses AI.

The arithmetic rules in this spec (VAL-07 to VAL-13) come from ADR 2, decided by the group on 2026-12-05 with exact comparison. On the CORD v2 dev labels they pass 90 of 100 receipts (domain-model.md §10).

## ADDED Requirements

### Requirement: VAL-01 Deterministic validation
Normalisation and Arithmetic Validation SHALL NOT call a model and SHALL return the same result for the same extracted Fields and configuration.

**Type:** constraint (AGENTS.md).

**Priority:** Must.

#### Scenario: Repeated validation
- **WHEN** the same extracted Fields are validated twice with the same configuration
- **THEN** both results are identical

### Requirement: VAL-02 Amount normalisation
The system SHALL convert printed amount text to an Amount, an integer in the smallest unit of the Receipt's currency, without floating-point arithmetic. Each currency SHALL have a configured number of decimal places: 2 for ILS, and 0 for IDR (whole rupiah, as in the glossary). Text that fits no supported format SHALL make the Field Unreadable.

**Type:** functional.

**Priority:** Must.

#### Scenario: No separator
- **WHEN** the printed amount is `100` on an IDR receipt
- **THEN** it becomes `Amount(value=100, currency="IDR")`

#### Scenario: No separator in a currency with decimal places
- **WHEN** the printed amount is `100` on an ILS receipt
- **THEN** it becomes `Amount(value=10000, currency="ILS")`

#### Scenario: One separator followed by three digits
- **WHEN** the printed amount is `25.000`, `25,000` or `25 000` on an IDR receipt
- **THEN** it becomes `Amount(value=25000, currency="IDR")`

#### Scenario: More than three digits before a single thousands separator
- **WHEN** the printed amount is `1071.000` on an IDR receipt
- **THEN** the Field is Unreadable, because at most three digits may come before a single thousands separator that is followed by exactly three digits

#### Scenario: Repeated separator
- **WHEN** the printed amount is `1.234.567` on an IDR receipt
- **THEN** it becomes `Amount(value=1234567, currency="IDR")`

#### Scenario: One or two digits after the separator
- **WHEN** the printed amount is `25.50`, `25,50` or `25.5` on an ILS receipt
- **THEN** it becomes `Amount(value=2550, currency="ILS")`

#### Scenario: Zero decimal part in IDR
- **WHEN** the printed amount is `Rp 42000.00` on an IDR receipt
- **THEN** it becomes `Amount(value=42000, currency="IDR")`, not 4200000

#### Scenario: Fractional part in IDR
- **WHEN** the printed amount is `Rp 5272.73` on an IDR receipt
- **THEN** it is rounded to the nearest whole rupiah, half up, and becomes `Amount(value=5273, currency="IDR")`

#### Scenario: Two kinds of separator
- **WHEN** the printed amount is `1,234.50` or `1.234,50` on an ILS receipt
- **THEN** the last separator is read as the decimal separator and it becomes `Amount(value=123450, currency="ILS")`

#### Scenario: Currency marker
- **WHEN** the printed amount is `Rp 12.000` or `@ 12.000` on an IDR receipt
- **THEN** the marker is removed and it becomes `Amount(value=12000, currency="IDR")`

#### Scenario: Unsupported format
- **WHEN** the printed amount is `12.34.5`
- **THEN** the Field is Unreadable

### Requirement: VAL-03 Currency is determined without conversion
The system SHALL assign one supported currency to a Receipt from its printed marker, the configured meaning of an ambiguous marker, or, only when no marker is printed, the configured default, and SHALL record which source was used. It SHALL report `unsupported_currency` for a recognised marker of an unsupported currency. It SHALL NOT convert between currencies.

**Type:** functional.

**Priority:** Must.

**Open decision:** ADR 6: Unreadable and Not Extracted markers (Shay, 2026-12-25).

#### Scenario: Clear marker
- **WHEN** the receipt prints `Rp`
- **THEN** its currency is IDR with source `printed`

#### Scenario: No marker
- **WHEN** the receipt prints no currency marker
- **THEN** its currency is the configured default with source `default`

#### Scenario: Conflicting markers
- **WHEN** the receipt prints markers of two different currencies
- **THEN** the review reason `currency_conflict` is reported

#### Scenario: Recognised marker of an unsupported currency
- **WHEN** the receipt prints `€`, `£`, `USD`, `Euro` or `Swiss Franc`, in the currency marker or beside an amount, and that currency is not supported
- **THEN** the review reason `unsupported_currency` is reported, and the default is not used

#### Scenario: Unsupported marker beside a supported one
- **WHEN** the receipt prints `€` and `Rp`, and EUR is not supported
- **THEN** both `currency_conflict` and `unsupported_currency` are reported

#### Scenario: Unreadable marker
- **WHEN** the currency marker is Unreadable
- **THEN** the Receipt has no currency, the default is not used, and no printed amount becomes an Amount
- **AND** the Total Rule gives `uncheckable`, so the Receipt Needs Review with `arithmetic_uncheckable` (POL-04), and `unsupported_currency` is not reported

#### Scenario: Text that is not a recognised marker
- **WHEN** the currency marker is read as `xyz`
- **THEN** it is Unreadable, and `unsupported_currency` is not reported

#### Scenario: Marker Not Extracted
- **WHEN** the currency marker is Not Extracted and no amount is printed with a marker
- **THEN** the Receipt has no currency and the default is not used, because nothing shows that no marker is printed

#### Scenario: Unrecognised text in the marker position
- **WHEN** a unit price is printed as `xyz 5.000`
- **THEN** `xyz` is an Unreadable marker, the Receipt has no currency, and the default is not used

#### Scenario: Damaged currency name
- **WHEN** a unit price is printed as `Eurc 5.000`, one letter away from `Euro`
- **THEN** `Eurc` is an Unreadable marker, no currency is guessed, and the default is not used

#### Scenario: Name of a supported currency
- **WHEN** the total is printed as `45.500 Rupiah`
- **THEN** the currency is IDR with source `printed`

#### Scenario: Name shared by several currencies
- **WHEN** an amount is printed as `Dollar 5.00` and no meaning is configured for `Dollar`
- **THEN** the marker is Unreadable, the Receipt has no currency, and the default is not used

#### Scenario: Ambiguous marker beside a clear one
- **WHEN** the currency marker is read as `Rp $` and no meaning is configured for `$`
- **THEN** the marker is Unreadable, the Receipt has no currency, and the default is not used

#### Scenario: Ordinary text beside an amount
- **WHEN** a unit price is printed as `TOTAL 5.000`, `TAX 5.000`, `ROUND 5.000`, `ROTI 5.000` or `5.000 T`, and no currency marker is printed
- **THEN** that text is not a currency marker, and the currency is the configured default

#### Scenario: Clear total without a currency
- **WHEN** the total is clearly read and the Receipt has no currency
- **THEN** the Total Rule gives `uncheckable`, and `missing_total` is not reported

### Requirement: VAL-04 Consistent separators
The system SHALL report the review reason `inconsistent_separators` when amounts on one Receipt use the same separator with different meanings, or different separators with the same meaning. An amount without a separator is consistent with any.

**Type:** functional.

**Priority:** Should.

#### Scenario: Mixed thousands separators
- **WHEN** one Receipt prints `25.000` and `10,000`
- **THEN** `inconsistent_separators` is reported

#### Scenario: Plain number beside a separated one
- **WHEN** one Receipt prints `100` and `1.000`
- **THEN** `inconsistent_separators` is not reported

### Requirement: VAL-05 Plausible Range
The system SHALL report the review reason `total_out_of_range` when the total is zero, negative, or outside the configured Plausible Range of its currency.

**Type:** functional.

**Priority:** Should.

#### Scenario: Scale error
- **WHEN** every amount of an IDR receipt is read 1,000 times too small and its total is below the Plausible Range
- **THEN** `total_out_of_range` is reported even though the arithmetic rules pass

#### Scenario: Zero total
- **WHEN** the printed total is 0
- **THEN** `total_out_of_range` is reported

### Requirement: VAL-06 Date normalisation
The system SHALL convert the printed date to a calendar date. It SHALL use the configured day and month order for ambiguous dates. It SHALL NOT infer the century of a two-digit year. When there is no valid date, the Receipt SHALL have no receipt date and the system SHALL record `missing_date`.

**Type:** functional.

**Priority:** Should.

#### Scenario: Ambiguous date
- **WHEN** the printed date is `03/04/2027` and the configured order is day first
- **THEN** the receipt date is 3 April 2027

#### Scenario: No valid date
- **WHEN** the date is Not Printed, Unreadable, Not Extracted, invalid, in the future, or older than the configured limit
- **THEN** the Receipt has no receipt date and `missing_date` is recorded

#### Scenario: Two-digit year
- **WHEN** the printed date is `25/04/27`
- **THEN** the date is Unreadable, the Receipt has no receipt date, and `missing_date` is recorded

### Requirement: VAL-07 Rule Results
Every arithmetic rule SHALL give one Rule Result: `pass` or `fail` when it can be computed, `not_applicable` when the receipt does not print what it needs, or `uncheckable` when a needed value is Unreadable or Not Extracted, or depends on an earlier failure. A printed subtotal without Line Items is the one exception (VAL-11).

**Type:** functional.

**Priority:** Must.

#### Scenario: Contradiction
- **WHEN** a line prints quantity 3, unit price 12.000 and line amount 24.000
- **THEN** the Line Rule gives `fail` for that line

#### Scenario: Nothing to compare
- **WHEN** a line prints only a description and a line amount
- **THEN** the Line Rule gives `not_applicable` for that line

#### Scenario: Unreadable unit price
- **WHEN** a line's unit price is Unreadable and its line amount is readable
- **THEN** the Line Rule gives `uncheckable` for that line

### Requirement: VAL-08 Absent values in rules
In arithmetic rules, a Not Printed discount, tax, service charge, other charge, printed rounding or line amount SHALL count as 0. A Not Extracted Field SHALL be treated like an Unreadable one. The total SHALL never count as 0 and SHALL never be replaced by a calculated value.

**Type:** functional.

**Priority:** Must.

#### Scenario: No tax printed
- **WHEN** tax is Not Printed, the subtotal is 24.000 and the total is 24.000
- **THEN** the Total Rule gives `pass` and the total remains 24.000

#### Scenario: Unreadable tax
- **WHEN** tax is Unreadable
- **THEN** the Total Rule gives `uncheckable`

#### Scenario: Missing total
- **WHEN** the total is Not Printed, Unreadable or Not Extracted
- **THEN** the Total Rule gives `uncheckable` and `missing_total` is reported

#### Scenario: Line Items Not Extracted
- **WHEN** the Line Items are Not Extracted and the subtotal is printed
- **THEN** the Subtotal Rule gives `uncheckable`, and no line amount counts as 0

### Requirement: VAL-09 Exact comparison
Arithmetic rules SHALL compare Amounts exactly, with no tolerance.

**Type:** quality attribute (correctness). Exact comparison protects Auto-post Precision at the cost of Auto-post Coverage (ADR 2).

**Priority:** Must.

#### Scenario: Difference of one
- **WHEN** the two sides of a rule differ by one smallest unit
- **THEN** the rule gives `fail`

### Requirement: VAL-10 Line Rule
For each Line Item with a printed quantity, unit price and line amount, the system SHALL check that quantity x unit price - line discount, rounded half up to the decimal places of the currency, equals the line amount. The receipt-level result SHALL be `fail` if any line fails, otherwise `uncheckable` if any line is uncheckable, otherwise `pass` if any line passes, otherwise `not_applicable`.

**Type:** functional.

**Priority:** Must.

#### Scenario: One failing line
- **WHEN** one line fails and all other lines pass
- **THEN** the receipt-level Line Rule result is `fail`

#### Scenario: Lines that do not apply are ignored
- **WHEN** one line passes and the others are `not_applicable`
- **THEN** the receipt-level Line Rule result is `pass`

#### Scenario: Weighed item rounded up
- **WHEN** a line on an IDR receipt prints quantity `0,335` and unit price `10.050`, which gives 3366.75
- **THEN** a line amount of `3.367` gives `pass`, and `3.366` gives `fail`

#### Scenario: Weighed item rounded down
- **WHEN** a line on an IDR receipt prints quantity `0,225` and unit price `10.050`, which gives 2261.25
- **THEN** a line amount of `2.261` gives `pass`, and `2.262` gives `fail`

#### Scenario: Weighed item exactly halfway
- **WHEN** a line on an IDR receipt prints quantity `0,250` and unit price `10.050`, which gives 2512.5
- **THEN** a line amount of `2.513` gives `pass`, and `2.512` gives `fail`

#### Scenario: Negative amount exactly halfway
- **WHEN** a line on an IDR receipt prints quantity `0,250` and unit price `-10.050`, which gives -2512.5
- **THEN** a line amount of `-2.513` gives `pass`, and `-2.512` gives `fail`

#### Scenario: Weighed item in a currency with decimal places
- **WHEN** a line on an ILS receipt prints quantity `0.335` and unit price `10.05`, which gives 3.36675
- **THEN** a line amount of `3.37` gives `pass`, and `3.36` gives `fail`

### Requirement: VAL-11 Subtotal Rule
The system SHALL check that line amounts, including priced sub-items and excluding voided items, equal the printed subtotal, the subtotal plus tax, or the subtotal plus tax and service charge. When the receipt prints a subtotal but no Line Items, the rule SHALL give `uncheckable`.

**Type:** functional.

**Priority:** Must.

#### Scenario: Lines equal subtotal
- **WHEN** line amounts are 10.000 and 14.000 and the subtotal is 24.000
- **THEN** the Subtotal Rule gives `pass`

#### Scenario: Line prices include tax
- **WHEN** line amounts add up to 26.400, the subtotal is 24.000, tax is 2.400 and the total is 26.400
- **THEN** the Subtotal Rule gives `pass`

#### Scenario: No subtotal printed
- **WHEN** the subtotal is Not Printed
- **THEN** the Subtotal Rule gives `not_applicable`

#### Scenario: No Line Items printed
- **WHEN** the Line Items are Not Printed, the subtotal is 24.000 and the total is 24.000
- **THEN** the Subtotal Rule gives `uncheckable`, and the Receipt Needs Review with reason `arithmetic_uncheckable` although the subtotal and total agree

#### Scenario: Unreadable line amount
- **WHEN** a line amount is Unreadable and the subtotal is printed
- **THEN** the Subtotal Rule gives `uncheckable`

### Requirement: VAL-12 Total Rule
The system SHALL check that subtotal - discount + service charge + other charge + printed rounding, plus tax when tax is not already included, equals the printed total. When no subtotal is printed, it SHALL use the sum of line amounts and add only what the line prices do not already include. With neither subtotal nor Line Items printed, it SHALL give `not_applicable`, unless VAL-08 makes it `uncheckable`.

**Type:** functional.

**Priority:** Must.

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

#### Scenario: Neither a subtotal nor Line Items printed
- **WHEN** the subtotal and the Line Items are Not Printed, tax is 2.400 and the total is 24.000
- **THEN** the Total Rule gives `not_applicable`, and the Receipt Needs Review with reason `arithmetic_not_applicable` (POL-04)

#### Scenario: Neither a subtotal nor Line Items printed, and tax Unreadable
- **WHEN** the subtotal and the Line Items are Not Printed, and tax is Unreadable
- **THEN** the Total Rule gives `uncheckable`

#### Scenario: Unreadable subtotal
- **WHEN** the subtotal is Unreadable
- **THEN** the Total Rule gives `uncheckable`

### Requirement: VAL-13 One Tax Treatment
The same Tax Treatment SHALL satisfy both the Subtotal Rule and the Total Rule when both can be computed, and SHALL be recorded. If several treatments satisfy them, the system SHALL record the first in the order `added`, `included`, `lines_include_tax`, `lines_include_tax_and_service`.

**Type:** functional.

**Priority:** Must.

#### Scenario: Rules need different treatments
- **WHEN** line amounts are 26.400, the subtotal is 24.000, tax is 2.400 and the total is 24.000
- **THEN** no single treatment satisfies both rules, and the Total Rule gives `fail`

#### Scenario: Tax drops out of the equation
- **WHEN** the rules pass without using the tax Amount
- **THEN** the tax Amount is marked unverified
