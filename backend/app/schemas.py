from pydantic import BaseModel, Field


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    email: str
    password: str


class BudgetLimitRead(BaseModel):
    id: int
    category: str
    monthly_limit: float

    model_config = {"from_attributes": True}


class BudgetLimitInput(BaseModel):
    category: str = Field(min_length=1, max_length=100)
    monthly_limit: float = Field(gt=0)


class BudgetLimitsUpdate(BaseModel):
    limits: list[BudgetLimitInput]
