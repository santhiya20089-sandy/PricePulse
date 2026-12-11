import streamlit as st
import joblib
import pandas as pd
from pricing_rules import adjust_price

st.set_page_config(page_title="PricePulse", page_icon="💰")
st.title("PricePulse – Dynamic Pricing")
model = joblib.load("model.pkl")

comp = st.slider("Competitor price", 10, 200, 100)
inv = st.slider("Inventory level", 0, 500, 200)
dem = st.slider("Demand", 1, 100, 50)
season = st.selectbox("Season (0-3)", [0, 1, 2, 3])
seg = st.selectbox("Customer segment (0-2)", [0, 1, 2])
flash = st.checkbox("Flash sale detected")

X = pd.DataFrame([[comp, inv, dem, season, seg]],
                 columns=["competitor_price", "inventory", "demand", "season", "segment"])
base = float(model.predict(X)[0])
final, reasons = adjust_price(base, inv, dem, flash, comp)

c1, c2 = st.columns(2)
c1.metric("Model price", f"${base:.2f}")
c2.metric("Final price", f"${final:.2f}", f"{final - base:+.2f}")
for r in reasons:
    st.info(r)
