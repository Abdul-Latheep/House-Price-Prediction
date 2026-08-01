from pathlib import Path
import joblib
import pandas as pd

# ==========================
# Load Trained Model
# ==========================
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "model.pkl"

model = joblib.load(MODEL_PATH)

print("✅ Model Loaded Successfully!\n")

# ==========================
# Get User Input
# ==========================
area = float(input("Enter Area (sqft): "))
bedrooms = int(input("Enter Bedrooms: "))
bathrooms = int(input("Enter Bathrooms: "))
stories = int(input("Enter Stories: "))
mainroad = int(input("Main Road? (1=Yes, 0=No): "))
guestroom = int(input("Guest Room? (1=Yes, 0=No): "))
basement = int(input("Basement? (1=Yes, 0=No): "))
hotwaterheating = int(input("Hot Water Heating? (1=Yes, 0=No): "))
airconditioning = int(input("Air Conditioning? (1=Yes, 0=No): "))
parking = int(input("Parking Spaces: "))
prefarea = int(input("Preferred Area? (1=Yes, 0=No): "))

print("\nFurnishing Status")
print("1. Furnished")
print("2. Semi-Furnished")
print("3. Unfurnished")

choice = int(input("Choose (1/2/3): "))

# ==========================
# Convert Furnishing Status
# ==========================
semi = False
unfurnished = False

if choice == 2:
    semi = True
elif choice == 3:
    unfurnished = True

# ==========================
# Create DataFrame
# ==========================
sample = pd.DataFrame([{
    "area": area,
    "bedrooms": bedrooms,
    "bathrooms": bathrooms,
    "stories": stories,
    "mainroad": mainroad,
    "guestroom": guestroom,
    "basement": basement,
    "hotwaterheating": hotwaterheating,
    "airconditioning": airconditioning,
    "parking": parking,
    "prefarea": prefarea,
    "furnishingstatus_semi-furnished": semi,
    "furnishingstatus_unfurnished": unfurnished
}])

# ==========================
# Prediction
# ==========================
prediction = model.predict(sample)

print("\n" + "=" * 45)
print(f"🏠 Predicted House Price: ₹ {prediction[0]:,.2f}")
print("=" * 45)