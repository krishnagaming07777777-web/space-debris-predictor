import pandas as pd


def clean_satellite_data(df):
    """Clean and validate satellite orbital data."""

    if df.empty:
        print("No data available for cleaning.")
        return df

    df = df.copy()

    # Remove duplicate satellites
    if "NORAD_CAT_ID" in df.columns:
        df = df.drop_duplicates(subset="NORAD_CAT_ID")

    # Convert numerical columns
    numeric_columns = [
        "NORAD_CAT_ID",
        "MEAN_MOTION",
        "ECCENTRICITY",
        "INCLINATION",
        "RA_OF_ASC_NODE",
        "ARG_OF_PERICENTER",
        "MEAN_ANOMALY",
        "BSTAR"
    ]

    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

    # Remove records with missing essential orbital data
    required_columns = [
        "NORAD_CAT_ID",
        "MEAN_MOTION",
        "ECCENTRICITY",
        "INCLINATION"
    ]

    available_required = [
        col for col in required_columns if col in df.columns
    ]

    df = df.dropna(subset=available_required)

    # Validate basic orbital parameters
    df = df[
        (df["MEAN_MOTION"] > 0) &
        (df["ECCENTRICITY"] >= 0) &
        (df["ECCENTRICITY"] < 1) &
        (df["INCLINATION"].between(0, 180))
    ]

    df = df.reset_index(drop=True)

    print(f"Cleaning complete: {len(df)} valid objects.")

    return df