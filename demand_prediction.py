
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib

from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Load dataset
base = Path(__file__).resolve().parent
df = pd.read_csv(base / "dataset.csv")

# Data preprocessing
df = df.drop_duplicates().dropna()
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["date", "start_hour"])

# Feature engineering
df["is_weekend"] = df["date"].dt.dayofweek.isin(
    [5, 6]
).astype(int)

# Convert categorical station IDs
df = pd.get_dummies(
    df, columns=["station_id"], dtype=int
)

# Select input features
features = [
    "start_hour",
    "temperature",
    "is_weekend"
]

features += [
    col for col in df.columns
    if col.startswith("station_id_")
]

X = df[features]
y = df["energy_kwh"]

# Chronological train-test split
split = int(len(df) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

# Initialize Random Forest model
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=5,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

# Predict energy demand
y_pred = model.predict(X_test)

# Model evaluation
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(
    mean_squared_error(y_test, y_pred)
)
r2 = r2_score(y_test, y_pred)

print("EV Charging Demand Prediction")
print("-----------------------------")
print("MAE:", round(mae, 4))
print("RMSE:", round(rmse, 4))
print("R2 Score:", round(r2, 4))

# Create results directory
results = base / "results"
results.mkdir(exist_ok=True)

# Save prediction results
predictions = pd.DataFrame({
    "Actual_Energy_kWh": y_test.to_numpy(),
    "Predicted_Energy_kWh": y_pred
})

predictions.to_csv(
    results / "prediction_results.csv",
    index=False
)

# Actual vs predicted visualization
plt.figure(figsize=(10, 5))
plt.plot(
    y_test.to_numpy(),
    marker="o",
    label="Actual Demand"
)
plt.plot(
    y_pred,
    marker="s",
    label="Predicted Demand"
)

plt.title("Actual vs Predicted EV Charging Demand")
plt.xlabel("Test Session")
plt.ylabel("Energy Demand (kWh)")
plt.legend()
plt.tight_layout()

plt.savefig(results / "demand_prediction.png")
plt.close()

# Feature importance
importance = pd.Series(
    model.feature_importances_,
    index=features
).sort_values(ascending=False)

importance.to_csv(
    results / "feature_importance.csv"
)

# Save evaluation metrics
with open(results / "model_metrics.txt", "w") as file:
    file.write(f"MAE: {mae:.4f}\n")
    file.write(f"RMSE: {rmse:.4f}\n")
    file.write(f"R2 Score: {r2:.4f}\n")

# Save trained model and feature names
joblib.dump(
    {"model": model, "features": features},
    results / "ev_demand_model.pkl"
)

print("\nModel training completed.")
print("Model and results saved successfully.")
