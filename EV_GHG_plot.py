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
g_norm = sns.lineplot(data = norm, x = "period", y = "normalized_amount", hue = "gas", palette = "deep", alpha = 0.75)
g_norm.set_title("Change in Greenhouse Gas Emissions over period 2020-2025")
g_norm.set_xlabel("Year")
g_norm.set_ylabel("Normalized amount of emission [%]")
sns.move_legend(g_norm, "upper left", bbox_to_anchor = (1, 1), title = "Gas")
plt.savefig("all_GHG_line.png", dpi = 300, bbox_inches = "tight")
plt.close()

# PLOT VEHICLES AND GAS: LINE
    # not plotted yet
ev = ["A041293", "A052778", "A041294"] # only selects electric vehicles
df_EV = vehicles[vehicles["vehicle_sort"].isin(ev)]
df_fossil = vehicles[~vehicles["vehicle_sort"].isin(ev)]

fig, ax1 = plt.subplots(figsize = (10, 5), layout = "constrained")
ax2 = ax1.twinx()

sns.lineplot(data = norm, x = "period", y = "normalized_amount", hue = "gas", estimator = "sum", errorbar = None, marker = "o", ax = ax1, legend = False)
sns.lineplot(data = df_EV, x = "period", y = "total_amount_vehicles", estimator = "sum", errorbar = None, marker = "s", ax = ax2, color = "green", label = "EV", legend = False)
sns.lineplot(data = df_fossil, x = "period", y = "total_amount_vehicles", hue = "category", estimator = "sum", errorbar = None, marker = "s", ax = ax2, palette = "Dark2")
ax1.set_title("Change in CO2 emissions vs fossil fuel vehicles")
ax1.set_xlabel("Year")
ax1.set_ylabel("Normalized amount of emission [%]")
ax2.set_ylabel("Total amount of fossil fuel vehicles")
line1, label1 = ax1.get_legend_handles_labels()
line2, label2 = ax2.get_legend_handles_labels()
plt.legend(line1 + line2, label1 + label2)
#plt.savefig("CO2_all_fossil_combined.png", dpi = 300)
plt.close()

# PLOT VEHICLES AND CO2: LINE
df_co2 = norm[norm["gas"] == "CO2"]

fig, ax1 = plt.subplots(figsize = (10, 5), layout = "constrained")
ax2 = ax1.twinx()

sns.lineplot(data = df_co2, x = "period", y = "normalized_amount", estimator = "sum", errorbar = None, marker = "o", ax = ax1, color = "purple", label = "CO2", legend = False)
#sns.lineplot(data = df_EV, x = "period", y = "total_amount_vehicles", estimator = "sum", errorbar = None, marker = "s", ax = ax2, color = "green", label = "EV", legend = False)
sns.lineplot(data = df_fossil, x = "period", y = "total_amount_vehicles", hue = "category", estimator = "sum", errorbar = None, marker = "s", ax = ax2, palette = "Dark2")
# label = ["Benzine", "Diesel", "Liquified Petroleum Gas (LPG)", "Natural Gas", "Other"]
ax1.set_title("Change in CO2 emissions vs fossil fuel vehicles")
ax1.set_xlabel("Year")
ax1.set_ylabel("Normalized amount of emission [%]")
ax2.set_ylabel("Total amount of fossil fuel vehicles")
line1, label1 = ax1.get_legend_handles_labels()
line2, label2 = ax2.get_legend_handles_labels()
plt.legend(line1 + line2, label1 + label2)
#plt.savefig("CO2_all_fossil_combined.png", dpi = 300)
plt.close()
