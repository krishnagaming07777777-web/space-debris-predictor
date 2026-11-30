
from src.data_fetcher import fetch_satellite_data
from src.data_cleaner import clean_satellite_data
from src.orbit_propagator import propagate_orbit
from src.feature_engineering import (
    calculate_altitude,
    calculate_relative_velocity,
    create_satellite_features
)

df = fetch_satellite_data()
clean_df = clean_satellite_data(df)

orbit_df = propagate_orbit(
    clean_df,
    hours=24,
    interval_minutes=10
)

altitude_df = calculate_altitude(orbit_df)
velocity_df = calculate_relative_velocity(orbit_df)
features_df = create_satellite_features(orbit_df)

print("\nAltitude Results:")
print(altitude_df[["OBJECT_NAME", "ALTITUDE_KM"]].head())

print("\nRelative Velocity Results:")
print(velocity_df.head())

print("\nMachine Learning Features:")
print(features_df.head())

print("\nTotal feature records:", len(features_df))
