"""
Centralized configuration management for the application.

This module uses Pydantic's BaseSettings to load configuration from
environment variables, making it secure and easy to manage for different
environments (development, testing, production).
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Defines the application's configuration settings.
    Pydantic will automatically read these from environment variables.
    """
    DATABASE_URL: str = "sqlite:///./alert_system.db"
    SECRET_KEY: str = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"

    class Config:
        env_file = ".env"
settings = Settings()
