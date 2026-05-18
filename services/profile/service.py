from decimal import Decimal
from typing import Dict, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from apps.api.models import UserProfile
from apps.api.schemas.profile import ProfileCreateRequest

class ProfileService:
    async def get_by_user_id(self, db: AsyncSession, user_id: str) -> Optional[Dict]:
        # For MVP, return a default profile if not found
        result = await db.execute(select(UserProfile).where(UserProfile.user_id == user_id))
        profile = result.scalar_one_or_none()
        if profile:
            return {
                "annual_income": profile.annual_income or Decimal("1800000"),
                "monthly_spend": profile.monthly_spend or Decimal("90000"),
                "credit_score": profile.credit_score or 780,
                "fee_tolerance": profile.fee_tolerance or "medium",
                "reward_preference": profile.reward_preference or "travel",
                "travel_frequency": profile.travel_frequency or "high",
                "annual_spend": Decimal("1500000"),
                "existing_cards": profile.existing_cards or [],
            }
        return None

    async def get_default_profile(self) -> Dict:
        return {
            "annual_income": Decimal("1800000"),
            "monthly_spend": Decimal("90000"),
            "credit_score": 780,
            "fee_tolerance": "medium",
            "reward_preference": "travel",
            "travel_frequency": "high",
            "annual_spend": Decimal("1500000"),
            "existing_cards": [],
        }

    async def create_or_update(self, db: AsyncSession, user_id: str, req: ProfileCreateRequest) -> UserProfile:
        result = await db.execute(select(UserProfile).where(UserProfile.user_id == user_id))
        profile = result.scalar_one_or_none()
        if not profile:
            profile = UserProfile(user_id=user_id)
            db.add(profile)

        profile.annual_income = req.annual_income
        profile.monthly_spend = req.monthly_spend
        profile.credit_score = req.credit_score
        profile.fee_tolerance = req.fee_tolerance
        profile.reward_preference = req.reward_preference
        profile.travel_frequency = req.travel_frequency
        profile.existing_cards = req.existing_cards

        await db.commit()
        await db.refresh(profile)
        return profile
