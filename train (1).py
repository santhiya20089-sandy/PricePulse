import numpy as np
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

# Simulated pricing data
np.random.seed(42)
n = 5000
df = pd.DataFrame({
    "competitor_price": np.random.uniform(10, 200, n),
    "inventory": np.random.randint(0, 500, n),
    "demand": np.random.randint(1, 100, n),
    "season": np.random.randint(0, 4, n),
    "segment": np.random.randint(0, 3, n),
})
df["optimal_price"] = (
    df.competitor_price * 0.95
    + df.demand * 0.3
    - df.inventory * 0.02
    + df.season * 2
    + np.random.normal(0, 2, n)
)

X = df.drop("optimal_price", axis=1)
y = df["optimal_price"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print("R2 score:", round(model.score(X_test, y_test), 4))

joblib.dump(model, "model.pkl")
print("Model saved as model.pkl")
