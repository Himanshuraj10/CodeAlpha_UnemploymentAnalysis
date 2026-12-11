# Unemployment Analysis in India (May 2019 – June 2020)

## Project Overview

This project performs Exploratory Data Analysis (EDA) on `Unemployment in India.csv` using Python, Pandas, NumPy, Matplotlib, and Seaborn. It examines overall unemployment trends, state-level regional differences, Rural vs. Urban disparities, changes observed during the COVID-19 period compared to pre-COVID months, and dataset limitations.

## Objectives

- Load, validate, and clean `Unemployment in India.csv` without silently dropping valid observations.
- Analyze overall unemployment rate distributions and identify high-rate observations (outliers).
- Compare unemployment trends across States/Union Territories and between Rural and Urban areas.
- Compare the COVID-19 period (March–June 2020) against the pre-COVID baseline (May 2019–February 2020), including Year-over-Year May–June comparisons.
- Evaluate whether the dataset supports multi-year seasonal analysis and clearly document limitations.
- Generate readable, publication-ready charts and an executable Jupyter Notebook.

## Dataset Description

The project uses the original `Unemployment in India.csv` file from the Kaggle **Unemployment in India** dataset, preserved untouched inside `data/`:

- **File:** `data/Unemployment in India.csv`
- **Raw shape:** 768 rows × 7 columns (28 completely empty rows removed during cleaning → **740 valid rows**).
- **Time coverage:** May 2019 – June 2020 (`2019-05-31` to `2020-06-30`, 14 unique monthly dates).
- **Granularity:** 28 States/Union Territories split by `Area` (`Urban`: 381 rows, `Rural`: 359 rows).
- **Columns:** `Region`, `Date`, `Frequency`, `Estimated Unemployment Rate (%)`, `Estimated Employed`, `Estimated Labour Participation Rate (%)`, `Area`.

## Technologies Used

- **Python** (3.x)
- **Pandas** — data loading, cleaning, grouping, and time-series handling
- **NumPy** — numerical operations
- **Matplotlib & Seaborn** — statistical and time-series visualizations
- **Jupyter Notebook** — interactive EDA walkthrough

## Project Structure

```text
CodeAlpha_UnemploymentAnalysis/
├── data/
│   └── Unemployment in India.csv
├── notebooks/
│   └── unemployment_analysis.ipynb
├── outputs/
│   └── charts/
│       ├── 01_overall_unemployment_trend.png
│       ├── 02_state_wise_unemployment.png
│       ├── 03_area_wise_comparison.png
│       ├── 04_covid_period_comparison.png
│       ├── 05_monthly_patterns_and_yoy.png
│       ├── 06_unemployment_distribution.png
│       └── 07_correlation_heatmap.png
├── src/
│   ├── data_loader.py
│   ├── data_cleaning.py
│   └── analysis.py
├── main.py
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
└── .gitignore
```

## Installation (Windows PowerShell)

Clone the repository, navigate into the `CodeAlpha_UnemploymentAnalysis` folder, create a virtual environment, activate it, and install dependencies:

```powershell
git clone https://github.com/Himanshuraj10/CodeAlpha_UnemploymentAnalysis.git
cd CodeAlpha_UnemploymentAnalysis
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Execution (Windows PowerShell)

Run the complete analysis pipeline and generate all charts:

```powershell
python main.py
```

To open and run the interactive Jupyter Notebook:

```powershell
jupyter notebook notebooks/unemployment_analysis.ipynb
```

## Analysis Performed

- **Data Cleaning:** Removed 28 completely blank rows, stripped leading/trailing whitespace from headers and string values, parsed `DD-MM-YYYY` dates, and derived `Year`, `Month`, `Month_Name`, `Year_Month`, and `Period` columns.
- **Descriptive Statistics & Outliers:** Computed mean, median, standard deviation, min/max observations, and IQR fences (`Q3 + 1.5 * IQR`), retaining high-rate observations because they reflect genuine April–May 2020 spikes.
- **Regional & Area Analysis:** Ranked all 28 States/UTs by mean unemployment rate and compared `Rural` vs. `Urban` areas.
- **COVID-19 Period Comparison:** Compared Pre-COVID (May 2019 – Feb 2020) vs. COVID-19 Period (Mar 2020 – Jun 2020) overall and by Area, plus Year-over-Year May–June (2019 vs. 2020).

## Visualizations

All charts are saved in `outputs/charts/`:

1. `01_overall_unemployment_trend.png` — Monthly mean unemployment trend (Overall, Urban, and Rural) from May 2019 to June 2020.
2. `02_state_wise_unemployment.png` — Horizontal bar ranking of all 28 States/UTs by mean unemployment rate.
3. `03_area_wise_comparison.png` — Rural vs. Urban unemployment rate and labour participation rate distributions.
4. `04_covid_period_comparison.png` — Pre-COVID vs. COVID-19 period comparison by Area (boxplots and mean ± SD).
5. `05_monthly_patterns_and_yoy.png` — Monthly profile (2019 vs. 2020) and Year-over-Year May–June comparison.
6. `06_unemployment_distribution.png` — Right-skewed distribution (histogram + KDE) and boxplot of unemployment rates.
7. `07_correlation_heatmap.png` — Correlation matrix for Unemployment Rate, Estimated Employed, and Labour Participation Rate.

## Key Findings (Observed from Execution)

- **Overall Summary (n = 740):** Mean unemployment rate was **11.79%** (median **8.35%**, std **10.72%**), ranging from **0.0%** (Puducherry – Rural, May 2019) to **76.74%** (Puducherry – Urban, April 2020).
- **Pre-COVID vs. COVID-19 Period:** Mean unemployment rose from **9.51%** (median **7.12%**) in May 2019–Feb 2020 to **17.77%** (median **14.52%**) in Mar–Jun 2020.
- **Rural vs. Urban:** Overall mean unemployment was **10.32%** (median **6.76%**) in Rural areas vs. **13.17%** (median **9.97%**) in Urban areas. During Mar–Jun 2020, Rural mean reached **16.18%** and Urban mean reached **19.28%**.
- **Year-over-Year Overlap (May & June):** Mean unemployment in May jumped from **8.87%** (2019) to **24.88%** (2020), and in June from **9.30%** (2019) to **11.90%** (2020).
- **Regional Differences:** Highest mean rates were observed in **Tripura (28.35%)**, **Haryana (26.28%)**, **Jharkhand (20.58%)**, **Bihar (18.92%)**, and **Himachal Pradesh (18.54%)**; lowest were **Meghalaya (4.80%)**, **Odisha (5.66%)**, **Assam (6.43%)**, **Uttarakhand (6.58%)**, and **Gujarat (6.66%)**.

## Limitations

- **Insufficient Coverage for Multi-Year Seasonality:** With 14 monthly dates (May 2019 – Jun 2020), the dataset cannot establish recurring annual seasonal patterns.
- **Observational vs. Causal:** The sharp increase in March–May 2020 coincides with nationwide COVID-19 restrictions, but observational EDA alone does not isolate causal effects from other macroeconomic factors.
- **Survey Estimates:** Values represent estimated survey rates rather than full census counts, and state-level row counts vary slightly by month.

## Conclusion

`Unemployment in India.csv` shows a relatively stable 9–10% mean unemployment rate from May 2019 through February 2020, followed by a sharp spike in April–May 2020 (peaking at 76.74% in Puducherry – Urban) and a partial easing in June 2020, alongside pronounced differences across states and between Rural and Urban areas.
