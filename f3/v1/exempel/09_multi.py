import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/bridge.csv")
fig, ax = plt.subplots()
for col in ["S01", "S02", "S03"]:
    ax.plot(df["time_s"], df[col], label=col)
ax.set(xlabel="Tid [s]", ylabel="Töjning [µε]")
ax.legend()
plt.show()
