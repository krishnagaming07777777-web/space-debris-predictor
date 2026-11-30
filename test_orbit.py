
from src.data_fetcher import fetch_satellite_data
from src.data_cleaner import clean_satellite_data
from src.orbit_propagator import propagate_orbit

df = fetch_satellite_data()
clean_df = clean_satellite_data(df)

orbit_df = propagate_orbit(
    clean_df,
    hours=24,
    interval_minutes=10
)

print("\nOrbit propagation results:")
print(orbit_df.head())

print("\nTotal calculated positions:", len(orbit_df))
print("\nTimestamp verification:")
print("Unique timestamps:", orbit_df["TIME"].nunique())

print(
    "Objects per timestamp:",
    orbit_df.groupby("TIME")["NORAD_CAT_ID"].nunique().value_counts().to_dict()
)