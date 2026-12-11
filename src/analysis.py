"""Exploratory Data Analysis and visualization functions for 'Unemployment in India.csv'."""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
import seaborn as sns


sns.set_theme(style="whitegrid", context="notebook")
plt.rcParams["figure.dpi"] = 150
plt.rcParams["savefig.dpi"] = 150
plt.rcParams["axes.titlesize"] = 13
plt.rcParams["axes.labelsize"] = 11

RATE_COL = "Estimated Unemployment Rate (%)"
EMP_COL = "Estimated Employed"
LPR_COL = "Estimated Labour Participation Rate (%)"


def compute_summary_statistics(df: pd.DataFrame) -> dict:
    """Compute descriptive statistics and IQR outlier bounds for unemployment rate."""
    series = df[RATE_COL]
    q1 = float(series.quantile(0.25))
    q3 = float(series.quantile(0.75))
    iqr = q3 - q1
    upper_fence = q3 + 1.5 * iqr
    lower_fence = max(0.0, q1 - 1.5 * iqr)
    outliers = df[series > upper_fence]

    max_row = df.loc[series.idxmax()]
    min_row = df.loc[series.idxmin()]

    return {
        "observations": int(len(df)),
        "mean_rate": round(float(series.mean()), 2),
        "median_rate": round(float(series.median()), 2),
        "std_rate": round(float(series.std()), 2),
        "min_rate": round(float(series.min()), 2),
        "min_obs": f"{min_row['State']} - {min_row['Area']} ({min_row['Date'].strftime('%Y-%m-%d')})",
        "max_rate": round(float(series.max()), 2),
        "max_obs": f"{max_row['State']} - {max_row['Area']} ({max_row['Date'].strftime('%Y-%m-%d')})",
        "q1": round(q1, 2),
        "q3": round(q3, 2),
        "iqr": round(iqr, 2),
        "upper_iqr_fence": round(upper_fence, 2),
        "lower_iqr_fence": round(lower_fence, 2),
        "iqr_outlier_count": int(len(outliers)),
    }


def compute_period_comparison(df: pd.DataFrame) -> dict:
    """Compare Pre-COVID vs COVID-19 periods and Year-over-Year May-June overlap."""
    period_summary = (
        df.groupby("Period")[RATE_COL]
        .agg(["count", "mean", "median", "std", "min", "max"])
        .round(2)
    )

    area_period = (
        df.groupby(["Period", "Area"])[RATE_COL]
        .agg(["count", "mean", "median"])
        .round(2)
    )

    overlap = df[df["Month"].isin([5, 6])].copy()
    yoy_summary = (
        overlap.groupby(["Year", "Month_Name"])[RATE_COL]
        .agg(["count", "mean", "median"])
        .round(2)
    )

    return {
        "period_summary": period_summary,
        "area_period_summary": area_period,
        "yoy_may_jun_summary": yoy_summary,
    }


def compute_regional_tables(df: pd.DataFrame) -> dict:
    """Compute state-wise and area-wise unemployment summaries."""
    state_summary = (
        df.groupby("State")[RATE_COL]
        .agg(["count", "mean", "median", "max"])
        .sort_values("mean", ascending=False)
        .round(2)
    )
    area_summary = (
        df.groupby("Area")[[RATE_COL, EMP_COL, LPR_COL]]
        .agg(["mean", "median"])
        .round(2)
    )
    return {
        "state_summary": state_summary,
        "area_summary": area_summary,
    }


def plot_overall_trend(df: pd.DataFrame, charts_dir: Path) -> Path:
    """Save Chart 1: Overall monthly unemployment trend (May 2019 - Jun 2020)."""
    fig, ax = plt.subplots(figsize=(12, 5.5))

    monthly_all = df.groupby("Date")[RATE_COL].mean()
    monthly_area = df.groupby(["Date", "Area"])[RATE_COL].mean().unstack("Area")

    ax.plot(
        monthly_all.index,
        monthly_all.values,
        marker="o",
        linewidth=2.5,
        color="#1f4e78",
        label="Overall Mean",
    )
    if "Urban" in monthly_area.columns:
        ax.plot(
            monthly_area.index,
            monthly_area["Urban"],
            marker="s",
            linestyle="--",
            linewidth=1.8,
            color="#d95f02",
            label="Urban",
        )
    if "Rural" in monthly_area.columns:
        ax.plot(
            monthly_area.index,
            monthly_area["Rural"],
            marker="^",
            linestyle="--",
            linewidth=1.8,
            color="#1b9e77",
            label="Rural",
        )
    ax.axvline(
        pd.Timestamp("2020-03-25"),
        color="crimson",
        linestyle=":",
        linewidth=1.8,
        label="Nationwide Lockdown Start (Mar 2020)",
    )

    ax.set_title("Monthly Mean Unemployment Rate in India (May 2019 - Jun 2020)")
    ax.set_xlabel("Date")
    ax.set_ylabel("Estimated Unemployment Rate (%)")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.tick_params(axis="x", rotation=30)
    ax.legend(loc="upper left")
    fig.tight_layout()

    out_path = charts_dir / "01_overall_unemployment_trend.png"
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return out_path


