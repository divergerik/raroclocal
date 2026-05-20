# Gemini Provider Abstraction Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a `providers/` package so the RAROC agent runs on Gemini (default) or Anthropic, selected via `RAROC_PROVIDER` env var.

**Architecture:** `BaseProvider` Protocol in `providers/base.py`; `GeminiProvider` (google-genai chat sessions) and `AnthropicProvider` (extracted from agent.py) as concrete implementations; `get_provider(settings, system_prompt)` factory in `providers/__init__.py`; `RarocAgent` becomes a thin shell that delegates `ask()`/`reset()` to the provider.

**Tech Stack:** Python 3.11, `google-genai>=1.0.0` (new SDK), `anthropic>=0.40.0`, `pytest`, `unittest.mock`

---

## File Structure

```
src/raroc_agent/
  providers/
    __init__.py            ← get_provider() factory (CREATE)
    base.py                ← BaseProvider Protocol (CREATE)
    anthropic_provider.py  ← extracted from agent.py (CREATE)
    gemini_provider.py     ← new Gemini implementation (CREATE)
  config.py                ← add provider field, per-provider key+model logic (MODIFY)
  agent.py                 ← thin shell, remove Anthropic import (MODIFY)

tests/
  test_providers.py        ← new, isolated tests per provider (CREATE)
  test_agent.py            ← replace Anthropic mock with provider mock (MODIFY)
  test_cli.py              ← update env vars + patch target (MODIFY)

pyproject.toml             ← add google-genai (MODIFY)
.env.example               ← add GOOGLE_API_KEY, RAROC_PROVIDER (MODIFY)
```

---

## Task 1: Add google-genai dependency + BaseProvider scaffold

**Files:**
- Modify: `pyproject.toml`
- Create: `src/raroc_agent/providers/__init__.py`
- Create: `src/raroc_agent/providers/base.py`

- [ ] **Step 1: Add `google-genai` to `pyproject.toml`**

Replace the dependencies block:

```toml
dependencies = [
    "anthropic>=0.40.0",
    "google-genai>=1.0.0",
    "python-dotenv>=1.0.0",
    "rich>=13.0.0",
]
```

- [ ] **Step 2: Install updated deps**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/pip install -e "/Users/erikmuniain/Projects/BM-RAROC[dev]"
```

Expected: `Successfully installed google-genai-...`

- [ ] **Step 3: Create `src/raroc_agent/providers/__init__.py` (empty for now)**

```python
# Provider factory — populated in Task 5
```

- [ ] **Step 4: Create `src/raroc_agent/providers/base.py`**

```python
from typing import Protocol


class BaseProvider(Protocol):
    """Common interface for all LLM provider implementations."""

    def ask(self, user_message: str) -> str:
        """Send a message and return the assistant reply."""
        ...

    def reset(self) -> None:
        """Clear conversation history to start a new session."""
        ...
```

- [ ] **Step 5: Verify imports work**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -c "from raroc_agent.providers.base import BaseProvider; from google import genai; print('OK')"
```

Expected: `OK`

- [ ] **Step 6: Run existing tests to confirm nothing broke**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/ -v
```

Expected: `13 passed`

- [ ] **Step 7: Commit**

```bash
git add pyproject.toml src/raroc_agent/providers/
git commit -m "chore: add google-genai dep and BaseProvider protocol"
```

---

## Task 2: Update config.py — provider-aware settings

**Files:**
- Modify: `src/raroc_agent/config.py`
- Modify: `tests/test_loader.py` (update 3 existing config tests + add 3 new)

- [ ] **Step 1: Add failing tests to `tests/test_loader.py`**

Replace the 3 existing config tests and add 3 new ones. The full updated config section (lines 1–52 of test_loader.py, keeping loader tests untouched below):

```python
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
```

- [ ] **Step 2: Run — expect FAIL**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/test_loader.py -v -k "settings"
```

Expected: several failures (`AssertionError`, `ValueError` not raised, etc.)

- [ ] **Step 3: Rewrite `src/raroc_agent/config.py`**

