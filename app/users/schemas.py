import uuid
from datetime import datetime

from pydantic import BaseModel

from app.users.models import ProfileType


class UserRead(BaseModel):
    id: uuid.UUID
    email: str
    full_name: str
    avatar_url: str | None = None
    profile_type: ProfileType | None = None
    preferences: dict | None = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class UserUpdate(BaseModel):
    full_name: str | None = None
    avatar_url: str | None = None


class ProfileTypeSet(BaseModel):
    profile_type: ProfileType


class PreferencesUpdate(BaseModel):
    preferences: dict
