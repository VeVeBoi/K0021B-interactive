"""K0021B • Kör med python f6.py i samma mapp som betong_demo.csv."""
# %% start
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

mapp = Path(__file__).parent if "__file__" in globals() else Path.cwd()
df = pd.read_csv(mapp / "betong_demo.csv").set_index("recept_id")
df["vct"] = df["vatten_kg_m3"] / df["cement_kg_m3"]
kol = ["vct", "cement_kg_m3"]
X = df[kol]
y = df["styrka_28d_MPa"]
tr = df["del"] == "train"
va = df["del"] == "val"

lin = LinearRegression().fit(X[tr], y[tr])
pred = lin.predict(X[va])
fel = y[va] - pred
tabell = pd.DataFrame({"prov": y[va], "modell": pred, "fel": fel})
print(tabell.round(3))
# %% bas
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error as mae

for strategi in ["median", "mean"]:
    bas = DummyRegressor(strategy=strategi).fit(X[tr], y[tr])
    gissning = bas.predict(X[va])
    print(strategi, gissning[0], mae(y[va], gissning))
# %% rakna
from sklearn.metrics import (mean_absolute_error,
                             mean_squared_error,
                             root_mean_squared_error, r2_score)
y_true = np.array([34, 40, 44, 50])
y_pred = np.array([36, 38, 44, 44])
residual = y_true - y_pred
print("ME", residual.mean())
print("MAE", mean_absolute_error(y_true, y_pred))
print("MSE", mean_squared_error(y_true, y_pred))
print("RMSE", root_mean_squared_error(y_true, y_pred))
print("R²", r2_score(y_true, y_pred))
# %% matt
from sklearn.metrics import mean_squared_error, r2_score

mse = mean_squared_error(y[va], pred)
print("ME", fel.mean(), "MAE", mae(y[va], pred))
print("MSE", mse, "RMSE", root_mean_squared_error(y[va], pred))
print("R²", r2_score(y[va], pred))
print("Största absoluta fel", fel.abs().idxmax(), fel.abs().max())
# %% plot
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(7, 4))
ax.scatter(pred, fel)
ax.axhline(0, color="grey", linestyle="--")
ax.set(xlabel="Prediktion (MPa)", ylabel="Residual (MPa)")
fig.tight_layout()
fig.savefig(mapp / "residualer.png", dpi=160)
plt.close(fig)
# %% check45
hog = pred >= 45
print("Antal", hog.sum(), "MAE", fel[hog].abs().mean())
# %% klass
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (confusion_matrix, accuracy_score,
                             precision_score, recall_score, f1_score)

klass = (y >= 40).astype(int)
trad = DecisionTreeClassifier(max_depth=2, random_state=42)
trad.fit(X[tr], klass[tr])
print("Klassordning", trad.classes_)
p = trad.predict_proba(X[va])[:, 1]
facit = klass[va]
print(pd.DataFrame({"klass": facit, "poäng": p}).round(3))
for t in [0.50, 0.60]:
    svar = (p >= t).astype(int)
    print(t, confusion_matrix(facit, svar, labels=[0, 1]))
    for matt in [accuracy_score, precision_score, recall_score, f1_score]:
        print(matt.__name__, matt(facit, svar))
# %% roc
from sklearn.metrics import roc_curve, roc_auc_score, precision_recall_curve
fpr, tpr, thresholds = roc_curve(facit, p, drop_intermediate=False)
precision, recall, pr_thresholds = precision_recall_curve(facit, p)
print("ROC-AUC", roc_auc_score(facit, p))
print(pd.DataFrame({"Tröskel": thresholds, "FPR": fpr, "TPR": tpr}))
print("Prediction bias", p.mean() - facit.mean())
# %% km
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

Z = StandardScaler().fit_transform(X[tr])
for k in range(2, 7):
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(Z)
    print(k, km.inertia_, silhouette_score(Z, km.labels_))
# %% djup
from sklearn.tree import DecisionTreeRegressor

def bygg(djup):
    return DecisionTreeRegressor(max_depth=djup, random_state=42)

for d in range(1, 11):
    modell = bygg(d).fit(X[tr], y[tr])
    train_mae = mae(y[tr], modell.predict(X[tr]))
    val_mae = mae(y[va], modell.predict(X[va]))
    print(d, modell.get_n_leaves(), train_mae, val_mae)
# %% feature
ravara = ["vatten_kg_m3", "cement_kg_m3"]
for namn in [["cement_kg_m3"], ravara, kol, kol + ["styrka_7d_MPa"]]:
    data = df[namn]
    m = LinearRegression().fit(data[tr], y[tr])
    print(namn, mae(y[va], m.predict(data[va])))
# %% egen
andelen_inom = (fel.abs() <= 2).mean()
krav = (mae(y[va], pred) <= 2) and (andelen_inom >= 0.90)
print("Andel inom ±2 MPa", andelen_inom)
print("Båda övningskraven uppfyllda?", krav)
# %% cv
from sklearn.model_selection import KFold, cross_val_score

utv = tr | va
kandidater = {
    "Median": (DummyRegressor(strategy="median"), kol),
    "Vatten och cement": (LinearRegression(), ravara),
    "Vct och cement": (LinearRegression(), kol),
    "Träd 2": (bygg(2), kol),
    "Träd 3": (bygg(3), kol),
}

def jamfor(fro):
    cv = KFold(n_splits=4, shuffle=True, random_state=fro)
    resultat = {}
    for namn, (modell, falt) in kandidater.items():
        resultat[namn] = -cross_val_score(
            modell, df.loc[utv, falt], y[utv],
            cv=cv, scoring="neg_mean_absolute_error"
        )
    return pd.DataFrame(resultat)

poang = jamfor(42)
print(poang.round(3))
print(poang.mean().round(4))
val = poang.mean().idxmin()
print("Val enligt regeln", val)
print("Känslighetskontroll", jamfor(7).mean().round(4))
# %% extra
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer

kedja = make_pipeline(
    SimpleImputer(strategy="mean"),
    LinearRegression()
)
delar = KFold(n_splits=4, shuffle=True, random_state=42)
fel_cv = -cross_val_score(
    kedja, X[utv], y[utv], cv=delar,
    scoring="neg_mean_absolute_error"
)
print(fel_cv.round(3))
# %% time
from sklearn.model_selection import TimeSeriesSplit

dag = np.arange(1, 11)
tidsdelar = TimeSeriesSplit(n_splits=3, test_size=2)
for train_idx, val_idx in tidsdelar.split(dag):
    print("Träning", dag[train_idx], "Validering", dag[val_idx])
# %% slut
# Kör detta block först när modellval och kriterier har låsts.
# I en terminal: python f6.py --sluttest
def sluttest():
    test = df["del"] == "test"
    for namn in [val, "Median"]:
        modell, falt = kandidater[namn]
        modell.fit(df.loc[utv, falt], y[utv])
        prognos = modell.predict(df.loc[test, falt])
        print(namn, "test-MAE", mae(y[test], prognos),
              "test-RMSE", np.sqrt(mean_squared_error(y[test], prognos)),
              "test-R²", r2_score(y[test], prognos))
    return None

import sys
if "--sluttest" in sys.argv:
    sluttest()
else:
    print("Sluttestet är reserverat. Kör med --sluttest efter låst val.")
