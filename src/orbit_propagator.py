
import pandas as pd
import numpy as np
from sgp4.api import Satrec, jday
from sgp4.omm import initialize
from datetime import datetime, timedelta, timezone


def propagate_orbit(df, hours=24, interval_minutes=10):

    if df.empty:
        print("No satellite data available.")
        return pd.DataFrame()

    results = []

    # Use the same start time for every satellite
    start_time = datetime.now(timezone.utc)

    for _, satellite in df.iterrows():

        sat = Satrec()
        initialize(sat, satellite.to_dict())

        for minutes in range(
            0, hours * 60 + 1, interval_minutes
        ):

            current_time = start_time + timedelta(
                minutes=minutes
            )

            jd, fr = jday(
                current_time.year,
                current_time.month,
                current_time.day,
                current_time.hour,
                current_time.minute,
                current_time.second
                + current_time.microsecond / 1e6
            )

            error, position, velocity = sat.sgp4(jd, fr)

            if error == 0:

                results.append({
                    "OBJECT_NAME": satellite["OBJECT_NAME"],
                    "NORAD_CAT_ID": satellite["NORAD_CAT_ID"],
                    "TIME": current_time,
                    "X_KM": position[0],
                    "Y_KM": position[1],
                    "Z_KM": position[2],
                    "VX_KM_S": velocity[0],
                    "VY_KM_S": velocity[1],
                    "VZ_KM_S": velocity[2]
                })

            else:
                print(
                    f"SGP4 error {error}: "
                    f"{satellite['OBJECT_NAME']}"
                )

    orbit_df = pd.DataFrame(results)

    print(
        f"Successfully calculated {len(orbit_df)} positions."
    )

    return orbit_df

def refine_conjunctions(
    conjunction_df,
    satellite_df,
    window_minutes=10,
    interval_seconds=30
):
    """
    Refine candidate close approaches using more frequent
    SGP4 propagation.

    Returns the minimum sampled separation within the
    refinement window. This is an estimate, not an exact
    collision probability or guaranteed true TCA.
    """

    columns = [
        "OBJECT_1",
        "OBJECT_2",
        "NORAD_ID_1",
        "NORAD_ID_2",
        "SAMPLED_TIME",
        "TCA_ESTIMATE",
        "MISS_DISTANCE_KM",
        "RELATIVE_VELOCITY_KM_S",
        "REFINEMENT_INTERVAL_SECONDS",
        "ALTITUDE_1_KM",
        "ALTITUDE_2_KM"
    ]

    if conjunction_df.empty:
        return pd.DataFrame(columns=columns)

    if interval_seconds <= 0 or window_minutes <= 0:
        raise ValueError("Window and interval must be positive.")

    # Create a lookup for satellite orbital data.
    satellite_lookup = {
        int(float(row["NORAD_CAT_ID"])): row.to_dict()
        for _, row in satellite_df.iterrows()
    }

    # Initialize each satellite only once.
    satellite_records = {}

    results = []

    for _, event in conjunction_df.iterrows():

        id1 = int(float(event["NORAD_ID_1"]))
        id2 = int(float(event["NORAD_ID_2"]))

        if id1 not in satellite_lookup or id2 not in satellite_lookup:
            continue

        if id1 not in satellite_records:
            sat1 = Satrec()
            initialize(sat1, satellite_lookup[id1])
            satellite_records[id1] = sat1

        if id2 not in satellite_records:
            sat2 = Satrec()
            initialize(sat2, satellite_lookup[id2])
            satellite_records[id2] = sat2

        sat1 = satellite_records[id1]
        sat2 = satellite_records[id2]

        center_time = pd.Timestamp(event["TIME"]).to_pydatetime()

        best_distance = float("inf")
        best_time = None
        best_relative_velocity = None
        best_altitude_1 = None
        best_altitude_2 = None

        window_seconds = window_minutes * 60

        for offset in range(
            -window_seconds,
            window_seconds + 1,
            interval_seconds
        ):

            current_time = center_time + timedelta(seconds=offset)

            jd, fr = jday(
                current_time.year,
                current_time.month,
                current_time.day,
                current_time.hour,
                current_time.minute,
                current_time.second
                + current_time.microsecond / 1e6
            )

            error1, position1, velocity1 = sat1.sgp4(jd, fr)
            error2, position2, velocity2 = sat2.sgp4(jd, fr)

            if error1 != 0 or error2 != 0:
                continue

            dx = position1[0] - position2[0]
            dy = position1[1] - position2[1]
            dz = position1[2] - position2[2]

            distance = (dx**2 + dy**2 + dz**2) ** 0.5

            dvx = velocity1[0] - velocity2[0]
            dvy = velocity1[1] - velocity2[1]
            dvz = velocity1[2] - velocity2[2]

            relative_velocity = (
                dvx**2 + dvy**2 + dvz**2
            ) ** 0.5

            if distance < best_distance:
                best_distance = distance
                best_time = current_time
                best_relative_velocity = relative_velocity

                earth_radius_km = 6378.137

                best_altitude_1 = (
                    np.linalg.norm(position1) - earth_radius_km
                )

                best_altitude_2 = (
                    np.linalg.norm(position2) - earth_radius_km
                )

        if best_time is not None:
            results.append({
                "OBJECT_1": event["OBJECT_1"],
                "OBJECT_2": event["OBJECT_2"],
                "NORAD_ID_1": id1,
                "NORAD_ID_2": id2,
                "SAMPLED_TIME": center_time,
                "TCA_ESTIMATE": best_time,
                "MISS_DISTANCE_KM": best_distance,
                "RELATIVE_VELOCITY_KM_S": best_relative_velocity,
                "REFINEMENT_INTERVAL_SECONDS": interval_seconds,
                "ALTITUDE_1_KM": best_altitude_1,
                "ALTITUDE_2_KM": best_altitude_2
            })

    return pd.DataFrame(results, columns=columns)
