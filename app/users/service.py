from sqlalchemy.ext.asyncio import AsyncSession

from app.users.models import ProfileType, User


async def update_user(db: AsyncSession, user: User, **kwargs) -> User:
    for key, value in kwargs.items():
        if value is not None:
            setattr(user, key, value)
    await db.commit()
    await db.refresh(user)
    return user


async def set_profile_type(db: AsyncSession, user: User, profile_type: ProfileType) -> User:
    user.profile_type = profile_type
    await db.commit()
    await db.refresh(user)
    return user


async def update_preferences(db: AsyncSession, user: User, preferences: dict) -> User:
    current = user.preferences or {}
    current.update(preferences)
    user.preferences = current
    await db.commit()
    await db.refresh(user)
    return user
