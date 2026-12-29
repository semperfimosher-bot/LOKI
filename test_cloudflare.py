import asyncio
from dotenv import load_dotenv
from providers.cloudflare import CloudflareProvider

load_dotenv()

async def main():
    cloudflare = CloudflareProvider()

    response = await cloudflare.generate_response(
        "Hello! Introduce yourself as LOKI."
    )

    print("\nLoki:", response)

asyncio.run(main())