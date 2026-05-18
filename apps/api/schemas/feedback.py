from pydantic import BaseModel
from typing import Optional

class FeedbackRequest(BaseModel):
    recommendation_id: str
    helpful: bool
    selected_card: Optional[str] = None
