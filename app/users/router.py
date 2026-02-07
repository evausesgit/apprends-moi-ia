from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.dependencies import get_current_user
from app.database import get_db
from app.users.models import User
from app.users.schemas import PreferencesUpdate, ProfileTypeSet, UserRead, UserUpdate
from app.users.service import set_profile_type, update_preferences, update_user

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserRead)
async def get_current_user_profile(current_user: User = Depends(get_current_user)):
    return current_user


@router.put("/me", response_model=UserRead)
async def update_current_user(
    data: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await update_user(
        db, current_user, full_name=data.full_name, avatar_url=data.avatar_url
    )


@router.post("/me/profile", response_model=UserRead)
async def choose_profile_type(
    data: ProfileTypeSet,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await set_profile_type(db, current_user, data.profile_type)


@router.patch("/me/preferences", response_model=UserRead)
async def patch_preferences(
    data: PreferencesUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await update_preferences(db, current_user, data.preferences)
