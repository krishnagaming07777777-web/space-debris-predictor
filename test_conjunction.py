from src.event_processor import group_conjunction_events
from src.data_fetcher import fetch_satellite_data
from src.data_cleaner import clean_satellite_data
from src.orbit_propagator import (
    propagate_orbit,
    refine_conjunctions
)
from src.conjunction_detector import detect_conjunctions

df = fetch_satellite_data()
clean_df = clean_satellite_data(df)

orbit_df = propagate_orbit(
    clean_df,
    hours=24,
    interval_minutes=10
)


conjunction_df = detect_conjunctions(
    orbit_df,
    threshold_km=10
)

print("\nCONJUNCTION RESULTS:")

if not conjunction_df.empty:
    print(
        conjunction_df.to_string(index=False)
    )

    print("\nCANDIDATE PAIR SUMMARY:")

    pair_summary = (
        conjunction_df
        .groupby(["NORAD_ID_1", "NORAD_ID_2"])
        .agg(
            OBJECT_1=("OBJECT_1", "first"),
            OBJECT_2=("OBJECT_2", "first"),
            OBSERVATIONS=("TIME", "count"),
            MIN_DISTANCE_KM=("MISS_DISTANCE_KM", "min")
        )
        .reset_index()
    )

    print(pair_summary.to_string(index=False))

else:
    print("No candidate close approaches found.")

print("\nREFINING CANDIDATE CLOSE APPROACHES...")

refined_df = refine_conjunctions(
    conjunction_df,
    clean_df,
    window_minutes=10,
    interval_seconds=30
)

print("\nREFINED CONJUNCTION RESULTS:")

if not refined_df.empty:
    print(refined_df.to_string(index=False))
else:
    print("No candidates could be refined.")

print("\nGROUPING CONJUNCTION EVENTS...")

events_df = group_conjunction_events(
    refined_df,
    merge_gap_minutes=10
)

print("\nFINAL CONJUNCTION EVENTS:")

if not events_df.empty:
    print(events_df.to_string(index=False))
else:
    print("No conjunction events found.")

print("\nTotal unique conjunction events:", len(events_df))