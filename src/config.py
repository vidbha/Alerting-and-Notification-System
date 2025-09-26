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
    # The connection string for your database.
    # Example for PostgreSQL: "postgresql://user:password@host/dbname"
    # Example for SQLite: "sqlite:///./test.db"
    DATABASE_URL: str = "sqlite:///./alert_system.db"

    # A secret key for security purposes (e.g., signing JWTs).
    # Generate a strong one using: openssl rand -hex 32
    SECRET_KEY: str = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"

    class Config:
        # This tells Pydantic to look for a .env file in the project root
        env_file = ".env"

# Create a single, importable instance of the settings
settings = Settings()

# --- Example .env file content ---
# You would create a file named ".env" in the project root:
#
# DATABASE_URL="postgresql://myuser:mypassword@localhost/alertdb"
# SECRET_KEY="a_different_strong_secret_key_for_production"
#