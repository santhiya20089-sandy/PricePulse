"""FastAPI backend. Run: uvicorn api:app --reload"""
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
from competitor import get_competitor_price, blend_prices

app = FastAPI(title="PricePulse API")
model = joblib.load("model.pkl")


class Item(BaseModel):
    sku: str = "demo-sku"
    inventory: int
    demand: int
    season: int
    segment: int
    competitor_price: float | None = None


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(item: Item):
    comp = item.competitor_price if item.competitor_price is not None else get_competitor_price(item.sku)
    X = pd.DataFrame([{
        "competitor_price": comp,
        "inventory": item.inventory,
        "demand": item.demand,
        "season": item.season,
        "segment": item.segment,
    }])
    model_price = float(model.predict(X)[0])
    final = blend_prices(model_price, comp)
    return {
        "sku": item.sku,
        "competitor_price": comp,
        "model_price": round(model_price, 2),
        "recommended_price": final,
        "flash_sale_alert": item.demand > 80 and item.inventory < 50,
    }
