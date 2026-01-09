
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
import uuid

class EventCreate(BaseModel):
    event_name: str = Field(..., min_length=1, max_length=255)
    event_data: str = Field(..., min_length=1)
    user_id: str = Field(..., min_length=1, max_length=100)

class EventResponse(BaseModel):
    id: str
    event_name: str
    event_data: str
    user_id: str
    timestamp: datetime
    created_at: datetime

class EventQuery(BaseModel):
    user_id: Optional[str] = None
    event_name: Optional[str] = None
    limit: int = Field(default=10, ge=1, le=100)