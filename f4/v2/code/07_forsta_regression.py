# Fiktivt energiexempel: indata vid timmens början och mål efteråt.
import pandas as pd
from sklearn.linear_model import LinearRegression

train = pd.DataFrame({
    "t_in": [21, 21, 21, 21],
    "t_out": [17, 13, 9, 5],
    "energy_kwh": [3, 5, 7, 9],
})
train["delta_T"] = train["t_in"] - train["t_out"]
X_train = train[["delta_T"]]  # tvådimensionell tabell, en feature
y_train = train["energy_kwh"]

model = LinearRegression()
model.fit(X_train, y_train)
print(f"Intercept: {model.intercept_:.2f}")
print(f"Lutning: {model.coef_[0]:.2f}")

new = pd.DataFrame({"delta_T": [10]})
print(f"Prediktion: {model.predict(new)[0]:.2f} kWh")
