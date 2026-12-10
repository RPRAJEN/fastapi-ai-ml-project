import pandas as pd
import joblib

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset
data = pd.read_csv("delivery_data.csv")

# Input features
X = data[["distance", "weight", "vehicle"]]

# Output
y = data["time"]

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create ML model
model = LinearRegression()

# Train model using training data
model.fit(X_train, y_train)

# Predict using testing data
y_pred = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("R2 Score:", r2)

# Train final model using the complete dataset
model.fit(X, y)

# Save trained model
joblib.dump(model, "delivery_model.pkl")

print("Model trained successfully!")