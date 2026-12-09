import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

vehicles = pd.read_csv("complete_data_86361.csv")
ghg = pd.read_csv("complete_data_85347.csv")
# melt ghg for long form data
gases = {"CO2", "N2O", "CH4", "CO", "Organic Carbon (OC)", "NOx", "Elemental Carbon (EC)", "Fine chemicals", "NH3", "SO2"}
melted = ghg.melt(id_vars = ["vehicle_type", "period", "category"], value_vars = gases, var_name = "gas", value_name = "amount")

g = sns.relplot(data = melted, x = "period", y = "amount", col = "gas", kind = "line", hue = "gas", col_wrap = 5, height = 4, aspect = 1, linewidth = 2.5, facet_kws = {"sharey": False}, legend = False)
g.figure.suptitle("Greenhouse Gas Emissions from vehicles")
g.set_axis_labels("Year", "Amount of emission")
g.set_titles("Gas: {col_name}")
#g.figure.subplots_adjust(top = 0.90)
#g.savefig("all_GHG_line.png", dpi = 300, bbox_inches = "tight")
plt.close()

# PLOT VEHICLES AND CO2
df_co2 = melted[melted["gas"] == "CO2"]
ev = ["A041293", "A052778", "A041294"] # only selects electric vehicles
df_EV = vehicles[vehicles["vehicle_sort"].isin(ev)]

fig, ax1 = plt.subplots() # two y-axes and shared x-axis
ax2 = ax1.twinx()

sns.lineplot(data = df_co2, x = "period", y = "amount", estimator = "sum", errorbar = None, marker = "o", ax = ax1)
sns.lineplot(data = df_EV, x = "period", y = "total_amount_vehicles", hue = "category", estimator = "sum", errorbar = None, marker = "s", ax = ax2)
#sns.histplot(data = df_EV, x = "period", weights = "total_amount_vehicles", hue = "category", multiple = "stack", discrete = True, alpha = 0.7, ax = ax2)
ax1.set_title("Change in CO2 emission through introduction EVs")
ax1.set_xlabel("Years")
ax1.set_ylabel("Amount of emission")
ax2.set_ylabel("Total amount of Evs")
plt.savefig("CO2_all_EV_combined.png", dpi = 300)
plt.close()
