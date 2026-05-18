import pytest
from decimal import Decimal
from services.rewards.engine import RewardSimulationEngine

def test_cashback_math():
    engine = RewardSimulationEngine()
    card = {"base_reward_rate": Decimal("0.05"), "annual_fee": Decimal("0"), "forex_markup": Decimal("0")}
    intent = {"amount": Decimal("10000"), "is_international": False, "category": "shopping", "subcategory": "online", "merchant": "Amazon"}
    sim = engine.simulate(card, intent, [], {})
    assert sim.base_rewards == Decimal("500")

def test_capped_offer():
    engine = RewardSimulationEngine()
    card = {"base_reward_rate": Decimal("0.01"), "annual_fee": Decimal("0"), "forex_markup": Decimal("0")}
    intent = {"amount": Decimal("50000"), "is_international": False, "category": "shopping", "subcategory": "online", "merchant": "Amazon"}
    offers = [{"discount_type": "percent", "discount_value": Decimal("10"), "max_discount": Decimal("2000"), "min_spend": Decimal("0")}]
    sim = engine.simulate(card, intent, offers, {})
    assert sim.offer_discount == Decimal("2000")

def test_forex_cost():
    engine = RewardSimulationEngine()
    card = {"base_reward_rate": Decimal("0.01"), "annual_fee": Decimal("0"), "forex_markup": Decimal("3.5")}
    intent = {"amount": Decimal("65000"), "is_international": True, "category": "travel", "subcategory": "flight", "merchant": "Indigo"}
    sim = engine.simulate(card, intent, [], {})
    assert sim.forex_cost == Decimal("2275")
