import pandas as pd

fires = pd.read_csv("data/processed/fire_mp.csv", parse_dates=["acq_date"])

# One count per calendar day, including days with zero detections
daily = fires.groupby("acq_date").size()
all_days = pd.date_range("2024-03-01", "2024-05-31")
daily = daily.reindex(all_days, fill_value=0)

print("Days checked:", len(daily))
print("Days with zero detections:")
print(daily[daily == 0])

print("\nBusiest 5 days:")
print(daily.sort_values(ascending=False).head(5))

print("\nTotal detections per month:")
print(daily.groupby(daily.index.month).sum())

print("\nLast 7 days:")
print(daily.tail(7))