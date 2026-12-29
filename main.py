from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from providers.gemini import GeminiProvider
from providers.manager import ProviderManager

app = FastAPI(
    title="Loki",
    description="Personal AI Voice Assistant",
    version="0.1.0"
)

load_dotenv()
provider_manager = ProviderManager()

class ChatRequest(BaseModel):
    message: str 
    session_id: str | None = None

@app.get("/")
async def home():
    return {
        "assistant": "LOKI",
        "status": "online"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }

@app.post("/chat")
async def chat(request: ChatRequest):
    response = await provider_manager.generate_response(
        request.message
    )
    return {
        "assistant": "LOKI",
        "response": response,
    }