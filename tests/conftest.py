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
