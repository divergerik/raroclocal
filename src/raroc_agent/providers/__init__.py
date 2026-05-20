from raroc_agent.providers.base import BaseProvider
from raroc_agent.providers.anthropic_provider import AnthropicProvider
from raroc_agent.providers.gemini_provider import GeminiProvider
from raroc_agent.config import Settings


def get_provider(settings: Settings, system_prompt: str) -> BaseProvider:
    """Return the configured provider instance."""
    if settings.provider == "gemini":
        return GeminiProvider(system_prompt=system_prompt, settings=settings)
    if settings.provider == "anthropic":
        return AnthropicProvider(system_prompt=system_prompt, settings=settings)
    raise ValueError(f"Unknown provider: {settings.provider}")
