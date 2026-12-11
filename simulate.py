"""Run the full pipeline locally, no Kafka needed. Usage: python simulate.py"""
import random
from pipeline import PricingEngine

random.seed(1)
engine = PricingEngine()
inventory = 300

print("tick | orders | inventory | price  | flash | reasons")
for tick in range(1, 41):
    orders = random.randint(2, 5)
    if 28 <= tick <= 31:          # simulated flash sale spike
        orders = random.randint(25, 35)
    inventory = max(0, inventory - orders)
    demand = min(100, max(1, orders * 3))
    d = engine.decide("SKU-1", inventory, demand, competitor_price=100.0,
                      orders_in_window=orders)
    flag = "YES" if d["flash_sale"] else "-"
    print(f"{tick:>4} | {orders:>6} | {inventory:>9} | {d['recommended_price']:>6} | {flag:^5} | {', '.join(d['reasons'])}")
