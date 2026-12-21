import matplotlib.pyplot as plt

x = [0, 1, 2, 3, 4]
y = [12.5, 13.0, 12.0, 12.8, 13.2]

fig, ax = plt.subplots()
ax.plot(x, y, color="tab:blue", marker="o",
        linestyle="-", label="Pump P01")
ax.set_title("Flöde under fem minuter")
ax.set_xlabel("Tid [min]")
ax.set_ylabel("Flöde [L/s]")
ax.grid(alpha=0.3)
ax.legend()
plt.show()
