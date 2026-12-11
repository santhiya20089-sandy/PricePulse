"""Inventory-based and demand-based price adjustments with safety guardrails."""


def adjust_price(base_price, inventory, demand, flash_sale=False, competitor_price=None):
    mult = 1.0
    reasons = []

    if inventory < 30:
        mult += 0.10
        reasons.append("low inventory +10%")
    elif inventory > 400:
        mult -= 0.08
        reasons.append("overstock -8%")

    if demand > 80:
        mult += 0.05
        reasons.append("high demand +5%")
    elif demand < 15:
        mult -= 0.05
        reasons.append("low demand -5%")

    if flash_sale:
        mult += 0.12
        reasons.append("flash sale +12%")

    price = base_price * mult

    # Guardrails to protect customer satisfaction
    floor = base_price * 0.70
    cap = base_price * 1.30
    if competitor_price:
        cap = min(cap, competitor_price * 1.30)
    price = max(floor, min(price, max(cap, floor)))

    return round(price, 2), reasons
