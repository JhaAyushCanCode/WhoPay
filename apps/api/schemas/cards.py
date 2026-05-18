from typing import Optional, List
from pydantic import BaseModel
from decimal import Decimal

class CardFilterRequest(BaseModel):
    issuer: Optional[str] = None
    reward_type: Optional[str] = None
    annual_fee_max: Optional[Decimal] = None
    travel_only: bool = False

class CardResponse(BaseModel):
    card_id: str
    issuer: str
    network: str
    name: str
    card_type: str
    annual_fee: Decimal
    forex_markup: Decimal
    reward_program: str
    base_reward_rate: Decimal
    income_requirement: Decimal
    credit_score_requirement: int
    is_active: bool
