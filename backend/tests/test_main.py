from app.main import app, on_startup, health_check


def test_health_check_endpoint(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_health_check_function_directly():
    assert health_check() == {"status": "ok"}


def test_routers_are_registered(client):
    paths = client.get("/openapi.json").json()["paths"]
    assert "/auth/login" in paths
    assert "/settings/budget-limits" in paths
    assert "/health" in paths


def test_on_startup_creates_schema_and_seeds(monkeypatch):
    calls = {"create_all": False, "seeded": False}

    class FakeMeta:
        def create_all(self, bind):
            calls["create_all"] = True

    class FakeBase:
        metadata = FakeMeta()

    class FakeSession:
        def close(self):
            pass

    import app.main as main_module

    monkeypatch.setattr(main_module, "Base", FakeBase)
    monkeypatch.setattr(main_module, "SessionLocal", lambda: FakeSession())
    monkeypatch.setattr(main_module, "engine", object())
    monkeypatch.setattr(
        main_module, "seed_demo_user", lambda db: calls.__setitem__("seeded", True)
    )

    on_startup()
    assert calls["create_all"] is True
    assert calls["seeded"] is True
