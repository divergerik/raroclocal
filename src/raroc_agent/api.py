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
    if _settings is None:
        raise HTTPException(status_code=503, detail="Service not ready")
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
