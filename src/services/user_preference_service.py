"""
Service layer for managing user-specific alert preferences.

This module contains the business logic for fetching notifications for a user
and handling their state changes (e.g., marking as read, snoozing).
"""
from typing import List, Optional
from datetime import datetime, time
from sqlalchemy.orm import Session
from sqlalchemy import or_

# --- Real Imports ---
from src.models.user import User
from src.models.alert import Alert, AlertVisibility
from src.models.user_alert_preference import UserAlertPreference, UserAlertStatusEnum


class UserPreferenceService:
    """
    Handles the business logic for user alert preferences.
    """
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def _get_or_create_preference(self, user_id: int, alert_id: int) -> UserAlertPreference:
        """
        Helper to retrieve a user's preference for an alert, creating it if it doesn't exist.
        """
        preference = self.db_session.query(UserAlertPreference).filter_by(
            user_id=user_id, alert_id=alert_id
        ).first()

        if not preference:
            preference = UserAlertPreference(user_id=user_id, alert_id=alert_id, status=UserAlertStatusEnum.UNREAD)
            self.db_session.add(preference)
            self.db_session.flush() # Flush to ensure the object is in the session before returning
        
        return preference

    def get_notifications_for_user(self, user: User) -> List[dict]:
        """
        Fetches all active alerts visible to a specific user, along with their current status.
        """
        now = datetime.utcnow()
        
        # This query finds all relevant alerts for the user and joins their preference status
        results = (
            self.db_session.query(Alert, UserAlertPreference)
            .join(AlertVisibility, or_(
                AlertVisibility.organization_wide == True,
                AlertVisibility.team_id == user.team_id,
                AlertVisibility.user_id == user.id
            ))
            .filter(Alert.id == AlertVisibility.alert_id)
            .outerjoin(UserAlertPreference, (UserAlertPreference.user_id == user.id) & (UserAlertPreference.alert_id == Alert.id))
            .filter(
                Alert.start_time <= now,
                Alert.expiry_time > now,
                or_(UserAlertPreference.status == None, UserAlertPreference.status != UserAlertStatusEnum.READ)
            )
            .order_by(Alert.start_time.desc())
            .all()
        )
        
        # Format the results into a user-friendly list of dictionaries
        notifications = []
        for alert, preference in results:
            status = preference.status if preference else UserAlertStatusEnum.UNREAD
            notifications.append({
                "alert_id": alert.id,
                "title": alert.title,
                "message": alert.message,
                "severity": alert.severity,
                "status": status,
                "received_at": preference.last_sent_at if preference and preference.last_sent_at else alert.created_at
            })
            
        return notifications

    def mark_alert_as_read(self, user_id: int, alert_id: int) -> Optional[UserAlertPreference]:
        """
        Marks an alert as 'READ' for a specific user.
        """
        preference = self._get_or_create_preference(user_id=user_id, alert_id=alert_id)
        
        preference.status = UserAlertStatusEnum.READ
        preference.snoozed_until = None # Clear any previous snooze
        
        self.db_session.commit()
        self.db_session.refresh(preference)
        return preference

    def snooze_alert_for_day(self, user_id: int, alert_id: int) -> Optional[UserAlertPreference]:
        """
        Snoozes an alert for a user until the end of the current day.
        """
        preference = self._get_or_create_preference(user_id=user_id, alert_id=alert_id)
        
        today = datetime.utcnow().date()
        end_of_day = datetime.combine(today, time.max)

        preference.status = UserAlertStatusEnum.SNOOZED
        preference.snoozed_until = end_of_day
        
        self.db_session.commit()
        self.db_session.refresh(preference)
        return preference