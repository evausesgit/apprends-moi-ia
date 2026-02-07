import uuid

from pydantic import BaseModel, EmailStr

from app.users.models import ProfileType


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserInfo(BaseModel):
    id: uuid.UUID
    email: str
    full_name: str
    avatar_url: str | None = None
    profile_type: ProfileType | None = None
