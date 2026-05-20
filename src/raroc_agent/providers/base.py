from typing import Protocol


class BaseProvider(Protocol):
    """Common interface for all LLM provider implementations."""

    def ask(self, user_message: str) -> str:
        """Send a message and return the assistant reply."""
        ...

    def reset(self) -> None:
        """Clear conversation history to start a new session."""
        ...
