# Data Visualization Mistakes (`task22` — Europe Sales Records)

Below are three common mistakes (including issues seen in exploratory notebooks like `sales.ipynb`), with screenshots in `mistakes_screenshots/`.

---

## Mistake 1: 12-Slice Cluttered Pie Chart
- **Screenshot:** `mistakes_screenshots/mistake_1_cluttered_pie.png`
- **What Went Wrong:** Plotting all 12 `Item Type` categories in a pie chart forces viewers to compare angles across many similar slices (`Clothes`, `Cereal`, `Baby Food`, `Meat`), making ranking difficult.

![Mistake 1 - 12-Slice Pie Chart](mistakes_screenshots/mistake_1_cluttered_pie.png)

---

## Mistake 2: Truncated Y-Axis, Rainbow Colors & Unclear Units (`"10 core"`)
- **Screenshot:** `mistakes_screenshots/mistake_2_truncated_axis_unclear_units.png`
- **What Went Wrong:**
  - The Y-axis starts at **35** instead of **0**, making **2017** look tiny compared to **2012**.
  - 8 unrelated rainbow colors add noise with zero meaning.
  - The Y-axis label `"Total Profit in 10 core"` (a typo from `sales.ipynb`) lacks currency (`USD`) and confuses readers, and **2017** is not labeled as a partial year.

![Mistake 2 - Truncated Y-Axis and Unclear Units](mistakes_screenshots/mistake_2_truncated_axis_unclear_units.png)

---

## Mistake 3: Overlapping Labels, Heavy Gridlines & Wrong Chart Type
- **Screenshot:** `mistakes_screenshots/mistake_3_overlapping_labels_wrong_chart.png`
- **What Went Wrong:**
  - Used a **line chart** across discrete `Item Type` categories (lines imply continuous time/progression).
  - Horizontal category names collide and overlap, heavy black gridlines clutter the plot, and the title `"Units"` gives no timeframe or takeaway.

![Mistake 3 - Overlapping Labels and Wrong Chart Type](mistakes_screenshots/mistake_3_overlapping_labels_wrong_chart.png)
