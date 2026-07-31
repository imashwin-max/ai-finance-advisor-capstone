from app.auth import hash_password
from app.models import User


def test_login_success_returns_token(client, db_session):
    db_session.add(
        User(email="login@example.com", hashed_password=hash_password("pw12345"))
    )
    db_session.commit()

    resp = client.post(
        "/auth/login", json={"email": "login@example.com", "password": "pw12345"}
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]


def test_login_wrong_password_returns_401(client, db_session):
    db_session.add(
        User(email="login@example.com", hashed_password=hash_password("pw12345"))
    )
    db_session.commit()

    resp = client.post(
        "/auth/login", json={"email": "login@example.com", "password": "wrong"}
    )
    assert resp.status_code == 401
    assert resp.json()["detail"] == "Invalid email or password"


def test_login_unknown_user_returns_401(client):
    resp = client.post(
        "/auth/login", json={"email": "nobody@example.com", "password": "pw"}
    )
    assert resp.status_code == 401


def test_login_missing_fields_returns_422(client):
    resp = client.post("/auth/login", json={"email": "a@b.com"})
    assert resp.status_code == 422
