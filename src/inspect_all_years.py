import pandas as pd

PATH = "data/raw/fire_archive_SV-C2_864137.csv"

df = pd.read_csv(PATH)
df["acq_date"] = pd.to_datetime(df["acq_date"])

print("Shape:", df.shape)
print("Missing values in total:", df.isna().sum().sum())
print("Exact duplicate rows:", df.duplicated().sum())
print("Date range:", df["acq_date"].min().date(), "to", df["acq_date"].max().date())

print("\nCount by type:")
print(df["type"].value_counts())

veg = df[df["type"] == 0]
print("\nType 0 detections per year:")
print(veg.groupby(veg["acq_date"].dt.year).size())

check = df[(df["acq_date"] >= "2024-05-30") & (df["acq_date"] <= "2024-05-31")]
print("\nRows on 30-31 May 2024:", len(check))