"""Flash sale detection: flags a sudden spike in orders for a SKU."""
from collections import defaultdict, deque
import statistics


class FlashSaleDetector:
    def __init__(self, window=20, z_threshold=3.0, min_orders=8):
        self.history = defaultdict(lambda: deque(maxlen=window))
        self.z_threshold = z_threshold
        self.min_orders = min_orders

    def update(self, sku: str, orders: int) -> bool:
        hist = self.history[sku]
        is_flash = False
        if len(hist) >= 5:
            mean = statistics.mean(hist)
            std = max(statistics.pstdev(hist), 1.0)
            z = (orders - mean) / std
            is_flash = z >= self.z_threshold and orders >= self.min_orders
        hist.append(orders)
        return is_flash
