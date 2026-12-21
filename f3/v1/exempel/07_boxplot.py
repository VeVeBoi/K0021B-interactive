import matplotlib.pyplot as plt

A = [20, 22, 19, 21, 23, 22, 21]
B = [14, 20, 25, 16, 23, 27, 24]
fig, ax = plt.subplots()
ax.boxplot([A, B])
ax.set_xticks([1, 2], ["Försök A", "Försök B"])
ax.set_ylabel("Töjning [µε]")
plt.show()
