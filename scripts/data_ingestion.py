from pathlib import Path
import pandas as pd

raw_path = Path("data/raw")

for file in raw_path.glob("*.csv"):
    print("\n" + "="*60)
    print("FILE:", file.name)

    df = pd.read_csv(file)

    print("Shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())

    print("\nDtypes:")
    print(df.dtypes)

    print("\nHead:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())