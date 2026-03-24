from pydantic_settings import BaseSettings
import os


class Settings(BaseSettings):
    """Application settings"""
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:postgres@localhost:5432/survey_db"
    )
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"
    APP_NAME: str = "Survey Service"
    APP_VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api/v1"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