```python
import os
from dataclasses import dataclass, field
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Required doc filenames in /docs
REQUIRED_DOCS = [
    "system_prompt.md",
    "knowledge_base.md",
    "reasoning_framework.md",
    "data_classification_policy.md",
]

SUPPORTED_PROVIDERS = {"gemini", "anthropic"}

DEFAULT_MODELS = {
    "gemini": "gemini-3.1-flash",
    "anthropic": "claude-opus-4-5",
}


@dataclass
class Settings:
    docs_dir: Path = field(default_factory=lambda: Path(os.getenv("RAROC_DOCS_DIR", "docs")))
    provider: str = field(default_factory=lambda: os.getenv("RAROC_PROVIDER", "gemini"))
    model: str = field(default_factory=lambda: os.getenv("RAROC_MODEL", ""))
    max_tokens: int = 2048
    api_key: str = field(default="", init=False)

    def __post_init__(self):
        self.docs_dir = Path(self.docs_dir)

        if self.provider not in SUPPORTED_PROVIDERS:
            raise ValueError(
                f"Unknown provider '{self.provider}'. "
                f"Supported providers: {sorted(SUPPORTED_PROVIDERS)}"
            )

        # Provider-aware model default
        if not self.model:
            self.model = DEFAULT_MODELS[self.provider]

        # Provider-aware API key selection
        if self.provider == "gemini":
            self.api_key = os.environ.get("GOOGLE_API_KEY", "")
            key_name = "GOOGLE_API_KEY"
        else:
            self.api_key = os.environ.get("ANTHROPIC_API_KEY", "")
            key_name = "ANTHROPIC_API_KEY"

        if not self.api_key:
            raise ValueError(
                f"{key_name} environment variable is not set. "
                "Copy .env.example to .env and add your key."
            )
```

- [ ] **Step 4: Run — expect PASS**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/test_loader.py -v
```

Expected: `10 passed` (7 config + 3 loader)

- [ ] **Step 5: Commit**

```bash
git add src/raroc_agent/config.py tests/test_loader.py
git commit -m "feat: add provider-aware Settings with Gemini/Anthropic key selection"
```

---

## Task 3: AnthropicProvider

**Files:**
- Create: `src/raroc_agent/providers/anthropic_provider.py`
- Create: `tests/test_providers.py` (Anthropic section only)

- [ ] **Step 1: Create `tests/test_providers.py` with Anthropic tests**

```python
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
```

- [ ] **Step 2: Run — expect FAIL**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/test_providers.py -v -k "anthropic"
```

Expected: `ImportError: cannot import name 'AnthropicProvider'`

- [ ] **Step 3: Create `src/raroc_agent/providers/anthropic_provider.py`**

```python
import anthropic
from raroc_agent.config import Settings


class AnthropicProvider:
    """Anthropic Claude provider using the messages API with manual history tracking."""

    def __init__(self, system_prompt: str, settings: Settings) -> None:
        self._system_prompt = system_prompt
        self._settings = settings
        self._client = anthropic.Anthropic(api_key=settings.api_key)
        self._history: list[dict] = []

    def ask(self, user_message: str) -> str:
        """Send a message and return the assistant reply. History is preserved."""
        self._history.append({"role": "user", "content": user_message})

        response = self._client.messages.create(
            model=self._settings.model,
            max_tokens=self._settings.max_tokens,
            system=self._system_prompt,
            messages=list(self._history),
        )

        reply = response.content[0].text
        self._history.append({"role": "assistant", "content": reply})
        return reply

    def reset(self) -> None:
        """Clear conversation history to start a new session."""
        self._history = []
```

- [ ] **Step 4: Run — expect PASS**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/test_providers.py -v -k "anthropic"
```

Expected: `5 passed`

- [ ] **Step 5: Commit**

```bash
git add src/raroc_agent/providers/anthropic_provider.py tests/test_providers.py
git commit -m "feat: add AnthropicProvider extracted from agent.py"
```

---

## Task 4: GeminiProvider

**Files:**
- Create: `src/raroc_agent/providers/gemini_provider.py`
- Modify: `tests/test_providers.py` (append Gemini tests)

- [ ] **Step 1: Append Gemini tests to `tests/test_providers.py`**

```python
from raroc_agent.providers.gemini_provider import GeminiProvider


# ── Shared Gemini fixture ────────────────────────────────────────────────────

@pytest.fixture
def gemini_settings(monkeypatch):
    monkeypatch.setenv("RAROC_PROVIDER", "gemini")
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.delenv("RAROC_MODEL", raising=False)
    return Settings()


# ── GeminiProvider tests ─────────────────────────────────────────────────────

