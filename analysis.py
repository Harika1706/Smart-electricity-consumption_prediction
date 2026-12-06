import pandas as pd

# Load electricity dataset
data = pd.read_csv("electricity_data.csv")

# Display electricity data
print("ELECTRICITY CONSUMPTION DATA")
print(data)

# Calculate total consumption
total = data["Units_Consumed"].sum()
print("\nTotal Electricity Consumption:", total, "units")

# Calculate average consumption
average = data["Units_Consumed"].mean()
print("Average Electricity Consumption:", round(average, 2), "units")

# Find maximum consumption
maximum = data["Units_Consumed"].max()
print("Maximum Electricity Consumption:", maximum, "units")

# Find minimum consumption
minimum = data["Units_Consumed"].min()
print("Minimum Electricity Consumption:", minimum, "units")
import matplotlib.pyplot as plt

plt.plot(data["Date"], data["Units_Consumed"])

plt.title("Daily Electricity Consumption")
plt.xlabel("Date")
plt.ylabel("Units Consumed")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("graphs/electricity_consumption.png")

plt.show()
# Find high electricity consumption days
high_consumption = data[data["Units_Consumed"] > average]

print("\nHIGH ELECTRICITY CONSUMPTION DAYS")
print(high_consumption)