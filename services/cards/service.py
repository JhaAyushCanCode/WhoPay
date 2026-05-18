from decimal import Decimal
from typing import List, Dict, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from apps.api.models import Card

class CardCatalogService:
    # Curated Indian credit card master catalog
    _SEED_CARDS = [
        {
            "card_id": "card_hdfc_infinia",
            "issuer": "HDFC",
            "network": "Visa",
            "name": "HDFC Infinia Metal",
            "card_type": "premium",
            "annual_fee": Decimal("12500"),
            "joining_fee": Decimal("12500"),
            "forex_markup": Decimal("2.0"),
            "reward_program": "travel",
            "base_reward_rate": Decimal("0.0333"),  # 5 RP per 150 = 3.33%
            "reward_cap": Decimal("0"),
            "milestone_logic": {"threshold": 800000, "bonus_value": 25000},
            "domestic_lounge_count": 999,
            "international_lounge_count": 999,
            "fuel_surcharge_waiver": True,
            "income_requirement": Decimal("4500000"),
            "credit_score_requirement": 780,
            "acceleration_map": {
                "travel": Decimal("0.0667"),  # 10 RP per 150
                "dining": Decimal("0.0667"),
            },
        },
        {
            "card_id": "card_hdfc_regalia",
            "issuer": "HDFC",
            "network": "Visa",
            "name": "HDFC Regalia",
            "card_type": "mid-premium",
            "annual_fee": Decimal("2500"),
            "joining_fee": Decimal("2500"),
            "forex_markup": Decimal("2.0"),
            "reward_program": "travel",
            "base_reward_rate": Decimal("0.0267"),  # 4 RP per 150
            "milestone_logic": {"threshold": 500000, "bonus_value": 10000},
            "domestic_lounge_count": 12,
            "international_lounge_count": 6,
            "fuel_surcharge_waiver": True,
            "income_requirement": Decimal("1200000"),
            "credit_score_requirement": 750,
            "acceleration_map": {
                "travel": Decimal("0.04"),
            },
        },
        {
            "card_id": "card_hdfc_millennia",
            "issuer": "HDFC",
            "network": "Visa",
            "name": "HDFC Millennia",
            "card_type": "cashback",
            "annual_fee": Decimal("1000"),
            "joining_fee": Decimal("1000"),
            "forex_markup": Decimal("3.5"),
            "reward_program": "cashback",
            "base_reward_rate": Decimal("0.01"),  # 1%
            "milestone_logic": {},
            "domestic_lounge_count": 0,
            "international_lounge_count": 0,
            "fuel_surcharge_waiver": False,
            "income_requirement": Decimal("300000"),
            "credit_score_requirement": 700,
            "acceleration_map": {
                "amazon": Decimal("0.05"),
                "flipkart": Decimal("0.05"),
                "zomato": Decimal("0.05"),
                "swiggy": Decimal("0.05"),
                "shopping:online": Decimal("0.05"),
            },
        },
        {
            "card_id": "card_axis_atlas",
            "issuer": "Axis",
            "network": "Visa",
            "name": "Axis Atlas",
            "card_type": "travel",
            "annual_fee": Decimal("5000"),
            "joining_fee": Decimal("5000"),
            "forex_markup": Decimal("2.0"),
            "reward_program": "travel",
            "base_reward_rate": Decimal("0.02"),  # 2 EDGE Miles per 100
            "milestone_logic": {"threshold": 300000, "bonus_value": 10000},
            "domestic_lounge_count": 8,
            "international_lounge_count": 4,
            "fuel_surcharge_waiver": True,
            "income_requirement": Decimal("900000"),
            "credit_score_requirement": 750,
            "acceleration_map": {
                "travel": Decimal("0.05"),
                "travel:hotel": Decimal("0.06"),
            },
        },
        {
            "card_id": "card_axis_magnus",
            "issuer": "Axis",
            "network": "Visa",
            "name": "Axis Magnus",
            "card_type": "premium",
            "annual_fee": Decimal("12000"),
            "joining_fee": Decimal("12000"),
            "forex_markup": Decimal("2.0"),
            "reward_program": "travel",
            "base_reward_rate": Decimal("0.06"),  # 12 EDGE RP per 200
            "milestone_logic": {"threshold": 2500000, "bonus_value": 50000},
            "domestic_lounge_count": 999,
            "international_lounge_count": 999,
            "fuel_surcharge_waiver": True,
            "income_requirement": Decimal("1800000"),
            "credit_score_requirement": 760,
            "acceleration_map": {
                "travel": Decimal("0.075"),
            },
        },
        {
            "card_id": "card_amex_platinum_travel",
            "issuer": "AMEX",
            "network": "Amex",
            "name": "Amex Platinum Travel",
            "card_type": "travel",
            "annual_fee": Decimal("3500"),
            "joining_fee": Decimal("3500"),
            "forex_markup": Decimal("3.5"),
            "reward_program": "travel",
            "base_reward_rate": Decimal("0.01"),  # 1 MR per 50
            "milestone_logic": {"threshold": 400000, "bonus_value": 15000},
            "domestic_lounge_count": 0,
            "international_lounge_count": 0,
            "fuel_surcharge_waiver": False,
            "income_requirement": Decimal("600000"),
            "credit_score_requirement": 750,
            "acceleration_map": {
                "travel": Decimal("0.02"),
                "travel:flight": Decimal("0.02"),
            },
        },
        {
            "card_id": "card_amex_mrcc",
            "issuer": "AMEX",
            "network": "Amex",
            "name": "Amex MRCC",
            "card_type": "rewards",
            "annual_fee": Decimal("1500"),
            "joining_fee": Decimal("1500"),
            "forex_markup": Decimal("3.5"),
            "reward_program": "points",
            "base_reward_rate": Decimal("0.0133"),  # 2 MR per 150
            "milestone_logic": {},
            "domestic_lounge_count": 0,
            "international_lounge_count": 0,
            "fuel_surcharge_waiver": False,
            "income_requirement": Decimal("450000"),
            "credit_score_requirement": 720,
            "acceleration_map": {
                "fuel": Decimal("0.02"),
            },
        },
        {
            "card_id": "card_sbi_cashback",
            "issuer": "SBI",
            "network": "Visa",
            "name": "SBI Cashback",
            "card_type": "cashback",
            "annual_fee": Decimal("999"),
            "joining_fee": Decimal("999"),
            "forex_markup": Decimal("3.5"),
            "reward_program": "cashback",
            "base_reward_rate": Decimal("0.01"),  # 1%
            "milestone_logic": {},
            "domestic_lounge_count": 0,
            "international_lounge_count": 0,
            "fuel_surcharge_waiver": False,
            "income_requirement": Decimal("300000"),
            "credit_score_requirement": 700,
            "acceleration_map": {
                "shopping:online": Decimal("0.05"),
                "amazon": Decimal("0.05"),
                "flipkart": Decimal("0.05"),
            },
        },
        {
            "card_id": "card_icici_amazonpay",
            "issuer": "ICICI",
            "network": "Visa",
            "name": "ICICI AmazonPay",
            "card_type": "cashback",
            "annual_fee": Decimal("0"),
            "joining_fee": Decimal("0"),
            "forex_markup": Decimal("3.5"),
            "reward_program": "cashback",
            "base_reward_rate": Decimal("0.01"),
            "milestone_logic": {},
            "domestic_lounge_count": 0,
            "international_lounge_count": 0,
            "fuel_surcharge_waiver": False,
            "income_requirement": Decimal("0"),
            "credit_score_requirement": 650,
            "acceleration_map": {
                "amazon": Decimal("0.05"),
                "shopping:online": Decimal("0.02"),
            },
        },
        {
            "card_id": "card_au_altitude",
            "issuer": "AU",
            "network": "Visa",
            "name": "AU Altitude",
            "card_type": "rewards",
            "annual_fee": Decimal("0"),
            "joining_fee": Decimal("0"),
            "forex_markup": Decimal("2.99"),
            "reward_program": "points",
            "base_reward_rate": Decimal("0.01"),
            "milestone_logic": {},
            "domestic_lounge_count": 0,
            "international_lounge_count": 0,
            "fuel_surcharge_waiver": False,
            "income_requirement": Decimal("0"),
            "credit_score_requirement": 650,
            "acceleration_map": {
                "dining": Decimal("0.05"),
                "travel": Decimal("0.05"),
            },
        },
    ]

    async def list_cards(self, db: AsyncSession, issuer=None, reward_type=None, annual_fee_max=None) -> List[Dict]:
        # For MVP, return seed data; production queries DB
        cards = self._SEED_CARDS
        if issuer:
            cards = [c for c in cards if c["issuer"].lower() == issuer.lower()]
        if reward_type:
            cards = [c for c in cards if reward_type.lower() in c["reward_program"].lower()]
        if annual_fee_max is not None:
            cards = [c for c in cards if c["annual_fee"] <= Decimal(str(annual_fee_max))]
        return cards

    async def get_by_id(self, db: AsyncSession, card_id: str) -> Optional[Dict]:
        for c in self._SEED_CARDS:
            if c["card_id"] == card_id:
                return c
        return None

    async def get_by_names(self, db: AsyncSession, names: List[str]) -> List[Dict]:
        result = []
        for name in names:
            for c in self._SEED_CARDS:
                if name.lower() in c["name"].lower():
                    result.append(c)
                    break
        return result

    async def get_candidates(self, db: AsyncSession, intent) -> List[Dict]:
        # Intent-aware prefiltering
        cards = self._SEED_CARDS

        # Boost travel cards for travel intent
        if intent.category == "travel":
            travel_cards = [c for c in cards if c["reward_program"] == "travel" or "travel" in c.get("acceleration_map", {})]
            others = [c for c in cards if c not in travel_cards]
            cards = travel_cards + others

        # Boost cashback cards for online shopping
        if intent.category == "shopping":
            cb_cards = [c for c in cards if c["reward_program"] == "cashback"]
            others = [c for c in cards if c not in cb_cards]
            cards = cb_cards + others

        return cards
