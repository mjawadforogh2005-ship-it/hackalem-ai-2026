from unittest.mock import patch
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def _get_token():
    client.post("/api/auth/register", json={
        "email": "ext@example.com",
        "password": "secret12345",
    })
    r = client.post("/api/auth/login", data={
        "username": "ext@example.com",
        "password": "secret12345",
    })
    return r.json()["access_token"]


@patch("api.routes.run_agent")
def test_weather_tool(mock_run):
    mock_run.return_value = {"result": "Astana: +15°C", "tools_used": [], "status": "success"}
    token = _get_token()
    r = client.post(
        "/api/agent/run",
        json={"prompt": "Weather in Astana?"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert r.status_code == 200
    assert "Astana" in r.json()["result"]