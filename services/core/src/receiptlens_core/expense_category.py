"""The closed list of Expense Categories (CAT-01, ADR 8)."""

from enum import StrEnum


class ExpenseCategory(StrEnum):
    """In the order that settles a tie on a mixed Receipt (CAT-06)."""

    MEALS = "meals"
    GROCERIES = "groceries"
    HOUSEHOLD = "household"
    HEALTH_PERSONAL = "health_personal"
    OFFICE = "office"
    ELECTRONICS = "electronics"
    CLOTHING = "clothing"
    TRANSPORT = "transport"
    OTHER = "other"
