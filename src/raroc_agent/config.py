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
