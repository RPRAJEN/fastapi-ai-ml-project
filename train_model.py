import pandas as pd
import joblib

from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("delivery_data.csv")

# Input features
X = data[["distance", "weight", "vehicle"]]

# Output
y = data["time"]

# Create ML model
model = LinearRegression()

# Train model
model.fit(X, y)

# Save trained model
joblib.dump(model, "delivery_model.pkl")

print("Model trained successfully!")