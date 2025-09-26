"""
Service layer for dispatching notifications.

This module contains the core logic for the reminder system. It is designed
to be called periodically by a scheduler (e.g., a cron job).
"""
from typing import Dict, List
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import or_, true

# --- Real Imports ---
from src.models.user import User
from src.models.alert import Alert, AlertVisibility
from src.models.user_alert_preference import UserAlertPreference, UserAlertStatusEnum
from src.models.notification_delivery import NotificationDelivery
from src.channels.base_channel import INotificationChannel


class NotificationDispatcher:
    """
    Finds and dispatches pending notifications based on alerts and user preferences.
    """
    def __init__(self, db_session: Session, channels: Dict[str, INotificationChannel]):
        self.db_session = db_session
        self.channels = channels

    def process_and_dispatch_reminders(self):
        """
        The main method to be called by a scheduler. It finds all users who are
        due for a notification reminder and sends it.
        """
        print(f"\n--- Running Notification Dispatcher at {datetime.utcnow()} UTC ---")
        now = datetime.utcnow()
        notifications_sent = 0

        active_alerts = self.db_session.query(Alert).filter(
            Alert.reminder_enabled == true(),
            Alert.start_time <= now,
            Alert.expiry_time > now
        ).all()

        print(f"Found {len(active_alerts)} active alerts to process.")
        if not active_alerts:
            print("--- Dispatcher finished. No active alerts found. ---")
            return

        for alert in active_alerts:
            target_users = self._get_target_users_for_alert(alert)
            
            for user in target_users:
                preference = self.db_session.query(UserAlertPreference).filter(
                    UserAlertPreference.user_id == user.id,
                    UserAlertPreference.alert_id == alert.id
                ).first()

                if self._should_send_to_user(preference, alert, now):
                    self._send_and_log_notification(user, alert, preference, now)
                    notifications_sent += 1

        if notifications_sent > 0:
            self.db_session.commit()
            
        print(f"--- Dispatcher finished. Sent {notifications_sent} notifications. ---")

    def _get_target_users_for_alert(self, alert: Alert) -> List[User]:
        """Finds all users targeted by a single alert's visibility rules."""
        visibility_rules = self.db_session.query(AlertVisibility).filter(
            AlertVisibility.alert_id == alert.id
        ).all()

        user_ids = set()

        for rule in visibility_rules:
            if rule.organization_wide:
                all_users = self.db_session.query(User.id).all()
                user_ids.update([uid for uid, in all_users])
                break 
            if rule.team_id:
                team_users = self.db_session.query(User.id).filter(User.team_id == rule.team_id).all()
                user_ids.update([uid for uid, in team_users])
            if rule.user_id:
                user_ids.add(rule.user_id)
        
        if not user_ids:
            return []
            
        return self.db_session.query(User).filter(User.id.in_(list(user_ids))).all()

    def _should_send_to_user(self, preference: UserAlertPreference, alert: Alert, now: datetime) -> bool:
        """Determines if a notification should be sent based on user preference."""
        if not preference:
            return True 
        
        if preference.status == UserAlertStatusEnum.READ:
            return False
        if preference.status == UserAlertStatusEnum.SNOOZED and preference.snoozed_until and preference.snoozed_until > now:
            return False
        
        if preference.last_sent_at and (preference.last_sent_at > (now - timedelta(hours=alert.reminder_frequency_hours))):
            return False
            
        return True

    def _send_and_log_notification(self, user: User, alert: Alert, preference: UserAlertPreference, now: datetime):
        """Handles the sending, logging, and preference update for one notification."""
        channel = self.channels.get(alert.delivery_type)
        if not channel:
            return

        try:
            channel.send(user, alert)
            if not preference:
                preference = UserAlertPreference(user_id=user.id, alert_id=alert.id, status=UserAlertStatusEnum.UNREAD)
                self.db_session.add(preference)
            preference.last_sent_at = now
            
            delivery_log = NotificationDelivery(
                user_id=user.id,
                alert_id=alert.id,
                channel=alert.delivery_type,
                sent_at=now
            )
            self.db_session.add(delivery_log)
        except Exception as e:
            print(f"ERROR: Failed to send notification for alert {alert.id} to user {user.id}. Reason: {e}")

