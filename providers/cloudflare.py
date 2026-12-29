import os
import httpx

from providers.base import AIProvider

class CloudflareProvider(AIProvider):

    def __init__(self):
        self.account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID")
        self.api_token = os.getenv("CLOUDFLARE_API_TOKEN")

        if not self.account_id or not self.api_token:
            raise ValueError("Cloudflare credentials are missing.")

        self.model = "@cf/google/gemma-4-26b-a4b-it"

        self.url = (
            f"https://api.cloudflare.com/client/v4/accounts/"
            f"{self.account_id}/ai/run/{self.model}"
        )

    async def generate_response(self, message: str) -> str:

        headers = {
            "Authorization": f"Bearer {self.api_token}",
            "Content-Type": "application/json"
        }

        payload = {
            "messages": [
                {"role": "user", "content": message}
            ]
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                self.url,
                headers=headers,
                json=payload
            )

            response.raise_for_status()

            data = response.json()

            return data["result"]["choices"][0]["message"]["content"]