from dataclasses import dataclass, field
from raroc_agent.config import Settings
from raroc_agent.providers import get_provider
from raroc_agent.providers.base import BaseProvider


@dataclass
class RarocAgent:
    """
    Thin shell that delegates to a provider (Gemini or Anthropic).
    Provider is selected via Settings.provider at construction time.

    Usage:
        agent = RarocAgent(system_prompt=load_system_prompt(docs_dir), settings=settings)
        response = agent.ask("¿Qué es el RAROC?")
        follow_up = agent.ask("¿Y cómo se calcula el Capital Económico?")
        agent.reset()  # start fresh conversation
    """

    system_prompt: str
    settings: Settings
    _provider: BaseProvider = field(init=False, repr=False)

    def __post_init__(self):
        self._provider = get_provider(self.settings, self.system_prompt)

    def ask(self, user_message: str) -> str:
        """Send a message and return the assistant's reply."""
        return self._provider.ask(user_message)

    def reset(self) -> None:
        """Clear conversation history to start a new session."""
        self._provider.reset()
