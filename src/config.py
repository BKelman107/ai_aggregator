from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    openai_api_key: str | None = None
    anthropic_api_key: str | None = None

    default_model: str = "openai/gpt-4.1-mini"


class Config:
    env_file = ".env"


settings = Settings()
