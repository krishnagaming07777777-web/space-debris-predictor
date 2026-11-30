import pandas as pd
import numpy as np
from scipy.spatial import cKDTree


def detect_conjunctions(orbit_df, threshold_km=10):

    output_columns = [
        "TIME",
        "OBJECT_1",
        "OBJECT_2",
        "NORAD_ID_1",
        "NORAD_ID_2",
        "MISS_DISTANCE_KM",
        "RELATIVE_VELOCITY_KM_S"
    ]

    if orbit_df.empty:
        print("No orbit data available.")
        return pd.DataFrame(columns=output_columns)

    required_columns = [
        "OBJECT_NAME", "NORAD_CAT_ID", "TIME",
        "X_KM", "Y_KM", "Z_KM"
    ]

    if not all(col in orbit_df.columns for col in required_columns):
        raise ValueError("Orbit data is missing required columns.")

    velocity_columns = [
        "VX_KM_S", "VY_KM_S", "VZ_KM_S"
    ]

    has_velocity = all(
        col in orbit_df.columns for col in velocity_columns
    )

    conjunctions = []

    for timestamp, group in orbit_df.groupby("TIME"):

        if group["NORAD_CAT_ID"].nunique() < 2:
            continue

        positions = group[
            ["X_KM", "Y_KM", "Z_KM"]
        ].to_numpy()

        tree = cKDTree(positions)

        pairs = tree.query_pairs(
            r=threshold_km,
            output_type="ndarray"
        )

        for i, j in pairs:

            sat1 = group.iloc[i]
            sat2 = group.iloc[j]

            distance = np.linalg.norm(
                positions[i] - positions[j]
            )

            relative_velocity = np.nan

            if has_velocity:
                velocity1 = sat1[velocity_columns].to_numpy(dtype=float)
                velocity2 = sat2[velocity_columns].to_numpy(dtype=float)

                relative_velocity = np.linalg.norm(
                    velocity1 - velocity2
                )

            conjunctions.append({
                "TIME": timestamp,
                "OBJECT_1": sat1["OBJECT_NAME"],
                "OBJECT_2": sat2["OBJECT_NAME"],
                "NORAD_ID_1": sat1["NORAD_CAT_ID"],
                "NORAD_ID_2": sat2["NORAD_CAT_ID"],
                "MISS_DISTANCE_KM": distance,
                "RELATIVE_VELOCITY_KM_S": relative_velocity
            })

    result = pd.DataFrame(
        conjunctions,
        columns=output_columns
    )

    print(
        f"Conjunction screening complete: {len(result)} events found."
    )

    return result