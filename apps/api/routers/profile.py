from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from apps.api.dependencies import get_db_session, get_current_user
from apps.api.schemas.profile import ProfileCreateRequest, ProfileResponse
from apps.api.models import UserProfile
from services.profile.service import ProfileService

router = APIRouter()
service = ProfileService()

@router.post("", response_model=ProfileResponse)
async def create_profile(
    req: ProfileCreateRequest,
    db: AsyncSession = Depends(get_db_session),
    user: dict = Depends(get_current_user),
):
    profile = await service.create_or_update(db, user["user_id"], req)
    return ProfileResponse(**profile.__dict__, user_id=user["user_id"])

@router.get("")
async def get_profile(
    db: AsyncSession = Depends(get_db_session),
    user: dict = Depends(get_current_user),
):
    profile = await service.get_by_user_id(db, user["user_id"])
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile
