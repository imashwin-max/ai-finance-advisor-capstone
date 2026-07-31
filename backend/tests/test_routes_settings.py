from app.routes.settings import DEFAULT_CATEGORIES


def test_get_budget_limits_seeds_defaults(auth_client):
    resp = auth_client.get("/settings/budget-limits")
    assert resp.status_code == 200
    body = resp.json()
    assert [item["category"] for item in body] == sorted(DEFAULT_CATEGORIES)
    assert all(item["monthly_limit"] == 0 for item in body)


def test_get_budget_limits_is_sorted_by_category(auth_client):
    body = auth_client.get("/settings/budget-limits").json()
    categories = [item["category"] for item in body]
    assert categories == sorted(categories)


def test_get_budget_limits_requires_auth(client):
    resp = client.get("/settings/budget-limits")
    assert resp.status_code == 401


def test_update_budget_limits_changes_existing(auth_client):
    resp = auth_client.put(
        "/settings/budget-limits",
        json={"limits": [{"category": "Food", "monthly_limit": 123.45}]},
    )
    assert resp.status_code == 200
    body = {item["category"]: item["monthly_limit"] for item in resp.json()}
    assert body["Food"] == 123.45
    # Untouched categories keep their default of 0.
    assert body["Transport"] == 0


def test_update_budget_limits_creates_new_category(auth_client):
    resp = auth_client.put(
        "/settings/budget-limits",
        json={"limits": [{"category": "Travel", "monthly_limit": 50}]},
    )
    assert resp.status_code == 200
    body = {item["category"]: item["monthly_limit"] for item in resp.json()}
    assert body["Travel"] == 50


def test_update_budget_limits_persists_between_requests(auth_client):
    auth_client.put(
        "/settings/budget-limits",
        json={"limits": [{"category": "Food", "monthly_limit": 200}]},
    )
    body = {item["category"]: item["monthly_limit"] for item in auth_client.get(
        "/settings/budget-limits"
    ).json()}
    assert body["Food"] == 200


def test_update_budget_limits_rejects_invalid_payload(auth_client):
    resp = auth_client.put(
        "/settings/budget-limits",
        json={"limits": [{"category": "Food", "monthly_limit": -5}]},
    )
    assert resp.status_code == 422


def test_update_budget_limits_requires_auth(client):
    resp = client.put(
        "/settings/budget-limits",
        json={"limits": [{"category": "Food", "monthly_limit": 10}]},
    )
    assert resp.status_code == 401
