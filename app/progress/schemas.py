import uuid
from datetime import datetime

from pydantic import BaseModel, Field


class ProgressCreate(BaseModel):
    content_id: uuid.UUID


class ProgressUpdate(BaseModel):
    completion_percent: int = Field(ge=0, le=100)
    is_completed: bool = False


class ProgressRead(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    content_id: uuid.UUID
    is_completed: bool
    completion_percent: int
    started_at: datetime
    completed_at: datetime | None = None

    model_config = {"from_attributes": True}


class ProgressStats(BaseModel):
    total_started: int
    total_completed: int
    average_completion: float
