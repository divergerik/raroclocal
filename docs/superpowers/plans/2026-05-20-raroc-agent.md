# RAROC Agent Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a Python CLI agent that answers RAROC tool questions strictly from the 4 docs in `/docs`, using the Anthropic SDK with full-context loading (no RAG).

**Architecture:** The agent assembles one large system prompt by concatenating `system_prompt.md` + `knowledge_base.md` + `reasoning_framework.md` + `data_classification_policy.md` at startup. All user queries go to Claude via a multi-turn conversation loop. The `reasoning_framework.md` is injected into the system prompt (confidential, never revealed). The `knowledge_base.md` is the only source cited in answers.

**Tech Stack:** Python 3.11+, `anthropic` SDK, `python-dotenv`, `pytest`, `rich` (terminal formatting)

---

## File Structure

```
src/
  raroc_agent/
    __init__.py        - package marker
    config.py          - doc paths, model name, env loading
    loader.py          - reads docs, assembles final system prompt string
    agent.py           - Anthropic client wrapper + multi-turn loop
    cli.py             - interactive CLI (entry point)
tests/
  conftest.py          - shared fixtures (fake docs dir)
  test_loader.py       - loader unit tests
  test_agent.py        - agent tests with mocked Anthropic client
main.py                - project entry point → delegates to cli.py
pyproject.toml         - deps + scripts
.env.example           - ANTHROPIC_API_KEY template
```

---

## Task 1: Project Scaffold

**Files:**
- Create: `pyproject.toml`
- Create: `.env.example`
- Create: `main.py`
- Create: `src/raroc_agent/__init__.py`

- [ ] **Step 1: Create `pyproject.toml`**

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.backends.legacy:build"

[project]
name = "raroc-agent"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = [
    "anthropic>=0.40.0",
    "python-dotenv>=1.0.0",
    "rich>=13.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-mock>=3.14.0",
]

[project.scripts]
raroc-agent = "raroc_agent.cli:main"

[tool.pytest.ini_options]
testpaths = ["tests"]
```

- [ ] **Step 2: Create `.env.example`**

```
ANTHROPIC_API_KEY=your_api_key_here
RAROC_MODEL=claude-opus-4-5
RAROC_DOCS_DIR=docs
```

- [ ] **Step 3: Create `main.py`**

```python
from raroc_agent.cli import main

if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Create `src/raroc_agent/__init__.py`**

```python
# RAROC Agent - Banca March
```

- [ ] **Step 5: Install dependencies**

```bash
pip install -e ".[dev]"
```

Expected output: `Successfully installed raroc-agent-0.1.0`

- [ ] **Step 6: Commit**

```bash
git add pyproject.toml .env.example main.py src/raroc_agent/__init__.py
git commit -m "chore: scaffold raroc-agent Python project"
```

---

## Task 2: Configuration Module

**Files:**
- Create: `src/raroc_agent/config.py`
- Create: `tests/conftest.py`

- [ ] **Step 1: Write failing test**

Create `tests/conftest.py`:

```python
import pytest
from pathlib import Path

@pytest.fixture
def docs_dir(tmp_path: Path) -> Path:
    """Create a fake docs directory with all required files."""
    (tmp_path / "system_prompt.md").write_text("# SYSTEM PROMPT\nYou are an agent.")
    (tmp_path / "knowledge_base.md").write_text("# [KNOWLEDGE_BASE]\nRARoc formula is X.")
    (tmp_path / "reasoning_framework.md").write_text("# [REASONING_FRAMEWORK]\nThink step by step.")
    (tmp_path / "data_classification_policy.md").write_text("# DATA POLICY\nPublic: anything public.")
    return tmp_path
```

Create `tests/test_loader.py` (just the config import test for now):

```python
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
```

- [ ] **Step 2: Run tests — expect FAIL**

```bash
pytest tests/test_loader.py -v
```

Expected: `ImportError: No module named 'raroc_agent.config'`

- [ ] **Step 3: Create `src/raroc_agent/config.py`**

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


