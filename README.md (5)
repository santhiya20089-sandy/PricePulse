# PricePulse

AI-powered dynamic pricing engine that predicts demand and recommends optimal product prices in real time.

## Features
- XGBoost price prediction
- FastAPI backend (`/predict`)
- Competitor price monitoring and blending
- Demand aggregation
- Flash sale detection (statistical spike detection on orders)
- Inventory-based and demand-based price adjustments with guardrails
- Kafka streaming producer and consumer
- Streamlit dashboard

## Tech Stack
Python, XGBoost, FastAPI, Kafka, Streamlit, Pandas

## How to Run
```
pip install -r requirements.txt
python train.py
python simulate.py          # full pipeline demo, no Kafka needed
uvicorn api:app --reload    # API
streamlit run app.py        # dashboard
```

## Kafka (optional)
With a broker on localhost:9092 (or set KAFKA_BROKER):
```
python stream_consumer.py
python stream_producer.py
```

## Roadmap
- TensorFlow model, Apache Flink stream processing
- Reinforcement learning, price optimization, LLM recommendations
- AWS deployment (EC2, S3, Lambda, CloudWatch)
