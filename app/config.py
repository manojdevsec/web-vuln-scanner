from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):

    app_name: str = "PurpleShield"

    app_version: str = "1.0.0"

    environment: str = "development"

    log_level: str = "INFO"

    database_url: str = "sqlite:///purpleshield.db"

    class Config:
        env_file = ".env"


@lru_cache
def get_settings():

    return Settings()