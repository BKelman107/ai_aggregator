from litellm import completion

from src.config import settings


class LLMGateway:
    """Unified interface to all LLM providers."""

    def chat(
        self,
        model: str,
        messages: list[dict[str, object]],
        temperature: float = 0.7,
    ) -> str:
        response = completion(
            model=model,
            messages=messages,
            temperature=temperature,
            api_key=settings.anthropic_api_key,
        )

        return str(response["choices"][0]["message"]["content"])
