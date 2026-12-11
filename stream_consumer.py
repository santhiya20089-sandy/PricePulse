"""Reads Kafka events and prints real-time price decisions.
Usage: python stream_consumer.py"""
import json, os
from kafka import KafkaConsumer
from pipeline import PricingEngine

BROKER = os.getenv("KAFKA_BROKER", "localhost:9092")
engine = PricingEngine()
consumer = KafkaConsumer("sales-events", bootstrap_servers=BROKER,
                         value_deserializer=lambda v: json.loads(v.decode()))

for msg in consumer:
    e = msg.value
    demand = min(100, max(1, int(e["clicks"] * 0.2 + e["orders"] * 2)))
    d = engine.decide(e["sku"], e["inventory"], demand,
                      orders_in_window=e["orders"])
    alert = " FLASH SALE!" if d["flash_sale"] else ""
    print(f"{d['sku']} -> ${d['recommended_price']}{alert} {d['reasons']}")
