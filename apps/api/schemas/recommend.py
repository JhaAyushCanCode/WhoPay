from typing import Optional, List
from pydantic import BaseModel, Field
from decimal import Decimal

class RecommendRequest(BaseModel):
    transaction_text: str
    compare_top_n: int = Field(5, ge=1, le=10)
    user_override_profile: Optional[dict] = None

class ReasonCode(BaseModel):
    code: str
    description: str

class RecommendationCard(BaseModel):
    card_id: str
    name: str
    issuer: str
    network: str
    expected_value: Decimal
    effective_return_percent: Decimal
    annual_fee: Decimal
    forex_markup: Decimal
    reason_codes: List[ReasonCode]
    simulation_breakdown: dict

class RecommendationResponse(BaseModel):
    best_card: RecommendationCard
    alternatives: List[RecommendationCard]
    audit_id: str
    intent: dict
    confidence: float

class SimulationRequest(BaseModel):
    cards: List[str]
    transaction_text: str

class SimulationResponse(BaseModel):
    results: List[RecommendationCard]
    intent: dict
