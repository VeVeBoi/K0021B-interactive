import pandas as pd

df = pd.read_csv("data/materialprov.csv")
# Endast prov-ID och sats-ID används vid indelningen.
ids = df[["sample_id", "batch_id"]].drop_duplicates()
groups_train = ["B01", "B02", "B03", "B04", "B05", "B06"]
groups_val = ["B07", "B08"]
groups_test = ["B09", "B10"]
for name, groups in [("train", groups_train),
                     ("val", groups_val),
                     ("test", groups_test)]:
    rows = ids[ids["batch_id"].isin(groups)]
    print(name, len(rows), "unika prov,", len(groups), "satser")
assert not set(groups_train) & set(groups_val)
assert not set(groups_train) & set(groups_test)
assert not set(groups_val) & set(groups_test)
