import pytest
from unittest.mock import MagicMock, patch
from fastapi.testclient import TestClient
from raroc_agent.api import app

VALID_KEY = "test-secret"
VALID_HEADERS = {"X-API-Key": VALID_KEY}


@pytest.fixture
def api_client(monkeypatch):
    """TestClient with env vars set and load_system_prompt mocked for startup."""
    monkeypatch.setenv("API_KEY", VALID_KEY)
    monkeypatch.setenv("GOOGLE_API_KEY", "fake-key")
    monkeypatch.setenv("RAROC_PROVIDER", "gemini")
    monkeypatch.setenv("RAROC_DOCS_DIR", "docs")
    with patch("raroc_agent.api.load_system_prompt", return_value="Mocked system prompt"):
        with TestClient(app) as client:
            yield client


def test_ask_valid_key_returns_answer(api_client):
    mock_provider = MagicMock()
    mock_provider.ask.return_value = "El RAROC es una métrica de rentabilidad ajustada al riesgo."
    with patch("raroc_agent.api.get_provider", return_value=mock_provider):
        response = api_client.post(
            "/ask",
            json={"question": "¿Qué es el RAROC?"},
            headers=VALID_HEADERS,
        )
    assert response.status_code == 200
    assert response.json()["answer"] == "El RAROC es una métrica de rentabilidad ajustada al riesgo."


def test_ask_missing_key_returns_401(api_client):
    response = api_client.post("/ask", json={"question": "test"})
    assert response.status_code == 401
    assert response.json()["detail"] == "Missing API key"


def test_ask_wrong_key_returns_401(api_client):
    response = api_client.post(
        "/ask",
        json={"question": "test"},
        headers={"X-API-Key": "wrong-key"},
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid API key"


def test_ask_provider_error_returns_502(api_client):
    mock_provider = MagicMock()
    mock_provider.ask.side_effect = Exception("API unavailable")
    with patch("raroc_agent.api.get_provider", return_value=mock_provider):
        response = api_client.post("/ask", json={"question": "test"}, headers=VALID_HEADERS)
    assert response.status_code == 502
    assert response.json()["detail"] == "Provider error: API unavailable"


def test_health_returns_ok(api_client):
    response = api_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_auth_not_enforced(api_client):
    # Wrong key must not affect the health endpoint — no auth dependency there
    response = api_client.get("/health", headers={"X-API-Key": "totally-wrong-key"})
    assert response.status_code == 200
