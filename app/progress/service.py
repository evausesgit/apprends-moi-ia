import uuid
from datetime import UTC, datetime

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.progress.models import UserProgress


async def get_user_progress(db: AsyncSession, user_id: uuid.UUID) -> list[UserProgress]:
    result = await db.execute(
        select(UserProgress)
        .where(UserProgress.user_id == user_id)
        .order_by(UserProgress.started_at.desc())
    )
    return list(result.scalars().all())


async def start_content(
    db: AsyncSession, user_id: uuid.UUID, content_id: uuid.UUID
) -> UserProgress:
    result = await db.execute(
        select(UserProgress).where(
            UserProgress.user_id == user_id,
            UserProgress.content_id == content_id,
        )
    )
    existing = result.scalar_one_or_none()
    if existing:
        return existing

    progress = UserProgress(user_id=user_id, content_id=content_id)
    db.add(progress)
    await db.commit()
    await db.refresh(progress)
    return progress


async def update_progress(
    db: AsyncSession,
    user_id: uuid.UUID,
    content_id: uuid.UUID,
    completion_percent: int,
    is_completed: bool,
) -> UserProgress | None:
    result = await db.execute(
        select(UserProgress).where(
            UserProgress.user_id == user_id,
            UserProgress.content_id == content_id,
        )
    )
    progress = result.scalar_one_or_none()
    if not progress:
        return None

    progress.completion_percent = completion_percent
    progress.is_completed = is_completed
    if is_completed:
        progress.completed_at = datetime.now(UTC)

    await db.commit()
    await db.refresh(progress)
    return progress


async def get_stats(db: AsyncSession, user_id: uuid.UUID) -> dict:
    result = await db.execute(
        select(
            func.count(UserProgress.id).label("total_started"),
            func.count(UserProgress.id)
            .filter(UserProgress.is_completed.is_(True))
            .label("total_completed"),
            func.coalesce(func.avg(UserProgress.completion_percent), 0).label(
                "average_completion"
            ),
        ).where(UserProgress.user_id == user_id)
    )
    row = result.one()
    return {
        "total_started": row.total_started,
        "total_completed": row.total_completed,
        "average_completion": round(float(row.average_completion), 1),
    }
