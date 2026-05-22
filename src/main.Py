from fastapi import FastAPI
from pydantic import BaseModel

from src.agents.simple_agent import SimpleAgent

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
