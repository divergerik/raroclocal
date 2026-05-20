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
