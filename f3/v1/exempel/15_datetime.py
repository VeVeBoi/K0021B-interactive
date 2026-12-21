import pandas as pd
import matplotlib.pyplot as plt

time = ["2027-01-18 08:00", "2027-01-18 08:01",
        "2027-01-18 08:10", "2027-01-18 08:12"]
flow = [12.5, 13.0, 12.0, 12.8]
df = pd.DataFrame({"time": time, "flow": flow})
df["datetime"] = pd.to_datetime(df["time"], errors="coerce")
df = df.sort_values("datetime")
fig, axs = plt.subplots(2, 1, figsize=(8, 5), layout="constrained")
axs[0].plot(df["time"].str[-5:], df["flow"], "o-")
axs[0].set_title("Text: jämnt avstånd")
axs[1].plot(df["datetime"], df["flow"], "o-")
axs[1].set_title("Datetime: verkligt tidsavstånd")
import matplotlib.dates as mdates
axs[1].xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
for ax in axs:
    ax.set_ylabel("Flöde [L/s]")
print("Ogiltiga tider:", df["datetime"].isna().sum())
plt.show()
