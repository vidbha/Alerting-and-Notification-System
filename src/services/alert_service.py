"""
Service layer for managing alerts.

This module contains the business logic for creating, retrieving, updating,
and deleting alerts. It interacts directly with the database models.
"""
from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session

# --- Real Imports ---
from src.models.alert import Alert, AlertVisibility, SeverityEnum
# We'll assume Pydantic schemas are defined in a separate file, e.g., src/api/schemas.py
# from src.api.schemas import AlertCreateModel, AlertUpdateModel


class AlertService:
    """
    Handles the business logic for alert management.
    """
    def __init__(self, db_session: Session):
        """
        Initializes the service with a SQLAlchemy database session.
        """
        self.db_session = db_session

    def create_alert(self, alert_data) -> Alert:
        """
        Creates a new alert and its associated visibility rules.
        """
        # Create the main Alert object from the Pydantic schema
        alert_dict = alert_data.dict(exclude={"visibility"})
        new_alert = Alert(**alert_dict)
        
        self.db_session.add(new_alert)
        self.db_session.flush() # Use flush to get the new_alert.id before the final commit

        # Create the visibility rules for the alert
        visibility_data = alert_data.visibility
        rules = []
        if visibility_data.organization_wide:
            rules.append(AlertVisibility(alert_id=new_alert.id, organization_wide=True))
        
        for team_id in visibility_data.team_ids:
            rules.append(AlertVisibility(alert_id=new_alert.id, team_id=team_id))

        for user_id in visibility_data.user_ids:
            rules.append(AlertVisibility(alert_id=new_alert.id, user_id=user_id))
        
        self.db_session.add_all(rules)
        self.db_session.commit()
        self.db_session.refresh(new_alert)
        return new_alert

    def get_all_alerts(self, severity: Optional[SeverityEnum] = None, status: Optional[str] = None) -> List[Alert]:
        """
        Retrieves a list of alerts, with functional filtering.
        """
        query = self.db_session.query(Alert)
        
        if severity:
            query = query.filter(Alert.severity == severity)
        
        now = datetime.utcnow()
        if status == 'active':
            query = query.filter(Alert.start_time <= now, Alert.expiry_time > now)
        elif status == 'expired':
            query = query.filter(Alert.expiry_time <= now)
        elif status == 'scheduled':
            query = query.filter(Alert.start_time > now)
            
        return query.all()

    def update_alert(self, alert_id: int, alert_data) -> Optional[Alert]:
        """
        Updates an existing alert.
        """
        db_alert = self.db_session.query(Alert).filter(Alert.id == alert_id).first()
        if not db_alert:
            return None

        update_data = alert_data.dict(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_alert, key, value)
        
        db_alert.updated_at = datetime.utcnow()
        self.db_session.commit()
        self.db_session.refresh(db_alert)
        return db_alert

    def delete_alert(self, alert_id: int) -> bool:
        """
        Performs a soft delete/archive of an alert by setting its expiry time to now.
        """
        db_alert = self.db_session.query(Alert).filter(Alert.id == alert_id).first()
        if not db_alert:
            return False

        db_alert.expiry_time = datetime.utcnow()
        db_alert.reminder_enabled = False
        self.db_session.commit()
        return True