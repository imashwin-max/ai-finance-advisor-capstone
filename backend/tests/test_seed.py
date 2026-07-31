from app.auth import verify_password
from app.models import User
from app.seed import (
    DEFAULT_LIMITS,
    DEMO_EMAIL,
    DEMO_PASSWORD,
    seed_demo_user,
)


def test_seed_creates_demo_user_and_limits(db_session):
    seed_demo_user(db_session)

    user = db_session.query(User).filter(User.email == DEMO_EMAIL).one()
    assert verify_password(DEMO_PASSWORD, user.hashed_password)

    categories = {limit.category for limit in user.budget_limits}
    assert categories == set(DEFAULT_LIMITS)
    assert len(user.budget_limits) == len(DEFAULT_LIMITS)


def test_seed_is_idempotent(db_session):
    seed_demo_user(db_session)
    seed_demo_user(db_session)

    users = db_session.query(User).filter(User.email == DEMO_EMAIL).all()
    assert len(users) == 1
    assert len(users[0].budget_limits) == len(DEFAULT_LIMITS)


def test_seed_adds_only_missing_categories(db_session):
    seed_demo_user(db_session)
    user = db_session.query(User).filter(User.email == DEMO_EMAIL).one()

    # Remove one limit, then re-seed; only the missing one should be recreated.
    removed_category = next(iter(DEFAULT_LIMITS))
    limit = next(l for l in user.budget_limits if l.category == removed_category)
    db_session.delete(limit)
    db_session.commit()

    seed_demo_user(db_session)
    db_session.refresh(user)
    categories = {limit.category for limit in user.budget_limits}
    assert categories == set(DEFAULT_LIMITS)


def test_seed_limit_amounts_match_defaults(db_session):
    seed_demo_user(db_session)
    user = db_session.query(User).filter(User.email == DEMO_EMAIL).one()
    amounts = {limit.category: float(limit.monthly_limit) for limit in user.budget_limits}
    assert amounts == {k: float(v) for k, v in DEFAULT_LIMITS.items()}
