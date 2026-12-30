# ADR 6: Currency and amount normalisation

*From the M1 decision register, dated 2026-12-02 (proposed by Roni; deciders: whole team). Terms follow [glossary.md](../glossary.md). Status words and the numbered conflicts are explained in [m1-shared-context.md](m1-shared-context.md).*

**Status:** **Accepted** (2026-12-25). On that date this covered only the group decisions listed here. The group approved Shay's individual decisions later. The exact date was not recorded.

- **Group decisions of 2026-12-05:** one currency and consistent separators (AP-6), and a total inside the Plausible Range (AP-7).
- **Group agreement of 2026-12-25, in the group chat:**
  - IDR has 0 decimal places, rounded half up. Shay Hahiashvili had chosen this after the measurement below.
  - Validation stays exact, and the [condition for reconsidering IDR precision](#condition-for-reconsidering-idr-precision) applies.
  - A clearly recognised currency that we do not support Needs Review, and the default is not used.
- **Shay's individual decisions of 2026-12-25, approved by the group later (exact date not recorded):**
  - The [default currency](#default-currency) is IDR.
  - [Ambiguous markers](#meanings-of-ambiguous-markers), such as `$`, `Dollar` or `Peso`, have no configured meaning. They are Unreadable, so the Receipt Needs Review. This is separate from the group's rule for unsupported currencies and was not part of the group agreement of 2026-12-25.
  - The [Plausible Range bounds](#plausible-range-bounds).
  - The rule for `1071.000`, and the other new rules for [markers without a supported currency](#markers-without-a-supported-currency).

Conflict 9 is resolved in favour of the team documents.

## Context

The brief lists "currency normalisation" as deterministic but does not define it. CORD receipts are Indonesian, and other sources use other currencies.

## Decision

Each posting keeps its own currency, and totals are shown per currency. There is no conversion. An Amount is an integer in the smallest unit plus a currency code, as in the glossary. AI copies amounts as printed, and deterministic code normalises them.

| Printed currency | Outcome |
| --- | --- |
| Clear code, symbol or name of a supported currency | Use it |
| Clearly recognised marker or name of a currency that is not supported, such as `€` or `Swiss Franc` *(group agreement, 2026-12-25)* | Needs Review. The configured default is not used |
| Ambiguous symbol, such as `$` | Use the configured meaning |
| None | Use the configured default, recorded as `default`; may be Auto-posted |
| Two that conflict | Needs Review |

How a marker is recognised, and what happens when it cannot be read, is under [Markers without a supported currency](#markers-without-a-supported-currency).

| Printed amount | Read as | Rule |
| --- | --- | --- |
| `100` | 100 | No separator: taken as printed, never scaled |
| `25.000`, `25,000` or `154 000` | 25000 or 154000 | One separator (dot, comma or space), one to three digits before it and exactly three after it: thousands |
| `1071.000` | Unreadable | More than three digits before a single thousands separator. One of the 600 `dev` receipts prints this; it Needs Review (decided by Shay, 2026-12-25) |
| `1.234.567` | 1234567 | The same separator repeated, always with three digits after it: thousands |
| `25.50` or `25,50` | 25.50 | One dot or comma and one or two digits: decimals |
| `1,234.50` or `1.234,50` | 1234.50 | Two kinds: the last one is the decimal |
| Anything else | Unreadable | ADR 2 applies |

Currency markers and symbols such as `Rp` and `@` are removed first.

**Decimal places.** Each currency has a configured number of decimal places: 0 for IDR and 2 for ILS. A printed amount with more decimals than its currency keeps is rounded to the nearest unit, half up, with integer arithmetic: `Rp 5272.73` becomes 5273. Half up applies to the size of the amount, and the sign is kept: `5272.50` becomes 5273 and `-5272.50` becomes -5273.

This is the rounding of printed amounts (VAL-02). The Line Rule rounds the amount it calculates in the same way (VAL-10): a calculated -2512.5 becomes -2513.

Validation stays exact, with Tolerance 0 (ADR 2).

Shay chose 0 for IDR because only 5 of the 600 `dev` receipts have a meaningful fractional amount, and 2 decimal places improved no validation result. The agent gave both options without a recommendation. Measured on the CORD labels at `ccdaf15`, before the Line Rule rounding of `4b9514c`, with [idr_fraction_check.py](../analysis/idr_fraction_check.py):

| Receipts | 0 decimal places | 2 decimal places |
| --- | --- | --- |
| The 5 with a meaningful fraction | 1 pass, 3 fail, 1 not checkable | the same |
| `dev_validation` (100) | 90 pass, 8 fail, 2 not checkable | the same |

Another 28 receipts have only zero decimals, such as `42000.00`.

**Scale guards.** The arithmetic rules cannot see a scale error: if every amount is read 1,000 times too small, A, B and C still pass.

1. Separators must be consistent across a Receipt, otherwise it Needs Review (`inconsistent_separators`). An amount with no separator is consistent with any.
2. A total outside the configured Plausible Range for its currency Needs Review.

## Alternatives considered

| Option | Why not preferred |
| --- | --- |
| One currency; the rest Needs Review | Cannot handle CORD and SROIE together |
| Convert to one currency | Posts numbers that are not on the receipt and needs exchange rates |
| Exact decimals (our earlier version) | The glossary uses integers, which are also exact |
| 2 decimal places for IDR | Always exact, but improved no result on `dev`; every stored IDR amount would be 100 times larger |
| ILS as the default currency | Shay's intended target market is Indonesia. Shay would choose ILS if the application primarily targeted Israeli stores and receipts ([Default currency](#default-currency)) |

## Consequences

- There is no single total across currencies.
- The default currency may be wrong, and no rule detects it.
- The Plausible Range catches only obvious scale errors.
- Currencies with three decimal places are out of scope.
- With 0 decimal places, two rounded IDR amounts can miss their total by 1 and fail the exact comparison: `100.50 + 100.50 = 201.00` becomes 101 + 101. No `dev` receipt does this.

## Condition for reconsidering IDR precision

Reconsider 2 decimal places for IDR if at least 25% of correctly read IDR Receipts fail validation solely because meaningful fractional amounts were rounded to whole rupiah.

- The share must come from measured evidence.
- OCR and extraction errors do not count as precision failures.
- Moving to 2 decimal places would keep validation exact. It would not introduce a Tolerance.

## Default currency

**Status:** Shay's decision of 2026-12-25, approved by the group later (exact date not recorded).

The default currency is **IDR**. It is a configurable default for a Receipt that prints no currency marker, not a guarantee that every such Receipt is in IDR. The Receipt records the source `default`, so an assumed currency can be told apart from a printed one. Another deployment can configure another supported currency.

- **Reason** (Shay): ReceiptLens targets Indonesia, and its primary receipt dataset is Indonesian.
- **When to switch:** make ILS the default if the target market and the primary receipt dataset change to Israel.

## Meanings of ambiguous markers

**Status:** Shay's decision of 2026-12-25, approved by the group later (exact date not recorded). It is a configurable setting.

No ambiguous marker, such as `$`, `Dollar` or `Peso`, has a configured meaning. It is never silently mapped to one currency: it is Unreadable, no currency is assigned, and the Receipt Needs Review with `arithmetic_uncheckable`. This also holds when a clear marker stands beside it, as in `Rp $`. A recognised currency that we do not support, such as `€` or `US Dollar`, is a different case: it follows the group agreement above and gives `unsupported_currency`.

- **Reason** (Shay): `$` can stand for several currencies, so by itself it should not be relied on to identify one. It is not a central case, because the intended dataset is Indonesian receipts in IDR.
- **Known limitation** (Tevel's review of PR #26, 2026-12-30): a configured meaning sets the currency of the Receipt but does not reach `parse_amount`. With `$` configured as ILS, the currency is ILS, but `$ 50.00` is Unreadable, and a total printed that way gives `missing_total`. The initial settings configure no such marker, so no Receipt is affected today. Before one is configured, `parse_amount` has to know the configured markers.

## Plausible Range bounds

**Status:** Shay's decision of 2026-12-25, approved by the group later (exact date not recorded). Both ranges are initial settings and can be configured.

| Currency | Lowest total | Highest total | Basis |
| --- | --- | --- | --- |
| IDR | Rp 1,000 | Rp 5,000,000 | Selected with the open labelled data (`dev`, never `test`) |
| ILS | ₪1 | ₪10,000 | A provisional judgement: we have no ILS evaluation data |

A total equal to a bound is inside the range. The 576 readable labelled totals of the 600 open receipts run from Rp 3,400 to Rp 3,600,000. Three ranges for IDR were compared on them:

| Range for IDR | Correct totals outside it | Caught if read 1,000 times too small | Caught if read 1,000 times too large |
| --- | --- | --- | --- |
| 1,000 to 10,000,000 | 0 | 563 (97.7%) | 557 (96.7%) |
| **1,000 to 5,000,000** | 0 | 563 (97.7%) | 574 (99.7%) |
| 1,000 to 2,000,000 | 3 | 563 (97.7%) | 576 (100%) |

The ranges were compared on the same receipts that were used to choose them, so the shares may be lower on new receipts. No range here catches most errors of a factor of 10.

- **Not validated:** Rp 5,000,000 is Shay's initial estimate of a plausible upper bound. That all 576 readable totals are within it is an observation from the existing labelled data, not proof of the correct upper bound for all Indonesian receipts. The agent had measured these totals and recommended this range before Shay chose it.
- **What a VLM run can show:** a run of the VLM with the rules does not exist yet. It may help evaluate how the range behaves on the available receipts, such as which misread totals it catches. It cannot establish the highest valid total for the entire target market.
- **When to revise:** if new evidence shows that the bound is too restrictive, especially independent valid Indonesian receipts with higher totals.

The default currency, the meanings of ambiguous markers and these ranges are in `INITIAL_SETTINGS` in `services/core/src/receiptlens_core/receipt_checks.py`.

## Markers without a supported currency

**Status:** The group agreed on the second row below in the group chat on 2026-12-25: such a Receipt Needs Review, and the default is not used. The other new rules in this section, and the reason name `unsupported_currency`, are Shay's decisions of 2026-12-25. The group approved them later (exact date not recorded).

The default is used only when no marker is printed:

| Printed currency | Outcome |
| --- | --- |
| Recognised marker of a supported currency | Use it |
| Recognised marker of a currency that is not supported, such as `€`, `£`, `USD`, `Euro` or `Swiss Franc` *(group agreement)* | Needs Review with the reason `unsupported_currency` |
| A marker that cannot be read, a damaged currency name such as `Eurc`, or text that is not a recognised marker, such as `xyz` | The marker is Unreadable, and no currency is assigned. Needs Review with the existing reason `arithmetic_uncheckable` |
| Marker Not Extracted, and none beside an amount | No currency is assigned: Not Extracted does not show that no marker is printed |
| Marker Not Printed, and none beside an amount | Use the configured default, recorded as `default`; may be Auto-posted |

- **Supported** means that the number of decimal places is configured: IDR and ILS.
- **Recognised** means that the marker is in an explicit list, which separates real currencies from OCR noise. For every currency of [ISO 4217](https://www.six-group.com/en/products-services/financial-information/market-reference-data/data-standards.html) (list of 2026-09-17, without funds, metals and test codes) it holds the code and the official name, such as `Swiss Franc` and `Pa'anga`. It also holds `Rp`, `NIS`, `₪`, `€` and `£`, the usual names of the shekel (also `שקל` and `ש"ח`), and a name without its country when only one current currency has it, such as `Lira`. Being in the list does not make a currency supported.
- **Not in the list:** `Gold`, `Mark` and `Sum` alone. They are ordinary words, and only `Zimbabwe Gold`, `Convertible Mark` and `Uzbekistan Sum` are official names. Historical currencies are not in the list either. `Bolívar Soberano` is the official name of two currencies (VED and VES), so it is Unreadable without a configured meaning.
- **Marker position.** Beside an amount, a currency name or a word of two or three letters directly before or after the number counts as a currency marker, so `xyz 5.000` gives an Unreadable marker. So does one letter directly before the number, such as `R 5.000`. Other longer words (`TOTAL`), one letter after a number (`5.000 T`), `x` and a short list of labels, tax codes and units (`TAX`, `PPN`, `PCS`) do not count. A currency symbol, or a marker of a supported currency, counts anywhere in the amount text. In the open `dev_train` labels, 53 of 2,999 printed amounts have letters or symbols: 50 print `Rp`, 2 print `x` and 1 prints the tax label `Pb1`.
  - **Known limitation** (Tevel's review of PR #26, 2026-12-30): a label or unit of two or three letters that is not in the list (`ORDINARY_WORDS`) is taken for a marker, and this can remove the currency of the whole Receipt. A unit price `5.000 CUP` is read as Cuban Peso and gives `unsupported_currency`. `TTL 45.500` leaves no currency. Both only send the Receipt to Needs Review.
- **Damaged names** (Shay's decision of 2026-12-25, approved by the group later). Text in the marker position that looks like a damaged currency name, such as `Eurc`, is an Unreadable marker, so the Receipt Needs Review. The system never guesses or corrects the currency. The default is used only when the marker is really Not Printed.
  - The code looks for one wrong, missing or extra letter in `Euro` or in a currency name of five letters or more. The word must stand where a currency name stands: directly beside the number, with at most three words before it, such as `Swiss Frane`.
  - Other short names are left out, because ordinary words are too close to them: `ROTI` to Loti, `KING` to Kina, `DEAL` to Real. `ROUND` (Pound) and `ROYAL` (Riyal) are the only exceptions, because receipts in `dev_train` print them.
  - False negatives: on 289 synthetic damaged names (drawn, blurred and read with Tesseract) that were not used to choose the rule, the default was used for 156 (54%) before and 57 (20%) after. Not found are damaged short names (`Bamt`), two wrong letters, damaged Hebrew names, and damaged names that became `ROUND` or `ROYAL`.
  - False positives: none in 1,196 `dev_train` item names and 112 common labels placed beside a price, and none in 2,999 printed amounts. In Tesseract's English and Indonesian word lists, 170 of about 101,500 words (0.17%) are close enough, such as `Diner` (Dinar). Beside a price, such a word sends the Receipt to Needs Review without need.
  - The real rates with a VLM are not measured.
- **The user is told** (Shay's decision of 2026-12-25, approved by the group later). `unsupported_currency` is a Review Reason that the user sees, not only an entry in the record. The user is told explicitly that the printed currency is not supported (REV-02, POL-05).
- An ambiguous symbol or a name of several currencies, such as `$`, `Dollar` or `Peso`, follows its configured meaning, so it can also be unsupported. Without a configured meaning it is Unreadable. The words before such a name are part of it: `US Dollar` and `Swiss Franc` are recognised, and `Bahraini Dollar`, which is no official name, is Unreadable.
- Without a currency no printed amount becomes an Amount. The Total Rule is then `uncheckable` and the Receipt Needs Review with `arithmetic_uncheckable`.
- `missing_total` is only for a total that is missing or unreadable. A total that is clearly read but has no currency does not get it, and a clear line amount does not get `unreadable_line_amount`.
- **Two different reasons.** `unsupported_currency` means that we know the currency but do not support it. When the currency cannot be read or normalised, the Receipt gets only `arithmetic_uncheckable`, and no new reason is added for it. A Receipt with an unsupported currency carries both, because its Total Rule is `uncheckable` too.

## Open points

- Whether repair runs for a Receipt without a currency. REP-01 starts it, because the Total Rule is `uncheckable` (ADR 3).
- Course staff have not confirmed what "currency normalisation" means ([question](m1-shared-context.md#questions-for-course-staff)). This ADR uses the meaning in its Decision.

## If the team decides differently

Conversion would need a rate source and date, and a change to what counts as a posted number.