def plot_state_wise_comparison(df: pd.DataFrame, charts_dir: Path) -> Path:
    """Save Chart 2: State/UT-wise mean unemployment rate ranking."""
    state_means = df.groupby("State")[RATE_COL].mean().sort_values(ascending=True)

    fig, ax = plt.subplots(figsize=(11, 9))
    colors = sns.color_palette("viridis", n_colors=len(state_means))
    bars = ax.barh(state_means.index, state_means.values, color=colors)
    ax.axvline(
        df[RATE_COL].mean(),
        color="crimson",
        linestyle="--",
        linewidth=1.5,
        label=f"Overall Mean ({df[RATE_COL].mean():.2f}%)",
    )

    for bar in bars:
        width = bar.get_width()
        ax.text(
            width + 0.3,
            bar.get_y() + bar.get_height() / 2,
            f"{width:.1f}%",
            va="center",
            fontsize=8.5,
        )

    ax.set_title("Mean Unemployment Rate by State / UT (May 2019 - Jun 2020)")
    ax.set_xlabel("Mean Estimated Unemployment Rate (%)")
    ax.set_ylabel("State / Union Territory")
    ax.set_xlim(0, state_means.max() + 4)
    ax.legend(loc="lower right")
    fig.tight_layout()

    out_path = charts_dir / "02_state_wise_unemployment.png"
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return out_path


def plot_area_comparison(df: pd.DataFrame, charts_dir: Path) -> Path:
    """Save Chart 3: Rural vs Urban unemployment rate and labour participation comparison."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    sns.boxplot(
        data=df,
        x="Area",
        y=RATE_COL,
        hue="Area",
        palette={"Rural": "#1b9e77", "Urban": "#d95f02"},
        legend=False,
        ax=axes[0],
    )
    axes[0].set_title("Unemployment Rate: Rural vs Urban")
    axes[0].set_xlabel("Area")
    axes[0].set_ylabel("Estimated Unemployment Rate (%)")

    sns.boxplot(
        data=df,
        x="Area",
        y=LPR_COL,
        hue="Area",
        palette={"Rural": "#1b9e77", "Urban": "#d95f02"},
        legend=False,
        ax=axes[1],
    )
    axes[1].set_title("Labour Participation Rate: Rural vs Urban")
    axes[1].set_xlabel("Area")
    axes[1].set_ylabel("Estimated Labour Participation Rate (%)")

    fig.tight_layout()
    out_path = charts_dir / "03_area_wise_comparison.png"
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return out_path


def plot_covid_period_comparison(df: pd.DataFrame, charts_dir: Path) -> Path:
    """Save Chart 4: Pre-COVID vs COVID-19 period comparison overall and by Area."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    period_order = [
        "Pre-COVID (May 2019 - Feb 2020)",
        "COVID-19 Period (Mar 2020 - Jun 2020)",
    ]
    sns.boxplot(
        data=df,
        x="Period",
        y=RATE_COL,
        hue="Area",
        order=period_order,
        palette={"Rural": "#1b9e77", "Urban": "#d95f02"},
        ax=axes[0],
    )
    axes[0].set_title("Pre-COVID vs COVID-19 Period by Area")
    axes[0].set_xlabel("Time Period")
    axes[0].set_ylabel("Estimated Unemployment Rate (%)")
    axes[0].tick_params(axis="x", rotation=12)
    axes[0].legend(title="Area")

    sns.barplot(
        data=df,
        x="Period",
        y=RATE_COL,
        hue="Area",
        order=period_order,
        palette={"Rural": "#1b9e77", "Urban": "#d95f02"},
        errorbar="sd",
        ax=axes[1],
    )
    axes[1].set_title("Mean Unemployment Rate (+/- SD): Pre-COVID vs COVID-19")
    axes[1].set_xlabel("Time Period")
    axes[1].set_ylabel("Mean Unemployment Rate (%)")
    axes[1].tick_params(axis="x", rotation=12)
    axes[1].legend(title="Area")

    fig.tight_layout()
    out_path = charts_dir / "04_covid_period_comparison.png"
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return out_path


