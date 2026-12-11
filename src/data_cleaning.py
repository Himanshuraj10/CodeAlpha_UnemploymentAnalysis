"""Data cleaning and preprocessing utilities for 'Unemployment in India.csv'."""

import pandas as pd


def clean_unemployment_data(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Clean and preprocess 'Unemployment in India.csv'.

    Steps:
    - Drop completely empty rows (all columns NaN) and record exact count.
    - Strip leading/trailing whitespace from column names and string values.
    - Rename 'Region' -> 'State' for clarity.
    - Parse 'Date' (DD-MM-YYYY) and derive Year, Month, Month_Name, and Year_Month.
    - Convert numeric columns explicitly.
    - Label COVID-19 period: Pre-COVID (before 2020-03-01) vs COVID-19 Period (>= 2020-03-01).
    - Check for remaining nulls and duplicate rows without silently dropping valid data.
    """
    all_null_rows = int(raw_df.isna().all(axis=1).sum())
    df = raw_df.dropna(how="all").copy()

    df.columns = [col.strip() for col in df.columns]
    string_cols = df.select_dtypes(include=["object", "string"]).columns
    for col in string_cols:
        df[col] = df[col].astype("string").str.strip()

    df = df.rename(columns={"Region": "State"})

    df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y", errors="raise")
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Month_Name"] = df["Date"].dt.strftime("%b")
    df["Year_Month"] = df["Date"].dt.to_period("M").astype(str)

    numeric_cols = [
        "Estimated Unemployment Rate (%)",
        "Estimated Employed",
        "Estimated Labour Participation Rate (%)",
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="raise")

    df["Period"] = df["Date"].apply(
        lambda d: "Pre-COVID (May 2019 - Feb 2020)"
        if d < pd.Timestamp("2020-03-01")
        else "COVID-19 Period (Mar 2020 - Jun 2020)"
    )

    df = df.sort_values(["Date", "State", "Area"]).reset_index(drop=True)

    report = {
        "raw_rows": int(raw_df.shape[0]),
        "all_null_rows_removed": all_null_rows,
        "clean_rows": int(df.shape[0]),
        "duplicate_rows": int(df.duplicated().sum()),
        "remaining_null_values": int(df.isna().sum().sum()),
        "date_min": df["Date"].min().strftime("%Y-%m-%d"),
        "date_max": df["Date"].max().strftime("%Y-%m-%d"),
        "unique_dates": int(df["Date"].nunique()),
        "unique_states": int(df["State"].nunique()),
        "areas": sorted(df["Area"].dropna().unique().tolist()),
    }
    return df, report
