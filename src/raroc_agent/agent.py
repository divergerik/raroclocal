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
            messages=list(self._history),
        )

        assistant_reply = response.content[0].text
        self._history.append({"role": "assistant", "content": assistant_reply})
        return assistant_reply

    def reset(self) -> None:
        """Clear conversation history to start a new session."""
        self._history = []
