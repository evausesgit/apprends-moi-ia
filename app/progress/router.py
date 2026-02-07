import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.dependencies import get_current_user
from app.database import get_db
from app.progress.schemas import ProgressCreate, ProgressRead, ProgressStats, ProgressUpdate
from app.progress.service import get_stats, get_user_progress, start_content, update_progress
from app.users.models import User

router = APIRouter(prefix="/progress", tags=["progress"])


@router.get("", response_model=list[ProgressRead])
async def list_progress(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await get_user_progress(db, current_user.id)


@router.post("", response_model=ProgressRead, status_code=status.HTTP_201_CREATED)
async def create_progress(
    data: ProgressCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await start_content(db, current_user.id, data.content_id)


@router.get("/stats", response_model=ProgressStats)
async def progress_stats(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await get_stats(db, current_user.id)


@router.patch("/{content_id}", response_model=ProgressRead)
async def patch_progress(
    content_id: uuid.UUID,
    data: ProgressUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    progress = await update_progress(
        db,
        current_user.id,
        content_id,
        data.completion_percent,
        data.is_completed,
    )
    if not progress:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Progression introuvable pour ce contenu",
        )
    return progress
