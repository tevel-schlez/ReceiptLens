from receiptlens_core.expense_category import CATEGORY_LIST_VERSION, ExpenseCategory

# Never change the list of an existing version, because stored categories refer to it (CAT-07). Add a new version instead.
LISTS = {
    "v1": [
        "meals",
        "groceries",
        "household",
        "health_personal",
        "office",
        "electronics",
        "clothing",
        "transport",
        "other",
    ],
}


def test_cat_07_the_list_and_its_order_belong_to_the_version() -> None:
    """The order is part of the version too, because it settles a tie (CAT-06)."""
    assert [category.value for category in ExpenseCategory] == LISTS[CATEGORY_LIST_VERSION]
