"""
SQLAlchemy models for the Alert and AlertVisibility tables.
"""
import enum
from datetime import datetime
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    Boolean,
    ForeignKey,
    Enum
)
from sqlalchemy.orm import relationship

# In a real application, this Base would be in a central database.py file
# from .database import Base
from src.database import Base # Import the central Base object


class SeverityEnum(str, enum.Enum):
    """Enum for the severity level of an alert."""
    INFO = "INFO"
    WARNING = "WARNING"
    CRITICAL = "CRITICAL"


class Alert(Base):
    """
    Represents an alert configured by an administrator.

    This table holds the content of the alert, its severity, timing,
    and reminder configuration.
    """
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    message = Column(Text, nullable=False)
    severity = Column(Enum(SeverityEnum), nullable=False)
    
    delivery_type = Column(String(20), nullable=False, default="IN_APP")
    
    start_time = Column(DateTime, nullable=False, default=datetime.utcnow)
    expiry_time = Column(DateTime, nullable=True)
    
    reminder_enabled = Column(Boolean, default=True)
    reminder_frequency_hours = Column(Integer, default=2, nullable=False)

    created_by_user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, onupdate=datetime.utcnow)

    # --- Relationships ---
    # Defines the one-to-many relationship from Alert to AlertVisibility
    visibility_rules = relationship("AlertVisibility", back_populates="alert", cascade="all, delete-orphan")


class AlertVisibility(Base):
    """
    Defines the audience for a specific alert.

    An alert can have multiple visibility rules. For example, one rule for
    a team and another for a specific user.
    """
    __tablename__ = "alert_visibility"

    id = Column(Integer, primary_key=True, index=True)
    alert_id = Column(Integer, ForeignKey("alerts.id"), nullable=False)

    # --- Targeting Rules ---
    # A rule can be org-wide, or target a specific team or user.
    organization_wide = Column(Boolean, default=False)
    team_id = Column(Integer, ForeignKey("teams.id"), nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    # --- Relationships ---
    # Defines the many-to-one relationship from AlertVisibility back to Alert
    alert = relationship("Alert", back_populates="visibility_rules")