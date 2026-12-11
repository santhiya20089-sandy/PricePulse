"""Demand aggregation from click events and orders."""
import pandas as pd


def aggregate_demand(events: pd.DataFrame) -> pd.DataFrame:
    """events columns: sku, timestamp, event_type ('click' or 'order')."""
    events = events.copy()
    events["hour"] = pd.to_datetime(events["timestamp"]).dt.floor("h")
    out = (
        events.pivot_table(index=["sku", "hour"], columns="event_type",
                           aggfunc="size", fill_value=0)
        .reset_index()
    )
    for col in ("click", "order"):
        if col not in out:
            out[col] = 0
    out["demand_score"] = out["click"] * 0.2 + out["order"] * 1.0
    return out
