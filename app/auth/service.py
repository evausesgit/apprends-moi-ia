import uuid
from datetime import UTC, datetime, timedelta

import jwt
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.users.models import User


def create_access_token(user_id: uuid.UUID) -> str:
    payload = {
        "sub": str(user_id),
        "exp": datetime.now(UTC) + timedelta(minutes=settings.JWT_EXPIRATION_MINUTES),
        "iat": datetime.now(UTC),
    }
    return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)


def decode_access_token(token: str) -> dict:
    return jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])


async def get_or_create_user(
    db: AsyncSession,
    *,
    oauth_provider: str,
    oauth_id: str,
    email: str,
    full_name: str,
    avatar_url: str | None = None,
) -> User:
    result = await db.execute(select(User).where(User.oauth_id == oauth_id))
    user = result.scalar_one_or_none()

    if user:
        user.email = email
        user.full_name = full_name
        user.avatar_url = avatar_url
        await db.commit()
        await db.refresh(user)
        return user

    user = User(
        oauth_provider=oauth_provider,
        oauth_id=oauth_id,
        email=email,
        full_name=full_name,
        avatar_url=avatar_url,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user
