
import os
import joblib
import pandas as pd

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    balanced_accuracy_score
)

# ==========================================
# PROJECT DIRECTORIES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "data" / "dataset.csv"

MODEL_DIR = BASE_DIR.parent / "backend" / "models"
MODEL_PATH = MODEL_DIR / "edupredict_model.pkl"


# ==========================================
# LOAD DATASET
# ==========================================

print("\nLoading EduPredict AI dataset...")

if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found at: {DATA_PATH}"
    )

df = pd.read_csv(DATA_PATH)

print("Dataset shape:", df.shape)


# ==========================================
# SEPARATE FEATURES AND TARGET
# ==========================================

TARGET_COLUMN = "Target"

if TARGET_COLUMN not in df.columns:
    raise ValueError("Target column not found in dataset!")

X = df.drop(columns=[TARGET_COLUMN])
y = df[TARGET_COLUMN].astype(str).str.strip()


# ==========================================
# VALIDATE DATA
# ==========================================

if X.isnull().sum().sum() > 0:
    raise ValueError("Dataset contains missing feature values.")

if not all(
    pd.api.types.is_numeric_dtype(dtype)
    for dtype in X.dtypes
):
    raise ValueError(
        "Non-numeric features found. Preprocessing is required."
    )

if y.isnull().any() or (y == "").any():
    raise ValueError("Target column contains missing values.")

features = X.columns.tolist()

print("Total features:", len(features))

print("\nTarget distribution:")
print(y.value_counts())


# ==========================================
# SPLIT DATASET
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))


# ==========================================
# RANDOM FOREST MODEL
# ==========================================

print("\nTraining Random Forest model...")

model = RandomForestClassifier(
    n_estimators=400,
    max_depth=None,
    min_samples_split=2,
    min_samples_leaf=1,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

# Train model
model.fit(X_train, y_train)


# ==========================================
# MODEL EVALUATION
# ==========================================

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

balanced_accuracy = balanced_accuracy_score(
    y_test,
    y_pred
)

print("\n========== MODEL EVALUATION ==========")

print(f"Accuracy: {accuracy * 100:.2f}%")

print(
    f"Balanced Accuracy: {balanced_accuracy * 100:.2f}%"
)

print("\nClassification Report:")

print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")

print(
    confusion_matrix(
        y_test,
        y_pred,
        labels=model.classes_
    )
)


# ==========================================
# SAVE TRAINED MODEL
# ==========================================

MODEL_DIR.mkdir(parents=True, exist_ok=True)

model_data = {
    "model": model,
    "features": features,
    "classes": model.classes_.tolist(),

    "metrics": {
        "accuracy": float(accuracy),
        "balanced_accuracy": float(balanced_accuracy)
    },

    "model_name": "Random Forest",
    "model_version": "2.0"
}

joblib.dump(model_data, MODEL_PATH)


# ==========================================
# TRAINING SUMMARY
# ==========================================

print("\n======================================")
print("MODEL TRAINED SUCCESSFULLY!")
print("======================================")

print("Model saved at:", MODEL_PATH)

print("Total dataset records:", len(df))
print("Total training records:", len(X_train))
print("Total testing records:", len(X_test))
print("Total features:", len(features))

print(f"Accuracy: {accuracy * 100:.2f}%")
print(f"Balanced Accuracy: {balanced_accuracy * 100:.2f}%")

print("Model: Random Forest")
print("Version: 2.0")

print("======================================")
