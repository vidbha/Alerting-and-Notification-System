"""
SQLAlchemy models for the User and Team tables.
"""
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

# In a real application, this Base would be in a central database.py file
# from .database import Base
from src.database import Base # Import the central Base object


class Team(Base):
    """
    Represents a team within the organization (e.g., Engineering, Marketing).
    """
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False, index=True)

    # --- Relationships ---
    # One-to-many relationship: One Team can have many Users.
    users = relationship("User", back_populates="team")


class User(Base):
    """
    Represents an end-user of the system who can receive notifications.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    
    # In a real app, you would store a hashed password, not a plain string.
    # hashed_password = Column(String)

    team_id = Column(Integer, ForeignKey("teams.id"), nullable=True)

    # --- Relationships ---
    # Many-to-one relationship: A User belongs to one Team.
    team = relationship("Team", back_populates="users")
