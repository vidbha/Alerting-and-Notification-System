"""
API routes for system-wide analytics.
"""
from typing import Dict
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

# --- Real Imports ---
from src.api.dependencies import get_db
from src.services.analytics_service import AnalyticsService
from src.models.alert import SeverityEnum

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"],
)

# --- Pydantic Models for Response ---
class DeliveredVsReadModel(BaseModel):
    delivered: int
    read: int

class SeverityBreakdownModel(BaseModel):
    INFO: int = 0
    WARNING: int = 0
    CRITICAL: int = 0

class AnalyticsSummaryResponseModel(BaseModel):
    total_alerts_created: int
    delivered_vs_read: DeliveredVsReadModel
    snoozed_counts_per_alert: Dict[str, int]
    severity_breakdown: SeverityBreakdownModel

# --- API Endpoint ---
@router.get("/summary", response_model=AnalyticsSummaryResponseModel)
async def get_analytics_summary(
    db: Session = Depends(get_db)
):
    """
    Retrieve a system-wide summary of alert and notification metrics.
    """
    try:
        analytics_service = AnalyticsService(db_session=db)
        summary_data = analytics_service.get_system_summary()
        return summary_data
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate analytics summary: {e}"
        )