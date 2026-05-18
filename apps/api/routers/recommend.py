from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from apps.api.dependencies import get_db_session, get_current_user
from apps.api.schemas.recommend import RecommendRequest, RecommendationResponse
from services.recommendation.orchestrator import RecommendationOrchestrator

router = APIRouter()
orchestrator = RecommendationOrchestrator()

@router.post("", response_model=RecommendationResponse)
async def recommend(
    req: RecommendRequest,
    db: AsyncSession = Depends(get_db_session),
    user: dict = Depends(get_current_user),
):
    result = await orchestrator.recommend(db, user_id=user["user_id"], request=req)
    return result
