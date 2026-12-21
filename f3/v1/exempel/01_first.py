import matplotlib.pyplot as plt

x = [0, 1, 2, 3, 4]
y = [12.5, 13.0, 12.0, 12.8, 13.2]

fig, ax = plt.subplots()
ax.plot(x, y, marker="o")
ax.set_xlabel("Tid [min]")
ax.set_ylabel("Flöde [L/s]")
plt.show()
