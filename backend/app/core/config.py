from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AgriTwin AI API"
    app_env: str = "development"
    app_debug: bool = True
    secret_key: str = "change-me"
    auth_cookie_name: str = "agritwin_session"
    auth_token_expiry_minutes: int = 60 * 24 * 7
    database_url: str = "postgresql://postgres:postgres@localhost:5432/agritwin"
    upload_dir: str = "./uploads"
    allowed_image_types: str = "image/jpeg,image/png"
    max_upload_size_mb: int = 10
    model_version: str = "v1-baseline"
    model_path: str = "./models/latest.pt"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
