import pytest
from decimal import Decimal
from services.eligibility.engine import EligibilityEngine

def test_income_pass():
    engine = EligibilityEngine()
    cards = [{"card_id": "c1", "income_requirement": Decimal("600000"), "credit_score_requirement": 750, "annual_fee": Decimal("5000")}]
    profile = {"annual_income": Decimal("1800000"), "credit_score": 780, "fee_tolerance": "medium"}
    decisions = engine.filter_eligible_cards(cards, profile)
    assert decisions[0].eligible is True

def test_income_fail():
    engine = EligibilityEngine()
    cards = [{"card_id": "c1", "income_requirement": Decimal("2000000"), "credit_score_requirement": 750, "annual_fee": Decimal("5000")}]
    profile = {"annual_income": Decimal("1800000"), "credit_score": 780, "fee_tolerance": "medium"}
    decisions = engine.filter_eligible_cards(cards, profile)
    assert decisions[0].eligible is False
    assert "income_below_threshold" in decisions[0].reasons

def test_fee_tolerance_low():
    engine = EligibilityEngine()
    cards = [{"card_id": "c1", "income_requirement": Decimal("0"), "credit_score_requirement": 0, "annual_fee": Decimal("5000")}]
    profile = {"annual_income": Decimal("1000000"), "credit_score": 750, "fee_tolerance": "low"}
    decisions = engine.filter_eligible_cards(cards, profile)
    assert decisions[0].eligible is False
    assert "fee_exceeds_tolerance" in decisions[0].reasons
