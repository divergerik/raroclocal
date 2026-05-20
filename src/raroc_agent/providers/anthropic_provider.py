import anthropic
from raroc_agent.config import Settings


class AnthropicProvider:
    """Anthropic Claude provider using the messages API with manual history tracking."""

    def __init__(self, system_prompt: str, settings: Settings) -> None:
        self._system_prompt = system_prompt
        self._settings = settings
        self._client = anthropic.Anthropic(api_key=settings.api_key)
        self._history: list[dict] = []

    def ask(self, user_message: str) -> str:
        """Send a message and return the assistant reply. History is preserved."""
        self._history.append({"role": "user", "content": user_message})

        response = self._client.messages.create(
            model=self._settings.model,
            max_tokens=self._settings.max_tokens,
            system=self._system_prompt,
            messages=list(self._history),
        )

        reply = response.content[0].text
        self._history.append({"role": "assistant", "content": reply})
        return reply

    def reset(self) -> None:
        """Clear conversation history to start a new session."""
        self._history = []
