import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("weather.csv/temperature.csv")

# Show column names
print("Columns in dataset:")
print(data.columns)

# Correct column names from dataset
DATE_COL = "datetime"
TEMP_COL = "Dallas"

# Convert datetime column
data[DATE_COL] = pd.to_datetime(data[DATE_COL])

# Display first rows
print("\nFirst 5 rows of dataset:")
print(data[[DATE_COL, TEMP_COL]].head())

# Calculate statistics
average_temp = data[TEMP_COL].mean()
max_temp = data[TEMP_COL].max()
min_temp = data[TEMP_COL].min()

# Print statistics
print("\nWeather Statistics for", TEMP_COL)
print("Average Temperature:", average_temp)
print("Maximum Temperature:", max_temp)
print("Minimum Temperature:", min_temp)

# Plot temperature trend
plt.figure()
plt.plot(data[DATE_COL], data[TEMP_COL])
plt.xlabel("Date")
plt.ylabel("Temperature")
plt.title(f"Temperature Trend Over Time ({TEMP_COL})")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

