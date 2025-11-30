from pydantic_settings import BaseSettings
from pydantic import ConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env", extra="ignore")

    # Database
    database_url: str = "sqlite://db.sqlite3"

    # JWT/Auth
    secret_key: str = "your-secret-key-change-in-production"
    magic_link_expiry_minutes: int = 15

    # Email
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_from: str = ""

    # Frontend
    frontend_url: str = "http://localhost:3000"

    # CORS
    cors_origins: list = ["http://localhost:3000"]

    # Environment
    environment: str = "development"


@lru_cache()
def get_settings():
    return Settings()
