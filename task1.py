import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
data = pd.read_csv("population.csv")

# Select countries
countries = ["India", "China", "United States",
             "Indonesia", "Pakistan"]

# Get the latest year in the dataset
year = data.columns[-1]

# Filter the selected countries
filtered_data = data[data["Country Name"].isin(countries)]

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(filtered_data["Country Name"],
        filtered_data[year])

# Add title and labels
plt.title("Population Distribution by Country")
plt.xlabel("Countries")
plt.ylabel("Population")

plt.xticks(rotation=30)
plt.tight_layout()

# Display chart
plt.savefig("population_chart.png")
plt.show()
