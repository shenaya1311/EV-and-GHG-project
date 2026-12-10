import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

vehicles= pd.read_csv('complete_data_86361.csv')

# PLOT VEHICLES: LINE
fig, ax = plt.subplots(figsize = (10, 5), layout = "constrained")
g = sns.lineplot(data = vehicles, x = "period", y = "total_amount_vehicles", hue = "category", palette = "tab20")
plt.title("Total registered vehicles")
plt.xlabel("Year")
plt.ylabel("Amount of vehicles")
sns.move_legend(g, "upper left", bbox_to_anchor = (1, 1), title = "Type of vehicle")
#plt.savefig("all_vehicles_line.png", dpi = 300)
plt.close()

# PLOT VEHICLES: LINE AND HISTOGRAM
fig, ax = plt.subplots(figsize = (10, 5))
sns.lineplot(data = vehicles, x = "period", y = "total_amount_vehicles", hue = "category", )
sns.histplot(data = vehicles, x = "period", weights = "total_amount_vehicles", hue = "category", multiple = "dodge", discrete = True, ax = ax)
plt.title("Total registered vehicles")
plt.xlabel("Year")
plt.ylabel("Amount of vehicles")
plt.savefig("all_vehicles_joint.png", dpi = 300)
plt.close()

# PLOT DIESEL AND EVs