@dataclass
class Settings:
    docs_dir: Path = field(default_factory=lambda: Path(os.getenv("RAROC_DOCS_DIR", "docs")))
    model: str = field(default_factory=lambda: os.getenv("RAROC_MODEL", "claude-opus-4-5"))
    max_tokens: int = 2048
    api_key: str = field(default_factory=lambda: os.environ.get("ANTHROPIC_API_KEY", ""))

    def __post_init__(self):
        self.docs_dir = Path(self.docs_dir)
        if not self.api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY environment variable is not set. "
                "Copy .env.example to .env and add your key."
            )
```

- [ ] **Step 4: Run tests — expect PASS**

```bash
pytest tests/test_loader.py -v
```

Expected: `3 passed`

- [ ] **Step 5: Commit**

```bash
git add src/raroc_agent/config.py tests/conftest.py tests/test_loader.py
git commit -m "feat: add Settings config module with env loading"
```

---

## Task 3: Doc Loader — Assembles System Prompt

**Files:**
- Create: `src/raroc_agent/loader.py`
- Modify: `tests/test_loader.py`

The loader reads the 4 docs and assembles them into one system prompt string. The assembly order matters:
1. `system_prompt.md` — agent constitution (sets rules + references KB and RF by concept)
2. `knowledge_base.md` — public RAROC knowledge (answer source)
3. `reasoning_framework.md` — internal decision examples (confidential)
4. `data_classification_policy.md` — data handling rules

- [ ] **Step 1: Add loader tests to `tests/test_loader.py`**

Append to the existing file:

```python
from raroc_agent.loader import load_system_prompt


