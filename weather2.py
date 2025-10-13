import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load the data
try:
    df = pd.read_csv('weather_data.csv')
except FileNotFoundError:
    print("Error: 'weather_data.csv' not found. Please create a sample CSV file.")
    print("Example 'weather_data.csv' content:")
    print("Date,Temperature_C,Humidity_percent")
    print("2024-01-01,10.5,75")
    print("2024-01-02,12.1,80")
    print("2024-01-03,9.8,70")
    print("2024-01-04,11.3,78")
    print("2024-01-05,13.0,82")
    exit()

# Convert 'Date' column to datetime objects
df['Date'] = pd.to_datetime(df['Date'])

# 2. Data Analysis
# Calculate basic statistics
mean_temp = df['Temperature_C'].mean()
max_humidity = df['Humidity_percent'].max()
min_temp = df['Temperature_C'].min()

print(f"Mean Temperature: {mean_temp:.2f} °C")
print(f"Maximum Humidity: {max_humidity:.2f}%")
print(f"Minimum Temperature: {min_temp:.2f} °C")

# Calculate rolling average of temperature
df['Rolling_Avg_Temp'] = df['Temperature_C'].rolling(window=3).mean()

# 3. Data Visualization
plt.figure(figsize=(12, 6))

# Plot temperature and rolling average
plt.plot(df['Date'], df['Temperature_C'], label='Daily Temperature', marker='o', linestyle='-')
plt.plot(df['Date'], df['Rolling_Avg_Temp'], label='3-Day Rolling Average Temperature', color='red', linestyle='--')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Daily Temperature and 3-Day Rolling Average')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Plot humidity
plt.figure(figsize=(12, 6))
plt.plot(df['Date'], df['Humidity_percent'], label='Daily Humidity', color='green', marker='x', linestyle=':')
plt.xlabel('Date')
plt.ylabel('Humidity (%)')
plt.title('Daily Humidity Levels')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
