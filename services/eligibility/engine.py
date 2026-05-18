from decimal import Decimal
from typing import List, Dict
from dataclasses import dataclass

@dataclass
class EligibilityDecision:
    card_id: str
    eligible: bool
    reasons: List[str]

class EligibilityEngine:
    def filter_eligible_cards(self, cards: List[Dict], profile: Dict) -> List[EligibilityDecision]:
        decisions = []
        for card in cards:
            reasons = []
            eligible = True

            # Income check
            income_req = card.get("income_requirement", Decimal("0"))
            if profile.get("annual_income", Decimal("0")) < income_req:
                eligible = False
                reasons.append("income_below_threshold")

            # Credit score check
            cs_req = card.get("credit_score_requirement", 0)
            if profile.get("credit_score", 0) < cs_req:
                eligible = False
                reasons.append("credit_score_below_threshold")

            # Fee tolerance check
            fee_tolerance = profile.get("fee_tolerance", "medium")
            annual_fee = card.get("annual_fee", Decimal("0"))
            if fee_tolerance == "low" and annual_fee > 1000:
                eligible = False
                reasons.append("fee_exceeds_tolerance")

            decisions.append(EligibilityDecision(
                card_id=card["card_id"],
                eligible=eligible,
                reasons=reasons,
            ))
        return decisions
