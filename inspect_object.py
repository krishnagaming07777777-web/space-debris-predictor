import json
from collections import Counter

with open("data/raw/stations_data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print("\nOBJECT CATEGORIES:\n")

categories = Counter(
    record.get("OBJECT_TYPE", "UNKNOWN")
    for record in data
)

for category, count in categories.items():
    print(f"{category}: {count}")

print("\nOBJECT NAMES:\n")

for record in data:
    print(
        record.get("OBJECT_NAME"),
        "| NORAD:",
        record.get("NORAD_CAT_ID"),
        "| TYPE:",
        record.get("OBJECT_TYPE", "UNKNOWN")
    )