"""
Database connection setup for the application.

This module initializes the SQLAlchemy engine and session management.
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from src.config import settings

# Create the SQLAlchemy engine using the URL from settings
engine = create_engine(
    settings.DATABASE_URL,
    # The 'connect_args' is needed only for SQLite
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
)

# Each instance of the SessionLocal class will be a new database session.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for our models. All SQLAlchemy models will inherit from this.
Base = declarative_base()