"""Application settings using Pydantic Settings."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration loaded from environment and .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: str = "development"
    app_host: str = "127.0.0.1"
    app_port: int = 8000

    openai_api_key: str = ""

    default_model: str = "gpt-6.1-sol"
    benchmark_model: str = "gpt-6-astra"
    default_reasoning_effort: str = "medium"

    database_url: str = "sqlite:///./data/ai_persona.db"
    session_secret_key: str = "default_local_secret_for_development"


settings = Settings()
