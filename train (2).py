import numpy as np
import pandas as pd
import joblib
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

np.random.seed(42)
n = 8000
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

model = XGBRegressor(n_estimators=300, learning_rate=0.05, max_depth=5, random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("R2 :", round(r2_score(y_test, pred), 4))
print("MAE:", round(mean_absolute_error(y_test, pred), 4))

joblib.dump(model, "model.pkl")
print("Saved model.pkl")
