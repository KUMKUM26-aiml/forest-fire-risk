import pandas as pd

mp = pd.read_csv("data/processed/fire_mp_all.csv", parse_dates=["acq_date"])
daily = mp.groupby("acq_date").size()
days = pd.date_range("2019-01-01", "2024-06-28")
daily = daily.reindex(days, fill_value=0)

zero = daily[daily == 0]
print("Total days:", len(daily), "| zero-detection days:", len(zero))

print("\nZero days per year and month:")
print(zero.groupby([zero.index.year, zero.index.month]).size())

print("\nMadhya Pradesh around 30 May 2024:")
print(daily["2024-05-26":"2024-06-03"])

raw = pd.read_csv("data/raw/fire_archive_SV-C2_864137.csv", usecols=["acq_date"])
raw["acq_date"] = pd.to_datetime(raw["acq_date"])
raw_daily = raw.groupby("acq_date").size()
raw_daily = raw_daily.reindex(pd.date_range("2024-05-26", "2024-06-03"), fill_value=0)

print("\nWhole download area, same dates:")
print(raw_daily)