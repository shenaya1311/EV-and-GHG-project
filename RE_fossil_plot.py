import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

consumption = pd.read_csv("complete_data_84918.csv")

# PLOT FOSSIL FUEL: LINE
g = sns.relplot(data = consumption, x = "period", y = "fossil fuel consumption", kind = "line", hue = "category")
g.figure.suptitle("Fossil fuel consumption avoided")
g.set_axis_labels("Year", "Consumption")
g.savefig("fossil_fuel.png", dpi = 300)
plt.close()
