import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

vehicles= pd.read_csv('complete_data_86361.csv')
#sns.relplot(data = vehicles, x = "period", y = "total_amount_vehicles", kind = "line", hue = "category")
#plt.title("Total registered vehicles")
#plt.xlabel("Year")
#plt.ylabel("Amount of vehicles")
#plt.savefig("all_vehicles_line.png", dpi = 300)
#plt.close()

fig, ax = plt.subplots(figsize = (10, 5))
sns.lineplot(data = vehicles, x = "period", y = "total_amount_vehicles", hue = "category", )
sns.histplot(data = vehicles, x = "period", weights = "total_amount_vehicles", hue = "category", multiple = "dodge", discrete = True, ax = ax)
#sns.histplot(data = vehicles, x = "period", weights = "total_amount_vehicles", hue = "category", kde = True, discrete = True)
plt.title("Total registered vehicles")
plt.xlabel("Year")
plt.ylabel("Amount of vehicles")
plt.savefig("all_vehicles_joint.png", dpi = 300)
plt.close()
