# Tolv fiktiva observationer (endast demonstrationsdata för train).
import pandas as pd
toy = pd.DataFrame({
    "delta_T": [4, 6, 8, 10, 12, 14] * 2,
    "mode": ["Eco"] * 6 + ["Normal"] * 6,
})
toy["energy"] = 1 + 0.5 * toy["delta_T"] + 2 * (toy["mode"] == "Normal")
toy["class"] = (toy["energy"] >= 7).map({True: "Hög", False: "Låg"})

print("A:", pd.crosstab(toy["mode"], toy["class"]))
print("B:", toy.groupby("class")["delta_T"].mean().round(2).to_dict())
print("C:", round(toy["delta_T"].corr(toy["energy"]), 2))
print("D:", toy.groupby("mode")["energy"].mean().to_dict())
