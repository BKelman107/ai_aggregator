from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    openai_api_key: str | None = None
    anthropic_api_key: str | None = None
    default_model: str = "anthropic/claude-haiku-4-5"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()


class Config:
    env_file = ".env"


settings = Settings()
