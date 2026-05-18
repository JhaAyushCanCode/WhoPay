from decimal import Decimal
from typing import List, Dict, Optional
from dataclasses import dataclass

@dataclass
class SimulationResult:
    card_id: str
    base_rewards: Decimal
    accelerated_rewards: Decimal
    offer_discount: Decimal
    milestone_value: Decimal
    forex_cost: Decimal
    fee_cost: Decimal
    exclusions_penalty: Decimal
    total_net_value: Decimal
    lounge_value: Decimal
    transfer_bonus_value: Decimal
    effective_return_percent: Decimal

class RewardSimulationEngine:
    LOUNGE_VALUE_DOMESTIC = Decimal("800")
    LOUNGE_VALUE_INTERNATIONAL = Decimal("2500")

    def simulate(self, card: Dict, intent: Dict, offers: List[Dict], profile: Dict) -> SimulationResult:
        amount = Decimal(str(intent.get("amount", 0)))
        if amount <= 0:
            amount = Decimal("1000")  # fallback

        # Base rewards
        base_rate = Decimal(str(card.get("base_reward_rate", 0)))
        base_rewards = amount * base_rate

        # Accelerated rewards
        accel_rate = self._get_accelerated_rate(card, intent)
        accelerated_rewards = Decimal("0")
        if accel_rate > base_rate:
            accelerated_rewards = amount * (accel_rate - base_rate)

        # Offer discounts
        offer_discount = self._compute_offer_discount(amount, offers)

        # Milestone value
        milestone_value = self._compute_milestone(card, profile, amount)

        # Forex cost
        forex_cost = Decimal("0")
        if intent.get("is_international", False):
            markup = Decimal(str(card.get("forex_markup", 0)))
            forex_cost = amount * (markup / Decimal("100"))

        # Fee amortization (monthly for transaction context)
        annual_fee = Decimal(str(card.get("annual_fee", 0)))
        fee_cost = annual_fee / Decimal("12")

        # Lounge value (only if travel and user travels)
        lounge_value = Decimal("0")
        if intent.get("category") == "travel" and profile.get("travel_frequency") in ["high", "medium"]:
            if intent.get("is_international", False) and card.get("international_lounge_count", 0) > 0:
                lounge_value = self.LOUNGE_VALUE_INTERNATIONAL
            elif card.get("domestic_lounge_count", 0) > 0:
                lounge_value = self.LOUNGE_VALUE_DOMESTIC

        # Transfer bonus (travel cards + hotel partners)
        transfer_bonus = Decimal("0")
        if card.get("reward_program") in ["travel", "points"] and intent.get("subcategory") == "hotel":
            # Simplified: assume 20% bonus on points value for hotel transfers
            transfer_bonus = (base_rewards + accelerated_rewards) * Decimal("0.20")

        total = base_rewards + accelerated_rewards + offer_discount + milestone_value + lounge_value + transfer_bonus - forex_cost - fee_cost

        effective_return = (total / amount * Decimal("100")) if amount > 0 else Decimal("0")

        return SimulationResult(
            card_id=card["card_id"],
            base_rewards=base_rewards,
            accelerated_rewards=accelerated_rewards,
            offer_discount=offer_discount,
            milestone_value=milestone_value,
            forex_cost=forex_cost,
            fee_cost=fee_cost,
            exclusions_penalty=Decimal("0"),
            total_net_value=total,
            lounge_value=lounge_value,
            transfer_bonus_value=transfer_bonus,
            effective_return_percent=effective_return.quantize(Decimal("0.01")),
        )

    def _get_accelerated_rate(self, card: Dict, intent: Dict) -> Decimal:
        merchant = intent.get("merchant", "").lower()
        category = intent.get("category", "")
        subcategory = intent.get("subcategory", "")

        accel_map = card.get("acceleration_map", {})

        # Merchant-specific acceleration
        if merchant in accel_map:
            return Decimal(str(accel_map[merchant]))

        # Category acceleration
        cat_key = f"{category}:{subcategory}"
        if cat_key in accel_map:
            return Decimal(str(accel_map[cat_key]))

        return Decimal(str(card.get("base_reward_rate", 0)))

    def _compute_offer_discount(self, amount: Decimal, offers: List[Dict]) -> Decimal:
        total = Decimal("0")
        for offer in offers:
            dtype = offer.get("discount_type", "")
            dval = Decimal(str(offer.get("discount_value", 0)))
            max_disc = offer.get("max_discount")
            min_spend = offer.get("min_spend", Decimal("0"))

            if amount < min_spend:
                continue

            if dtype == "percent":
                discount = amount * (dval / Decimal("100"))
                if max_disc:
                    discount = min(discount, Decimal(str(max_disc)))
                total += discount
            elif dtype == "flat":
                total += dval
            elif dtype == "points_multiplier":
                # Points multipliers handled in accelerated rewards
                pass
        return total

    def _compute_milestone(self, card: Dict, profile: Dict, amount: Decimal) -> Decimal:
        milestones = card.get("milestone_logic", {})
        if not milestones:
            return Decimal("0")

        # Simplified: if transaction pushes over threshold, award milestone value
        current_spend = profile.get("annual_spend", Decimal("0"))
        threshold = Decimal(str(milestones.get("threshold", 0)))
        bonus_value = Decimal(str(milestones.get("bonus_value", 0)))

        if threshold > 0 and current_spend < threshold <= (current_spend + amount):
            return bonus_value
        return Decimal("0")
