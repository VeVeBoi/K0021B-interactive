import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({"minute":[0,1,2,3,4],
                   "temperature_C":[8.0,8.2,np.nan,8.6,8.8]})
df["estimated"] = df["temperature_C"].interpolate(
    method="linear", limit_area="inside")
missing = df["temperature_C"].isna()
fig, ax = plt.subplots()
ax.plot(df["minute"], df["temperature_C"], "o-", label="Mätt")
ax.plot(df["minute"], df["estimated"], "--", color="tab:orange",
        label="Efter interpolation")
ax.scatter(df.loc[missing, "minute"], df.loc[missing, "estimated"],
           color="tab:orange", zorder=5, label="Uppskattat")
ax.set(xlabel="Tid [min]", ylabel="Temperatur [°C]")
ax.legend()
print(df.to_string(index=False))
plt.show()
