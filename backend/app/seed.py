from sqlalchemy.orm import Session

from app.auth import hash_password
from app.constants import DEFAULT_BUDGET_LIMITS
from app.crud import get_user_by_email
from app.models import BudgetLimit, User

DEMO_EMAIL = "demo@example.com"
DEMO_PASSWORD = "demo1234"


def seed_demo_user(db: Session) -> None:
    user = get_user_by_email(db, DEMO_EMAIL)
    if user is None:
        user = User(email=DEMO_EMAIL, hashed_password=hash_password(DEMO_PASSWORD))
        db.add(user)
        db.commit()
        db.refresh(user)

    existing_categories = {limit.category for limit in user.budget_limits}
    for category, amount in DEFAULT_BUDGET_LIMITS.items():
        if category not in existing_categories:
            db.add(BudgetLimit(user_id=user.id, category=category, monthly_limit=amount))

    db.commit()
