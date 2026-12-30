# ADR 10: Repair Limit

*From the M1 decision register, dated 2026-12-02 (proposed by Roni; deciders: whole team). Terms follow [glossary.md](../glossary.md). Status words and the numbered conflicts are explained in [m1-shared-context.md](m1-shared-context.md).*

**Status:** Pending. Not decided.

## Question

Repair Limit value, and when to switch from Blind Extractions to Repair Attempts

## Starting suggestion

Compare values on `dev`, with token cost. The limit is shared by both steps ([async ADR](0011-asynchronous-receipt-processing.md#6-repair-limit-across-delivery-attempts)).

## Related records

- [verifiability.md §7.4](../verifiability.md#74-repair-limit-sensitivity-sweep-adr-10--decision-rule): the measurement on `dev` that decides the value.
- [ADR 3](0003-repairing-a-failed-receipt.md#open-points): open point on the Repair Limit value and the switching rule.
- [ADR 11, §6](0011-asynchronous-receipt-processing.md#6-repair-limit-across-delivery-attempts): the shared limit is decided. Its [proposed defaults](0011-asynchronous-receipt-processing.md#proposed-defaults) table lists a value that is not decided.