def test_gemini_provider_sends_message(gemini_settings):
    with patch("raroc_agent.providers.gemini_provider.genai.Client") as MockClient:
        mock_client = MockClient.return_value
        mock_chat = MagicMock()
        mock_client.chats.create.return_value = mock_chat
        mock_response = MagicMock()
        mock_response.text = "El RAROC es una métrica."
        mock_chat.send_message.return_value = mock_response

        provider = GeminiProvider(system_prompt="You are RAROC.", settings=gemini_settings)
        result = provider.ask("¿Qué es el RAROC?")

        mock_chat.send_message.assert_called_once_with("¿Qué es el RAROC?")
        assert result == "El RAROC es una métrica."


def test_gemini_provider_returns_response_text(gemini_settings):
    with patch("raroc_agent.providers.gemini_provider.genai.Client") as MockClient:
        mock_client = MockClient.return_value
        mock_chat = MagicMock()
        mock_client.chats.create.return_value = mock_chat
        mock_response = MagicMock()
        mock_response.text = "Respuesta esperada."
        mock_chat.send_message.return_value = mock_response

        provider = GeminiProvider(system_prompt="You are RAROC.", settings=gemini_settings)
        result = provider.ask("Pregunta")

        assert result == "Respuesta esperada."


def test_gemini_provider_reset_creates_new_chat(gemini_settings):
    with patch("raroc_agent.providers.gemini_provider.genai.Client") as MockClient:
        mock_client = MockClient.return_value
        original_chat = MagicMock()
        new_chat = MagicMock()
        mock_client.chats.create.side_effect = [original_chat, new_chat]

        provider = GeminiProvider(system_prompt="You are RAROC.", settings=gemini_settings)
        provider.reset()

        assert provider._chat is new_chat
        assert mock_client.chats.create.call_count == 2


def test_gemini_provider_uses_model_from_settings(gemini_settings):
    with patch("raroc_agent.providers.gemini_provider.genai.Client") as MockClient:
        mock_client = MockClient.return_value
        mock_client.chats.create.return_value = MagicMock()

        GeminiProvider(system_prompt="You are RAROC.", settings=gemini_settings)

        call_kwargs = mock_client.chats.create.call_args.kwargs
        assert call_kwargs["model"] == "gemini-3.1-flash"


def test_gemini_provider_passes_system_instruction(gemini_settings):
    with patch("raroc_agent.providers.gemini_provider.genai.Client") as MockClient:
        mock_client = MockClient.return_value
        mock_client.chats.create.return_value = MagicMock()

        GeminiProvider(system_prompt="Custom system prompt.", settings=gemini_settings)

        call_kwargs = mock_client.chats.create.call_args.kwargs
        assert call_kwargs["config"].system_instruction == "Custom system prompt."
```

- [ ] **Step 2: Run — expect FAIL**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/test_providers.py -v -k "gemini"
```

Expected: `ImportError: cannot import name 'GeminiProvider'`

- [ ] **Step 3: Create `src/raroc_agent/providers/gemini_provider.py`**

```python
from google import genai
from google.genai import types
from raroc_agent.config import Settings


class GeminiProvider:
    """Google Gemini provider using the google-genai SDK chat sessions."""

    def __init__(self, system_prompt: str, settings: Settings) -> None:
        self._system_prompt = system_prompt
        self._settings = settings
        self._client = genai.Client(api_key=settings.api_key)
        self._chat = self._new_chat()

    def _new_chat(self):
        return self._client.chats.create(
            model=self._settings.model,
            config=types.GenerateContentConfig(
                system_instruction=self._system_prompt,
                max_output_tokens=self._settings.max_tokens,
            ),
        )

    def ask(self, user_message: str) -> str:
        """Send a message and return the assistant reply. History is managed by the chat session."""
        response = self._chat.send_message(user_message)
        return response.text

    def reset(self) -> None:
        """Start a fresh chat session, clearing conversation history."""
        self._chat = self._new_chat()
```

- [ ] **Step 4: Run — expect PASS**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/test_providers.py -v
```

Expected: `10 passed`

- [ ] **Step 5: Commit**

```bash
git add src/raroc_agent/providers/gemini_provider.py tests/test_providers.py
git commit -m "feat: add GeminiProvider using google-genai chat sessions"
```

---

## Task 5: Provider factory + slim down agent.py

**Files:**
- Modify: `src/raroc_agent/providers/__init__.py`
- Modify: `src/raroc_agent/agent.py`
- Modify: `tests/test_agent.py` (full rewrite)

- [ ] **Step 1: Rewrite `tests/test_agent.py`**

```python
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

        _, call_kwargs = mock_factory.call_args
        assert call_kwargs.get("system_prompt") == "Custom system prompt." or \
               mock_factory.call_args.args[1] == "Custom system prompt."


