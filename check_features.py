
import pandas as pd
import joblib
import json
import math
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# File paths
MODEL_PATH = BASE_DIR / "backend" / "models" / "edupredict_model.pkl"
DATASET_PATH = BASE_DIR / "machine_learning" / "data" / "dataset.csv"

# Load trained Random Forest model
model_data = joblib.load(MODEL_PATH)
features = model_data["features"]

# Load dataset
df = pd.read_csv(DATASET_PATH, encoding="utf-8-sig")

# Clean column names
df.columns = df.columns.str.strip()

print("\nMODEL FEATURES:", len(features))
print("DATASET COLUMNS:", len(df.columns))

# Check missing features
missing = [f for f in features if f not in df.columns]

if missing:
    print("\nERROR! Missing features:")
    print(missing)
    raise SystemExit(1)

print("\nSUCCESS! All model features matched.")

# Select a sample row
sample = df.loc[0, features].to_dict()

# Convert values into JSON-compatible Python values
clean_sample = {}

for key, value in sample.items():

    if pd.isna(value):
        raise ValueError(f"Missing value found in feature: {key}")

    if hasattr(value, "item"):
        value = value.item()

    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"Invalid numeric value in: {key}")

    clean_sample[key] = value

# Enter valid academic term ID
term_id = int(input("\nEnter valid academic term ID: "))

# Generate request JSON
request_data = {
    "term_id": term_id,
    "features": clean_sample
}

print("\nCOPY THIS JSON INTO SWAGGER:\n")
print(json.dumps(request_data, indent=4, allow_nan=False))
