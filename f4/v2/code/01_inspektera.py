import pandas as pd

df = pd.read_csv("data/materialprov.csv")
train_raw = df[df["batch_id"].isin(["B01","B02","B03","B04","B05","B06"])]
print("Hela filens form:", df.shape)
print("Saknade värden (train):")
print(train_raw.isna().sum())
print("Identiska dubblettrader:", train_raw.duplicated().sum())
print("Negativ vattenmängd (train):")
print(train_raw.loc[train_raw["water"] < 0, ["sample_id","water"]])
