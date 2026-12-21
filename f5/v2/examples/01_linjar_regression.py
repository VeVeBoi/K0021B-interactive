import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# Fyra fiktiva tidigare energimätningar
X_train = np.array([[1], [2], [3], [4]])  # temperaturskillnad, °C
y_train = np.array([3, 5, 4, 8])          # energi, kWh

model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_train)

print(f"Lutning: {model.coef_[0]:.2f} kWh/°C")
print(f"Intercept: {model.intercept_:.2f} kWh")
print("Prediktioner:", np.round(y_pred, 2))
print(f"MAE på train: {mean_absolute_error(y_train, y_pred):.2f} kWh")
print(f"Vid 5 °C: {model.predict([[5]])[0]:.2f} kWh")
