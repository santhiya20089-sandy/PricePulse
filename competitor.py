"""Competitor price monitoring via REST API (falls back to simulated data)."""
import os
import random
import requests

API_URL = os.getenv("COMPETITOR_API_URL")  # e.g. https://example.com/prices


def get_competitor_price(sku: str) -> float:
    if API_URL:
        try:
            r = requests.get(f"{API_URL}/{sku}", timeout=3)
            r.raise_for_status()
            return float(r.json()["price"])
        except Exception:
            pass
    return round(random.uniform(10, 200), 2)  # simulated fallback


def blend_prices(model_price: float, competitor_price: float, weight: float = 0.7) -> float:
    """Blend model price with competitor price (weight = trust in the model)."""
    return round(weight * model_price + (1 - weight) * competitor_price, 2)
