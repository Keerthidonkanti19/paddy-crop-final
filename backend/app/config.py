
from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(ENV_FILE),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Database credentials must come from backend/.env
    database_url: str

    jwt_secret: str
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60 * 24 * 7


    otp_expire_minutes: int = 10
    otp_pepper: str

    twilio_account_sid: str | None = None
    twilio_auth_token: str | None = None
    twilio_from_number: str | None = None

    # cors_origins: str = (
    #     "http://localhost:5173,http://127.0.0.1:5173,"
    #     "http://localhost:5174,http://127.0.0.1:5174,"
    #     "http://localhost:5175,http://127.0.0.1:5175"
    # )
    cors_origins: str = (
    "http://localhost:5173,http://127.0.0.1:5173,"
    "http://localhost:5174,http://127.0.0.1:5174,"
    "http://localhost:5175,http://127.0.0.1:5175"
)


@lru_cache
def get_settings() -> Settings:
    return Settings()
