from decimal import Decimal
from typing import List, Dict, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

class OfferService:
    _SEED_OFFERS = [
        {
            "offer_id": "off_1",
            "merchant": "Marriott",
            "issuer": "Axis",
            "network": "Visa",
            "discount_type": "percent",
            "discount_value": Decimal("10"),
            "max_discount": Decimal("2000"),
            "min_spend": Decimal("5000"),
            "start_date": datetime(2026, 1, 1),
            "end_date": datetime(2026, 12, 31),
        },
        {
            "offer_id": "off_2",
            "merchant": "Amazon",
            "issuer": "HDFC",
            "network": "Visa",
            "discount_type": "percent",
            "discount_value": Decimal("10"),
            "max_discount": Decimal("1500"),
            "min_spend": Decimal("3000"),
            "start_date": datetime(2026, 1, 1),
            "end_date": datetime(2026, 12, 31),
        },
        {
            "offer_id": "off_3",
            "merchant": "Indigo",
            "issuer": "AMEX",
            "network": "Amex",
            "discount_type": "flat",
            "discount_value": Decimal("1500"),
            "max_discount": None,
            "min_spend": Decimal("5000"),
            "start_date": datetime(2026, 1, 1),
            "end_date": datetime(2026, 12, 31),
        },
        {
            "offer_id": "off_4",
            "merchant": "Taj",
            "issuer": "HDFC",
            "network": "Visa",
            "discount_type": "percent",
            "discount_value": Decimal("15"),
            "max_discount": Decimal("3000"),
            "min_spend": Decimal("10000"),
            "start_date": datetime(2026, 1, 1),
            "end_date": datetime(2026, 12, 31),
        },
    ]

    async def list_offers(self, db: AsyncSession, merchant=None, issuer=None, active_only=True) -> List[Dict]:
        offers = self._SEED_OFFERS
        if merchant:
            offers = [o for o in offers if o["merchant"].lower() == merchant.lower()]
        if issuer:
            offers = [o for o in offers if o["issuer"].lower() == issuer.lower()]
        if active_only:
            now = datetime.utcnow()
            offers = [o for o in offers if o["start_date"] <= now <= o["end_date"]]
        return offers

    async def get_active_offers_for_merchant(self, db: AsyncSession, merchant: Optional[str]) -> List[Dict]:
        if not merchant:
            return []
        return await self.list_offers(db, merchant=merchant, active_only=True)
