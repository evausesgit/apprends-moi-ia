import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.content.models import Content, Difficulty


async def get_contents(
    db: AsyncSession,
    *,
    profile: str | None = None,
    category_id: uuid.UUID | None = None,
    difficulty: Difficulty | None = None,
    skip: int = 0,
    limit: int = 20,
) -> list[Content]:
    query = select(Content).where(Content.is_published.is_(True))

    if profile:
        query = query.where(Content.target_profiles.any(profile))

    if category_id:
        query = query.where(Content.category_id == category_id)

    if difficulty:
        query = query.where(Content.difficulty == difficulty)

    query = query.order_by(Content.created_at.desc()).offset(skip).limit(limit)
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_content_by_id(db: AsyncSession, content_id: uuid.UUID) -> Content | None:
    result = await db.execute(select(Content).where(Content.id == content_id))
    return result.scalar_one_or_none()
