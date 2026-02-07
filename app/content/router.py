import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.dependencies import get_current_user
from app.content.models import Difficulty
from app.content.schemas import ContentDetail, ContentSummary
from app.content.service import get_content_by_id, get_contents
from app.database import get_db
from app.users.models import User

router = APIRouter(prefix="/content", tags=["content"])


@router.get("", response_model=list[ContentSummary])
async def list_content(
    profile: str | None = Query(None),
    category_id: uuid.UUID | None = Query(None),
    difficulty: Difficulty | None = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await get_contents(
        db,
        profile=profile or (current_user.profile_type.value if current_user.profile_type else None),
        category_id=category_id,
        difficulty=difficulty,
        skip=skip,
        limit=limit,
    )


@router.get("/{content_id}", response_model=ContentDetail)
async def get_content(
    content_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    content = await get_content_by_id(db, content_id)
    if not content:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contenu introuvable",
        )
    return content
