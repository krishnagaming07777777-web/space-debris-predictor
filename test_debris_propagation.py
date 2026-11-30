from src.data_fetcher import fetch_satellite_data
from src.data_cleaner import clean_satellite_data
from src.orbit_propagator import propagate_orbit

# Load and clean debris data
df = fetch_satellite_data()
clean_df = clean_satellite_data(df)

# Propagate all objects for 24 hours
orbit_df = propagate_orbit(
    clean_df,
    hours=24,
    interval_minutes=10
)

print("\nPROPAGATION TEST RESULTS")
print("------------------------------")

print("Input objects:", len(clean_df))
print("Calculated positions:", len(orbit_df))

if not orbit_df.empty:
    print(
        "Successfully propagated objects:",
        orbit_df["NORAD_CAT_ID"].nunique()
    )

    print(
        "Unique timestamps:",
        orbit_df["TIME"].nunique()
    )

    print(
        "Objects per timestamp:",
        orbit_df.groupby("TIME")["NORAD_CAT_ID"].nunique().value_counts().to_dict()
    )