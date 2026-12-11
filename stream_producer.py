"""Sends simulated click/order counts to Kafka. Needs a running broker.
Usage: python stream_producer.py"""
import json, os, random, time
from kafka import KafkaProducer

BROKER = os.getenv("KAFKA_BROKER", "localhost:9092")
producer = KafkaProducer(bootstrap_servers=BROKER,
                         value_serializer=lambda v: json.dumps(v).encode())
inventory = 300
for i in range(200):
    orders = random.randint(2, 5)
    if 100 <= i <= 104:
        orders = random.randint(25, 35)
    inventory = max(0, inventory - orders)
    producer.send("sales-events", {"sku": "SKU-1", "orders": orders,
                                   "clicks": orders * random.randint(5, 10),
                                   "inventory": inventory})
    time.sleep(1)
