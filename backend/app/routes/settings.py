from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models import BudgetLimit, User
from app.schemas import BudgetLimitRead, BudgetLimitsUpdate

router = APIRouter(prefix="/settings", tags=["settings"])

DEFAULT_CATEGORIES = [
    "Food",
    "Transport",
    "Entertainment",
    "Shopping",
    "Utilities",
    "Healthcare",
    "Other",
]


def _ensure_default_limits(db: Session, user: User) -> list[BudgetLimit]:
    existing = {limit.category: limit for limit in user.budget_limits}
    created = False

    for category in DEFAULT_CATEGORIES:
        if category not in existing:
            limit = BudgetLimit(user_id=user.id, category=category, monthly_limit=0)
            db.add(limit)
            created = True

    if created:
        try:
            db.commit()
        except SQLAlchemyError as exc:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to initialize default budget limits.",
            ) from exc
        db.refresh(user)

    return sorted(user.budget_limits, key=lambda item: item.category)


@router.get("/budget-limits", response_model=list[BudgetLimitRead])
def get_budget_limits(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return _ensure_default_limits(db, current_user)


@router.put("/budget-limits", response_model=list[BudgetLimitRead])
def update_budget_limits(
    payload: BudgetLimitsUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    limits = _ensure_default_limits(db, current_user)
    limits_by_category = {limit.category: limit for limit in limits}

    for item in payload.limits:
        limit = limits_by_category.get(item.category)
        if limit is None:
            limit = BudgetLimit(
                user_id=current_user.id,
                category=item.category,
                monthly_limit=item.monthly_limit,
            )
            db.add(limit)
        else:
            limit.monthly_limit = item.monthly_limit

    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Duplicate category in budget limits.",
        ) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save budget limits.",
        ) from exc

    db.refresh(current_user)
    return sorted(current_user.budget_limits, key=lambda item: item.category)
