# Gemini Provider Abstraction — Design Spec

**Date:** 2026-05-20
**Status:** Approved

---

## Goal

Introduce a provider abstraction layer so the RAROC agent can run on either Google Gemini (`google-genai` SDK) or Anthropic, selected via environment variable. Default provider switches to Gemini.

---

## Architecture

### New `providers/` package

```
src/raroc_agent/
  providers/
    __init__.py            ← get_provider(settings, system_prompt) factory
    base.py                ← BaseProvider Protocol: ask(str) -> str, reset() -> None
    anthropic_provider.py  ← moves current agent.py Anthropic logic
    gemini_provider.py     ← new: google-genai chat session
  config.py                ← +RAROC_PROVIDER, +GOOGLE_API_KEY, per-provider validation
  agent.py                 ← thin shell: holds system_prompt + BaseProvider instance
  cli.py                   ← unchanged

tests/
  test_providers.py        ← new: isolated tests for each provider (mocked)
  test_agent.py            ← updated: mocks BaseProvider, not SDK directly
  test_cli.py              ← minor: RAROC_PROVIDER + GOOGLE_API_KEY in fixtures
  conftest.py              ← add GOOGLE_API_KEY to Settings fixture
```

### Provider selection

Selected at startup via `RAROC_PROVIDER=gemini|anthropic` (default: `gemini`).
`get_provider(settings, system_prompt)` returns the correct implementation.

---

## Provider Contract

```python
# base.py
from typing import Protocol

class BaseProvider(Protocol):
    def ask(self, user_message: str) -> str: ...
    def reset(self) -> None: ...
```

Both providers implement `ask()` and `reset()`. History is managed natively inside each provider — no shared neutral format.

---

## GeminiProvider

- **SDK:** `google-genai` (`pip install google-genai`)
- **Client init:** `genai.Client(api_key=settings.api_key)`
- **System prompt:** passed as `system_instruction` in `types.GenerateContentConfig`
- **Multi-turn:** `client.chats.create(model=..., config=...)` creates a chat session; `chat.send_message(user_message)` sends each turn
- **History:** managed natively by the chat session object
- **Reset:** create a new chat session
- **Reply extraction:** `response.text`
- **Model:** `settings.model` (default: `gemini-3.1-flash`)
- **Max output tokens:** `settings.max_tokens` passed as `max_output_tokens` in config

```python
# Sketch
from google import genai
from google.genai import types

class GeminiProvider:
    def __init__(self, system_prompt: str, settings: Settings):
        self._settings = settings
        self._system_prompt = system_prompt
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
        response = self._chat.send_message(user_message)
        return response.text

    def reset(self) -> None:
        self._chat = self._new_chat()
```

---

## AnthropicProvider

Exact logic extracted from current `agent.py`:
- `anthropic.Anthropic(api_key=settings.api_key)`
- `_history: list[dict]` with `{"role": "user"|"assistant", "content": "..."}`
- `client.messages.create(model, max_tokens, system, messages)`
- `response.content[0].text`
- `reset()` clears `_history`

---

## Config Changes

### New fields in `Settings`

| Field | Env var | Default |
|-------|---------|---------|
| `provider` | `RAROC_PROVIDER` | `"gemini"` |
| `api_key` | `GOOGLE_API_KEY` (gemini) or `ANTHROPIC_API_KEY` (anthropic) | `""` |
| `model` | `RAROC_MODEL` | `"gemini-3.1-flash"` (gemini) / `"claude-opus-4-5"` (anthropic) — auto-selected in `__post_init__` if `RAROC_MODEL` not set |

### Validation in `__post_init__`

```python
SUPPORTED_PROVIDERS = {"gemini", "anthropic"}

if self.provider not in SUPPORTED_PROVIDERS:
    raise ValueError(f"Unknown provider '{self.provider}'. Use: {SUPPORTED_PROVIDERS}")

# Select correct API key env var per provider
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

---

## agent.py (Thin Shell)

`RarocAgent` becomes a coordinator: holds `system_prompt` and a `BaseProvider`. All logic moves into providers.

```python
@dataclass
class RarocAgent:
    system_prompt: str
    settings: Settings
    _provider: BaseProvider = field(init=False, repr=False)

    def __post_init__(self):
        self._provider = get_provider(self.settings, self.system_prompt)

    def ask(self, user_message: str) -> str:
        return self._provider.ask(user_message)

    def reset(self) -> None:
        self._provider.reset()
```

---

## Testing

### test_providers.py (new)

Tests each provider in isolation with mocked SDK client.

**AnthropicProvider tests** (patch `raroc_agent.providers.anthropic_provider.anthropic.Anthropic`):
- Sends user message with correct role/content
- Returns text from `response.content[0].text`
- Maintains history across turns
- Reset clears history
- Uses model from settings

**GeminiProvider tests** (patch `raroc_agent.providers.gemini_provider.genai.Client`):
- Creates chat session with system_instruction on init
- Sends message via `chat.send_message()`
- Returns `response.text`
- Reset creates new chat session (not the same object)
- Uses model from settings

### test_agent.py (updated)

Replace SDK-specific mock with a `MagicMock` that satisfies `BaseProvider`. Patch `get_provider` to return the mock. Tests verify that `RarocAgent.ask()` and `reset()` delegate to the provider.

### test_cli.py + conftest.py (minor)

- `conftest.py` Settings fixture: set `RAROC_PROVIDER=gemini`, `GOOGLE_API_KEY=test-key`
- `test_cli.py` mock fixtures: patch `GeminiProvider` or `get_provider`

---

## Dependencies

### pyproject.toml additions

```toml
dependencies = [
    "anthropic>=0.40.0",
    "google-genai>=1.0.0",   # new
    "python-dotenv>=1.0.0",
    "rich>=13.0.0",
]
```

---

## .env.example (updated)

```
# Provider selection
RAROC_PROVIDER=gemini

# Gemini (default provider)
GOOGLE_API_KEY=your_google_api_key_here

# Anthropic (alternative provider)
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Model (auto-selected per provider if unset)
RAROC_MODEL=gemini-3.1-flash

RAROC_DOCS_DIR=docs
```

---

## Files Changed

| File | Change |
|------|--------|
| `pyproject.toml` | Add `google-genai>=1.0.0` |
| `src/raroc_agent/config.py` | Add `provider`, per-provider key validation, new default model |
| `src/raroc_agent/agent.py` | Replace SDK logic with provider delegation |
| `src/raroc_agent/providers/__init__.py` | `get_provider()` factory |
| `src/raroc_agent/providers/base.py` | `BaseProvider` Protocol |
| `src/raroc_agent/providers/anthropic_provider.py` | Extracted from agent.py |
| `src/raroc_agent/providers/gemini_provider.py` | New Gemini implementation |
| `tests/test_providers.py` | New — tests both providers mocked |
| `tests/test_agent.py` | Mock provider instead of SDK |
| `tests/test_cli.py` | Update env vars in fixtures |
| `tests/conftest.py` | Add GOOGLE_API_KEY, RAROC_PROVIDER to Settings fixture |
| `.env.example` | Add GOOGLE_API_KEY, RAROC_PROVIDER |

---

## Out of Scope

- Streaming responses
- Async/await
- Switching providers mid-conversation
- Persisting conversation history to disk
