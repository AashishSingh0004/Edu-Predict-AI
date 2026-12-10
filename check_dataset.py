
import pandas as pd
from pathlib import Path

DATA_DIR = Path("machine_learning/data")

files = [
    "datos_preprocesados.csv",
    "dataset_abandono.csv",
    "dataset.csv"
]

for filename in files:
    path = DATA_DIR / filename

    print("\n" + "=" * 60)
    print("FILE:", filename)

    if not path.exists():
        print("File not found:", path)
        continue

    try:
        df = pd.read_csv(path, sep=None, engine="python")

        print("Shape:", df.shape)
        print("Columns:", df.columns.tolist())
        print("\nFirst 5 rows:")
        print(df.head())
        print("\nMissing values:", df.isnull().sum().sum())

    except Exception as e:
        print("Error:", e)
