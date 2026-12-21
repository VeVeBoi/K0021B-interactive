import matplotlib.pyplot as plt

x = [1, 2, 3]
medel = [22, 35, 48]
sd = [2, 4, 3]
fig, ax = plt.subplots()
ax.errorbar(x, medel, yerr=sd, fmt="o", capsize=5,
            label="Medel ± 1 standardavvikelse")
ax.set(xlabel="Laststeg", ylabel="Töjning [µε]")
ax.legend()
plt.show()
