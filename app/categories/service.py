from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.content.models import Category


async def get_all_categories(db: AsyncSession) -> list[Category]:
    result = await db.execute(select(Category).order_by(Category.display_order))
    return list(result.scalars().all())
