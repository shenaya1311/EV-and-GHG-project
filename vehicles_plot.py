import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

vehicles= pd.read_csv('complete_data_86361.csv')
vehicles["total_amount/M"] = vehicles["total_amount_vehicles"]/ (1e6)
category_labels = {"benzine": "Benzine", "diesel": "Diesel", "volledig elektrisch (fev)": "Electric (FEV)", "hybride elektrisch (hev)": "Hybrid (HEV)", "plug-inhybride (phev)": "Plug-in Hybrid (PHEV)", "liquefied petroleum gas (lpg)": "LPG", "aardgas": "Natural Gas", "overig": "Other"}
vehicles["cat"] = (vehicles["category"].str.split(":").str[-1].str.strip().str.lower()).replace(category_labels)

# PLOT VEHICLES: LINE
fig, ax = plt.subplots(figsize = (10, 5), layout = "constrained")
sns.set_theme()
sns.set_context("notebook")
g = sns.lineplot(data = vehicles, x = "period", y = "total_amount/M", hue = "cat", palette = "tab10")
plt.title("Total registered vehicles")
plt.xlabel("Year")
plt.ylabel("Amount of vehicles (x 10^6)")
sns.move_legend(g, "upper left", bbox_to_anchor = (1, 1), title = "Fuel type")
#plt.savefig("all_vehicles_line.png", dpi = 300)
plt.close()

# PLOT VEHICLES: LINE AND HISTOGRAM
fig, ax = plt.subplots(figsize = (10, 5), layout = "constrained")
sns.set_theme()
sns.set_context("notebook")
sns.lineplot(data = vehicles, x = "period", y = "total_amount/M", hue = "cat", palette = "tab20")
sns.histplot(data = vehicles, x = "period", weights = "total_amount/M", hue = "cat", multiple = "dodge", discrete = True, ax = ax, palette = "tab10")
plt.title("Total registered vehicles")
plt.xlabel("Year")
plt.ylabel("Amount of vehicles (x 10^6)")
handle, label = ax.get_legend_handles_labels()
plt.legend(handle, label, title = "Fuel type", bbox_to_anchor = (1,1))
#plt.savefig("all_vehicles_joint.png", dpi = 300)
plt.close()

# PLOT EVs and FOSSILS
ev = ["A041293", "A052778", "A041294"] # only selects electric vehicles
df_EV = vehicles[vehicles["vehicle_sort"].isin(ev)]
df_EV["fuel_type"] = "EV"
df_fossil = vehicles[~vehicles["vehicle_sort"].isin(ev)]
df_fossil["fuel_type"] = "Fossil fuel"
combined = pd.concat([df_EV, df_fossil], ignore_index = True)

# get total EV and fossil
total_vehicles = combined.groupby(["period", "fuel_type"], as_index = False)["total_amount/M"].sum()

fig, ax = plt.subplots(figsize = (10, 5), layout = "constrained")
sns.set_theme()
sns.set_context("notebook")
sns.lineplot(data = total_vehicles, x = "period", y = "total_amount/M", hue = "fuel_type", ax = ax, palette = "tab10")
#sns.histplot(data = total_vehicles, x = "period", y = "total_amount/M", hue = "fuel_type", ax = ax, palette = "tab10")
plt.title("Total registered vehicles: EVs vs fossil fuel")
plt.xlabel("Year")
plt.ylabel("Amount of vehicles (x 10^6)")
plt.legend(title = "Fuel type")
#plt.savefig("EV_fossil_combined_line.png", dpi = 300)
plt.close()

# PLOT DIESEL AND EVs
codes = ["A019275", "A041293", "A052778", "A041294"]
diesel_EV_df = vehicles[vehicles["vehicle_sort"].isin(codes)]

fig, ax = plt.subplots(figsize = (10, 5), layout = "constrained")
sns.set_theme()
sns.set_context("notebook")
sns.lineplot(data = diesel_EV_df, x = "period", y = "total_amount/M", hue = "cat", ax = ax, palette = "tab10")
plt.title("Total registered vehicles: Diesel vs EVs")
plt.xlabel("Year")
plt.ylabel("Amount of vehicles (x 10^6)")
plt.legend(title = "Fuel type")
plt.savefig("diesel_EV_combined_line.png", dpi = 300)
plt.close()
