import pandas as pd
import numpy as np
import os

np.random.seed(42)

records = []
# generate 10 sample delivery records.
for i in range(10):

    distance = np.random.randint(1, 10)
    weight = np.random.randint(1, 10)

    vehicle = np.random.randint(1, 10)
  

    time = (
        15
        + distance * 4
        + weight * 1.5
        + np.random.normal(0, 5)
    )

    records.append({
        "distance_km": distance,
        "weight_kg": weight,
        "vehicle_type": vehicle,
        "delivery_time": max(5, round(time, 2))
    })

df = pd.DataFrame(records)

os.makedirs("data", exist_ok=True)

df.to_csv("delivery_data.csv", index=False)

print("Dataset generated successfully!")
print(df.head())