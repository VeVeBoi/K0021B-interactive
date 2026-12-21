import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/pump.csv")
fig, ax = plt.subplots()
ax.plot(df["minute"], df["flow_L_s"], marker="o")
ax.set(xlabel="Tid [min]", ylabel="Flöde [L/s]")
plt.show()
