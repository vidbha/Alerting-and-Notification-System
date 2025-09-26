"""
SQLAlchemy model for the UserAlertPreference table.
"""
import enum
from datetime import datetime
from sqlalchemy import (
    Column,
    Integer,
    DateTime,
    ForeignKey,
    Enum,
    UniqueConstraint
)
from sqlalchemy.orm import relationship

# In a real application, this Base would be in a central database.py file
# from .database import Base
from src.database import Base # Import the central Base object


class UserAlertStatusEnum(str, enum.Enum):
    """Enum for the user-specific status of an alert."""
    UNREAD = "UNREAD"
    READ = "READ"
    SNOOZED = "SNOOZED"


class UserAlertPreference(Base):
    """
    Represents the state of a specific alert for a specific user.

    This table is the "join table" between users and alerts, tracking
    individual interactions like reading or snoozing.
    """
    __tablename__ = "user_alert_preferences"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    alert_id = Column(Integer, ForeignKey("alerts.id"), nullable=False, index=True)

    status = Column(
        Enum(UserAlertStatusEnum),
        nullable=False,
        default=UserAlertStatusEnum.UNREAD,
        index=True
    )

    snoozed_until = Column(DateTime, nullable=True)
    last_sent_at = Column(DateTime, nullable=True)

    # --- Relationships ---
    # Optional: define relationships to easily access the User and Alert
    # objects from a preference instance.
    user = relationship("User")
    alert = relationship("Alert")

    # --- Constraints ---
    # Ensures that there can only be one preference entry per user per alert.
    __table_args__ = (
        UniqueConstraint('user_id', 'alert_id', name='_user_alert_uc'),
    )
