# FastAPI Wrapper Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Expose the RAROC agent as a stateless HTTP API via FastAPI, secured with an `X-API-Key` header, deployable on Google Cloud Run.

**Architecture:** `api.py` loads docs once at startup (lifespan) into a cached `_system_prompt` string. Each `POST /ask` request creates a fresh provider instance (stateless — no history bleed between requests). Auth is a FastAPI `Depends` dependency that validates `X-API-Key` against the `API_KEY` env var; `/health` is exempt for Cloud Run health checks.

**Tech Stack:** Python 3.11, `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `httpx>=0.27.0` (TestClient transport), `pytest`, `unittest.mock`

---

## File Structure

```
src/raroc_agent/
  api.py              ← FastAPI app, lifespan, Pydantic models, auth dep, routes, main()  (CREATE)

tests/
  test_api.py         ← 6 tests via TestClient  (CREATE)

pyproject.toml        ← add fastapi, uvicorn[standard], httpx deps + raroc-api script  (MODIFY)
.env.example          ← add API_KEY  (MODIFY)
```

---

## Task 1: Add dependencies and install

**Files:**
- Modify: `pyproject.toml`

- [ ] **Step 1: Update `pyproject.toml` dependencies and scripts**

Replace the `[project]` dependencies block and `[project.scripts]` section:

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[tool.setuptools]
packages = ["raroc_agent", "raroc_agent.providers"]

[tool.setuptools.package-dir]
"" = "src"

[project]
name = "raroc-agent"
version = "0.2.0"
requires-python = ">=3.11"
dependencies = [
    "anthropic>=0.40.0",
    "fastapi>=0.110.0",
    "google-genai>=1.0.0",
    "httpx>=0.27.0",
    "python-dotenv>=1.0.0",
    "rich>=13.0.0",
    "uvicorn[standard]>=0.29.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-mock>=3.14.0",
]

[project.scripts]
raroc-agent = "raroc_agent.cli:main"
raroc-api   = "raroc_agent.api:main"

[tool.pytest.ini_options]
testpaths = ["tests"]
```

- [ ] **Step 2: Install updated deps**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/pip install -e "/Users/erikmuniain/Projects/BM-RAROC[dev]"
```

Expected output contains: `Successfully installed fastapi-... uvicorn-... httpx-...`

- [ ] **Step 3: Verify imports**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -c "import fastapi; import uvicorn; import httpx; print('OK')"
```

Expected: `OK`

- [ ] **Step 4: Run existing tests to confirm nothing broke**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/ -v --tb=short
```

Expected: `26 passed`

- [ ] **Step 5: Commit**

```bash
git -C /Users/erikmuniain/Projects/BM-RAROC add pyproject.toml
git -C /Users/erikmuniain/Projects/BM-RAROC commit -m "chore: add fastapi, uvicorn, httpx dependencies"
```

---

## Task 2: Create `api.py` and `tests/test_api.py`

**Files:**
- Create: `src/raroc_agent/api.py`
- Create: `tests/test_api.py`

- [ ] **Step 1: Create `tests/test_api.py` with all 6 tests**

```python
import pytest
from unittest.mock import MagicMock, patch
from fastapi.testclient import TestClient
from raroc_agent.api import app

VALID_KEY = "test-secret"
VALID_HEADERS = {"X-API-Key": VALID_KEY}


@pytest.fixture
def api_client(monkeypatch):
    """TestClient with env vars and load_system_prompt mocked for startup."""
    monkeypatch.setenv("API_KEY", VALID_KEY)
    monkeypatch.setenv("GOOGLE_API_KEY", "fake-key")
    monkeypatch.setenv("RAROC_PROVIDER", "gemini")
    monkeypatch.setenv("RAROC_DOCS_DIR", "docs")
    with patch("raroc_agent.api.load_system_prompt", return_value="Mocked system prompt"):
        with TestClient(app) as client:
            yield client


def test_ask_valid_key_returns_answer(api_client):
    mock_provider = MagicMock()
    mock_provider.ask.return_value = "El RAROC es una métrica de rentabilidad ajustada al riesgo."
    with patch("raroc_agent.api.get_provider", return_value=mock_provider):
        response = api_client.post(
            "/ask",
            json={"question": "¿Qué es el RAROC?"},
            headers=VALID_HEADERS,
        )
    assert response.status_code == 200
    assert response.json()["answer"] == "El RAROC es una métrica de rentabilidad ajustada al riesgo."


def test_ask_missing_key_returns_401(api_client):
    response = api_client.post("/ask", json={"question": "test"})
    assert response.status_code == 401
    assert response.json()["detail"] == "Missing API key"


