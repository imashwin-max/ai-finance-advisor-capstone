import pytest
from sqlalchemy.exc import IntegrityError

from app.models import BudgetLimit, User


def test_user_budget_limit_relationship(db_session):
    user = User(email="rel@example.com", hashed_password="x")
    user.budget_limits.append(BudgetLimit(category="Food", monthly_limit=10))
    db_session.add(user)
    db_session.commit()

    db_session.refresh(user)
    assert len(user.budget_limits) == 1
    assert user.budget_limits[0].user is user


def test_cascade_delete_removes_limits(db_session):
    user = User(email="rel@example.com", hashed_password="x")
    user.budget_limits.append(BudgetLimit(category="Food", monthly_limit=10))
    db_session.add(user)
    db_session.commit()

    db_session.delete(user)
    db_session.commit()
    assert db_session.query(BudgetLimit).count() == 0


def test_unique_user_category_constraint(db_session):
    user = User(email="rel@example.com", hashed_password="x")
    db_session.add(user)
    db_session.commit()

    db_session.add(BudgetLimit(user_id=user.id, category="Food", monthly_limit=1))
    db_session.commit()
    db_session.add(BudgetLimit(user_id=user.id, category="Food", monthly_limit=2))
    with pytest.raises(IntegrityError):
        db_session.commit()


def test_unique_email_constraint(db_session):
    db_session.add(User(email="dupe@example.com", hashed_password="x"))
    db_session.commit()
    db_session.add(User(email="dupe@example.com", hashed_password="y"))
    with pytest.raises(IntegrityError):
        db_session.commit()
