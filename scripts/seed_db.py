import asyncio

from sqlalchemy import select

from app.content.models import Category, Content
from app.database import async_session
from app.progress.models import UserProgress  # noqa: F401 — register with mapper
from app.seed.data import CATEGORIES, CONTENTS
from app.users.models import User  # noqa: F401 — register with mapper


async def seed():
    async with async_session() as db:
        # Seed categories
        for cat_data in CATEGORIES:
            result = await db.execute(
                select(Category).where(Category.slug == cat_data["slug"])
            )
            if not result.scalar_one_or_none():
                db.add(Category(**cat_data))
        await db.commit()

        # Build slug -> id mapping
        result = await db.execute(select(Category))
        categories = {cat.slug: cat.id for cat in result.scalars().all()}

        # Seed contents
        for content_data in CONTENTS:
            result = await db.execute(
                select(Content).where(Content.slug == content_data["slug"])
            )
            if not result.scalar_one_or_none():
                data = {**content_data}
                category_slug = data.pop("category_slug")
                data["category_id"] = categories[category_slug]
                db.add(Content(**data))
        await db.commit()

    print("Seed terminé avec succès !")


if __name__ == "__main__":
    asyncio.run(seed())
