from sqlalchemy.orm import Session

from app.auth import hash_password
from app.database import SessionLocal
from app.models import BudgetLimit, User

DEMO_EMAIL = "demo@example.com"
DEMO_PASSWORD = "demo1234"

DEFAULT_LIMITS = {
    "Food": 500.0,
    "Transport": 200.0,
    "Entertainment": 150.0,
    "Shopping": 300.0,
    "Utilities": 250.0,
    "Healthcare": 100.0,
    "Other": 200.0,
}


def seed_demo_user(db: Session) -> None:
    user = db.query(User).filter(User.email == DEMO_EMAIL).first()
    if user is None:
        user = User(email=DEMO_EMAIL, hashed_password=hash_password(DEMO_PASSWORD))
        db.add(user)
        db.commit()
        db.refresh(user)

    existing_categories = {limit.category for limit in user.budget_limits}
    for category, amount in DEFAULT_LIMITS.items():
        if category not in existing_categories:
            db.add(BudgetLimit(user_id=user.id, category=category, monthly_limit=amount))

    db.commit()
