import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

raw = pd.read_csv("data/materialprov.csv")
recept = pd.read_csv("data/receptregister.csv").set_index("batch_id")
prov = pd.read_csv("data/provregister.csv").set_index("sample_id")

# 1. Dela efter sats, test används inte i detta exempel.
train_raw = raw[raw["batch_id"].isin(
    ["B01", "B02", "B03", "B04", "B05", "B06"])].copy()
val_raw = raw[raw["batch_id"].isin(["B07", "B08"])].copy()

# 2. Korrigera kända fel från oberoende register.
train = train_raw.drop_duplicates().copy()
assert train["sample_id"].is_unique
train.loc[train["sample_id"] == "P004", "water"] = recept.loc["B02", "water"]
train.loc[train["sample_id"] == "P007", "age"] = prov.loc["P007", "age"]
val = val_raw.copy()  # inga registreringsfel i den valda val-mängden
for table in [train_raw, train, val]:
    table["vct"] = table["water"] / table["cement"]

# 3. Välj X och y.
features = ["vct", "age"]
target = "strength"
assert train[features + [target]].notna().all().all()
assert val[features + [target]].notna().all().all()
X_train, y_train = train[features], train[target]
X_val, y_val = val[features], val[target]

# 4. Förväntat fel när rådata används.
try:
    LinearRegression().fit(train_raw[features], train_raw[target])
except ValueError as exc:
    print("Rådata:", str(exc).splitlines()[0])

# 5. Gör råfilen körbar på ett AVSIKTLIGT dåligt sätt.
naive = train_raw.copy()
naive["age"] = naive["age"].fillna(0)
bad_model = LinearRegression().fit(naive[features], naive[target])
good_model = LinearRegression().fit(X_train, y_train)

# 6. Samma valideringsprov i båda jämförelserna.
pred_bad = bad_model.predict(X_val)
pred_good = good_model.predict(X_val)
print(f"MAE naiv: {mean_absolute_error(y_val, pred_bad):.2f} MPa")
print(f"MAE verifierad: {mean_absolute_error(y_val, pred_good):.2f} MPa")

# 7. Ett nytt hypotetiskt recept, inget uppmätt facit.
new = pd.DataFrame({"vct": [170 / 340], "age": [28]})
print(f"Prediktion: {good_model.predict(new)[0]:.2f} MPa")
