from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AHM"
    app_version: str = "0.1.0-alpha"
    api_prefix: str = "/api/v1"

    database_url: str = "sqlite+aiosqlite:///./ahm.db"
    sync_database_url: str = "sqlite:///./ahm.db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()