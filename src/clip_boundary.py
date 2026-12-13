import json
import unicodedata

import pandas as pd
import requests
import truststore
from shapely import contains_xy
from shapely.geometry import shape

API_URL = "https://www.geoboundaries.org/api/current/gbOpen/IND/ADM1/"
truststore.inject_into_ssl()
BOUNDARY_PATH = "data/sample/mp_boundary.geojson"
INPUT_PATH = "data/processed/fire_type0.csv"
OUTPUT_PATH = "data/processed/fire_mp.csv"


def plain(text):
    """Remove accent marks and use lowercase, so names compare reliably."""
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c)).lower()


# 1. Ask the API where the India state boundary file is
info = requests.get(API_URL, timeout=60)
info.raise_for_status()

# 2. Download that file
response = requests.get(info.json()["gjDownloadURL"], timeout=120)
response.raise_for_status()
states = response.json()["features"]

# 3. Pick Madhya Pradesh
matches = [s for s in states if "madhya pradesh" in plain(s["properties"]["shapeName"])]
if len(matches) != 1:
    print([s["properties"]["shapeName"] for s in states])
    raise SystemExit("Could not find exactly one Madhya Pradesh boundary.")

# 4. Save it locally for offline use
with open(BOUNDARY_PATH, "w", encoding="utf-8") as f:
    json.dump({"type": "FeatureCollection", "features": matches}, f)

# 5. Keep only points inside the state
mp_shape = shape(matches[0]["geometry"])
fires = pd.read_csv(INPUT_PATH)
inside = contains_xy(mp_shape, fires["longitude"].to_numpy(), fires["latitude"].to_numpy())
mp_fires = fires[inside]
mp_fires.to_csv(OUTPUT_PATH, index=False)

print("Before clipping:", len(fires))
print("Inside Madhya Pradesh:", len(mp_fires))
print("Outside:", len(fires) - len(mp_fires))
print(mp_fires[["latitude", "longitude"]].agg(["min", "max"]))