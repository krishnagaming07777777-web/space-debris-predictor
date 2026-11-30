import json
import pandas as pd

with open(
    "data/raw/fengyun_debris.json",
    "r",
    encoding="utf-8"
) as file:
    data = json.load(file)

df = pd.DataFrame(data)

# Separate debris fragments from the original satellite
debris_df = df[
    df["OBJECT_NAME"].str.contains(
        "DEB",
        case=False,
        na=False
    )
]

print("\nDATASET SUMMARY")
print("----------------------")
print("Total objects:", len(df))
print("Debris fragments:", len(debris_df))
print("Original / other objects:", len(df) - len(debris_df))

print("\nNORAD ID CHECK")
print("----------------------")
print("Unique NORAD IDs:", df["NORAD_CAT_ID"].nunique())
print("Duplicate NORAD IDs:", df["NORAD_CAT_ID"].duplicated().sum())

required_columns = [
    "NORAD_CAT_ID",
    "EPOCH",
    "MEAN_MOTION",
    "ECCENTRICITY",
    "INCLINATION"
]

print("\nMISSING DATA CHECK")
print("----------------------")
print(df[required_columns].isnull().sum())

print("\nFIRST 10 DEBRIS FRAGMENTS")
print("----------------------")
print(
    debris_df[
        ["OBJECT_NAME", "NORAD_CAT_ID", "EPOCH"]
    ].head(10).to_string(index=False)
)
# Check orbital data freshness
epochs = pd.to_datetime(df["EPOCH"], utc=True)

now = pd.Timestamp.now(tz="UTC")
ages = (now - epochs).dt.total_seconds() / 86400

print("\nORBITAL DATA FRESHNESS")
print("----------------------")
print("Newest epoch:", epochs.max())
print("Oldest epoch:", epochs.min())
print(f"Average TLE age: {ages.mean():.2f} days")
print(f"Oldest TLE age: {ages.max():.2f} days")
print(f"Records older than 7 days: {(ages > 7).sum()}")