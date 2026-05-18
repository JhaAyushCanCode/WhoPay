from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from apps.api.dependencies import get_db_session
from apps.api.schemas.cards import CardResponse
from services.cards.service import CardCatalogService

router = APIRouter()
service = CardCatalogService()

@router.get("")
async def list_cards(
    issuer: str = Query(None),
    reward_type: str = Query(None),
    annual_fee_max: float = Query(None),
    db: AsyncSession = Depends(get_db_session),
):
    cards = await service.list_cards(db, issuer=issuer, reward_type=reward_type, annual_fee_max=annual_fee_max)
    return cards

@router.get("/{card_id}")
async def get_card(card_id: str, db: AsyncSession = Depends(get_db_session)):
    card = await service.get_by_id(db, card_id)
    return card
