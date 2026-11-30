
import pandas as pd
import numpy as np


def calculate_altitude(orbit_df):
    """
    Calculate approximate geocentric altitude from
    propagated position coordinates.
    """

    if orbit_df.empty:
        return orbit_df.copy()

    df = orbit_df.copy()

    earth_radius_km = 6378.137

    df["DISTANCE_FROM_EARTH_CENTER_KM"] = np.sqrt(
        df["X_KM"]**2 +
        df["Y_KM"]**2 +
        df["Z_KM"]**2
    )

    df["ALTITUDE_KM"] = (
        df["DISTANCE_FROM_EARTH_CENTER_KM"] - earth_radius_km
    )

    return df


def calculate_relative_velocity(orbit_df):
    """
    Calculate relative velocity between objects
    at matching timestamps.
    """

    if orbit_df.empty:
       return pd.DataFrame(columns=[
    "TIME",
    "OBJECT_1",
    "OBJECT_2",
    "RELATIVE_VELOCITY_KM_S"
])

    results = []

    for timestamp, group in orbit_df.groupby("TIME"):

        if group["NORAD_CAT_ID"].nunique() < 2:
            continue

        for i in range(len(group)):
            for j in range(i + 1, len(group)):

                sat1 = group.iloc[i]
                sat2 = group.iloc[j]

                relative_velocity = np.sqrt(
                    (sat1["VX_KM_S"] - sat2["VX_KM_S"])**2 +
                    (sat1["VY_KM_S"] - sat2["VY_KM_S"])**2 +
                    (sat1["VZ_KM_S"] - sat2["VZ_KM_S"])**2
                )

                results.append({
                    "TIME": timestamp,
                    "OBJECT_1": sat1["OBJECT_NAME"],
                    "OBJECT_2": sat2["OBJECT_NAME"],
                    "RELATIVE_VELOCITY_KM_S": relative_velocity
                })

    return pd.DataFrame(results, columns=[
    "TIME",
    "OBJECT_1",
    "OBJECT_2",
    "RELATIVE_VELOCITY_KM_S"
])


def create_satellite_features(orbit_df):
    """
    Generate basic machine-learning features
    from propagated satellite positions.
    """

    if orbit_df.empty:
        return pd.DataFrame()

    df = calculate_altitude(orbit_df)

    df["TIME"] = pd.to_datetime(df["TIME"])

    df["HOUR"] = df["TIME"].dt.hour
    df["DAY_OF_YEAR"] = df["TIME"].dt.dayofyear

    return df

def create_conjunction_features(events_df, satellite_df):
    """
    Create event-level features for conjunction risk analysis.
    """

    if events_df.empty:
        return pd.DataFrame()

    df = events_df.copy()

    df["TCA_ESTIMATE"] = pd.to_datetime(
        df["TCA_ESTIMATE"],
        utc=True
    )
    # Event timing features
    df["TCA_HOUR"] = df["TCA_ESTIMATE"].dt.hour

    df["TCA_DAY_OF_YEAR"] = (
        df["TCA_ESTIMATE"].dt.dayofyear
    )

    analysis_time = pd.to_datetime(
        df["SAMPLED_TIME"],
        utc=True
    )

    df["HOURS_FROM_SAMPLE_TO_TCA"] = (
        df["TCA_ESTIMATE"] - analysis_time
    ).dt.total_seconds() / 3600
    satellite_lookup = {
        int(float(row["NORAD_CAT_ID"])): row
        for _, row in satellite_df.iterrows()
    }

    tle_age_1 = []
    tle_age_2 = []

    for _, event in df.iterrows():

        id1 = int(float(event["NORAD_ID_1"]))
        id2 = int(float(event["NORAD_ID_2"]))

        tca = event["TCA_ESTIMATE"]

        ages = []

        for satellite_id in [id1, id2]:

            if satellite_id not in satellite_lookup:
                ages.append(np.nan)
                continue

            epoch = pd.to_datetime(
                satellite_lookup[satellite_id]["EPOCH"],
                utc=True
            )

            age_days = (
                tca - epoch
            ).total_seconds() / 86400

            ages.append(
                age_days if age_days >= 0 else np.nan
            )

        tle_age_1.append(ages[0])
        tle_age_2.append(ages[1])

    df["TLE_AGE_1_DAYS"] = tle_age_1
    df["TLE_AGE_2_DAYS"] = tle_age_2

    # Combined TLE freshness features
    df["MAX_TLE_AGE_DAYS"] = df[
        ["TLE_AGE_1_DAYS", "TLE_AGE_2_DAYS"]
    ].max(axis=1)

    df["AVG_TLE_AGE_DAYS"] = df[
        ["TLE_AGE_1_DAYS", "TLE_AGE_2_DAYS"]
    ].mean(axis=1)

    # Altitude-based features
    df["AVG_ALTITUDE_KM"] = df[
        ["ALTITUDE_1_KM", "ALTITUDE_2_KM"]
    ].mean(axis=1)

    df["ALTITUDE_DIFFERENCE_KM"] = (
        df["ALTITUDE_1_KM"] - df["ALTITUDE_2_KM"]
    ).abs()
        # Data-quality indicators

    df["TLE_DATA_STALE"] = (
        df["MAX_TLE_AGE_DAYS"] > 7
    )

    df["TLE_DATA_MISSING"] = (
        df["TLE_AGE_1_DAYS"].isna() |
        df["TLE_AGE_2_DAYS"].isna()
    )

    df["ORBIT_DATA_VALID"] = (
        df["ALTITUDE_1_KM"].notna() &
        df["ALTITUDE_2_KM"].notna() &
        df["MISS_DISTANCE_KM"].notna() &
        df["RELATIVE_VELOCITY_KM_S"].notna()
    )

    # Relative velocity magnitude is already calculated
    # by the conjunction detector/refinement pipeline.

    return df
