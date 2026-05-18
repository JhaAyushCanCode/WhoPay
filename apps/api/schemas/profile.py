from typing import Optional, List
from pydantic import BaseModel, Field
from decimal import Decimal

class ProfileCreateRequest(BaseModel):
    annual_income: Decimal = Field(..., gt=0)
    monthly_spend: Decimal = Field(..., ge=0)
    fuel_spend: Optional[Decimal] = Field(0, ge=0)
    travel_spend: Optional[Decimal] = Field(0, ge=0)
    dining_spend: Optional[Decimal] = Field(0, ge=0)
    online_spend: Optional[Decimal] = Field(0, ge=0)
    international_spend: Optional[Decimal] = Field(0, ge=0)
    credit_score: int = Field(..., ge=300, le=900)
    salary_mode: bool = False
    existing_cards: List[str] = []
    fee_tolerance: str = "medium"
    reward_preference: str = "cashback"
    travel_frequency: str = "low"

class ProfileResponse(ProfileCreateRequest):
    user_id: str
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
