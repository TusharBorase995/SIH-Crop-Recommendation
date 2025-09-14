# demoo.py

import pickle
import pandas as pd
import sys

# Step 1: Load the trained model
with open("crop_recommendation_model.pkl", "rb") as f:
    model = pickle.load(f)

# Step 2: Get user input for soil & weather
print("Enter the following values:")

try:
    N = float(input("Nitrogen (N): "))
    P = float(input("Phosphorus (P): "))
    K = float(input("Potassium (K): "))
    temperature = float(input("Temperature (°C): "))
    humidity = float(input("Humidity (%): "))
    ph = float(input("Soil pH: "))
    rainfall = float(input("Rainfall (mm/year): "))
except ValueError:
    print("❌ Invalid input! Please enter numeric values only.")
    sys.exit()

# Step 3: Input validation
if not (0 <= N <= 500):
    print("❌ Error: Nitrogen must be between 0 and 500")
    sys.exit()
if not (0 <= P <= 500):
    print("❌ Error: Phosphorus must be between 0 and 500")
    sys.exit()
if not (0 <= K <= 500):
    print("❌ Error: Potassium must be between 0 and 500")
    sys.exit()
if not (0 <= temperature <= 50):
    print("❌ Error: Temperature must be between 0°C and 50°C")
    sys.exit()
if not (0 <= humidity <= 100):
    print("❌ Error: Humidity must be between 0% and 100%")
    sys.exit()
if not (0 <= ph <= 14):
    print("❌ Error: Soil pH must be between 0 and 14")
    sys.exit()
if not (0 <= rainfall <= 5000):
    print("❌ Error: Rainfall must be between 0 and 5000 mm/year")
    sys.exit()

# Step 4: Prepare input for model (as DataFrame to avoid warning)
input_data = pd.DataFrame(
    [[N, P, K, temperature, humidity, ph, rainfall]],
    columns=["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
)

# Step 5: Predict crop
predicted_crop = model.predict(input_data)[0]

# Step 6: Show result
print(f"\n✅ Recommended Crop: {predicted_crop}")
