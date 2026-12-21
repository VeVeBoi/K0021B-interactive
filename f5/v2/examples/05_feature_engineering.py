import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

df = pd.read_csv("betong_demo.csv")
df["vct"] = df["vatten_kg_m3"] / df["cement_kg_m3"]
train = df[df["del"] == "train"]
val = df[df["del"] == "val"]
y_train = train["styrka_28d_MPa"]
y_val = val["styrka_28d_MPa"]

# Två olika användningstidpunkter: inte utbytbara modeller
features_fore = ["vct", "cement_kg_m3"]
features_dag7 = ["vct", "cement_kg_m3", "styrka_7d_MPa"]

for name, features in [("Före blandning", features_fore),
                       ("Efter dag 7", features_dag7)]:
    model = LinearRegression()
    model.fit(train[features], y_train)
    y_pred = model.predict(val[features])
    print(f"{name}: MAE på val = {mean_absolute_error(y_val, y_pred):.2f} MPa")
