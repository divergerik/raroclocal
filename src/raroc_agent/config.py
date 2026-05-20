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
