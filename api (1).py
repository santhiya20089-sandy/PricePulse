"""FastAPI backend. Run: uvicorn api:app --reload"""
from fastapi import FastAPI
from pydantic import BaseModel
from pipeline import PricingEngine

app = FastAPI(title="PricePulse API")
engine = PricingEngine()


class Item(BaseModel):
    sku: str = "demo-sku"
    inventory: int
    demand: int
    season: int = 0
    segment: int = 0
    competitor_price: float | None = None
    orders_in_window: int = 0


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(item: Item):
    return engine.decide(**item.model_dump())
