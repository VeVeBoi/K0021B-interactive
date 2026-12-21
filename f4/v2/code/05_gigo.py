import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

uci = pd.read_csv("data/concrete_uci.csv")
u28 = uci.loc[uci["age_days"] == 28].copy()
binder = u28["cement_kg_m3"] + u28["slag_kg_m3"] + u28["flyash_kg_m3"]
X = (u28["water_kg_m3"] / binder).to_numpy().reshape(-1, 1)
y = u28["strength_mpa"].to_numpy()
y_wrong = y.copy()
rng = np.random.default_rng(42)
wrong_rows = rng.choice(len(y), size=len(y)//4, replace=False)
y_wrong[wrong_rows] /= 10

original = LinearRegression().fit(X, y)
wrong = LinearRegression().fit(X, y_wrong)
print("Rader:", len(y), "fel:", len(wrong_rows))
print(f"Original: {original.predict([[0.5]])[0]:.2f} MPa")
print(f"Ändrade mål: {wrong.predict([[0.5]])[0]:.2f} MPa")
