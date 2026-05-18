import uuid
from decimal import Decimal
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

from apps.api.schemas.recommend import RecommendRequest, RecommendationResponse, RecommendationCard, ReasonCode
from apps.api.schemas.recommend import SimulationRequest, SimulationResponse
from services.intent.parser import IntentParser
from services.eligibility.engine import EligibilityEngine
from services.rewards.engine import RewardSimulationEngine
from services.ranking.ranker import RankingEngine
from services.explanation.service import ExplanationService
from services.cards.service import CardCatalogService
from services.offers.service import OfferService
from services.profile.service import ProfileService

class RecommendationOrchestrator:
    def __init__(self):
        self.intent_parser = IntentParser()
        self.eligibility = EligibilityEngine()
        self.reward_engine = RewardSimulationEngine()
        self.ranking = RankingEngine()
        self.explanation = ExplanationService()
        self.card_service = CardCatalogService()
        self.offer_service = OfferService()
        self.profile_service = ProfileService()

    async def recommend(self, db: AsyncSession, user_id: str, request: RecommendRequest) -> RecommendationResponse:
        # 1. Parse intent
        intent = self.intent_parser.parse(request.transaction_text)

        # 2. Get user profile
        profile = await self.profile_service.get_by_user_id(db, user_id)
        if not profile:
            profile = await self.profile_service.get_default_profile()

        # 3. Fetch candidate cards
        candidates = await self.card_service.get_candidates(db, intent)

        # 4. Eligibility filtering
        elig_decisions = self.eligibility.filter_eligible_cards(candidates, profile)
        eligible_ids = {d.card_id for d in elig_decisions if d.eligible}
        eligible_cards = [c for c in candidates if c["card_id"] in eligible_ids]

        if not eligible_cards:
            # Fallback: return top cards with ineligibility noted
            eligible_cards = candidates[:3]

        # 5. Fetch active offers
        offers = await self.offer_service.get_active_offers_for_merchant(db, intent.merchant)

        # 6. Simulate rewards
        simulations = []
        for card in eligible_cards:
            sim = self.reward_engine.simulate(card, intent.__dict__, offers, profile)
            simulations.append({
                "card_id": card["card_id"],
                "card_meta": card,
                **sim.__dict__,
            })

        # 7. Rank
        ranked = self.ranking.rank(simulations, profile, intent.__dict__)

        # 8. Build response
        best_sim = next((s for s in simulations if s["card_id"] == ranked[0].card_id), None)
        best_card = self._build_recommendation_card(best_sim, ranked[0])

        alternatives = []
        for r in ranked[1:request.compare_top_n]:
            sim = next((s for s in simulations if s["card_id"] == r.card_id), None)
            if sim:
                alternatives.append(self._build_recommendation_card(sim, r))

        # 9. Generate explanation
        expl = self.explanation.generate(best_card, alternatives, intent.__dict__, profile)

        audit_id = str(uuid.uuid4())

        return RecommendationResponse(
            best_card=best_card,
            alternatives=alternatives,
            audit_id=audit_id,
            intent={
                "category": intent.category,
                "subcategory": intent.subcategory,
                "merchant": intent.merchant,
                "amount": float(intent.amount),
                "is_international": intent.is_international,
            },
            confidence=0.92 if intent.merchant else 0.78,
        )

    async def simulate(self, db: AsyncSession, user_id: str, request: SimulationRequest) -> SimulationResponse:
        intent = self.intent_parser.parse(request.transaction_text)
        profile = await self.profile_service.get_by_user_id(db, user_id)
        if not profile:
            profile = await self.profile_service.get_default_profile()

        cards = await self.card_service.get_by_names(db, request.cards)
        offers = await self.offer_service.get_active_offers_for_merchant(db, intent.merchant)

        results = []
        for card in cards:
            sim = self.reward_engine.simulate(card, intent.__dict__, offers, profile)
            # Create a mock rank for formatting
            results.append(self._build_recommendation_card({"card_id": card["card_id"], "card_meta": card, **sim.__dict__}, None))

        return SimulationResponse(
            results=results,
            intent={
                "category": intent.category,
                "subcategory": intent.subcategory,
                "merchant": intent.merchant,
                "amount": float(intent.amount),
            },
        )

    def _build_recommendation_card(self, sim: dict, rank: Optional) -> RecommendationCard:
        card_meta = sim.get("card_meta", {})
        reasons = []
        if sim.get("accelerated_rewards", 0) > 0:
            reasons.append(ReasonCode(code="ACCELERATED_REWARDS", description="Higher reward rate on this merchant/category"))
        if sim.get("offer_discount", 0) > 0:
            reasons.append(ReasonCode(code="ACTIVE_OFFER", description="Active merchant or issuer offer applied"))
        if sim.get("milestone_value", 0) > 0:
            reasons.append(ReasonCode(code="MILESTONE_UNLOCK", description="Spend milestone unlock bonus"))
        if sim.get("transfer_bonus_value", 0) > 0:
            reasons.append(ReasonCode(code="TRANSFER_BONUS", description="Travel partner transfer bonus value"))
        if sim.get("forex_cost", 0) == 0 and sim.get("card_meta", {}).get("forex_markup", 0) < Decimal("2.0"):
            reasons.append(ReasonCode(code="LOW_FOREX", description="Low forex markup for international use"))

        if not reasons:
            reasons.append(ReasonCode(code="BEST_NET_VALUE", description="Highest net expected value across all factors"))

        return RecommendationCard(
            card_id=sim["card_id"],
            name=card_meta.get("name", "Unknown"),
            issuer=card_meta.get("issuer", ""),
            network=card_meta.get("network", ""),
            expected_value=sim.get("total_net_value", Decimal("0")),
            effective_return_percent=sim.get("effective_return_percent", Decimal("0")),
            annual_fee=card_meta.get("annual_fee", Decimal("0")),
            forex_markup=card_meta.get("forex_markup", Decimal("0")),
            reason_codes=reasons,
            simulation_breakdown={
                "base_rewards": float(sim.get("base_rewards", 0)),
                "accelerated_rewards": float(sim.get("accelerated_rewards", 0)),
                "offer_discount": float(sim.get("offer_discount", 0)),
                "milestone_value": float(sim.get("milestone_value", 0)),
                "lounge_value": float(sim.get("lounge_value", 0)),
                "transfer_bonus": float(sim.get("transfer_bonus_value", 0)),
                "forex_cost": float(sim.get("forex_cost", 0)),
                "fee_cost": float(sim.get("fee_cost", 0)),
                "net_value": float(sim.get("total_net_value", 0)),
            },
        )
