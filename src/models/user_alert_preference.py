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
from src.database import Base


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


    user = relationship("User")
    alert = relationship("Alert")

    __table_args__ = (
        UniqueConstraint('user_id', 'alert_id', name='_user_alert_uc'),
    )
