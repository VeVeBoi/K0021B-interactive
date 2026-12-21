import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

df = pd.read_csv("betong_demo.csv")
df["vct"] = df["vatten_kg_m3"] / df["cement_kg_m3"]
# Övningens påhittade gräns; inte en norm eller godkännandeklass
df["klass"] = (df["styrka_28d_MPa"] >= 40).astype(int)
train = df[df["del"] == "train"]
val = df[df["del"] == "val"]
features = ["vct", "cement_kg_m3"]
X_train = train[features]
y_train = train["klass"]
X_val = val[features]
y_val = val["klass"]

model = DecisionTreeClassifier(max_depth=2, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_val)
resultat = pd.DataFrame({"prov": val["recept_id"].to_numpy(),
                         "observerad": y_val.to_numpy(), "predikterad": y_pred})
print(resultat.head(6).to_string(index=False))
print(export_text(model, feature_names=features, decimals=2))
nytt = pd.DataFrame({"vct": [0.50], "cement_kg_m3": [320]})
print("Predikterad klass:", model.predict(nytt)[0])
print("Klassordning:", model.classes_)
print("Andelar i bladet:", model.predict_proba(nytt).round(2)[0])
