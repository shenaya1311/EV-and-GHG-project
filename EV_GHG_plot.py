import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def normalize_GHG_data(df):
    '''
    Normalizes gas data to get equal proportions for plotting gas data.
    Normalization is calculated using the min-max method and scaled to range from 0-100.
    @df -- DataFrame that contains data
    Output is a DataFrame with a new column containing normalized values.
    '''
    min_and_max = df.groupby("gas", as_index = False)["amount"].agg(min_value = "min", max_value = "max")
    df_norm = df.merge(min_and_max, on = "gas", how = "left")

    norm_calc = (df_norm["amount"] - df_norm["min_value"]) / (df_norm["max_value"] - df_norm["min_value"])

    # add conditional: for max - min = 0, normalized amount = 0 no inf
    df_norm["normalized_amount"] = norm_calc.where(df_norm["max_value"] - df_norm["min_value"] != 0, other = 0.0) * 100
    return df_norm

# DATA vehicle
vehicles = pd.read_csv("complete_data_86361.csv")

# DATA gas emission
ghg = pd.read_csv("complete_data_85347.csv")
# melt ghg for long form data
gases = {"CO2", "N2O", "CH4", "CO", "Organic Carbon (OC)", "NOx", "Elemental Carbon (EC)", "Fine chemicals", "NH3", "SO2"}
melted = ghg.melt(id_vars = ["vehicle_type", "period", "category"], value_vars = gases, var_name = "gas", value_name = "amount")
# normalize data
total_gas = melted.groupby(["period", "gas"], as_index = False)["amount"].sum()
norm = normalize_GHG_data(total_gas)

# PLOT GAS: LINE
fig, ax = plt.subplots(figsize = (10, 5), layout = "constrained")
sns.set_style("white")
g_norm = sns.lineplot(data = norm, x = "period", y = "normalized_amount", hue = "gas", palette = "tab10", alpha = 0.75)
g_norm.set_title("Change in Greenhouse Gas Emissions over period 2020-2025")
g_norm.set_xlabel("Year")
g_norm.set_ylabel("Normalized amount of emission [%]")
sns.move_legend(g_norm, "upper left", bbox_to_anchor = (1, 1), title = "Gas")
#plt.savefig("all_GHG_line.png", dpi = 300, bbox_inches = "tight")
plt.close()

# PLOT VEHICLES AND GAS: LINE
ev = ["A041293", "A052778", "A041294"] # only selects electric vehicles
df_EV = vehicles[vehicles["vehicle_sort"].isin(ev)]
df_EV["fuel_type"] = "EV"
df_fossil = vehicles[~vehicles["vehicle_sort"].isin(ev)]
df_fossil["fuel_type"] = "Fossil fuel"
combined = pd.concat([df_EV, df_fossil], ignore_index = True)

# get total EV and fossil
total_vehicles = combined.groupby(["period", "fuel_type"], as_index = False)["total_amount_vehicles"].sum()
total_vehicles["amount/M"]= total_vehicles["total_amount_vehicles"]/ (1e6)

fig, ax1 = plt.subplots(figsize = (10, 5), layout = "constrained")
ax2 = ax1.twinx()

sns.lineplot(data = norm, x = "period", y = "normalized_amount", hue = "gas", palette = "tab10", alpha = 0.75, ax = ax1)
sns.lineplot(data = total_vehicles, x = "period", y = "amount/M", hue = "fuel_type", marker = "o", ax = ax2, palette = "inferno")
ax1.set_title("Change in gas emission against EVs and fossil fuel vehicles ")
ax1.set_xlabel("Year")
ax1.set_ylabel("Normalized amount of emission [%]")
ax2.set_ylabel("Total amount vehicles")
handle1, label1 = ax1.get_legend_handles_labels()
handle2, label2 = ax2.get_legend_handles_labels()
if ax1.get_legend():
    ax1.get_legend().remove()
if ax2.get_legend():
    ax2.get_legend().remove()
ax1.legend(handle1, label1, title = "Gas", loc = "upper left", bbox_to_anchor = (1.07,1))
ax2.legend(handle2, label2, title = "Vehicles", loc = "upper left", bbox_to_anchor = (1.07, 0.35))
#plt.savefig("gases_vehicle_combined.png", dpi = 300)
plt.close()

    #PLOT DIESEL & HEV AND GAS: LINE
codes = ["A019275", "A052778"] # selects diesel and HEV
diesel_HEV_df = vehicles[vehicles["vehicle_sort"].isin(codes)]

fig, ax1 = plt.subplots(figsize = (10, 5), layout = "constrained")
ax2 = ax1.twinx()

sns.set_theme()
sns.set_context("notebook")
sns.lineplot(data = norm, x = "period", y = "normalized_amount", hue = "gas", palette = "tab10", alpha = 0.75, ax = ax1)
sns.lineplot(data = diesel_HEV_df, x = "period", y = "total_amount_vehicles", hue = "category", estimator = "sum", errorbar = None, marker = "s", ax = ax2, palette = "inferno")
ax1.set_title("Change in gas emissions: diesel and HEV")
ax1.set_xlabel("Year")
ax1.set_ylabel("Normalized amount of emission [%]")
ax2.set_ylabel("Total amount of fossil fuel vehicles")
handle1, label1 = ax1.get_legend_handles_labels()
handle2, label2 = ax2.get_legend_handles_labels()
if ax1.get_legend():
    ax1.get_legend().remove()
if ax2.get_legend():
    ax2.get_legend().remove()
plt.legend(handle1 + handle2, label1 + label2, bbox_to_anchor = (1.1,1), loc = "upper left")
#plt.savefig("gas_diesel_HEV.png", dpi = 300)
plt.close()


# PLOT VEHICLES AND CO2: LINE
df_co2 = norm[norm["gas"] == "CO2"]

fig, ax1 = plt.subplots(figsize = (10, 5), layout = "constrained")
ax2 = ax1.twinx()

sns.set_style("white")
sns.lineplot(data = df_co2, x = "period", y = "normalized_amount", estimator = "sum", errorbar = None, marker = "o", ax = ax1, color = "green", label = "CO2", legend = False)
#sns.lineplot(data = df_EV, x = "period", y = "total_amount_vehicles", estimator = "sum", errorbar = None, marker = "s", ax = ax2, color = "green", label = "EV", legend = False)
sns.lineplot(data = df_fossil, x = "period", y = "total_amount_vehicles", hue = "category", estimator = "sum", errorbar = None, marker = "s", ax = ax2, palette = "inferno")
# label = ["Benzine", "Diesel", "Liquified Petroleum Gas (LPG)", "Natural Gas", "Other"]
ax1.set_title("Change in CO2 emissions vs fossil fuel vehicles")
ax1.set_xlabel("Year")
ax1.set_ylabel("Normalized amount of emission [%]")
ax2.set_ylabel("Total amount of fossil fuel vehicles")
line1, label1 = ax1.get_legend_handles_labels()
line2, label2 = ax2.get_legend_handles_labels()
plt.legend(line1 + line2, label1 + label2)
plt.savefig("CO2_all_fossil_combined.png", dpi = 300)
plt.close()