def plot_monthly_patterns(df: pd.DataFrame, charts_dir: Path) -> Path:
    """Save Chart 5: Monthly profile (2019 vs 2020) and Year-over-Year May-June overlap."""
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.5))

    monthly_yr = (
        df.groupby(["Year", "Month", "Month_Name"])[RATE_COL]
        .mean()
        .reset_index()
        .sort_values(["Year", "Month"])
    )
    monthly_yr["Year_Str"] = monthly_yr["Year"].astype(str)
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    present_months = [m for m in month_order if m in monthly_yr["Month_Name"].unique()]

    sns.lineplot(
        data=monthly_yr,
        x="Month_Name",
        y=RATE_COL,
        hue="Year_Str",
        marker="o",
        linewidth=2.2,
        palette={"2019": "#4c72b0", "2020": "#dd8452"},
        ax=axes[0],
    )
    axes[0].set_xticks(range(len(present_months)))
    axes[0].set_xticklabels(present_months)
    axes[0].set_title("Monthly Mean Unemployment Rate by Year (2019 vs 2020)")
    axes[0].set_xlabel("Month")
    axes[0].set_ylabel("Mean Unemployment Rate (%)")
    axes[0].legend(title="Year")

    overlap = df[df["Month"].isin([5, 6])].copy()
    overlap["Year_Str"] = overlap["Year"].astype(str)
    sns.barplot(
        data=overlap,
        x="Month_Name",
        y=RATE_COL,
        hue="Year_Str",
        order=["May", "Jun"],
        palette={"2019": "#4c72b0", "2020": "#dd8452"},
        ax=axes[1],
    )
    axes[1].set_title("Year-over-Year Overlap: May & June (2019 vs 2020)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Mean Unemployment Rate (%)")
    axes[1].legend(title="Year")

    fig.tight_layout()
    out_path = charts_dir / "05_monthly_patterns_and_yoy.png"
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return out_path


def plot_distribution_and_outliers(df: pd.DataFrame, charts_dir: Path) -> Path:
    """Save Chart 6: Distribution (Histogram + KDE) and Boxplot of Unemployment Rate."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    sns.histplot(df[RATE_COL], bins=30, kde=True, color="#2b5c8f", ax=axes[0])
    axes[0].axvline(
        df[RATE_COL].mean(),
        color="crimson",
        linestyle="--",
        linewidth=1.6,
        label=f"Mean ({df[RATE_COL].mean():.2f}%)",
    )
    axes[0].axvline(
        df[RATE_COL].median(),
        color="darkgreen",
        linestyle=":",
        linewidth=1.8,
        label=f"Median ({df[RATE_COL].median():.2f}%)",
    )
    axes[0].set_title("Distribution of Unemployment Rate (May 2019 - Jun 2020)")
    axes[0].set_xlabel("Estimated Unemployment Rate (%)")
    axes[0].set_ylabel("Frequency (Observations)")
    axes[0].legend()

    sns.boxplot(x=df[RATE_COL], color="#6baed6", ax=axes[1])
    axes[1].set_title("Boxplot & High-Rate Observations (COVID-19 Spikes)")
    axes[1].set_xlabel("Estimated Unemployment Rate (%)")

    fig.tight_layout()
    out_path = charts_dir / "06_unemployment_distribution.png"
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return out_path


def plot_correlation_heatmap(df: pd.DataFrame, charts_dir: Path) -> Path:
    """Save Chart 7: Correlation heatmap for numeric labor-market indicators."""
    cols = [RATE_COL, EMP_COL, LPR_COL]
    short_labels = ["Unemployment\nRate (%)", "Estimated\nEmployed", "Labour Part.\nRate (%)"]

    fig, ax = plt.subplots(figsize=(7.5, 5.5))
    corr = df[cols].corr()
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        vmin=-1,
        vmax=1,
        xticklabels=short_labels,
        yticklabels=short_labels,
        ax=ax,
    )
    ax.set_title("Correlation Matrix: Labor Market Indicators (May 2019 - Jun 2020)")
    fig.tight_layout()

    out_path = charts_dir / "07_correlation_heatmap.png"
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return out_path


def generate_all_charts(df: pd.DataFrame, charts_dir: Path) -> list[Path]:
    """Generate and save all analysis charts into charts_dir."""
    plt.switch_backend("Agg")
    charts_dir.mkdir(parents=True, exist_ok=True)
    return [
        plot_overall_trend(df, charts_dir),
        plot_state_wise_comparison(df, charts_dir),
        plot_area_comparison(df, charts_dir),
        plot_covid_period_comparison(df, charts_dir),
        plot_monthly_patterns(df, charts_dir),
        plot_distribution_and_outliers(df, charts_dir),
        plot_correlation_heatmap(df, charts_dir),
    ]
