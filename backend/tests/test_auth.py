from datetime import timedelta

import pytest
from jose import jwt

from app import auth
from app.config import settings
from app.models import User


def test_hash_password_is_not_plaintext():
    hashed = auth.hash_password("secret123")
    assert hashed != "secret123"
    assert isinstance(hashed, str)


def test_verify_password_roundtrip():
    hashed = auth.hash_password("secret123")
    assert auth.verify_password("secret123", hashed) is True
    assert auth.verify_password("wrong", hashed) is False


def test_hash_password_uses_random_salt():
    assert auth.hash_password("secret123") != auth.hash_password("secret123")


def test_create_access_token_encodes_subject():
    token = auth.create_access_token("alice@example.com")
    payload = jwt.decode(token, settings.secret_key, algorithms=[auth.ALGORITHM])
    assert payload["sub"] == "alice@example.com"
    assert "exp" in payload


def test_decode_access_token_returns_subject():
    token = auth.create_access_token("bob@example.com")
    assert auth.decode_access_token(token) == "bob@example.com"


def test_decode_access_token_invalid_returns_none():
    assert auth.decode_access_token("not-a-real-token") is None


def test_decode_access_token_wrong_secret_returns_none():
    token = jwt.encode(
        {"sub": "x@example.com"}, "a-different-secret", algorithm=auth.ALGORITHM
    )
    assert auth.decode_access_token(token) is None


def test_decode_expired_token_returns_none():
    from datetime import datetime, timezone

    expired = datetime.now(timezone.utc) - timedelta(minutes=1)
    token = jwt.encode(
        {"sub": "x@example.com", "exp": expired},
        settings.secret_key,
        algorithm=auth.ALGORITHM,
    )
    assert auth.decode_access_token(token) is None


def test_authenticate_user_success(db_session):
    db_session.add(
        User(email="c@example.com", hashed_password=auth.hash_password("pw12345"))
    )
    db_session.commit()

    result = auth.authenticate_user(db_session, "c@example.com", "pw12345")
    assert result is not None
    assert result.email == "c@example.com"


def test_authenticate_user_wrong_password(db_session):
    db_session.add(
        User(email="c@example.com", hashed_password=auth.hash_password("pw12345"))
    )
    db_session.commit()
    assert auth.authenticate_user(db_session, "c@example.com", "nope") is None


def test_authenticate_user_unknown_email(db_session):
    assert auth.authenticate_user(db_session, "missing@example.com", "pw") is None
