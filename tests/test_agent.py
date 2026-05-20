import pytest
from unittest.mock import MagicMock, patch
from raroc_agent.agent import RarocAgent
from raroc_agent.config import Settings


@pytest.fixture
def settings(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    monkeypatch.setenv("RAROC_DOCS_DIR", "docs")
    return Settings()


@pytest.fixture
def mock_anthropic_response():
    response = MagicMock()
    response.content = [MagicMock(text="El RAROC es una métrica de rentabilidad ajustada al riesgo.")]
    return response


def test_agent_sends_user_message_to_api(settings, mock_anthropic_response):
    with patch("raroc_agent.agent.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_anthropic_response

        agent = RarocAgent(system_prompt="You are RAROC agent.", settings=settings)
        response = agent.ask("¿Qué es el RAROC?")

        mock_client.messages.create.assert_called_once()
        call_kwargs = mock_client.messages.create.call_args.kwargs
        assert call_kwargs["messages"][0]["role"] == "user"
        assert call_kwargs["messages"][0]["content"] == "¿Qué es el RAROC?"


def test_agent_returns_text_from_response(settings, mock_anthropic_response):
    with patch("raroc_agent.agent.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_anthropic_response

        agent = RarocAgent(system_prompt="You are RAROC agent.", settings=settings)
        response = agent.ask("¿Qué es el RAROC?")

        assert response == "El RAROC es una métrica de rentabilidad ajustada al riesgo."


def test_agent_maintains_conversation_history(settings, mock_anthropic_response):
    with patch("raroc_agent.agent.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_anthropic_response

        agent = RarocAgent(system_prompt="You are RAROC agent.", settings=settings)
        agent.ask("Primera pregunta")
        agent.ask("Segunda pregunta")

        second_call_kwargs = mock_client.messages.create.call_args.kwargs
        messages = second_call_kwargs["messages"]
        # history: user1, assistant1, user2
        assert len(messages) == 3
        assert messages[0]["role"] == "user"
        assert messages[1]["role"] == "assistant"
        assert messages[2]["role"] == "user"
        assert messages[2]["content"] == "Segunda pregunta"


def test_agent_reset_clears_history(settings, mock_anthropic_response):
    with patch("raroc_agent.agent.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_anthropic_response

        agent = RarocAgent(system_prompt="You are RAROC agent.", settings=settings)
        agent.ask("Primera pregunta")
        agent.reset()
        agent.ask("Después del reset")

        last_call_kwargs = mock_client.messages.create.call_args.kwargs
        assert len(last_call_kwargs["messages"]) == 1


def test_agent_uses_model_from_settings(settings, mock_anthropic_response):
    with patch("raroc_agent.agent.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_anthropic_response

        agent = RarocAgent(system_prompt="You are RAROC agent.", settings=settings)
        agent.ask("Test")

        call_kwargs = mock_client.messages.create.call_args.kwargs
        assert call_kwargs["model"] == settings.model
