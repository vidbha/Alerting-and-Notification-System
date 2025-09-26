"""
API routes for End Users to view and manage their notifications.
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

# --- Real Imports ---
from src.api.dependencies import get_db, get_current_user
from src.services.user_preference_service import UserPreferenceService
from src.models.user import User
from .schemas import UserNotificationResponseModel, StatusUpdateResponseModel

router = APIRouter(
    prefix="/user/notifications",
    tags=["User"],
    dependencies=[Depends(get_current_user)] # This applies auth to all routes here
)

@router.get("/", response_model=List[UserNotificationResponseModel])
async def get_user_notifications(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Fetch all active and relevant notifications for the current user.
    """
    preference_service = UserPreferenceService(db_session=db)
    notifications = preference_service.get_notifications_for_user(user=current_user)
    return notifications

@router.post("/{alert_id}/read", response_model=StatusUpdateResponseModel)
async def mark_notification_as_read(
    alert_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Mark a specific notification as read.
    """
    preference_service = UserPreferenceService(db_session=db)
    result = preference_service.mark_alert_as_read(user_id=current_user.id, alert_id=alert_id)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Alert not found for this user.")
    return {"status": "success", "message": f"Alert {alert_id} marked as read."}

@router.post("/{alert_id}/snooze", response_model=StatusUpdateResponseModel)
async def snooze_notification(
    alert_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Snooze a notification for the current day.
    """
    preference_service = UserPreferenceService(db_session=db)
    result = preference_service.snooze_alert_for_day(user_id=current_user.id, alert_id=alert_id)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Alert not found for this user.")
    return {"status": "success", "message": f"Alert {alert_id} snoozed for the day."}