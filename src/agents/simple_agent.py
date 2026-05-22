from src.agents.base_agent import BaseAgent
from src.llm import LLMGateway


class SimpleAgent(BaseAgent):
    def __init__(self, model: str) -> None:
        self.model = model
        self.llm = LLMGateway()

    def run(self, user_input: str) -> str:
        messages: list[dict[str, object]] = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_input},
        ]
        return self.llm.chat(self.model, messages)

    # def run(self, user_input: str) -> str:
    #     messages = [
    #         {"role": "system", "content": "You are a helpful assistant."},
    #         {"role": "user", "content": user_input},
    #     ]

    #     return self.llm.chat(self.model, messages)
