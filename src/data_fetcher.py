

import json
import pandas as pd
from pathlib import Path

DATA_FILES = [
    Path("data/raw/fengyun_debris.json")
]



def fetch_satellite_data():
    """Load and combine satellite data from local JSON files."""

    dataframes = []

    for file_path in DATA_FILES:

        if not file_path.exists():
            print(f"Data file not found: {file_path}")
            continue

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            df = pd.DataFrame(data)

            if not df.empty:
                dataframes.append(df)
                print(
                    f"Loaded {len(df)} objects from {file_path.name}"
                )

        except (json.JSONDecodeError, OSError) as error:
            print(f"Error reading {file_path}: {error}")

    if not dataframes:
        print("No satellite data available.")
        return pd.DataFrame()

    combined_df = pd.concat(dataframes, ignore_index=True)

    combined_df["NORAD_CAT_ID"] = pd.to_numeric(
        combined_df["NORAD_CAT_ID"],
        errors="coerce"
    )

    # Preserve original EPOCH while creating a sorting column.
    combined_df["_EPOCH_SORT"] = pd.to_datetime(
        combined_df["EPOCH"],
        utc=True,
        errors="coerce"
    )

    combined_df = combined_df.dropna(
        subset=["NORAD_CAT_ID"]
    )

    combined_df = combined_df.sort_values(
        "_EPOCH_SORT",
        na_position="first"
    )

    combined_df = combined_df.drop_duplicates(
        subset="NORAD_CAT_ID",
        keep="last"
    )

    combined_df = combined_df.drop(
        columns=["_EPOCH_SORT"]
    )

    combined_df = combined_df.reset_index(drop=True)

    print(
        f"\nTotal unique space objects loaded: {len(combined_df)}"
    )

    return combined_df
