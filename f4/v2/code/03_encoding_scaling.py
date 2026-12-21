import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Små oberoende exempel, inte det syntetiska betongdatasetet.
train = pd.DataFrame({"cement_type": ["A", "B", "C"],
                      "cement": [300, 350, 400]})
val = pd.DataFrame({"cement_type": ["B", "D"],
                    "cement": [450, 250]})
encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
encoder.fit(train[["cement_type"]])
print(encoder.get_feature_names_out())
print(encoder.transform(train[["cement_type"]]))
print("Val:", encoder.transform(val[["cement_type"]]))

scaler = StandardScaler()
scaler.fit(train[["cement"]])
print("Medelvärde (train):", scaler.mean_)
print("Standardavvikelse (train):", scaler.scale_.round(2))
print("Val, z:", scaler.transform(val[["cement"]]).round(2))
