from pydantic import AnyHttpUrl, Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "DW Private RAG AI Engineer"
    environment: str = "development"
    jwt_secret: str = Field(min_length=24)
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 30
    refresh_token_days: int = 14
    database_url: str
    redis_url: str = "redis://redis:6379/0"
    qdrant_url: AnyHttpUrl | str = "http://qdrant:6333"
    llm_base_url: str = "http://vllm:8000/v1"
    llm_api_key: str = "local-private-key"
    llm_model: str = "dw-coder"
    embedding_model: str = "BAAI/bge-m3"
    cors_origins: list[str] = ["http://localhost:3000"]
    trusted_hosts: list[str] = ["localhost", "127.0.0.1", "backend"]
    rate_limit_per_minute: int = 60
    max_upload_mb: int = 100
    admin_email: str = "admin@digitalwave.local"
    admin_password: str = "change-me-now"

    @field_validator("cors_origins", "trusted_hosts", mode="before")
    @classmethod
    def split_csv(cls, value):
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value


settings = Settings()
