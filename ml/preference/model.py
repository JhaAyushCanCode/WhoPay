import joblib
from typing import Dict

class PreferencePredictionModel:
    def __init__(self):
        self.model = None

    def predict(self, features: Dict) -> Dict[str, float]:
        # Placeholder: returns heuristic-based preference distribution
        travel_ratio = features.get("travel_spend", 0) / max(features.get("monthly_spend", 1), 1)
        if travel_ratio > 0.3:
            return {"cashback": 0.15, "travel": 0.75, "premium": 0.45, "low_fee": 0.20}
        if features.get("online_spend", 0) > features.get("travel_spend", 0):
            return {"cashback": 0.70, "travel": 0.20, "premium": 0.10, "low_fee": 0.40}
        return {"cashback": 0.40, "travel": 0.35, "premium": 0.25, "low_fee": 0.30}

    def save(self, path: str):
        joblib.dump(self, path)

    @classmethod
    def load(cls, path: str):
        return joblib.load(path)
