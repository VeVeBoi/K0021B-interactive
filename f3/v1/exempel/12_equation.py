import numpy as np
import matplotlib.pyplot as plt

L = 10
q = 8
x = np.linspace(0, L, 100)
M = q * x * (L - x) / 2

fig, ax = plt.subplots()
ax.plot(x, M)
ax.set(xlabel="Position [m]", ylabel="Böjmoment [kNm]")
print("Teoretiskt max:", q * L**2 / 8, "kNm")
plt.show()
