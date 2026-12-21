import pandas as pd
import matplotlib.pyplot as plt

x = ["1", "5", "2", "10"]
y = [1, 4, 2, 3]
fig, axs = plt.subplots(1, 2, figsize=(8, 3.2), layout="constrained")
axs[0].scatter(x, y)
axs[0].set_title("Text: kategori")
axs[1].scatter(pd.to_numeric(x), y)
axs[1].set_title("Tal: numerisk skala")
for ax in axs:
    ax.set(xlabel="x", ylabel="y")
plt.show()