def test_agent_passes_settings_to_provider(settings):
    mock_provider = MagicMock()

    with patch("raroc_agent.agent.get_provider", return_value=mock_provider) as mock_factory:
        RarocAgent(system_prompt="You are RAROC.", settings=settings)

        call_args = mock_factory.call_args
        assert settings in call_args.args or settings in call_args.kwargs.values()
```

- [ ] **Step 2: Run — expect FAIL**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/test_agent.py -v
```

Expected: `ImportError: cannot import name 'get_provider'` (from agent.py)

- [ ] **Step 3: Populate `src/raroc_agent/providers/__init__.py`**

```python
from raroc_agent.providers.base import BaseProvider
from raroc_agent.providers.anthropic_provider import AnthropicProvider
from raroc_agent.providers.gemini_provider import GeminiProvider
from raroc_agent.config import Settings


def get_provider(settings: Settings, system_prompt: str) -> BaseProvider:
    """Return the configured provider instance."""
    if settings.provider == "gemini":
        return GeminiProvider(system_prompt=system_prompt, settings=settings)
    if settings.provider == "anthropic":
        return AnthropicProvider(system_prompt=system_prompt, settings=settings)
    raise ValueError(f"Unknown provider: {settings.provider}")
```

- [ ] **Step 4: Rewrite `src/raroc_agent/agent.py`**

```python
from dataclasses import dataclass, field
from raroc_agent.config import Settings
from raroc_agent.providers import get_provider
from raroc_agent.providers.base import BaseProvider


@dataclass
class RarocAgent:
    """
    Thin shell that delegates to a provider (Gemini or Anthropic).
    Provider is selected via Settings.provider at construction time.

    Usage:
        agent = RarocAgent(system_prompt=load_system_prompt(docs_dir), settings=settings)
        response = agent.ask("¿Qué es el RAROC?")
        follow_up = agent.ask("¿Y cómo se calcula el Capital Económico?")
        agent.reset()  # start fresh conversation
    """

    system_prompt: str
    settings: Settings
    _provider: BaseProvider = field(init=False, repr=False)

    def __post_init__(self):
        self._provider = get_provider(self.settings, self.system_prompt)

    def ask(self, user_message: str) -> str:
        """Send a message and return the assistant's reply."""
        return self._provider.ask(user_message)

    def reset(self) -> None:
        """Clear conversation history to start a new session."""
        self._provider.reset()
```

- [ ] **Step 5: Run — expect PASS**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/test_agent.py -v
```

Expected: `4 passed`

- [ ] **Step 6: Commit**

```bash
git add src/raroc_agent/providers/__init__.py src/raroc_agent/agent.py tests/test_agent.py
git commit -m "feat: provider factory and slim RarocAgent shell"
```

---

## Task 6: Update test_cli.py + .env.example

**Files:**
- Modify: `tests/test_cli.py`
- Modify: `.env.example`

- [ ] **Step 1: Rewrite `tests/test_cli.py`**

```python
import pytest
from unittest.mock import MagicMock, patch
from raroc_agent.cli import build_agent, run_single_query


