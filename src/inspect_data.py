import pandas as pd

FILE_PATH = "data/raw/fire_archive_SV-C2_861199.csv"

df = pd.read_csv(FILE_PATH)

print("Rows and columns:", df.shape)

print("\nData types:")
print(df.dtypes)

print("\nMissing values per column:")
print(df.isna().sum())

print("\nExact duplicate rows:", df.duplicated().sum())

print("\nDate range:", df["acq_date"].min(), "to", df["acq_date"].max())

print("\nCount by type:")
print(df["type"].value_counts())

print("\nCount by confidence:")
print(df["confidence"].value_counts())