from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "opensearch-rag-copilot"
    env: str = "local"

    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "copilot"
    postgres_user: str = "copilot"
    postgres_password: str = "copilot"

    opensearch_host: str = ""
    opensearch_user: str = "admin"
    opensearch_password: str = ""

    valkey_host: str = "localhost"
    valkey_port: int = 6379
    valkey_password: str = ""

    kafka_bootstrap_servers: str = "localhost:9092"

settings = Settings()
