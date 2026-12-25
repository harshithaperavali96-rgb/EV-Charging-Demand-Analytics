
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load dataset
base = Path(__file__).resolve().parent
df = pd.read_csv(base / "dataset.csv")

# Display dataset information
print("First Five Records:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

# Data cleaning
df = df.drop_duplicates()
df = df.dropna()
df["date"] = pd.to_datetime(df["date"])

# Feature engineering
df["day_of_week"] = df["date"].dt.day_name()
df["month"] = df["date"].dt.month

df["average_power_kw"] = np.where(
    df["duration_minutes"] > 0,
    df["energy_kwh"] / (df["duration_minutes"] / 60),
    np.nan
)

# Statistical analysis
print("\nStatistical Summary:")
print(df.describe())

# Total energy consumption
total_energy = df["energy_kwh"].sum()
print("\nTotal Energy Consumption:", total_energy, "kWh")

# Station-wise energy consumption
station_energy = df.groupby("station_id")["energy_kwh"].sum()
print("\nStation-wise Energy Consumption:")
print(station_energy)

# Hourly charging demand
hourly_demand = df.groupby("start_hour")["energy_kwh"].sum()
print("\nHourly Charging Demand:")
print(hourly_demand)

# Peak charging hour in the sample
peak_hour = hourly_demand.idxmax()
print("\nPeak Charging Start Hour:", peak_hour)

# Create results directory
results = base / "results"
results.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

# Visualization 1: Station-wise energy consumption
plt.figure(figsize=(8, 5))
station_energy.plot(kind="bar", color="steelblue")
plt.title("Energy Consumption by Charging Station")
plt.xlabel("Station ID")
plt.ylabel("Energy Consumption (kWh)")
plt.tight_layout()
plt.savefig(results / "station_energy.png")
plt.close()

# Visualization 2: Hourly charging demand
plt.figure(figsize=(10, 5))
hourly_demand.plot(kind="line", marker="o")
plt.title("Energy Demand by Session Start Hour")
plt.xlabel("Start Hour")
plt.ylabel("Total Session Energy (kWh)")
plt.tight_layout()
plt.savefig(results / "hourly_demand.png")
plt.close()

# Visualization 3: Weekday vs weekend
plt.figure(figsize=(7, 5))
sns.barplot(data=df, x="day_type", y="energy_kwh")
plt.title("Average Weekday vs Weekend Energy Demand")
plt.xlabel("Day Type")
plt.ylabel("Average Energy per Session (kWh)")
plt.tight_layout()
plt.savefig(results / "day_type_analysis.png")
plt.close()

# Visualization 4: Correlation heatmap
plt.figure(figsize=(9, 6))
columns = [
    "start_hour",
    "duration_minutes",
    "energy_kwh",
    "temperature",
    "average_power_kw"
]
sns.heatmap(df[columns].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Analysis")
plt.tight_layout()
plt.savefig(results / "correlation_heatmap.png")
plt.close()

# Export cleaned dataset for Power BI
df.to_csv(results / "cleaned_ev_data.csv", index=False)

print("\nEV Charging Data Analysis Completed!")
print("Results saved in the results folder.")
