"""
API routes for Admin users to manage alerts.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

# --- Real Imports ---
from src.api.dependencies import get_db
from src.services.alert_service import AlertService
from src.models.alert import SeverityEnum
from .schemas import AlertCreateModel, AlertUpdateModel, AlertResponseModel

router = APIRouter(
    prefix="/admin/alerts",
    tags=["Admin"],
    # dependencies=[Depends(get_current_admin_user)] # For future authentication
)

@router.post("/", response_model=AlertResponseModel, status_code=status.HTTP_201_CREATED)
async def create_alert(
    alert_data: AlertCreateModel,
    db: Session = Depends(get_db)
):
    """
    Create a new alert.
    """
    alert_service = AlertService(db_session=db)
    new_alert = alert_service.create_alert(alert_data=alert_data)
    return new_alert

@router.get("/", response_model=List[AlertResponseModel])
async def list_alerts(
    severity: Optional[SeverityEnum] = Query(None, description="Filter by severity"),
    status: Optional[str] = Query(None, description="Filter by status (active, expired, scheduled)"),
    db: Session = Depends(get_db)
):
    """
    List all created alerts with optional filtering.
    """
    alert_service = AlertService(db_session=db)
    alerts = alert_service.get_all_alerts(severity=severity, status=status)
    return alerts

@router.put("/{alert_id}", response_model=AlertResponseModel)
async def update_alert(
    alert_id: int,
    alert_update_data: AlertUpdateModel,
    db: Session = Depends(get_db)
):
    """
    Update an existing alert.
    """
    alert_service = AlertService(db_session=db)
    updated_alert = alert_service.update_alert(alert_id=alert_id, alert_data=alert_update_data)
    if not updated_alert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Alert with id {alert_id} not found."
        )
    return updated_alert

@router.delete("/{alert_id}", status_code=status.HTTP_204_NO_CONTENT)
async def archive_alert(
    alert_id: int,
    db: Session = Depends(get_db)
):
    """
    Archive an alert (soft delete).
    """
    alert_service = AlertService(db_session=db)
    success = alert_service.delete_alert(alert_id=alert_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Alert with id {alert_id} not found."
        )
    return None