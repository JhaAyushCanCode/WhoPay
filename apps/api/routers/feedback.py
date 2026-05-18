from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from apps.api.dependencies import get_db_session, get_current_user
from apps.api.schemas.feedback import FeedbackRequest
from apps.api.models import Feedback

router = APIRouter()

@router.post("")
async def submit_feedback(
    req: FeedbackRequest,
    db: AsyncSession = Depends(get_db_session),
    user: dict = Depends(get_current_user),
):
    feedback = Feedback(
        recommendation_id=req.recommendation_id,
        helpful=req.helpful,
        selected_card=req.selected_card,
    )
    db.add(feedback)
    await db.commit()
    return {"success": True}
