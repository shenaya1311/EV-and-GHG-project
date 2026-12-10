import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

consumption = pd.read_csv("complete_data_84918.csv")

# PLOT FOSSIL FUEL: LINE
g = sns.relplot(data = consumption, x = "period", y = "fossil fuel consumption", kind = "line", hue = "category")
g.figure.suptitle("Fossil fuel consumption avoided")
g.set_axis_labels("Year", "Consumption")
#g.savefig("fossil_fuel.png", dpi = 300)
plt.close()

# PLOT FOSSIL FUEL & CO2: BIOGASES
biogas = ["E006678", "E006679", "E007020"]
df_biogas = consumption[consumption["type of (bio)energy"].isin(biogas)]

fig, ax = plt.subplots(figsize = (10, 5), layout = "constrained")
sns.set_theme()
sns.set_context("notebook")
#sns.lineplot(data = df_biogas, x = "period", y = "relative fossil fuel", hue = "category", ax = ax, palette = "Dark2")
sns.lineplot(data = df_biogas, x = "period", y = "relative CO2 emission", hue = "category", ax = ax, palette = "Dark2")
plt.title("Evaded CO2 emission: use of biofuels")
plt.xlabel("Year")
plt.ylabel("Relative emission [in kton]")
plt.ylim(0,2)
plt.legend(title = "Biofuel type")
plt.savefig("CO2_biogas.png", dpi = 300, bbox_inches = "tight")
plt.close()
