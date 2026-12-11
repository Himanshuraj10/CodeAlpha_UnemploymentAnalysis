# Project Report: Exploratory Data Analysis of Unemployment in India (May 2019 – June 2020)

## 1. Executive Summary

This report summarizes the data cleaning, exploratory analysis, and key observations from analyzing `Unemployment in India.csv`. Across 740 cleaned Rural and Urban observations spanning May 2019 to June 2020, unemployment remained relatively stable around 9–10% prior to March 2020, surged sharply during March–May 2020 (reaching a peak of 76.74% in Puducherry – Urban in April 2020), and eased toward 11.90% in June 2020.

## 2. Data Quality & Preprocessing

- **Raw Dataset:** 768 rows × 7 columns (`Region`, ` Date`, ` Frequency`, ` Estimated Unemployment Rate (%)`, ` Estimated Employed`, ` Estimated Labour Participation Rate (%)`, `Area`).
- **Missing & Empty Rows:** 28 rows were completely blank (all 7 columns `NaN`). Removing only completely empty rows yielded **740 valid rows** with 0 remaining nulls and 0 duplicate records.
- **Formatting:** Leading whitespace in column names and string values (e.g., `' 31-05-2019'`) was stripped, `Region` was renamed to `State`, and `Date` was parsed as `DD-MM-YYYY`.
- **Coverage:** 28 States/UTs across `Urban` (381 rows) and `Rural` (359 rows) from `2019-05-31` to `2020-06-30` (14 monthly dates).

## 3. Statistical & Outlier Analysis

- **Overall Distribution (n = 740):** Mean = **11.79%**, Median = **8.35%**, Std = **10.72%**, Min = **0.0%** (Puducherry – Rural, `2019-05-31`), Max = **76.74%** (Puducherry – Urban, `2020-04-30`).
- **IQR Outlier Check:** `Q1 = 4.66%`, `Q3 = 15.89%`, `IQR = 11.23%`, upper IQR fence = **32.73%**. **35 observations** exceeded the upper IQR fence.
- **Handling of Outliers:** High-rate observations were **retained** rather than removed because they represent genuine April–May 2020 spikes rather than data-entry errors.

## 4. COVID-19 Period & Area Observations

- **Pre-COVID (May 2019 – Feb 2020, n = 536):** Mean = **9.51%**, Median = **7.12%**, Max = **34.69%**.
  - Rural (n = 260): Mean = **8.09%**, Median = **5.79%**.
  - Urban (n = 276): Mean = **10.84%**, Median = **7.88%**.
- **COVID-19 Period (Mar 2020 – Jun 2020, n = 204):** Mean = **17.77%**, Median = **14.52%**, Max = **76.74%**.
  - Rural (n = 99): Mean = **16.18%**, Median = **12.50%**.
  - Urban (n = 105): Mean = **19.28%**, Median = **15.22%**.
- **Year-over-Year Overlap (May & June):**
  - May 2019 mean **8.87%** (median **6.87%**) vs. May 2020 mean **24.88%** (median **20.54%**).
  - June 2019 mean **9.30%** (median **7.57%**) vs. June 2020 mean **11.90%** (median **10.34%**).

*Note: These temporal comparisons document observed associations coinciding with pandemic restrictions; they do not constitute causal econometric proof.*

## 5. State-Level Patterns

- **Top 5 States (Mean, May 2019–Jun 2020):** Tripura (28.35%), Haryana (26.28%), Jharkhand (20.58%), Bihar (18.92%), Himachal Pradesh (18.54%).
- **Bottom 5 States (Mean, May 2019–Jun 2020):** Meghalaya (4.80%), Odisha (5.66%), Assam (6.43%), Uttarakhand (6.58%), Gujarat (6.66%).

## 6. Limitations

1. **Seasonality:** 14 months (May 2019–Jun 2020) are insufficient to isolate recurring multi-year seasonal cycles.
2. **Causal Inference:** Observational monthly averages cannot separate lockdown effects from concurrent economic shocks.
3. **Survey Scope:** Figures are estimated survey rates with slight month-to-month variation in state/area row counts.
