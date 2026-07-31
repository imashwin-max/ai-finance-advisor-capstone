import pytest
from pydantic import ValidationError

from app.models import BudgetLimit
from app.schemas import (
    BudgetLimitInput,
    BudgetLimitRead,
    BudgetLimitsUpdate,
    LoginRequest,
    Token,
)


def test_token_defaults_to_bearer():
    token = Token(access_token="abc")
    assert token.token_type == "bearer"


def test_login_request_fields():
    req = LoginRequest(email="a@b.com", password="pw")
    assert req.email == "a@b.com"
    assert req.password == "pw"


def test_budget_limit_input_valid():
    item = BudgetLimitInput(category="Food", monthly_limit=100.0)
    assert item.category == "Food"
    assert item.monthly_limit == 100.0


def test_budget_limit_input_rejects_non_positive_limit():
    with pytest.raises(ValidationError):
        BudgetLimitInput(category="Food", monthly_limit=0)


def test_budget_limit_input_rejects_empty_category():
    with pytest.raises(ValidationError):
        BudgetLimitInput(category="", monthly_limit=10)


def test_budget_limit_input_rejects_too_long_category():
    with pytest.raises(ValidationError):
        BudgetLimitInput(category="x" * 101, monthly_limit=10)


def test_budget_limits_update_wraps_items():
    payload = BudgetLimitsUpdate(limits=[{"category": "Food", "monthly_limit": 5}])
    assert len(payload.limits) == 1
    assert payload.limits[0].category == "Food"


def test_budget_limit_read_from_orm_attributes():
    model = BudgetLimit(id=1, user_id=1, category="Food", monthly_limit=42.0)
    read = BudgetLimitRead.model_validate(model)
    assert read.id == 1
    assert read.category == "Food"
    assert read.monthly_limit == 42.0
