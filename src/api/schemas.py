from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime
from src.models.alert import SeverityEnum
from src.models.user_alert_preference import UserAlertStatusEnum

# --- Visibility Schemas ---
# This is the schema for CREATING an alert
class AlertVisibilityModel(BaseModel):
    organization_wide: bool = False
    team_ids: Optional[List[int]] = Field(default_factory=list)
    user_ids: Optional[List[int]] = Field(default_factory=list)

# This NEW schema is for RESPONSES from the API
class AlertVisibilityResponse(BaseModel):
    id: int
    organization_wide: bool
    team_id: Optional[int]
    user_id: Optional[int]
    class Config:
        orm_mode = True

# --- Alert Schemas ---
class AlertCreateModel(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    message: str = Field(..., min_length=10)
    severity: SeverityEnum
    visibility: AlertVisibilityModel # <-- Uses the creation schema
    start_time: datetime = Field(default_factory=datetime.utcnow)
    expiry_time: Optional[datetime] = None
    reminder_enabled: bool = True

class AlertUpdateModel(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=100)
    message: Optional[str] = Field(None, min_length=10)
    severity: Optional[SeverityEnum] = None
    # visibility update is not included in this simplified version
    start_time: Optional[datetime] = None
    expiry_time: Optional[datetime] = None
    reminder_enabled: Optional[bool] = None

# V-- THIS IS THE CLASS THAT WAS FIXED --V
class AlertResponseModel(BaseModel):
    id: int
    title: str
    message: str
    severity: SeverityEnum
    start_time: datetime
    expiry_time: Optional[datetime]
    reminder_enabled: bool
    created_at: datetime
    
    # The key change is here:
    # The field name is now 'visibility_rules' and it expects a LIST
    visibility_rules: List[AlertVisibilityResponse]

    class Config:
        orm_mode = True

# --- User Schemas ---
class UserNotificationResponseModel(BaseModel):
    alert_id: int
    title: str
    message: str
    severity: SeverityEnum
    status: UserAlertStatusEnum
    received_at: datetime

class StatusUpdateResponseModel(BaseModel):
    status: str
    message: str