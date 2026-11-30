
import pandas as pd
from src.conjunction_detector import detect_conjunctions

test_data = pd.DataFrame([
    {
        "OBJECT_NAME": "OBJECT_A",
        "NORAD_CAT_ID": 10001,
        "TIME": "2026-11-30 12:00:00",
        "X_KM": 7000.0,
        "Y_KM": 0.0,
        "Z_KM": 0.0,
    },
    {
        "OBJECT_NAME": "OBJECT_B",
        "NORAD_CAT_ID": 10002,
        "TIME": "2026-11-30 12:00:00",
        "X_KM": 7005.0,
        "Y_KM": 0.0,
        "Z_KM": 0.0,
    },
])

test_data["TIME"] = pd.to_datetime(test_data["TIME"])

result = detect_conjunctions(test_data, threshold_km=10)

print("\nControlled Test Results:")
print(result)

assert len(result) == 1, "Expected exactly one close approach."
assert abs(result.iloc[0]["MISS_DISTANCE_KM"] - 5.0) < 1e-9

print("\nTEST PASSED: Expected 5 km separation detected.")
