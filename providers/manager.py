from providers.gemini import GeminiProvider
from providers.cloudflare import CloudflareProvider

class ProviderManager:

    def __init__(self):
        self.providers = []

    #Register Gemini
        try:
            self.providers.append(GeminiProvider())
            print("Gemini provider loaded!")
        except Exception as error:
            print(f"Gemini unavailable: {error}")

    #Register Cloudflare
        try:
            self.providers.append(CloudflareProvider())
            print("Cloudflare provider loaded!")
        except Exception as error:
            print(f"Cloudflare unavailable: {error}")

    async def generate_response(self, message: str) -> str:

        if not self.providers:
            raise RuntimeError("No AI providers are available.")
        
        errors = []

        for provider in self.providers:
            try:
                return await provider.generate_response(message)

            except Exception as error:
                errors.append(str(error))
                
                print(
                    f"{provider.__class__.__name__} failed: {error}"
                )

        raise RuntimeError(
            "All AI providers failed: "+" | ".join(errors)
        )