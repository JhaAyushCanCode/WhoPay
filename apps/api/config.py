from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "credit-which"
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000

    postgres_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/creditwhich"
    redis_url: str = "redis://localhost:6379/0"
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "password"

    qdrant_url: str = "http://localhost:6333"
    qdrant_api_key: str = ""

    openai_api_key: str = ""
    anthropic_api_key: str = ""

    jwt_secret: str = "dev-secret"
    jwt_algorithm: str = "HS256"

    celery_broker_url: str = "redis://localhost:6379/1"
    celery_backend_url: str = "redis://localhost:6379/2"

    prometheus_enabled: bool = True
    log_level: str = "INFO"

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings() -> Settings:
    return Settings()
