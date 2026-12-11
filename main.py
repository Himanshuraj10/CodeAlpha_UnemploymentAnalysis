"""Main entry point for the Unemployment in India Exploratory Data Analysis project."""

from pathlib import Path
import sys

from src.data_loader import DATASET_FILENAME, get_dataset_overview, load_unemployment_data
from src.data_cleaning import clean_unemployment_data
from src.analysis import (
    compute_period_comparison,
    compute_regional_tables,
    compute_summary_statistics,
    generate_all_charts,
)


def main() -> int:
    """Run data loading, cleaning, statistical analysis, and chart generation."""
    project_root = Path(__file__).resolve().parent
    data_dir = project_root / "data"
    charts_dir = project_root / "outputs" / "charts"

    print("=" * 72)
    print("UNEMPLOYMENT ANALYSIS IN INDIA - EXPLORATORY DATA ANALYSIS")
    print("=" * 72)

    try:
        raw_df = load_unemployment_data(data_dir)
    except (FileNotFoundError, ValueError) as exc:
        print(f"\n[ERROR] {exc}", file=sys.stderr)
        return 1

    overview = get_dataset_overview(raw_df)
    print("\n1. RAW DATASET OVERVIEW")
    print(
        f"  - {overview['name']}: {overview['rows']} rows x {overview['columns']} cols | "
        f"all-null rows: {overview['all_null_rows']} | duplicates: {overview['duplicate_rows']}"
    )

    df, clean_report = clean_unemployment_data(raw_df)
    print("\n2. DATA CLEANING SUMMARY")
    print(
        f"  - Clean rows: {clean_report['clean_rows']} "
        f"({clean_report['all_null_rows_removed']} completely empty rows removed)\n"
        f"  - Date range: {clean_report['date_min']} to {clean_report['date_max']} "
        f"({clean_report['unique_dates']} monthly dates)\n"
        f"  - States/UTs: {clean_report['unique_states']} | Areas: {clean_report['areas']}\n"
        f"  - Remaining nulls: {clean_report['remaining_null_values']} | "
        f"Duplicates: {clean_report['duplicate_rows']}"
    )

    stats = compute_summary_statistics(df)
    print("\n3. DESCRIPTIVE STATISTICS & OUTLIER CHECK")
    print(
        f"  - {DATASET_FILENAME}:\n"
        f"      Mean={stats['mean_rate']}%, Median={stats['median_rate']}%, Std={stats['std_rate']}%\n"
        f"      Min={stats['min_rate']}% [{stats['min_obs']}]\n"
        f"      Max={stats['max_rate']}% [{stats['max_obs']}]\n"
        f"      IQR={stats['iqr']}% (Q1={stats['q1']}%, Q3={stats['q3']}%), "
        f"Upper Fence={stats['upper_iqr_fence']}%, High-Rate Observations={stats['iqr_outlier_count']}"
    )

    period_results = compute_period_comparison(df)
    regional_results = compute_regional_tables(df)

    print("\n4. PRE-COVID VS COVID-19 PERIOD SUMMARY (May 2019 - Jun 2020)")
    print(period_results["period_summary"].to_string())

    print("\n5. AREA BY PERIOD SUMMARY (Rural vs Urban)")
    print(period_results["area_period_summary"].to_string())

    print("\n6. YEAR-OVER-YEAR OVERLAP: MAY & JUNE (2019 vs 2020)")
    print(period_results["yoy_may_jun_summary"].to_string())

    print("\n7. TOP 5 & BOTTOM 5 STATES BY MEAN UNEMPLOYMENT RATE")
    print("  Top 5 Highest:")
    print(regional_results["state_summary"].head(5).to_string())
    print("  Bottom 5 Lowest:")
    print(regional_results["state_summary"].tail(5).to_string())

    print("\n8. OVERALL AREA SUMMARY (Rural vs Urban)")
    print(regional_results["area_summary"]["Estimated Unemployment Rate (%)"].to_string())

    chart_paths = generate_all_charts(df, charts_dir)
    print("\n9. CHARTS GENERATED")
    for path in chart_paths:
        print(f"  - {path.relative_to(project_root)}")

    print("\nAnalysis complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
