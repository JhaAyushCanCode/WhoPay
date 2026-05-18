from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from apps.api.dependencies import get_db_session
from services.offers.service import OfferService

router = APIRouter()
service = OfferService()

@router.get("")
async def list_offers(
    merchant: str = Query(None),
    issuer: str = Query(None),
    active_only: bool = Query(True),
    db: AsyncSession = Depends(get_db_session),
):
    offers = await service.list_offers(db, merchant=merchant, issuer=issuer, active_only=active_only)
    return offers
