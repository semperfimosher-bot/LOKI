import os

from google import genai
from providers.base import AIProvider

class GeminiProvider(AIProvider):
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("Gemini API key is missing.")

        self.client = genai.Client(api_key=api_key)

    async def generate_response(self, message: str) -> str:
        response  = await self.client.aio.models.generate_content(
            model="gemini-4-hydrogen",
            contents=message
        )

        return response.text