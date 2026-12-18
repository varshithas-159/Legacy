"""
Application configuration settings.
Modernized for modernizeduserauthapp.
"""
import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "modernizeduserauthapp API"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./modernized.db")
    DEBUG: bool = os.getenv("DEBUG", "False").lower() in ("true", "1", "t")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "legacy-modernization-secret-key-production-grade")
    DEFAULT_ROLE: str = "SIE"
    DEFAULT_MONTHLY_FEE: float = 12.50

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()