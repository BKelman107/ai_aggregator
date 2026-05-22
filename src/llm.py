from litellm import completion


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
        )

        return str(response["choices"][0]["message"]["content"])
