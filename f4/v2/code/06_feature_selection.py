# Exempel på statistiskt feature-urval, ENDAST på train.
import pandas as pd
from sklearn.feature_selection import SelectKBest, f_regression

raw = pd.read_csv("data/materialprov.csv")
train = raw[raw["batch_id"].isin(
    ["B01", "B02", "B03", "B04", "B05", "B06"]
)].drop_duplicates().copy()

# Samma källverifierade rättningar som i 04_modell.py.
recept = pd.read_csv("data/receptregister.csv").set_index("batch_id")
prov = pd.read_csv("data/provregister.csv").set_index("sample_id")
train.loc[train["sample_id"] == "P004", "water"] = recept.loc["B02", "water"]
train.loc[train["sample_id"] == "P007", "age"] = prov.loc["P007", "age"]
train["vct"] = train["water"] / train["cement"]

candidates = ["cement", "water", "age", "vct"]
X_train = train[candidates]
y_train = train["strength"]

# Ett enkelt filter: hur starkt linjärt samband har varje feature med y?
selector = SelectKBest(score_func=f_regression, k=2)
selector.fit(X_train, y_train)
scores = pd.Series(selector.scores_, index=candidates)
for name, score in scores.sort_values(ascending=False).items():
    print(f"{name}: F = {score:.2f}")
print("Valda features:", list(selector.get_feature_names_out()))
print("Shape:", X_train.shape, "->", selector.transform(X_train).shape)
