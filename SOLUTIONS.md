# Complete Solutions for `task22` Mistakes

Each mistake from `MISTAKES.md` was fixed in the final charts (`screenshots/`):

---

## Solution to Mistake 1 → Sorted Horizontal Bar Chart
- **Fixed Chart:** `screenshots/chart_2_item_type_profit.png`
- **How It Was Solved:**
  1. Switched from a 12-slice pie chart to a **sorted horizontal bar chart** so every `Item Type` is ranked cleanly from highest (`Cosmetics $92.7M`) to lowest (`Fruits $1.4M`).
  2. Used 3 meaningful colors: **Teal** for top profit drivers (≥\$70M), **Blue** for mid-tier, and **Coral** for low-profit items (<\$20M).
  3. Added direct `\$M` data labels and an insight-driven title.

![Solution 1 - Sorted Horizontal Bar](screenshots/chart_2_item_type_profit.png)

---

## Solution to Mistake 2 → Honest Zero-Based Line Chart With Clear Units & Context
- **Fixed Chart:** `screenshots/chart_1_yearly_profit_trend.png`
- **How It Was Solved:**
  1. Set the Y-axis baseline to **0** and clearly labeled units as **Total Profit (\$ Millions USD)**.
  2. Used a clean **single-color line chart** for the 2010–2017 time series.
  3. Annotated both the **2012 peak (\$87.9M)** and the fact that **2017 is partial-year data** (through Jul 23, 2017).

![Solution 2 - Clean Yearly Profit Trend](screenshots/chart_1_yearly_profit_trend.png)

---

## Solution to Mistake 3 → Clustered Horizontal Bar Chart (No Overlapping Labels)
- **Fixed Chart:** `screenshots/chart_3_channel_units_sold.png`
- **How It Was Solved:**
  1. Replaced the categorical line chart with a **clustered horizontal bar chart** (`Blue = Offline`, `Teal = Online`).
  2. Horizontal layout eliminates overlapping category names completely.
  3. Replaced heavy black gridlines with subtle light-gray dashed lines and added a clear takeaway title.

![Solution 3 - Clustered Horizontal Bar](screenshots/chart_3_channel_units_sold.png)
