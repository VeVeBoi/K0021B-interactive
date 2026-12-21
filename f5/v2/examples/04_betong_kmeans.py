import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv("betong_demo.csv")
df["vct"] = df["vatten_kg_m3"] / df["cement_kg_m3"]
train = df[df["del"] == "train"]
val = df[df["del"] == "val"]
features = ["vct", "cement_kg_m3"]
X_train = train[features]
X_val = val[features]

scaler = StandardScaler()
Z_train = scaler.fit_transform(X_train)
Z_val = scaler.transform(X_val)

model = KMeans(n_clusters=3, n_init=10, random_state=42)
model.fit(Z_train)  # inget y!
clusters = model.predict(Z_val)
centrum = scaler.inverse_transform(model.cluster_centers_)
print(pd.DataFrame(centrum, columns=features).round(3).rename_axis("kluster").to_string())
print("Kluster-ID för val:", clusters)
print(f"Inertia på train: {model.inertia_:.2f}")
