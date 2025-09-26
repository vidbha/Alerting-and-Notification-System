"""
SQLAlchemy model for the NotificationDelivery table.

This table acts as an immutable log of every notification that has been
successfully dispatched to a user.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey

# In a real application, this Base would be in a central database.py file
# from .database import Base
from src.database import Base # Import the central Base object


class NotificationDelivery(Base):
    """
    Represents a log entry for a single notification sent to a user.

    This data is used for auditing and for powering the analytics dashboard.
    """
    __tablename__ = "notification_deliveries"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    alert_id = Column(Integer, ForeignKey("alerts.id"), nullable=False, index=True)

    # The channel used for this delivery, e.g., "IN_APP", "EMAIL"
    channel = Column(String(20), nullable=False)

    sent_at = Column(DateTime, nullable=False, default=datetime.utcnow, index=True)