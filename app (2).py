import streamlit as st
import joblib
import pandas as pd

st.set_page_config(page_title="PricePulse", page_icon="💰")
st.title("PricePulse – Dynamic Pricing")
st.caption("AI-powered price recommendations")

model = joblib.load("model.pkl")

comp = st.slider("Competitor price", 10, 200, 100)
inv = st.slider("Inventory level", 0, 500, 200)
dem = st.slider("Demand", 1, 100, 50)
season = st.selectbox("Season (0-3)", [0, 1, 2, 3])
seg = st.selectbox("Customer segment (0-2)", [0, 1, 2])

X = pd.DataFrame(
    [[comp, inv, dem, season, seg]],
    columns=["competitor_price", "inventory", "demand", "season", "segment"],
)
price = model.predict(X)[0]
st.metric("Recommended price", f"${price:.2f}")

if inv < 30:
    st.warning("Low inventory: consider raising the price.")
if dem > 80:
    st.info("High demand detected: possible flash sale pattern.")
