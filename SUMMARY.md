# Complete Summary — Europe Sales Records (`sales.ipynb`)

## 1. Dataset Profile
- **Source:** `Europe Sales Records.csv` analyzed in `sales.ipynb`
- **Rows & Columns:** **1,330 orders**, **14 columns**
- **Missing Values:** **0** across all 14 columns
- **Time Period:** `Order Date` from **Jan 1, 2010 to Jul 23, 2017** (2,760 days)
- **Columns:**
  - Categorical: `Region` (Europe), `Country`, `Item Type` (12 categories), `Sales Channel` (`Online`, `Offline`), `Order Priority`
  - Dates & ID: `Order Date`, `Ship Date`, `Order ID`
  - Measures: `Units Sold`, `Unit Price`, `Unit Cost`, `Total Revenue`, `Total Cost`, `Total Profit`

---

## 2. Key Metrics (Per Order Summary from `data.describe()`)
| Metric | Mean | Min | Median (50%) | Max |
| :--- | :---: | :---: | :---: | :---: |
| **Units Sold** | 4,949.11 | 2 | 4,958 | 9,999 |
| **Unit Price** | \$264.89 | \$9.33 | \$154.06 | \$668.27 |
| **Unit Cost** | \$187.25 | \$6.92 | \$97.44 | \$524.96 |
| **Total Revenue** | \$1,280,919 | \$503.82 | \$761,305 | \$6,672,676 |
| **Total Cost** | \$903,719 | \$373.68 | \$433,223 | \$5,248,025 |
| **Total Profit** | \$377,200 | \$130.14 | \$273,595 | \$1,700,449 |

---

## 3. Storyboard Flow
1. **KPI Banner:** 1,330 Orders | Avg Revenue \$1.28M | Avg Profit \$377.2K (~29.4% margin) | Jan 2010 – Jul 2017.
2. **Act 1 (Annual Profit Trend):** Show the 2012 peak (\$87.9M) and clearly annotate that 2017 is partial-year data (`chart_1_yearly_profit_trend.png`).
3. **Act 2 (Category Profit Drivers):** Rank all 12 Item Types so Cosmetics (\$92.7M), Office Supplies (\$78.0M), and Household (\$73.0M) stand out (`chart_2_item_type_profit.png`).
4. **Act 3 (Channel Strategy):** Compare Online vs. Offline units sold (`chart_3_channel_units_sold.png`) and multi-year stability (`chart_4_top_vs_bottom_trends.png`).
5. **Action Plan:** Double down on high-margin Cosmetics & Household, grow Online adoption for Office Supplies, and always flag partial-year endpoints.

---

## 4. Interview Q&A Quick Prep
1. **Importance of data visualization:** Turns raw tables into clear visual patterns so stakeholders can spot trends and act quickly.
2. **Pie vs. bar chart:** Use bar charts for >3–4 categories or close values (length is easier to judge than angles); reserve pie charts for simple 2–4 part-to-whole splits.
3. **Making visuals engaging:** Use insight-driven titles, a 2–3 color palette, callout annotations, and a logical story flow.
4. **Data storytelling:** Combining data, visuals, and narrative to explain *what* happened, *why*, and *what to do next*.
5. **Avoiding misleading visuals:** Start bar axes at zero, state units/timeframes clearly, avoid 3D distortion, and annotate partial periods (like 2017 here).
6. **Dashboard best practices:** KPIs at top, top-left to bottom-right flow, minimal clutter/gridlines, and every visual tied to a business question.
7. **Tools used:** Tableau Public / Power BI Desktop for dashboards, plus Python (`matplotlib`, `pandas`) in `sales.ipynb` for profiling and reproducible visuals.
