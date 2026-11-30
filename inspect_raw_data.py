
import json

with open("data/raw/stations_data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

target_ids = {
    69180, 69049, 101512,
    101457, 68837, 100057, 100712, 100882,
    54216, 48274, 53239
}

print("\nRAW JSON RECORD INSPECTION:\n")

for record in data:
    norad_id = int(record["NORAD_CAT_ID"])

    if norad_id in target_ids:
        print(
            record["OBJECT_NAME"],
            "| NORAD:", norad_id,
            "| EPOCH:", record["EPOCH"],
            "| MEAN MOTION:", record["MEAN_MOTION"],
            "| INCLINATION:", record["INCLINATION"],
            "| RAAN:", record["RA_OF_ASC_NODE"],
            "| MEAN ANOMALY:", record["MEAN_ANOMALY"]
        )