def test_ask_wrong_key_returns_401(api_client):
    response = api_client.post(
        "/ask",
        json={"question": "test"},
        headers={"X-API-Key": "wrong-key"},
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid API key"


def test_ask_provider_error_returns_502(api_client):
    mock_provider = MagicMock()
    mock_provider.ask.side_effect = Exception("API unavailable")
    with patch("raroc_agent.api.get_provider", return_value=mock_provider):
        response = api_client.post("/ask", json={"question": "test"}, headers=VALID_HEADERS)
    assert response.status_code == 502
    assert "Provider error" in response.json()["detail"]


def test_health_returns_ok(api_client):
    response = api_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_auth_not_enforced(api_client):
    # Wrong key must not affect the health endpoint — no auth dependency there
    response = api_client.get("/health", headers={"X-API-Key": "totally-wrong-key"})
    assert response.status_code == 200
```

- [ ] **Step 2: Run — expect FAIL**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/test_api.py -v
```

Expected: `ModuleNotFoundError` or `ImportError: cannot import name 'app'`

- [ ] **Step 3: Create `src/raroc_agent/api.py`**

```python
from contextlib import asynccontextmanager
import os
from typing import Optional

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel

from raroc_agent.config import Settings
from raroc_agent.loader import load_system_prompt
from raroc_agent.providers import get_provider

# Cached at startup — never reloaded while the process is alive
_system_prompt: str = ""
_settings: Optional[Settings] = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load docs and validate config once at process startup."""
    global _system_prompt, _settings
    api_key = os.environ.get("API_KEY", "")
    if not api_key:
        raise ValueError("API_KEY environment variable is not set.")
    _settings = Settings()  # validates GOOGLE_API_KEY / ANTHROPIC_API_KEY
    _system_prompt = load_system_prompt(_settings.docs_dir)
    yield


app = FastAPI(lifespan=lifespan, title="RAROC Agent API")


# ── Pydantic models ──────────────────────────────────────────────────────────

class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    answer: str


class HealthResponse(BaseModel):
    status: str


# ── Auth dependency ──────────────────────────────────────────────────────────

async def verify_api_key(x_api_key: Optional[str] = Header(default=None)) -> None:
    """Validate X-API-Key header against API_KEY env var."""
    if x_api_key is None:
        raise HTTPException(status_code=401, detail="Missing API key")
    if x_api_key != os.environ.get("API_KEY", ""):
        raise HTTPException(status_code=401, detail="Invalid API key")


# ── Routes ───────────────────────────────────────────────────────────────────

@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok")


@app.post("/ask", response_model=AskResponse, dependencies=[Depends(verify_api_key)])
async def ask(body: AskRequest) -> AskResponse:
    try:
        provider = get_provider(_settings, _system_prompt)
        answer = provider.ask(body.question)
        return AskResponse(answer=answer)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Provider error: {e}")


# ── Entry point (used by `raroc-api` script) ─────────────────────────────────

def main() -> None:
    import uvicorn
    uvicorn.run("raroc_agent.api:app", host="0.0.0.0", port=8080)
```

- [ ] **Step 4: Run — expect PASS**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/test_api.py -v
```

Expected: `6 passed`

- [ ] **Step 5: Run full test suite**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/ -v --tb=short
```

Expected: `32 passed` (26 existing + 6 new)

- [ ] **Step 6: Commit**

```bash
git -C /Users/erikmuniain/Projects/BM-RAROC add src/raroc_agent/api.py tests/test_api.py
git -C /Users/erikmuniain/Projects/BM-RAROC commit -m "feat: add FastAPI wrapper with /ask and /health endpoints"
```

---

## Task 3: Update `.env.example` and final integration check

**Files:**
- Modify: `.env.example`

- [ ] **Step 1: Update `.env.example`**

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

# FastAPI — shared secret between this service and Azure Bot
API_KEY=your_api_key_here
```

- [ ] **Step 2: Verify `raroc-api` entry point resolves**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/pip install -e "/Users/erikmuniain/Projects/BM-RAROC[dev]" -q && \
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -c "from raroc_agent.api import app, main; print('OK')"
```

Expected: `OK`

- [ ] **Step 3: Run full test suite**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -m pytest /Users/erikmuniain/Projects/BM-RAROC/tests/ -v --tb=short
```

Expected: `32 passed`, `0 failed`

- [ ] **Step 4: Smoke-test lifespan validation (API_KEY missing → startup error)**

```bash
/Users/erikmuniain/Projects/BM-RAROC/venv311/bin/python -c "
import os
os.environ.pop('API_KEY', None)
os.environ['GOOGLE_API_KEY'] = 'fake'
os.environ['RAROC_PROVIDER'] = 'gemini'
from fastapi.testclient import TestClient
from raroc_agent.api import app
try:
    with TestClient(app) as c:
        pass
    print('ERROR: should have raised')
except Exception as e:
    print(f'OK — startup correctly rejected missing API_KEY: {type(e).__name__}')
"
```

Expected: `OK — startup correctly rejected missing API_KEY: ValueError`

- [ ] **Step 5: Commit**

```bash
git -C /Users/erikmuniain/Projects/BM-RAROC add .env.example
git -C /Users/erikmuniain/Projects/BM-RAROC commit -m "chore: add API_KEY to .env.example"
```

---

## Self-Review

### Spec coverage

| Requirement | Task |
|---|---|
| `POST /ask` endpoint | Task 2 |
| `GET /health` endpoint | Task 2 |
| `X-API-Key` header auth | Task 2 |
| 401 missing key | Task 2 test 2 |
| 401 wrong key | Task 2 test 3 |
| 502 on provider error | Task 2 test 4 |
| Health exempt from auth | Task 2 test 6 |
| Docs cached at startup via lifespan | Task 2 (`api.py` lifespan) |
| Fresh provider per request (stateless) | Task 2 (`ask` handler calls `get_provider` each time) |
| `API_KEY` missing at startup → fail fast | Task 3 smoke test |
| `fastapi`, `uvicorn[standard]`, `httpx` deps | Task 1 |
| `raroc-api` script entry point | Task 1 (`pyproject.toml`) + Task 2 (`main()`) |
| `.env.example` updated | Task 3 |

### Placeholder scan ✅
No TBDs or incomplete steps. All code blocks are complete.

### Type consistency ✅
- `get_provider(_settings, _system_prompt)` — `_settings: Optional[Settings]`, `_system_prompt: str`. `get_provider` signature is `(Settings, str) -> BaseProvider`. `_settings` is `None` only before lifespan runs; since `TestClient` runs lifespan on enter, and the real server always runs lifespan before serving requests, this is safe.
- `AskRequest.question: str`, `AskResponse.answer: str`, `HealthResponse.status: str` — consistent across tests and implementation.
- `verify_api_key` returns `None` (declared `-> None`) — correct for a FastAPI dependency used only for side-effects.
