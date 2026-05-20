import pytest
from unittest.mock import MagicMock, patch
from raroc_agent.cli import build_agent, run_single_query


@pytest.fixture
def mock_response():
    response = MagicMock()
    response.content = [MagicMock(text="El RAROC es el cociente entre resultado ajustado al riesgo y capital.")]
    return response


def test_build_agent_loads_all_docs(docs_dir, monkeypatch, mock_response):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    monkeypatch.setenv("RAROC_DOCS_DIR", str(docs_dir))

    with patch("raroc_agent.agent.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_response

        agent = build_agent()
        # System prompt should contain content from all 4 docs
        assert "You are an agent." in agent.system_prompt
        assert "RARoc formula is X." in agent.system_prompt
        assert "Think step by step." in agent.system_prompt
        assert "Public: anything public." in agent.system_prompt


def test_run_single_query_calls_agent_and_prints(docs_dir, monkeypatch, mock_response, capsys):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    monkeypatch.setenv("RAROC_DOCS_DIR", str(docs_dir))

    with patch("raroc_agent.agent.anthropic.Anthropic") as MockClient:
        mock_client = MockClient.return_value
        mock_client.messages.create.return_value = mock_response

        agent = build_agent()
        run_single_query(agent, "¿Qué es el RAROC?")

        mock_client.messages.create.assert_called_once()
        call_kwargs = mock_client.messages.create.call_args.kwargs
        assert call_kwargs["messages"][0]["content"] == "¿Qué es el RAROC?"
