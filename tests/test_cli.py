import pytest
from unittest.mock import MagicMock, patch
from raroc_agent.cli import build_agent, run_single_query


@pytest.fixture
def mock_provider():
    provider = MagicMock()
    provider.ask.return_value = "El RAROC es el cociente entre resultado ajustado al riesgo y capital."
    return provider


def test_build_agent_loads_all_docs(docs_dir, monkeypatch, mock_provider):
    monkeypatch.setenv("RAROC_PROVIDER", "gemini")
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.setenv("RAROC_DOCS_DIR", str(docs_dir))

    with patch("raroc_agent.agent.get_provider", return_value=mock_provider):
        agent = build_agent()
        # System prompt should contain content from all 4 docs
        assert "You are an agent." in agent.system_prompt
        assert "RARoc formula is X." in agent.system_prompt
        assert "Think step by step." in agent.system_prompt
        assert "Public: anything public." in agent.system_prompt


def test_run_single_query_calls_agent_and_prints(docs_dir, monkeypatch, mock_provider, capsys):
    monkeypatch.setenv("RAROC_PROVIDER", "gemini")
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.setenv("RAROC_DOCS_DIR", str(docs_dir))

    with patch("raroc_agent.agent.get_provider", return_value=mock_provider):
        agent = build_agent()
        run_single_query(agent, "¿Qué es el RAROC?")

        mock_provider.ask.assert_called_once_with("¿Qué es el RAROC?")
