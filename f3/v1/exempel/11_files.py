import pandas as pd
import matplotlib.pyplot as plt

A = pd.read_csv("data/forsok_A.csv")
B = pd.read_csv("data/forsok_B.csv")
fig, ax = plt.subplots()
ax.plot(A["position_m"], A["strain_ue"], "o-", label="Försök A")
ax.plot(B["position_m"], B["strain_ue"], "s-", label="Försök B")
ax.set(xlabel="Position [m]", ylabel="Töjning [µε]")
ax.legend()
plt.show()
