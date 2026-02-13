from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="APP_", extra="ignore")

    name: str = "k8s-demo-api"
    env: str = "local"
    log_level: str = "INFO"

    redis_url: str = "redis://redis:6379/0"
    database_url: str = "postgresql://postgres:postgres@postgres:5432/postgres"


settings = Settings()
