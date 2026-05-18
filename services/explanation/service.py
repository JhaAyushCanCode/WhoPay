import json
from typing import Dict, List
from dataclasses import dataclass

@dataclass
class ExplanationResult:
    summary: str
    detailed_reasoning: str
    tradeoffs: str
    caveats: List[str]

class ExplanationService:
    def generate(self, best_card: Dict, alternatives: List[Dict], intent: Dict, profile: Dict) -> ExplanationResult:
        # Template-based deterministic explanation (LLM abstraction ready)
        card_name = best_card["name"]
        issuer = best_card["issuer"]
        merchant = intent.get("merchant", "this purchase")
        amount = intent.get("amount", 0)
        net_value = best_card["expected_value"]

        reasons = best_card.get("reason_codes", [])
        reason_texts = [r["description"] for r in reasons]

        summary = f"{card_name} by {issuer} is the optimal choice for your {merchant} transaction of ₹{amount:,}. It delivers an estimated net benefit of ₹{net_value:,}."

        detailed = "Key drivers:\n"
        for rt in reason_texts:
            detailed += f"- {rt}\n"

        # Tradeoffs
        if alternatives:
            alt = alternatives[0]
            diff = best_card["expected_value"] - alt["expected_value"]
            tradeoffs = f"Compared to {alt['name']}, {card_name} yields ₹{diff:,} more in net value. However, consider {alt['name']} if you prefer lower fees or different reward structures."
        else:
            tradeoffs = "No close alternatives matched your constraints."

        caveats = [
            "Actual rewards depend on issuer T&C and offer validity at transaction time.",
            "Approval is subject to issuer discretion beyond modeled eligibility.",
            "Forex markup applies only to international transactions.",
        ]

        if intent.get("is_international"):
            caveats.append("International transactions may incur additional DCC or dynamic currency conversion fees.")

        return ExplanationResult(
            summary=summary,
            detailed_reasoning=detailed,
            tradeoffs=tradeoffs,
            caveats=caveats,
        )
