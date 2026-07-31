from sqlalchemy import ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))

    budget_limits: Mapped[list["BudgetLimit"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )


class BudgetLimit(Base):
    __tablename__ = "budget_limits"
    __table_args__ = (UniqueConstraint("user_id", "category", name="uq_user_category"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    category: Mapped[str] = mapped_column(String(100))
    monthly_limit: Mapped[float] = mapped_column(Numeric(10, 2))

    user: Mapped["User"] = relationship(back_populates="budget_limits")
