import os
import pytest
from raroc_agent.config import Settings


def test_settings_loads_docs_dir_from_env(tmp_path, monkeypatch):
    monkeypatch.setenv("RAROC_DOCS_DIR", str(tmp_path))
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    settings = Settings()
    assert settings.docs_dir == tmp_path


def test_settings_default_model(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    monkeypatch.delenv("RAROC_MODEL", raising=False)
    settings = Settings()
    assert settings.model == "claude-opus-4-5"


def test_settings_raises_when_api_key_missing(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    with pytest.raises(ValueError, match="ANTHROPIC_API_KEY"):
        Settings()
