import pandas as pd

INPUT_PATH = "data/raw/fire_archive_SV-C2_861199.csv"
OUTPUT_PATH = "data/processed/fire_type0.csv"

df = pd.read_csv(INPUT_PATH)

# Keep only presumed vegetation fires
fires = df[df["type"] == 0].copy()

# Convert date text into real dates
fires["acq_date"] = pd.to_datetime(fires["acq_date"])

# Keep only the columns needed for matching and checking
columns = ["latitude", "longitude", "acq_date", "acq_time", "confidence", "daynight"]
fires = fires[columns]

fires.to_csv(OUTPUT_PATH, index=False)

print("Original rows:", len(df))
print("Kept rows:", len(fires))
print("Removed rows:", len(df) - len(fires))

print("\nDetections per day, last 10 dates present:")
print(fires.groupby("acq_date").size().tail(10))

print("\nSaved to:", OUTPUT_PATH)