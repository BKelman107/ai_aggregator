import os

from fastapi import FastAPI
from pydantic import BaseModel

from src.agents.simple_agent import SimpleAgent
from src.config import settings

# Inject keys into environment BEFORE litellm is imported
os.environ["ANTHROPIC_API_KEY"] = settings.anthropic_api_key or ""

print("DEBUG KEY:", repr(os.environ.get("ANTHROPIC_API_KEY")))

app = FastAPI()


class ChatRequest(BaseModel):
    message: str
    model: str


@app.get("/health")  # type: ignore
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/chat")  # type: ignore
def chat(req: ChatRequest) -> dict[str, str]:
    agent = SimpleAgent(model=req.model)

    response = agent.run(req.message)

    return {"response": response}
