"""
Service layer for analytics.

This module contains the business logic for aggregating and calculating
system-wide metrics for the analytics dashboard.
"""
from sqlalchemy.orm import Session
from sqlalchemy import func

# --- Real Imports ---
from src.models.alert import Alert, SeverityEnum
from src.models.notification_delivery import NotificationDelivery
from src.models.user_alert_preference import UserAlertPreference, UserAlertStatusEnum

class AnalyticsService:
    """
    Handles the business logic for aggregating analytics data.
    """
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def get_system_summary(self):
        """
        Performs database queries to generate a system-wide summary.
        """
        # 1. Total alerts created
        total_alerts = self.db_session.query(func.count(Alert.id)).scalar()

        # 2. Delivered vs. Read
        total_delivered = self.db_session.query(func.count(NotificationDelivery.id)).scalar()
        total_read = self.db_session.query(func.count(UserAlertPreference.id)).filter(
            UserAlertPreference.status == UserAlertStatusEnum.READ
        ).scalar()
        delivered_vs_read = {"delivered": total_delivered, "read": total_read}

        # 3. Snoozed counts per alert
        snoozed_counts = self.db_session.query(
            UserAlertPreference.alert_id,
            func.count(UserAlertPreference.id)
        ).filter(
            UserAlertPreference.status == UserAlertStatusEnum.SNOOZED
        ).group_by(UserAlertPreference.alert_id).all()
        snoozed_map = {f"alert-{alert_id}": count for alert_id, count in snoozed_counts}

        # 4. Severity breakdown
        severity_counts = self.db_session.query(
            Alert.severity,
            func.count(Alert.id)
        ).group_by(Alert.severity).all()
        severity_map = {severity.name: count for severity, count in severity_counts}

        return {
            "total_alerts_created": total_alerts,
            "delivered_vs_read": delivered_vs_read,
            "snoozed_counts_per_alert": snoozed_map,
            "severity_breakdown": severity_map
        }