def test_load_system_prompt_contains_all_docs(docs_dir, monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    prompt = load_system_prompt(docs_dir)
    assert "You are an agent." in prompt
    assert "RAROC formula is X." in prompt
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
```

- [ ] **Step 2: Run tests — expect FAIL**

```bash
pytest tests/test_loader.py -v -k "load_system_prompt"
```

Expected: `ImportError: cannot import name 'load_system_prompt'`

- [ ] **Step 3: Create `src/raroc_agent/loader.py`**

```python
from pathlib import Path
from raroc_agent.config import REQUIRED_DOCS


def load_system_prompt(docs_dir: Path) -> str:
    """
    Reads all 4 required docs and assembles the full system prompt.

    Assembly order:
      1. system_prompt.md  — agent constitution + rules
      2. knowledge_base.md — public RAROC knowledge (answer source)
      3. reasoning_framework.md — internal reasoning examples (confidential)
      4. data_classification_policy.md — data handling rules

    Raises:
        FileNotFoundError: if any required doc is missing from docs_dir.
    """
    docs_dir = Path(docs_dir)

    # Validate all required docs exist before reading any
    for filename in REQUIRED_DOCS:
        path = docs_dir / filename
        if not path.exists():
            raise FileNotFoundError(
                f"Required document not found: {filename}\n"
                f"Expected at: {path}\n"
                f"Make sure all docs are present in: {docs_dir}"
            )

    sections: list[str] = []
    for filename in REQUIRED_DOCS:
        content = (docs_dir / filename).read_text(encoding="utf-8")
        sections.append(content)

    return "\n\n---\n\n".join(sections)
```

- [ ] **Step 4: Run tests — expect PASS**

```bash
pytest tests/test_loader.py -v
```

Expected: `6 passed`

- [ ] **Step 5: Commit**

```bash
git add src/raroc_agent/loader.py tests/test_loader.py
git commit -m "feat: add doc loader that assembles system prompt from 4 docs"
```

---

## Task 4: Agent — Anthropic Client Wrapper

**Files:**
- Create: `src/raroc_agent/agent.py`
- Create: `tests/test_agent.py`

The agent wraps the Anthropic client, maintains conversation history across turns, and returns text responses.

- [ ] **Step 1: Write failing tests**

Create `tests/test_agent.py`:

```python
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
```

- [ ] **Step 2: Run tests — expect FAIL**

```bash
pytest tests/test_agent.py -v
```

Expected: `ImportError: cannot import name 'RarocAgent'`

- [ ] **Step 3: Create `src/raroc_agent/agent.py`**

```python
from dataclasses import dataclass, field
import anthropic
from raroc_agent.config import Settings


@dataclass
class RarocAgent:
    """
    Wraps the Anthropic client with multi-turn conversation history.

    Usage:
        agent = RarocAgent(system_prompt=load_system_prompt(docs_dir), settings=settings)
        response = agent.ask("¿Qué es el RAROC?")
        follow_up = agent.ask("¿Y cómo se calcula el Capital Económico?")
        agent.reset()  # start fresh conversation
    """

    system_prompt: str
    settings: Settings
    _history: list[dict] = field(default_factory=list, init=False, repr=False)
    _client: anthropic.Anthropic = field(init=False, repr=False)

    def __post_init__(self):
        self._client = anthropic.Anthropic(api_key=self.settings.api_key)

    def ask(self, user_message: str) -> str:
        """Send a message and return the assistant's reply. History is preserved."""
        self._history.append({"role": "user", "content": user_message})

        response = self._client.messages.create(
            model=self.settings.model,
            max_tokens=self.settings.max_tokens,
            system=self.system_prompt,
            messages=self._history,
        )

        assistant_reply = response.content[0].text
        self._history.append({"role": "assistant", "content": assistant_reply})
        return assistant_reply

    def reset(self) -> None:
        """Clear conversation history to start a new session."""
        self._history = []
```

- [ ] **Step 4: Run tests — expect PASS**

```bash
pytest tests/test_agent.py -v
```

Expected: `5 passed`

- [ ] **Step 5: Commit**

```bash
git add src/raroc_agent/agent.py tests/test_agent.py
git commit -m "feat: add RarocAgent with multi-turn conversation history"
```

---

## Task 5: CLI Interface

**Files:**
- Create: `src/raroc_agent/cli.py`

The CLI supports two modes:
- **Interactive**: REPL loop, `exit` or `Ctrl+C` to quit, `reset` to start new conversation
- **Single query**: `python main.py "¿Qué es el RAROC?"` for scripted use

- [ ] **Step 1: Create `src/raroc_agent/cli.py`**

```python
import sys
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from raroc_agent.config import Settings
from raroc_agent.loader import load_system_prompt
from raroc_agent.agent import RarocAgent

console = Console()

WELCOME = """
**Asistente RAROC - Banca March**

Soy un agente de IA especializado en la metodología RAROC.
Puedo ayudarte con:
- Interpretación de resultados de la herramienta
- Diagnóstico de valores extraños (RAROC 999%, negativos, etc.)
- Dudas metodológicas sobre el cálculo

Escribe `reset` para iniciar una nueva conversación.
Escribe `exit` o pulsa Ctrl+C para salir.
"""


def build_agent() -> RarocAgent:
    """Initialize settings, load docs, build agent."""
    settings = Settings()
    docs_dir = Path(settings.docs_dir)
    system_prompt = load_system_prompt(docs_dir)
    return RarocAgent(system_prompt=system_prompt, settings=settings)


def run_interactive(agent: RarocAgent) -> None:
    """Start the interactive REPL loop."""
    console.print(Panel(Markdown(WELCOME), border_style="blue"))

    while True:
        try:
            user_input = console.input("\n[bold cyan]Tú:[/bold cyan] ").strip()
        except (KeyboardInterrupt, EOFError):
            console.print("\n[dim]Hasta luego.[/dim]")
            break

        if not user_input:
            continue

        if user_input.lower() == "exit":
            console.print("[dim]Hasta luego.[/dim]")
            break

        if user_input.lower() == "reset":
            agent.reset()
            console.print("[dim]Conversación reiniciada.[/dim]")
            continue

        console.print("\n[bold green]Agente:[/bold green]")
        with console.status("[dim]Pensando...[/dim]"):
            reply = agent.ask(user_input)

        console.print(Markdown(reply))


def run_single_query(agent: RarocAgent, query: str) -> None:
    """Run a single query and print the result (for scripted use)."""
    reply = agent.ask(query)
    console.print(Markdown(reply))


def main() -> None:
    """Entry point — interactive mode or single query from args."""
    try:
        agent = build_agent()
    except FileNotFoundError as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)
    except ValueError as e:
        console.print(f"[red]Configuración:[/red] {e}")
        sys.exit(1)

    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        run_single_query(agent, query)
    else:
        run_interactive(agent)
