
import numpy as np
import pandas as pd

# Fixed random seed
np.random.seed(42)

# Generate 500 records
records = 500

# Generate input features
distance = np.random.uniform(1, 100, records)
weight = np.random.uniform(0.5, 50, records)

# Vehicle: 1 = Bike, 2 = Car
vehicle = np.random.choice([1, 2], records)

# Vehicle contribution
vehicle_time = np.where(vehicle == 1, 10, 5)

# Generate delivery time with feature contributions
time = (
    10
    + distance * 2.0
    + weight * 0.3
    + vehicle_time
    + np.random.normal(0, 5, records)
)

# Ensure positive delivery time
time = np.maximum(time, 1)

# Create DataFrame
df = pd.DataFrame({
    "distance": distance,
    "weight": weight,
    "vehicle": vehicle,
    "time": time
})

# Save CSV
df.to_csv("delivery_data.csv", index=False)

print("Delivery dataset generated successfully!")
print(df.head())
print("Total records:", len(df))
print("Columns:", df.columns.tolist())
