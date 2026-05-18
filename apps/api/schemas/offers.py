from typing import Optional
from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime

class OfferFilterRequest(BaseModel):
    merchant: Optional[str] = None
    issuer: Optional[str] = None
    network: Optional[str] = None
    active_only: bool = True

class OfferResponse(BaseModel):
    offer_id: str
    merchant: str
    issuer: str
    network: str
    discount_type: str
    discount_value: Decimal
    max_discount: Optional[Decimal]
    min_spend: Optional[Decimal]
    start_date: datetime
    end_date: datetime
