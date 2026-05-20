import pytest
from unittest.mock import MagicMock, patch
from raroc_agent.agent import RarocAgent
from raroc_agent.config import Settings


@pytest.fixture
def settings(monkeypatch):
    monkeypatch.setenv("RAROC_PROVIDER", "gemini")
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.setenv("RAROC_DOCS_DIR", "docs")
    return Settings()


def test_agent_delegates_ask_to_provider(settings):
    mock_provider = MagicMock()
    mock_provider.ask.return_value = "El RAROC es una métrica de rentabilidad ajustada al riesgo."

    with patch("raroc_agent.agent.get_provider", return_value=mock_provider):
        agent = RarocAgent(system_prompt="You are RAROC.", settings=settings)
        result = agent.ask("¿Qué es el RAROC?")

    mock_provider.ask.assert_called_once_with("¿Qué es el RAROC?")
    assert result == "El RAROC es una métrica de rentabilidad ajustada al riesgo."


def test_agent_delegates_reset_to_provider(settings):
    mock_provider = MagicMock()

    with patch("raroc_agent.agent.get_provider", return_value=mock_provider):
        agent = RarocAgent(system_prompt="You are RAROC.", settings=settings)
        agent.reset()

    mock_provider.reset.assert_called_once()


def test_agent_passes_system_prompt_to_provider(settings):
    mock_provider = MagicMock()

    with patch("raroc_agent.agent.get_provider", return_value=mock_provider) as mock_factory:
        RarocAgent(system_prompt="Custom system prompt.", settings=settings)

    args, _ = mock_factory.call_args
    assert args[1] == "Custom system prompt."


def test_agent_passes_settings_to_provider(settings):
    mock_provider = MagicMock()

    with patch("raroc_agent.agent.get_provider", return_value=mock_provider) as mock_factory:
        RarocAgent(system_prompt="You are RAROC.", settings=settings)

    args, _ = mock_factory.call_args
    assert args[0] is settings
