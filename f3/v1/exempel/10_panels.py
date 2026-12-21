import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/pump.csv")
fig, axs = plt.subplots(3, 1, sharex=True, figsize=(7, 6),
                        layout="constrained")
axs[0].plot(df["minute"], df["flow_L_s"])
axs[0].set_ylabel("Flöde [L/s]")
axs[1].plot(df["minute"], df["pressure_bar"], color="tab:orange")
axs[1].set_ylabel("Tryck [bar]")
axs[2].plot(df["minute"], df["temperature_C"], color="tab:green")
axs[2].set_ylabel("Temperatur [°C]")
axs[2].set_xlabel("Tid [min]")
plt.show()
