import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/pump.csv")
fig, ax = plt.subplots()
ax.hist(df["flow_L_s"], bins=6, edgecolor="white")
ax.set(xlabel="Flöde [L/s]", ylabel="Antal observationer")
plt.show()
