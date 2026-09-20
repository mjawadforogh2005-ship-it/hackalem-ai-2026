from unittest.mock import patch
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    r = client.get("/")
    assert r.status_code == 200


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"


def test_register_and_login():
    r = client.post("/api/auth/register", json={
        "email": "test@example.com",
        "password": "secret12345",
    })
    assert r.status_code in (200, 400)

    r = client.post("/api/auth/login", data={
        "username": "test@example.com",
        "password": "secret12345",
    })
    assert r.status_code == 200
    assert "access_token" in r.json()


def test_register_weak_password():
    r = client.post("/api/auth/register", json={
        "email": "weak@example.com",
        "password": "123",
    })
    assert r.status_code == 422  # validation error


def _get_token():
    client.post("/api/auth/register", json={
        "email": "agenttest@example.com",
        "password": "secret12345",
    })
    r = client.post("/api/auth/login", data={
        "username": "agenttest@example.com",
        "password": "secret12345",
    })
    return r.json()["access_token"]


@patch("api.routes.run_agent")
def test_agent_calculation(mock_run):
    mock_run.return_value = {"result": "96", "tools_used": [], "status": "success"}
    token = _get_token()
    r = client.post(
        "/api/agent/run",
        json={"prompt": "What is 12 * 8?"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert r.status_code == 200
    assert "96" in r.json()["result"]


def test_agent_unauthorized():
    r = client.post("/api/agent/run", json={"prompt": "hello"})
    assert r.status_code == 401


def test_security_headers():
    r = client.get("/")
    assert r.headers.get("X-Content-Type-Options") == "nosniff"
    assert r.headers.get("X-Frame-Options") == "DENY"