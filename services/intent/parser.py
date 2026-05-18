import re
from decimal import Decimal
from typing import Optional, List
from dataclasses import dataclass

@dataclass
class TransactionIntent:
    category: str
    subcategory: str
    merchant: Optional[str]
    amount: Decimal
    currency: str = "INR"
    country: str = "IN"
    is_international: bool = False
    installment_preference: bool = False
    raw_text: str = ""

class IntentParser:
    MERCHANT_ALIASES = {
        "marriott": "Marriott", "marriot": "Marriott", "marriot": "Marriott",
        "taj": "Taj", "taj hotel": "Taj", "taj hotels": "Taj", "ihcl": "Taj",
        "itc": "ITC", "itc maurya": "ITC",
        "amazon": "Amazon", "amazn": "Amazon", "flipkart": "Flipkart",
        "indigo": "Indigo", "air india": "Air India", "vistara": "Vistara",
        "indian oil": "Indian Oil", "bpcl": "BPCL", "hp": "HPCL",
        "zomato": "Zomato", "swiggy": "Swiggy",
        "myntra": "Myntra", "ajio": "Ajio",
        "bigbasket": "BigBasket", "blinkit": "Blinkit",
        "make my trip": "MakeMyTrip", "makemytrip": "MakeMyTrip",
        "goibibo": "Goibibo", "ease my trip": "EaseMyTrip",
    }

    CATEGORY_MAP = {
        "marriott": ("travel", "hotel"),
        "taj": ("travel", "hotel"),
        "itc": ("travel", "hotel"),
        "indigo": ("travel", "flight"),
        "air india": ("travel", "flight"),
        "amazon": ("shopping", "online"),
        "flipkart": ("shopping", "online"),
        "myntra": ("shopping", "fashion"),
        "zomato": ("dining", "restaurant"),
        "swiggy": ("dining", "restaurant"),
        "indian oil": ("fuel", "fuel"),
        "bpcl": ("fuel", "fuel"),
        "bigbasket": ("grocery", "online"),
        "make my trip": ("travel", "ota"),
    }

    INTERNATIONAL_MARKERS = ["bali", "singapore", "dubai", "thailand", "usa", "uk", "europe", "international", "abroad", "overseas"]

    def parse(self, text: str) -> TransactionIntent:
        text_lower = text.lower()

        # Amount extraction
        amount = self._extract_amount(text_lower)

        # Merchant extraction
        merchant = self._extract_merchant(text_lower)

        # Category inference
        if merchant and merchant.lower() in self.CATEGORY_MAP:
            category, subcategory = self.CATEGORY_MAP[merchant.lower()]
        else:
            category, subcategory = self._infer_category(text_lower)

        # Geography
        is_intl = any(marker in text_lower for marker in self.INTERNATIONAL_MARKERS)
        country = "IN" if not is_intl else self._infer_country(text_lower)

        # Installment
        installment = any(x in text_lower for x in ["emi", "installment", "monthly"])

        return TransactionIntent(
            category=category,
            subcategory=subcategory,
            merchant=merchant,
            amount=amount,
            is_international=is_intl,
            country=country,
            installment_preference=installment,
            raw_text=text,
        )

    def _extract_amount(self, text: str) -> Decimal:
        # Handle various formats: 45k, 45,000, 1.2 lakh, 2L, ₹45000
        patterns = [
            r'(?:₹|rs\.?\s*)?(\d+(?:,\d+)*(?:\.\d+)?)\s*(?:k|thousand)',
            r'(?:₹|rs\.?\s*)?(\d+(?:\.\d+)?)\s*(?:l|lakh)',
            r'(?:₹|rs\.?\s*)?(\d{1,3}(?:,\d{2,3})+(?:\.\d+)?)',
            r'(?:₹|rs\.?\s*)?(\d+(?:\.\d+)?)',
        ]

        # Check lakh first
        m = re.search(r'(\d+(?:\.\d+)?)\s*(?:l|lakh)', text)
        if m:
            return Decimal(str(float(m.group(1)) * 100000))

        # Check k/thousand
        m = re.search(r'(\d+(?:\.\d+)?)\s*(?:k|thousand)', text)
        if m:
            return Decimal(str(float(m.group(1)) * 1000))

        # Standard number with commas
        m = re.search(r'(?:₹|rs\.?\s*)?(\d{1,3}(?:,\d{2,3})+(?:\.\d+)?)', text)
        if m:
            return Decimal(m.group(1).replace(',', ''))

        # Plain number
        m = re.search(r'(?:₹|rs\.?\s*)?(\d+(?:\.\d+)?)', text)
        if m:
            return Decimal(m.group(1))

        return Decimal("0")

    def _extract_merchant(self, text: str) -> Optional[str]:
        for alias, canonical in self.MERCHANT_ALIASES.items():
            if alias in text:
                return canonical
        return None

    def _infer_category(self, text: str) -> tuple:
        if any(x in text for x in ["flight", "airport", "airline", "ticket"]):
            return ("travel", "flight")
        if any(x in text for x in ["hotel", "stay", "resort", "booking"]):
            return ("travel", "hotel")
        if any(x in text for x in ["dinner", "lunch", "restaurant", "food", "eat"]):
            return ("dining", "restaurant")
        if any(x in text for x in ["fuel", "petrol", "diesel", "gas"]):
            return ("fuel", "fuel")
        if any(x in text for x in ["amazon", "flipkart", "shopping", "online"]):
            return ("shopping", "online")
        return ("general", "general")

    def _infer_country(self, text: str) -> str:
        if "bali" in text or "indonesia" in text: return "ID"
        if "singapore" in text: return "SG"
        if "dubai" in text or "uae" in text: return "AE"
        if "thailand" in text: return "TH"
        if "usa" in text or "america" in text: return "US"
        if "uk" in text or "london" in text: return "GB"
        return "XX"
