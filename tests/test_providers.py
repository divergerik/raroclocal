import pytest
from unittest.mock import MagicMock, patch
from raroc_agent.config import Settings
from raroc_agent.providers.anthropic_provider import AnthropicProvider


# ── Shared fixtures ──────────────────────────────────────────────────────────

@pytest.fixture
def anthropic_settings(monkeypatch):
    monkeypatch.setenv("RAROC_PROVIDER", "anthropic")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    monkeypatch.delenv("RAROC_MODEL", raising=False)
    return Settings()


@pytest.fixture
def mock_anthropic_response():
    response = MagicMock()
    response.content = [MagicMock(text="El RAROC es una métrica de rentabilidad ajustada al riesgo.")]
    return response


# ── AnthropicProvider tests ──────────────────────────────────────────────────

def test_anthropic_provider_sends_user_message(anthropic_settings, mock_anthropic_response):
    with patch("raroc_agent.providers.anthropic_provider.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_anthropic_response

        provider = AnthropicProvider(system_prompt="You are RAROC.", settings=anthropic_settings)
        provider.ask("¿Qué es el RAROC?")

        call_kwargs = mock_client.messages.create.call_args.kwargs
        assert call_kwargs["messages"][0]["role"] == "user"
        assert call_kwargs["messages"][0]["content"] == "¿Qué es el RAROC?"


def test_anthropic_provider_returns_text(anthropic_settings, mock_anthropic_response):
    with patch("raroc_agent.providers.anthropic_provider.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_anthropic_response

        provider = AnthropicProvider(system_prompt="You are RAROC.", settings=anthropic_settings)
        result = provider.ask("¿Qué es el RAROC?")

        assert result == "El RAROC es una métrica de rentabilidad ajustada al riesgo."


def test_anthropic_provider_maintains_history(anthropic_settings, mock_anthropic_response):
    with patch("raroc_agent.providers.anthropic_provider.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_anthropic_response

        provider = AnthropicProvider(system_prompt="You are RAROC.", settings=anthropic_settings)
        provider.ask("Primera pregunta")
        provider.ask("Segunda pregunta")

        call_kwargs = mock_client.messages.create.call_args.kwargs
        messages = call_kwargs["messages"]
        assert len(messages) == 3
        assert messages[0]["role"] == "user"
        assert messages[1]["role"] == "assistant"
        assert messages[2]["role"] == "user"
        assert messages[2]["content"] == "Segunda pregunta"


def test_anthropic_provider_reset_clears_history(anthropic_settings, mock_anthropic_response):
    with patch("raroc_agent.providers.anthropic_provider.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_anthropic_response

        provider = AnthropicProvider(system_prompt="You are RAROC.", settings=anthropic_settings)
        provider.ask("Primera pregunta")
        provider.reset()
        provider.ask("Después del reset")

        call_kwargs = mock_client.messages.create.call_args.kwargs
        assert len(call_kwargs["messages"]) == 1


def test_anthropic_provider_uses_model_from_settings(anthropic_settings, mock_anthropic_response):
    with patch("raroc_agent.providers.anthropic_provider.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_anthropic_response

        provider = AnthropicProvider(system_prompt="You are RAROC.", settings=anthropic_settings)
        provider.ask("Test")

        call_kwargs = mock_client.messages.create.call_args.kwargs
        assert call_kwargs["model"] == "claude-opus-4-5"
