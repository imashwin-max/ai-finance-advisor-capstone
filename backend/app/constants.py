"""Shared budget category constants used by seeding and settings routes."""

# Default budget categories with their seed monthly limits (USD).
DEFAULT_BUDGET_LIMITS: dict[str, float] = {
    "Food": 500.0,
    "Transport": 200.0,
    "Entertainment": 150.0,
    "Shopping": 300.0,
    "Utilities": 250.0,
    "Healthcare": 100.0,
    "Other": 200.0,
}

# Ordered list of the default budget categories.
DEFAULT_BUDGET_CATEGORIES: list[str] = list(DEFAULT_BUDGET_LIMITS)
