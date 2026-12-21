import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/load_deflection.csv")
fig, ax = plt.subplots()
ax.scatter(df["load_kN"], df["deflection_mm"])
ax.set(xlabel="Last [kN]", ylabel="Nedböjning [mm]")
plt.show()
