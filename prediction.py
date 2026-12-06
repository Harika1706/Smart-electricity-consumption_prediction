import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

# Load electricity dataset
data = pd.read_csv("electricity_data.csv")

# Create day numbers
data["Day"] = range(1, len(data) + 1)

# Prepare input and output
X = data[["Day"]]
y = data["Units_Consumed"]

# Create Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Create models folder if it does not exist
os.makedirs("models", exist_ok=True)

# Save the trained model
joblib.dump(model, "models/electricity_model.pkl")

# Predict electricity consumption for next day
next_day = len(data) + 1
prediction = model.predict(pd.DataFrame({"Day": [next_day]}))

print("ELECTRICITY CONSUMPTION PREDICTION")
print("Next Day:", next_day)
print("Predicted Electricity Consumption:", round(prediction[0], 2), "units")

print("\nModel saved successfully!")