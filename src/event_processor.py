
import pandas as pd


def group_conjunction_events(
    refined_df,
    merge_gap_minutes=10
):
    """
    Group repeated observations of the same close approach.

    Keeps the observation with the smallest refined
    miss distance for each event.
    """

    if refined_df.empty:
        return refined_df.copy()

    required_columns = [
        "OBJECT_1",
        "OBJECT_2",
        "NORAD_ID_1",
        "NORAD_ID_2",
        "SAMPLED_TIME",
        "TCA_ESTIMATE",
        "MISS_DISTANCE_KM",
        "RELATIVE_VELOCITY_KM_S"
    ]

    missing = [
        col for col in required_columns
        if col not in refined_df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    if merge_gap_minutes < 0:
        raise ValueError(
            "merge_gap_minutes cannot be negative."
        )

    df = refined_df.copy()

    df["TCA_ESTIMATE"] = pd.to_datetime(
        df["TCA_ESTIMATE"],
        utc=True
    )

    df["SAMPLED_TIME"] = pd.to_datetime(
        df["SAMPLED_TIME"],
        utc=True
    )

    df["PAIR_ID_1"] = df[
        ["NORAD_ID_1", "NORAD_ID_2"]
    ].min(axis=1)

    df["PAIR_ID_2"] = df[
        ["NORAD_ID_1", "NORAD_ID_2"]
    ].max(axis=1)

    events = []

    for _, pair_group in df.groupby(
        ["PAIR_ID_1", "PAIR_ID_2"]
    ):

        pair_group = pair_group.sort_values(
            "TCA_ESTIMATE"
        )

        current_event = []

        for _, row in pair_group.iterrows():

            if not current_event:
                current_event.append(row)
                continue

            previous_tca = current_event[-1][
                "TCA_ESTIMATE"
            ]

            time_gap = (
                row["TCA_ESTIMATE"] - previous_tca
            ).total_seconds() / 60

            if time_gap <= merge_gap_minutes:
                current_event.append(row)

            else:
                event_df = pd.DataFrame(current_event)

                best = event_df.loc[
                    event_df["MISS_DISTANCE_KM"].idxmin()
                ]

                events.append(best)
                current_event = [row]

        if current_event:
            event_df = pd.DataFrame(current_event)

            best = event_df.loc[
                event_df["MISS_DISTANCE_KM"].idxmin()
            ]

            events.append(best)

    result = pd.DataFrame(events)

    result = result.drop(
        columns=["PAIR_ID_1", "PAIR_ID_2"],
        errors="ignore"
    )

    result = result.sort_values(
        "TCA_ESTIMATE"
    ).reset_index(drop=True)

    result.insert(
        0,
        "EVENT_ID",
        [
            f"EVENT-{i:03d}"
            for i in range(1, len(result) + 1)
        ]
    )

    return result