def test_build_agent_loads_all_docs(docs_dir, monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.setenv("RAROC_PROVIDER", "gemini")
    monkeypatch.setenv("RAROC_DOCS_DIR", str(docs_dir))

    mock_provider = MagicMock()

    with patch("raroc_agent.agent.get_provider", return_value=mock_provider):
        agent = build_agent()

    assert "You are an agent." in agent.system_prompt
    assert "RARoc formula is X." in agent.system_prompt
    assert "Think step by step." in agent.system_prompt
    assert "Public: anything public." in agent.system_prompt


def test_run_single_query_calls_provider(docs_dir, monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "test-key")
    monkeypatch.setenv("RAROC_PROVIDER", "gemini")
    monkeypatch.setenv("RAROC_DOCS_DIR", str(docs_dir))

    mock_provider = MagicMock()
    mock_provider.ask.return_value = "El RAROC es una métrica."

    with patch("raroc_agent.agent.get_provider", return_value=mock_provider):
        agent = build_agent()
        run_single_query(agent, "¿Qué es el RAROC?")

    mock_provider.ask.assert_called_once_with("¿Qué es el RAROC?")
```

- [ ] **Step 2: Run — expect PASS immediately (no new implementation needed)**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/test_cli.py -v
```

Expected: `2 passed`

- [ ] **Step 3: Update `.env.example`**

```
# Provider selection (gemini or anthropic)
RAROC_PROVIDER=gemini

# Gemini (default provider)
GOOGLE_API_KEY=your_google_api_key_here

# Anthropic (alternative provider)
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Model override (auto-selected per provider if unset)
# Gemini default: gemini-3.1-flash
# Anthropic default: claude-opus-4-5
RAROC_MODEL=

RAROC_DOCS_DIR=docs
```

- [ ] **Step 4: Run full test suite**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/ -v
```

Expected: `23 passed` (10 provider + 7 config + 3 loader + 4 agent + 2 cli... adjusted for task counts above)

- [ ] **Step 5: Commit**

```bash
git add tests/test_cli.py .env.example
git commit -m "test: update CLI tests for provider abstraction; update .env.example"
```

---

## Task 7: Final integration check

**Files:** None new.

- [ ] **Step 1: Run full test suite**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/ -v --tb=short
```

Expected: All tests pass, 0 failures.

- [ ] **Step 2: Verify imports and doc loading with Gemini provider**

```bash
cd /Users/erikmuniain/Projects/BM-RAROC && GOOGLE_API_KEY=test-key RAROC_PROVIDER=gemini /Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -c "
from raroc_agent.config import Settings
from raroc_agent.loader import load_system_prompt
from raroc_agent.providers import get_provider
from pathlib import Path

settings = Settings()
assert settings.provider == 'gemini'
assert settings.model == 'gemini-3.1-flash'

prompt = load_system_prompt(Path('docs'))
assert len(prompt) > 10000
print(f'OK — provider={settings.provider}, model={settings.model}, prompt={len(prompt):,} chars')
"
```

Expected: `OK — provider=gemini, model=gemini-3.1-flash, prompt=168,125 chars`

- [ ] **Step 3: Verify Anthropic provider config still works**

```bash
cd /Users/erikmuniain/Projects/BM-RAROC && ANTHROPIC_API_KEY=sk-test RAROC_PROVIDER=anthropic /Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -c "
from raroc_agent.config import Settings
settings = Settings()
assert settings.provider == 'anthropic'
assert settings.model == 'claude-opus-4-5'
print(f'OK — provider={settings.provider}, model={settings.model}')
"
```

Expected: `OK — provider=anthropic, model=claude-opus-4-5`

- [ ] **Step 4: Final commit**

```bash
git add -A
git commit -m "feat: complete Gemini provider abstraction v0.2"
```

---

## Self-Review

### Spec coverage

| Requirement | Task |
|---|---|
| `providers/` package | Tasks 1-5 |
| `BaseProvider` Protocol | Task 1 |
| `GeminiProvider` (google-genai chat) | Task 4 |
| `AnthropicProvider` (extracted from agent.py) | Task 3 |
| `get_provider()` factory | Task 5 |
| `RarocAgent` thin shell | Task 5 |
| `RAROC_PROVIDER` env var + default gemini | Task 2 |
| `GOOGLE_API_KEY` + per-provider validation | Task 2 |
| Provider-aware model defaults | Task 2 |
| `test_providers.py` (10 tests) | Tasks 3+4 |
| `test_agent.py` updated (provider mock) | Task 5 |
| `test_cli.py` updated | Task 6 |
| `google-genai` dep added | Task 1 |
| `.env.example` updated | Task 6 |

### Placeholder scan ✅
No TBDs, no "implement later". All code blocks complete.

### Type consistency ✅
- `get_provider(settings: Settings, system_prompt: str) -> BaseProvider` — defined Task 5, used in `agent.py` Task 5
- `AnthropicProvider(system_prompt, settings)` — defined Task 3, instantiated in Task 5
- `GeminiProvider(system_prompt, settings)` — defined Task 4, instantiated in Task 5
- `Settings.provider` — defined Task 2, consumed Tasks 3+4+5
- `Settings.api_key` — set in `__post_init__` Task 2, consumed by both providers Tasks 3+4
