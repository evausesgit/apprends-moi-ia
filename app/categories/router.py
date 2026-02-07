from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.categories.schemas import CategoryRead
from app.categories.service import get_all_categories
from app.database import get_db

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("", response_model=list[CategoryRead])
async def list_categories(db: AsyncSession = Depends(get_db)):
    return await get_all_categories(db)
