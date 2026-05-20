from google import genai
from google.genai import types
from raroc_agent.config import Settings


class GeminiProvider:
    """Google Gemini provider using the google-genai SDK chat sessions."""

    def __init__(self, system_prompt: str, settings: Settings) -> None:
        self._system_prompt = system_prompt
        self._settings = settings
        self._client = genai.Client(api_key=settings.api_key)
        self._chat = self._new_chat()

    def _new_chat(self):
        return self._client.chats.create(
            model=self._settings.model,
            config=types.GenerateContentConfig(
                system_instruction=self._system_prompt,
                max_output_tokens=self._settings.max_tokens,
            ),
        )

    def ask(self, user_message: str) -> str:
        """Send a message and return the assistant reply. History managed by chat session."""
        response = self._chat.send_message(user_message)
        return response.text

    def reset(self) -> None:
        """Start a fresh chat session, clearing conversation history."""
        self._chat = self._new_chat()
