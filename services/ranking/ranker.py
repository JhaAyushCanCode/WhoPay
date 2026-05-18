from decimal import Decimal
from typing import List, Dict
from dataclasses import dataclass

@dataclass
class RankedCard:
    card_id: str
    score: Decimal
    rank: int
    score_breakdown: Dict

class RankingEngine:
    WEIGHTS = {
        "expected_return": Decimal("0.40"),
        "preference_alignment": Decimal("0.20"),
        "approval_probability": Decimal("0.15"),
        "merchant_fit": Decimal("0.15"),
        "confidence": Decimal("0.10"),
    }

    def rank(self, simulations: List[Dict], profile: Dict, intent: Dict) -> List[RankedCard]:
        scored = []

        for sim in simulations:
            card_id = sim["card_id"]
            card_meta = sim.get("card_meta", {})

            # Normalize expected return (0-1 scale relative to max)
            max_return = max(s["total_net_value"] for s in simulations) if simulations else Decimal("1")
            return_score = (sim["total_net_value"] / max_return) if max_return > 0 else Decimal("0")

            # Preference alignment
            pref = profile.get("reward_preference", "cashback")
            reward_type = card_meta.get("reward_program", "")
            pref_align = Decimal("1.0") if pref in reward_type or (pref == "travel" and reward_type == "travel") else Decimal("0.3")

            # Approval probability (heuristic)
            income_margin = self._income_margin(card_meta, profile)
            cs_margin = self._cs_margin(card_meta, profile)
            approval_prob = (income_margin + cs_margin) / Decimal("2")

            # Merchant fit
            merchant = intent.get("merchant", "").lower()
            accel_map = card_meta.get("acceleration_map", {})
            merchant_fit = Decimal("1.0") if merchant in accel_map else Decimal("0.4")

            # Confidence
            confidence = Decimal("0.95") if merchant else Decimal("0.75")

            # Weighted score
            score = (
                return_score * self.WEIGHTS["expected_return"] +
                pref_align * self.WEIGHTS["preference_alignment"] +
                approval_prob * self.WEIGHTS["approval_probability"] +
                merchant_fit * self.WEIGHTS["merchant_fit"] +
                confidence * self.WEIGHTS["confidence"]
            )

            scored.append({
                "card_id": card_id,
                "score": score,
                "breakdown": {
                    "expected_return": return_score,
                    "preference_alignment": pref_align,
                    "approval_probability": approval_prob,
                    "merchant_fit": merchant_fit,
                    "confidence": confidence,
                }
            })

        # Sort descending
        scored.sort(key=lambda x: x["score"], reverse=True)

        ranked = []
        for i, item in enumerate(scored):
            ranked.append(RankedCard(
                card_id=item["card_id"],
                score=item["score"].quantize(Decimal("0.0001")),
                rank=i+1,
                score_breakdown=item["breakdown"],
            ))
        return ranked

    def _income_margin(self, card: Dict, profile: Dict) -> Decimal:
        req = Decimal(str(card.get("income_requirement", 0)))
        actual = profile.get("annual_income", Decimal("0"))
        if req == 0:
            return Decimal("1.0")
        margin = (actual - req) / req
        return min(Decimal("1.0"), max(Decimal("0.0"), margin + Decimal("0.5")))

    def _cs_margin(self, card: Dict, profile: Dict) -> Decimal:
        req = card.get("credit_score_requirement", 0)
        actual = profile.get("credit_score", 0)
        if req == 0:
            return Decimal("1.0")
        margin = (actual - req) / req
        return min(Decimal("1.0"), max(Decimal("0.0"), margin + Decimal("0.5")))
