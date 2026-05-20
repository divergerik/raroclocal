# FastAPI Wrapper — Design Spec

**Date:** 2026-05-20
**Status:** Approved

---

## Goal

Expose the RAROC agent via an HTTP API so Azure Bot (and any HTTP client) can query it. Hosted on Google Cloud Run.

---

## Architecture

### Request model

**Stateless per-request.** Each `POST /ask` is independent — no conversation history preserved across calls. Each request gets a fresh `RarocAgent` instance so provider-internal history (Gemini chat session, Anthropic `_history` list) never bleeds between requests.

**System prompt cached at startup.** Docs are loaded once via FastAPI `lifespan` into a module-level `_system_prompt` string. Agent construction is cheap; doc loading is not. This avoids re-reading disk on every request.

### New files

```
src/raroc_agent/api.py       ← FastAPI app, lifespan, routes, auth dependency
tests/test_api.py            ← httpx TestClient tests (6 tests)
```

### Modified files

```
pyproject.toml               ← add fastapi, uvicorn[standard] deps + uvicorn entry point
```

---

## Endpoints

### `POST /ask`

Requires `X-API-Key` header.

**Request body:**
```json
{"question": "¿Qué es el RAROC?"}
```

**Response 200:**
```json
{"answer": "El RAROC es una métrica de rentabilidad ajustada al riesgo..."}
```

### `GET /health`

No authentication required. Used by Cloud Run health checks.

**Response 200:**
```json
{"status": "ok"}
```

---

## Authentication

`X-API-Key` header validated against `API_KEY` environment variable.

- Missing header → `401 {"detail": "Missing API key"}`
- Wrong value → `401 {"detail": "Invalid API key"}`
- `/health` endpoint is exempt from auth (Cloud Run needs it unauthenticated)
- `API_KEY` env var not set at startup → app refuses to start with `ValueError`

`API_KEY` is stored as a Cloud Run secret and injected as an env var. Azure Bot injects it as a custom header on outbound requests.

---

## Pydantic Models

```python
class AskRequest(BaseModel):
    question: str

class AskResponse(BaseModel):
    answer: str

class HealthResponse(BaseModel):
    status: str
```

---

## Error Handling

| Condition | Status | Body |
|-----------|--------|------|
| Missing `X-API-Key` | 401 | `{"detail": "Missing API key"}` |
| Wrong `X-API-Key` | 401 | `{"detail": "Invalid API key"}` |
| Empty/missing `question` | 422 | FastAPI automatic Pydantic validation |
| Provider raises exception | 502 | `{"detail": "Provider error: <message>"}` |

Raw exception messages are never forwarded to the caller verbatim in the 502 — only the sanitized string from `str(e)`.

---

## Lifespan

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    global _system_prompt
    settings = Settings()           # validates API_KEY, GOOGLE_API_KEY, etc.
    _system_prompt = load_system_prompt(settings.docs_dir)
    yield
```

`Settings()` instantiation also validates `API_KEY` presence. App fails fast at cold start, not at first request.

---

## Entry Point

Added to `pyproject.toml`:

```toml
[project.scripts]
raroc-agent = "raroc_agent.cli:main"
raroc-api   = "uvicorn raroc_agent.api:app --host 0.0.0.0 --port 8080"
```

Run locally:
```bash
uvicorn raroc_agent.api:app --reload --port 8080
```

---

## Dependencies

```toml
dependencies = [
    "anthropic>=0.40.0",
    "fastapi>=0.110.0",
    "google-genai>=1.0.0",
    "httpx>=0.27.0",          # TestClient transport (dev/test)
    "python-dotenv>=1.0.0",
    "rich>=13.0.0",
    "uvicorn[standard]>=0.29.0",
]
```

`httpx` is needed at runtime by FastAPI's `TestClient`; include in main deps (not dev-only) to keep the test environment simple.

---

## Testing (`tests/test_api.py`)

All tests use `fastapi.testclient.TestClient`. Provider mocked via `patch("raroc_agent.api.get_provider")`.

| # | Test | Expected |
|---|------|----------|
| 1 | Valid key + question | 200, `answer` string in body |
| 2 | Missing `X-API-Key` | 401 |
| 3 | Wrong `X-API-Key` | 401 |
| 4 | Provider raises exception | 502 |
| 5 | `GET /health` | 200 `{"status": "ok"}` |
| 6 | `GET /health` without key | 200 (auth not required) |

---

## .env.example additions

```
# FastAPI
API_KEY=your_api_key_here
```

---

## Out of Scope

- Streaming responses
- Conversation sessions / history across requests
- Rate limiting
- Request logging / observability
- Dockerfile / Cloud Run deployment config
- HTTPS termination (handled by Cloud Run)