```

- [ ] **Step 2: Run the CLI to verify it starts (requires `.env` with real key)**

```bash
python main.py "¿Qué es el RAROC?"
```

Expected: Agent responds with a definition from the knowledge base. If no `.env`, it prints config error and exits cleanly.

- [ ] **Step 3: Test interactive mode starts and shows welcome banner**

```bash
echo "exit" | python main.py
```

Expected: Welcome banner printed, then "Hasta luego."

- [ ] **Step 4: Commit**

```bash
git add src/raroc_agent/cli.py
git commit -m "feat: add interactive CLI with REPL loop and single-query mode"
```

---

## Task 6: End-to-End Smoke Test (Mocked)

**Files:**
- Create: `tests/test_cli.py`

This tests the full pipeline from CLI → agent → mocked API, without hitting the real API.

- [ ] **Step 1: Write failing tests**

Create `tests/test_cli.py`:

```python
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
        assert "RAROC formula is X." in agent.system_prompt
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
```

- [ ] **Step 2: Run tests — expect FAIL**

```bash
pytest tests/test_cli.py -v
```

Expected: `ImportError` or similar

- [ ] **Step 3: Run tests — expect PASS (no changes needed, code already written)**

```bash
pytest tests/test_cli.py -v
```

Expected: `2 passed`

- [ ] **Step 4: Run full test suite**

```bash
pytest -v
```

Expected: All tests pass (target: 11+ tests, 0 failures)

- [ ] **Step 5: Commit**

```bash
git add tests/test_cli.py
git commit -m "test: add end-to-end smoke test for CLI pipeline"
```

---

## Task 7: Final Integration Check

**Files:** None new — validates the working system against real docs.

- [ ] **Step 1: Verify docs exist**

```bash
ls -la docs/
```

Expected: 4 files present — `system_prompt.md`, `knowledge_base.md`, `reasoning_framework.md`, `data_classification_policy.md`

- [ ] **Step 2: Create `.env` from template**

```bash
cp .env.example .env
# Then edit .env and set ANTHROPIC_API_KEY=sk-ant-...
```

- [ ] **Step 3: Run the agent with a real RAROC question**

```bash
python main.py "He introducido un aval pignorado al 100% y me sale un RAROC de 999%. ¿Es un error?"
```

Expected: Agent explains the mathematical reason (denominator → 0), does NOT cite internal doc names or framework sections, responds in Spanish, confirms it is not an error.

- [ ] **Step 4: Run the agent with an escalation case**

```bash
python main.py "Quiero simular una línea de crédito revolving. ¿Cómo lo hago?"
```

Expected: Agent confirms product not available, escalates to the responsible team per the escalation protocol in the knowledge base. Does NOT invent a workaround.

- [ ] **Step 5: Run full test suite one final time**

```bash
pytest -v --tb=short
```

Expected: All tests green.

- [ ] **Step 6: Final commit**

```bash
git add .
git commit -m "feat: complete RAROC agent v0.1 - CLI agent with full doc context"
```

---

## Self-Review Checklist

### Spec coverage
| Requirement | Task |
|---|---|
| Answer RAROC tool questions | Tasks 4+5 |
| Follow docs strictly (system_prompt, KB, RF, policy) | Task 3 |
| No RAG — full context | Task 3 (loader concatenates all docs) |
| Reasoning framework used internally, never revealed | Task 3 (injected in system prompt as per system_prompt.md §5) |
| KB is the only cited source | Task 3 + agent constitution in system_prompt.md |
| Multi-turn conversation | Task 4 (history maintained) |
| CLI interface | Task 5 |
| Graceful error on missing config | Task 5 (cli.py catches ValueError/FileNotFoundError) |
| Escalation when out of scope | Handled by the system prompt + reasoning framework |
| Data classification compliance | data_classification_policy.md injected in system prompt |

### Placeholder scan
No TBDs, no "implement later", no "similar to Task N". All code blocks complete.

### Type consistency
- `RarocAgent.ask(user_message: str) -> str` — used identically in Tasks 4, 5, 6
- `load_system_prompt(docs_dir: Path) -> str` — used identically in Tasks 3, 5, 6
- `Settings.docs_dir: Path` — set in Task 2, consumed in Task 5
- `REQUIRED_DOCS` list — defined in Task 2 (`config.py`), imported in Task 3 (`loader.py`)
