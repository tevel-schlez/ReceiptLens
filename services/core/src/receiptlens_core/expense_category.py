"""The closed list of Expense Categories (CAT-01, ADR 8)."""

from enum import StrEnum

CATEGORY_LIST_VERSION = "v1"  # stored with each category (CAT-07); a changed list or order needs a new version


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
