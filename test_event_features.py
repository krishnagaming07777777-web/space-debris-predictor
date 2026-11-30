from src.data_fetcher import fetch_satellite_data
from src.data_cleaner import clean_satellite_data
from src.orbit_propagator import (
    propagate_orbit,
    refine_conjunctions
)
from src.conjunction_detector import detect_conjunctions
from src.event_processor import group_conjunction_events
from src.feature_engineering import create_conjunction_features

# Load and clean data
df = fetch_satellite_data()
clean_df = clean_satellite_data(df)

# Propagate orbits
orbit_df = propagate_orbit(
    clean_df,
    hours=24,
    interval_minutes=10
)

# Detect candidate conjunctions
conjunction_df = detect_conjunctions(
    orbit_df,
    threshold_km=10
)

# Refine candidate events
refined_df = refine_conjunctions(
    conjunction_df,
    clean_df,
    window_minutes=10,
    interval_seconds=30
)

# Group repeated observations
events_df = group_conjunction_events(
    refined_df,
    merge_gap_minutes=10
)

# Generate event features
features_df = create_conjunction_features(
    events_df,
    clean_df
)

print("\nCONJUNCTION FEATURES:")
print(features_df.to_string(index=False))

print("\nFEATURE COLUMNS:")
print(features_df.columns.tolist())

print("\nTotal feature records:", len(features_df))
features_df.to_csv(
    "data/processed/conjunction_features.csv",
    index=False
)

print("\nConjunction features saved successfully!")