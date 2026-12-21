import pandas as pd

raw = pd.read_csv("data/pump_dirty.csv")
df = raw.copy()
df["time"] = pd.to_datetime(df["time"], errors="coerce")
df["flow_L_s"] = pd.to_numeric(df["flow_L_s"], errors="coerce")
invalid = raw["flow_L_s"].notna() & df["flow_L_s"].isna()
print("Värden som inte kunde konverteras:")
print(raw.loc[invalid, ["time", "flow_L_s"]])
print("Saknade värden:")
print(df.isna().sum())
print("Rader med upprepad tid:")
print(df.loc[df.duplicated("time", keep=False), ["time","flow_L_s"]])
df = df.sort_values("time")
