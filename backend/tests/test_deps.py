import pytest
from fastapi import HTTPException

from app.auth import create_access_token, hash_password
from app.deps import get_current_user
from app.models import User


def test_get_current_user_returns_user(db_session):
    db_session.add(
        User(email="d@example.com", hashed_password=hash_password("pw12345"))
    )
    db_session.commit()

    token = create_access_token("d@example.com")
    result = get_current_user(token=token, db=db_session)
    assert result.email == "d@example.com"


def test_get_current_user_invalid_token(db_session):
    with pytest.raises(HTTPException) as exc:
        get_current_user(token="garbage", db=db_session)
    assert exc.value.status_code == 401
    assert exc.value.detail == "Invalid credentials"


def test_get_current_user_missing_user(db_session):
    token = create_access_token("ghost@example.com")
    with pytest.raises(HTTPException) as exc:
        get_current_user(token=token, db=db_session)
    assert exc.value.status_code == 401
    assert exc.value.detail == "User not found"
