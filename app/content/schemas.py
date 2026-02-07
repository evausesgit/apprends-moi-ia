import uuid
from datetime import datetime

from pydantic import BaseModel

from app.content.models import ContentType, Difficulty


class ContentSummary(BaseModel):
    id: uuid.UUID
    title: str
    slug: str
    summary: str
    content_type: ContentType
    difficulty: Difficulty
    target_profiles: list[str]
    category_id: uuid.UUID
    is_published: bool
    estimated_read_minutes: int
    created_at: datetime

    model_config = {"from_attributes": True}


class ContentDetail(ContentSummary):
    body: str
    updated_at: datetime
