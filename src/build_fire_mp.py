import json

import pandas as pd
import shapely
from shapely import contains_xy
from shapely.geometry import shape

RAW_PATH = "data/raw/fire_archive_SV-C2_864137.csv"
BOUNDARY_PATH = "data/sample/mp_boundary.geojson"
OUTPUT_PATH = "data/processed/fire_mp_all.csv"

df = pd.read_csv(RAW_PATH)
print("Raw shape:", df.shape)
print("Missing values in total:", df.isna().sum().sum())

duplicates = df.duplicated().sum()
print("Exact duplicate rows:", duplicates)
df = df.drop_duplicates()

print("\nCount by type:")
print(df["type"].value_counts())

# Keep presumed vegetation fires and only the columns we need
fires = df[df["type"] == 0].copy()
fires["acq_date"] = pd.to_datetime(fires["acq_date"])
fires = fires[["latitude", "longitude", "acq_date", "acq_time", "confidence", "daynight"]]
print("\nType 0 rows:", len(fires))

# Clip to Madhya Pradesh using the saved boundary
with open(BOUNDARY_PATH, encoding="utf-8") as f:
    mp_shape = shape(json.load(f)["features"][0]["geometry"])
shapely.prepare(mp_shape)

inside = contains_xy(mp_shape, fires["longitude"].to_numpy(), fires["latitude"].to_numpy())
mp = fires[inside]
mp.to_csv(OUTPUT_PATH, index=False)

print("Inside Madhya Pradesh:", len(mp))
print("Date range:", mp["acq_date"].min().date(), "to", mp["acq_date"].max().date())

print("\nMP detections per year:")
print(mp.groupby(mp["acq_date"].dt.year).size())

days = mp[(mp["acq_date"] >= "2024-05-30") & (mp["acq_date"] <= "2024-05-31")]
print("\nRows on 30-31 May 2024:", len(days))
print("Saved to:", OUTPUT_PATH)