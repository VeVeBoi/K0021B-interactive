import numpy as np
import matplotlib.pyplot as plt

t = np.arange(7)
y = np.array([10, 11, 12, 14, 13, 12, 11], dtype=float)
y_nan = y.copy()
y_nan[3] = np.nan

fig, axs = plt.subplots(1, 3, figsize=(10, 3.2), sharey=True,
                        layout="constrained")
axs[0].plot(t, y, "o-")
axs[0].set_title("Komplett")
keep = t != 3
axs[1].plot(t[keep], y[keep], "o-")
axs[1].set_title("Rad saknas")
axs[2].plot(t, y_nan, "o-")
axs[2].set_title("NaN")
for ax in axs:
    ax.set_xlabel("Tid [min]")
    ax.set_xticks(t)
axs[0].set_ylabel("Mätvärde")
plt.show()
