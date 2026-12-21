import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/load_deflection.csv")
x = df["load_kN"]
y = df["deflection_mm"]
coeff = np.polyfit(x, y, 1)
x_line = np.linspace(x.min(), x.max(), 100)
y_line = np.polyval(coeff, x_line)
fig, ax = plt.subplots()
ax.scatter(x, y, label="Observationer")
ax.plot(x_line, y_line, color="tab:orange", label="Anpassad linje")
ax.set(xlabel="Last [kN]", ylabel="Nedböjning [mm]")
ax.legend()
print("Koefficienter:", coeff)
print("Uppskattad nedböjning vid 35 kN:", round(np.polyval(coeff,35),2), "mm")
plt.show()
