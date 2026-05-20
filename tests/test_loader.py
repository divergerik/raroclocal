import os
import pytest
from raroc_agent.config import Settings
from raroc_agent.loader import load_system_prompt


# ── Config tests ────────────────────────────────────────────────────────────

def test_settings_loads_docs_dir_from_env(tmp_path, monkeypatch):
    monkeypatch.setenv("RAROC_DOCS_DIR", str(tmp_path))
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.delenv("RAROC_PROVIDER", raising=False)
    settings = Settings()
    assert settings.docs_dir == tmp_path


def test_settings_default_provider_is_gemini(monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.delenv("RAROC_PROVIDER", raising=False)
    settings = Settings()
    assert settings.provider == "gemini"


def test_settings_default_model_gemini(monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.setenv("RAROC_PROVIDER", "gemini")
    monkeypatch.delenv("RAROC_MODEL", raising=False)
    settings = Settings()
    assert settings.model == "gemini-3.1-flash"


def test_settings_default_model_anthropic(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    monkeypatch.setenv("RAROC_PROVIDER", "anthropic")
    monkeypatch.delenv("RAROC_MODEL", raising=False)
    settings = Settings()
    assert settings.model == "claude-opus-4-5"


def test_settings_raises_when_gemini_key_missing(monkeypatch):
    monkeypatch.setenv("RAROC_PROVIDER", "gemini")
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    with pytest.raises(ValueError, match="GOOGLE_API_KEY"):
        Settings()


def test_settings_raises_when_anthropic_key_missing(monkeypatch):
    monkeypatch.setenv("RAROC_PROVIDER", "anthropic")
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    with pytest.raises(ValueError, match="ANTHROPIC_API_KEY"):
        Settings()


def test_settings_raises_on_unknown_provider(monkeypatch):
    monkeypatch.setenv("RAROC_PROVIDER", "openai")
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    with pytest.raises(ValueError, match="openai"):
        Settings()


# ── Loader tests ─────────────────────────────────────────────────────────────

def test_load_system_prompt_contains_all_docs(docs_dir, monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    prompt = load_system_prompt(docs_dir)
    assert "You are an agent." in prompt
    assert "RARoc formula is X." in prompt
    assert "Think step by step." in prompt
    assert "Public: anything public." in prompt


def test_load_system_prompt_order_knowledge_before_framework(docs_dir, monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    prompt = load_system_prompt(docs_dir)
    kb_pos = prompt.index("KNOWLEDGE_BASE")
    rf_pos = prompt.index("REASONING_FRAMEWORK")
    assert kb_pos < rf_pos, "KNOWLEDGE_BASE must appear before REASONING_FRAMEWORK"


def test_load_system_prompt_raises_on_missing_doc(tmp_path, monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    # Only create 3 of 4 required docs
    (tmp_path / "system_prompt.md").write_text("# SYS")
    (tmp_path / "knowledge_base.md").write_text("# KB")
    (tmp_path / "reasoning_framework.md").write_text("# RF")
    # data_classification_policy.md intentionally missing
    with pytest.raises(FileNotFoundError, match="data_classification_policy.md"):
        load_system_prompt(tmp_path)
