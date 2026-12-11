"""Data loading utilities for the Unemployment in India analysis project."""

from pathlib import Path
import pandas as pd


DATASET_FILENAME = "Unemployment in India.csv"

REQUIRED_COLUMNS = {
    "Region",
    "Date",
    "Frequency",
    "Estimated Unemployment Rate (%)",
    "Estimated Employed",
    "Estimated Labour Participation Rate (%)",
    "Area",
}


def load_unemployment_data(data_dir: Path) -> pd.DataFrame:
    """Load and validate 'Unemployment in India.csv' from data_dir."""
    file_path = data_dir / DATASET_FILENAME
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset file not found: '{file_path}'. "
            f"Please place '{DATASET_FILENAME}' inside the 'data/' directory."
        )

    df = pd.read_csv(file_path)
    stripped_cols = {col.strip() for col in df.columns}
    missing = sorted(REQUIRED_COLUMNS - stripped_cols)
    if missing:
        raise ValueError(
            f"Dataset '{DATASET_FILENAME}' is missing required columns: {missing}. "
            f"Found columns: {list(df.columns)}"
        )
    return df


def get_dataset_overview(df: pd.DataFrame) -> dict:
    """Return a concise structural overview of the raw DataFrame."""
    return {
        "name": DATASET_FILENAME,
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": list(df.columns),
        "all_null_rows": int(df.isna().all(axis=1).sum()),
        "any_null_rows": int(df.isna().any(axis=1).sum()),
        "missing_by_column": {col: int(cnt) for col, cnt in df.isna().sum().items()},
        "duplicate_rows": int(df.duplicated().sum()),
    }
