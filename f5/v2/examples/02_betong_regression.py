import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error

df = pd.read_csv("betong_demo.csv")
df["vct"] = df["vatten_kg_m3"] / df["cement_kg_m3"]
train = df[df["del"] == "train"]
val = df[df["del"] == "val"]
features = ["vct", "cement_kg_m3"]
X_train = train[features]
y_train = train["styrka_28d_MPa"]
X_val = val[features]
y_val = val["styrka_28d_MPa"]

linear = LinearRegression()
tree = DecisionTreeRegressor(max_depth=2, random_state=42)

for name, model in [("Linjär regression", linear), ("Beslutsträd", tree)]:
    model.fit(X_train, y_train)
    y_pred = model.predict(X_val)
    print(f"{name}: MAE på val = {mean_absolute_error(y_val, y_pred):.2f} MPa")

nytt = pd.DataFrame({"vct": [0.50], "cement_kg_m3": [320]})
print(f"Linjär prediktion för nytt recept: {linear.predict(nytt)[0]:.2f} MPa")
print(f"Trädets prediktion för nytt recept: {tree.predict(nytt)[0]:.2f} MPa")
