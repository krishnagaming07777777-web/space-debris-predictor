
import pandas as pd

# Load generated feature dataset
df = pd.read_csv(
    "data/processed/conjunction_features.csv"
)

print("\n========== FEATURE VALIDATION ==========")

# Dataset dimensions
print("\nDataset shape:", df.shape)

# Missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check physical values
print("\nInvalid miss distances:",
      (df["MISS_DISTANCE_KM"] < 0).sum())

print("Invalid relative velocities:",
      (df["RELATIVE_VELOCITY_KM_S"] < 0).sum())

print("Negative TLE ages:",
      (
          (df["TLE_AGE_1_DAYS"] < 0) |
          (df["TLE_AGE_2_DAYS"] < 0)
      ).sum())

# Quality indicators
print("\nStale TLE events:",
      df["TLE_DATA_STALE"].astype(bool).sum())

print("Missing TLE events:",
      df["TLE_DATA_MISSING"].astype(bool).sum())

print("Valid orbit-data events:",
      df["ORBIT_DATA_VALID"].astype(bool).sum())

print("\n========== VALIDATION COMPLETE ==========")
