"""Core pricing engine used by the API, the simulator and the Kafka consumer."""
import joblib
import pandas as pd
from competitor import get_competitor_price, blend_prices
from flash_sale import FlashSaleDetector
from pricing_rules import adjust_price

FEATURES = ["competitor_price", "inventory", "demand", "season", "segment"]


class PricingEngine:
    def __init__(self, model_path="model.pkl"):
        self.model = joblib.load(model_path)
        self.detector = FlashSaleDetector()

    def decide(self, sku, inventory, demand, season=0, segment=0,
               competitor_price=None, orders_in_window=0):
        comp = competitor_price if competitor_price is not None else get_competitor_price(sku)
        X = pd.DataFrame([[comp, inventory, demand, season, segment]], columns=FEATURES)
        model_price = float(self.model.predict(X)[0])
        blended = blend_prices(model_price, comp)
        flash = self.detector.update(sku, orders_in_window)
        final, reasons = adjust_price(blended, inventory, demand, flash, comp)
        return {
            "sku": sku,
            "competitor_price": comp,
            "model_price": round(model_price, 2),
            "blended_price": blended,
            "recommended_price": final,
            "flash_sale": flash,
            "reasons": reasons,
        }
