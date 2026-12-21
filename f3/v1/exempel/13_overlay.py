import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

obs = pd.read_csv("data/moment_obs.csv")
L = 10
q = 8
x = np.linspace(0, L, 100)
M = q * x * (L - x) / 2
fig, ax = plt.subplots()
ax.plot(x, M, label="Beräkning")
ax.scatter(obs["position_m"], obs["moment_kNm"],
           color="tab:orange", label="Syntetiska observationer")
ax.set(xlabel="Position [m]", ylabel="Böjmoment [kNm]")
ax.legend()
plt.show()
