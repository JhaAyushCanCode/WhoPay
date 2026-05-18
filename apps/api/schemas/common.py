from typing import Optional, List
from pydantic import BaseModel
from decimal import Decimal

class Money(BaseModel):
    amount: Decimal
    currency: str = "INR"

class PaginationRequest(BaseModel):
    page: int = 1
    page_size: int = 20

class PaginationResponse(BaseModel):
    total: int
    page: int
    page_size: int
    pages: int

class ApiError(BaseModel):
    error: str
    message: Optional[str] = None

class ApiSuccess(BaseModel):
    success: bool = True
    data: Optional[dict] = None
