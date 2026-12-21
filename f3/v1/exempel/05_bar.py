import matplotlib.pyplot as plt

sensors = ["S01", "S02", "S03"]
means = [22, 18, 30]
fig, ax = plt.subplots()
ax.bar(sensors, means)
ax.set_ylabel("Medeltöjning [µε]")
plt.show()
