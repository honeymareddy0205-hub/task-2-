import base64
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NB_PATH = os.path.join(BASE_DIR, "sales.ipynb")
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
MISTAKES_DIR = os.path.join(BASE_DIR, "mistakes_screenshots")
DATA_PHOTOS_DIR = os.path.join(BASE_DIR, "data_photos")

for d in (SCREENSHOTS_DIR, MISTAKES_DIR, DATA_PHOTOS_DIR):
    os.makedirs(d, exist_ok=True)

BLUE = "#2B5C8F"
TEAL = "#1B9E77"
CORAL = "#D95F02"
GRAY = "#6B7280"
LIGHT_GRAY = "#E5E7EB"
DARK = "#111827"

plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial"]
plt.rcParams["axes.edgecolor"] = "#D1D5DB"
plt.rcParams["axes.linewidth"] = 0.8
plt.rcParams["text.parse_math"] = False

# Exact verified data from sales.ipynb Cell 15 (Total Profit by Item Type & Year, USD)
PROFIT_BY_ITEM_YEAR = {
    "Baby Food":       [6891087.82, 5452804.38, 10612468.88, 6892429.86, 9764778.90, 7495580.98, 4626874.62, 2204971.72],
    "Beverages":       [1220884.92, 1080540.00, 1229372.64, 1196079.48, 946177.20, 1339697.34, 1321171.56, 1267739.64],
    "Cereal":          [7579583.22, 6867496.80, 5220165.75, 6606776.43, 5118198.66, 5386892.13, 3984866.79, 491054.37],
    "Clothes":         [5188315.68, 4971520.80, 8429516.64, 3284089.92, 7592594.40, 3990729.60, 8196932.16, 1777615.20],
    "Cosmetics":       [10188955.87, 15645865.82, 22534769.09, 5769528.21, 12261834.01, 8170499.04, 7318536.04, 10833318.09],
    "Fruits":          [181236.82, 228142.65, 135396.21, 198571.95, 179311.23, 145501.34, 258472.50, 99296.82],
    "Household":       [8320806.11, 7461827.52, 10834598.75, 7423709.62, 11429237.99, 11441004.82, 10550371.80, 5500910.16],
    "Meat":            [4894375.20, 4131270.00, 5445268.40, 3511107.60, 3326122.80, 3817642.40, 2882422.40, 2500898.40],
    "Office Supplies": [7905396.25, 11346718.75, 10144061.25, 7921935.00, 10959383.75, 14627072.50, 8440065.00, 6632543.75],
    "Personal Care":   [2175208.00, 2051361.48, 1845368.28, 1642081.56, 2789904.74, 1360131.50, 1532744.78, 648828.46],
    "Snacks":          [4242637.02, 2643687.30, 4602149.82, 4926428.16, 2185363.62, 1659272.88, 2679032.04, 4088851.56],
    "Vegetables":      [2633972.99, 7163424.23, 6850930.73, 4015257.39, 4878307.62, 2300015.29, 5980431.16, 2953663.31],
}
YEARS = [2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017]

# Exact verified data from sales.ipynb Cell 22 (Units Sold by Item Type & Sales Channel)
CHANNEL_UNITS = {
    "Baby Food":       (334927, 227779),
    "Beverages":       (291836, 321297),
    "Cereal":          (211326, 254359),
    "Clothes":         (298383, 293002),
    "Cosmetics":       (256198, 277093),
    "Fruits":          (288877, 302795),
    "Household":       (190554, 249695),
    "Meat":            (282173, 251203),
    "Office Supplies": (358036, 259605),
    "Personal Care":   (296688, 263792),
    "Snacks":          (231597, 258563),
    "Vegetables":      (285566, 296978),
}


def clean_axes(ax, axis="y"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis=axis, color=LIGHT_GRAY, linestyle="--", linewidth=0.6, alpha=0.85)
    ax.set_axisbelow(True)


def make_chart1_yearly_profit(out_path):
    yearly_totals = [sum(PROFIT_BY_ITEM_YEAR[item][i] for item in PROFIT_BY_ITEM_YEAR) / 1e6 for i in range(len(YEARS))]
    fig, ax = plt.subplots(figsize=(10, 5.0), dpi=160)
    ax.plot(YEARS, yearly_totals, marker="o", color=BLUE, linewidth=2.4, markersize=7)
    clean_axes(ax, "y")

    for y, val in zip(YEARS, yearly_totals):
        ax.text(y, val + 2.5, f"${val:.1f}M", ha="center", va="bottom", fontsize=9, fontweight="bold", color=DARK)

    # Highlight 2012 peak and 2017 partial year note
    ax.scatter([2012], [yearly_totals[2]], color=TEAL, s=90, zorder=5)
    ax.annotate(
        f"Peak Year: 2012 (${yearly_totals[2]:.1f}M)\nDriven by Cosmetics ($22.5M)",
        xy=(2012, yearly_totals[2]),
        xytext=(2012.4, yearly_totals[2] + 6),
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
        fontsize=8.8,
        fontweight="bold",
        color=DARK,
        bbox=dict(boxstyle="round,pad=0.3", fc="#ECFDF5", ec=TEAL, lw=0.8),
    )
    ax.annotate(
        "2017 is partial year\n(through Jul 23, 2017)",
        xy=(2017, yearly_totals[-1]),
        xytext=(2015.1, yearly_totals[-1] - 12),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
        fontsize=8.5,
        color=DARK,
        bbox=dict(boxstyle="round,pad=0.3", fc="#FFF7ED", ec=CORAL, lw=0.8),
    )

    ax.set_ylim(0, 105)
    ax.set_ylabel("Total Profit ($ Millions USD)", fontsize=9.5, color=DARK)
    fig.suptitle(
        "Europe Profit Peaked at $87.9M in 2012; 2017 Reflects Partial-Year Data",
        fontsize=12.5,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Annual Total Profit (USD), Europe Sales Records (Jan 2010 – Jul 2017)  |  1,330 Orders",
        fontsize=9,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart2_item_profit(out_path):
    totals = {k: sum(v) / 1e6 for k, v in PROFIT_BY_ITEM_YEAR.items()}
    items = sorted(totals.keys(), key=lambda k: totals[k])
    vals = [totals[k] for k in items]
    colors = [TEAL if v >= 70 else (BLUE if v >= 20 else CORAL) for v in vals]

    fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=160)
    ax.barh(items, vals, color=colors, height=0.65)
    clean_axes(ax, "x")
    for i, v in enumerate(vals):
        ax.text(v + 1.2, i, f"${v:.1f}M", va="center", fontsize=8.8, fontweight="bold" if v > 70 or v < 10 else "normal", color=DARK)

    ax.set_xlim(0, 108)
    ax.set_xlabel("Total Profit ($ Millions USD)", fontsize=9.5, color=DARK)
    fig.suptitle(
        "Cosmetics, Household, and Office Supplies Drive Half of All European Profit",
        fontsize=12.5,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.97,
    )
    ax.set_title(
        "Total Profit by Item Type (USD), 2010–2017  |  Top 3 items earn $243.7M; Fruits ($1.4M) & Beverages ($9.6M) trail.",
        fontsize=8.8,
        color=GRAY,
        loc="left",
        pad=10,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart3_channel_units(out_path):
    items = sorted(CHANNEL_UNITS.keys(), key=lambda k: CHANNEL_UNITS[k][0] + CHANNEL_UNITS[k][1])
    offline = [CHANNEL_UNITS[k][0] / 1000.0 for k in items]
    online = [CHANNEL_UNITS[k][1] / 1000.0 for k in items]

    fig, ax = plt.subplots(figsize=(10.5, 6.0), dpi=160)
    y = list(range(len(items)))
    h = 0.36
    ax.barh([i + h / 2 for i in y], online, height=h, color=TEAL, label="Online Units (K)")
    ax.barh([i - h / 2 for i in y], offline, height=h, color=BLUE, label="Offline Units (K)")
    clean_axes(ax, "x")

    ax.set_yticks(y)
    ax.set_yticklabels(items, fontsize=9, color=DARK)
    ax.set_xlabel("Units Sold (Thousands)", fontsize=9.5, color=DARK)
    ax.legend(frameon=False, loc="lower right", fontsize=9.5)

    fig.suptitle(
        "Online Leads in 7 of 12 Categories, While Office Supplies & Baby Food Stay Offline",
        fontsize=12,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.97,
    )
    ax.set_title(
        "Units Sold by Item Type & Sales Channel (2010–2017)  |  Office Supplies leads Offline (358K); Beverages leads Online (321K).",
        fontsize=8.7,
        color=GRAY,
        loc="left",
        pad=10,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart4_top_items_trend(out_path):
    top3 = ["Cosmetics", "Office Supplies", "Household"]
    bottom2 = ["Fruits", "Beverages"]
    fig, ax = plt.subplots(figsize=(10.5, 5.2), dpi=160)
    for item, col in zip(top3, [TEAL, BLUE, "#6366F1"]):
        vals = [v / 1e6 for v in PROFIT_BY_ITEM_YEAR[item]]
        ax.plot(YEARS, vals, marker="o", linewidth=2.2, label=item, color=col)
    for item, col in zip(bottom2, [CORAL, GRAY]):
        vals = [v / 1e6 for v in PROFIT_BY_ITEM_YEAR[item]]
        ax.plot(YEARS, vals, marker="s", linestyle="--", linewidth=1.8, label=item, color=col)

    clean_axes(ax, "y")
    ax.set_ylabel("Total Profit ($ Millions USD)", fontsize=9.5, color=DARK)
    ax.legend(frameon=False, loc="upper right", ncol=2, fontsize=9)

    fig.suptitle(
        "Cosmetics Spiked to $22.5M in 2012, While Household Stayed Consistently Strong",
        fontsize=12,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Yearly Profit Trajectory: Top 3 vs. Bottom 2 Item Types (USD), 2010–2017",
        fontsize=9,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_mistake_screenshots():
    # Mistake 1: 12-slice cluttered pie chart of Item Type Profit
    items = list(PROFIT_BY_ITEM_YEAR.keys())
    vals = [sum(PROFIT_BY_ITEM_YEAR[k]) for k in items]
    fig, ax = plt.subplots(figsize=(8, 6), dpi=150)
    ax.pie(vals, labels=items, autopct="%1.1f%%", startangle=90)
    ax.set_title("MISTAKE 1: 12-Slice Pie Chart for Item Type Profit\nCrowded slices & impossible to compare mid-tier items accurately", fontsize=11, fontweight="bold", color="#991B1B")
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_1_cluttered_pie.png"), dpi=150)
    plt.close(fig)

    # Mistake 2: Truncated Y-Axis + Rainbow Colors + Confusing Unit Label ("10 core")
    yearly = [sum(PROFIT_BY_ITEM_YEAR[k][i] for k in PROFIT_BY_ITEM_YEAR) / 1e6 for i in range(len(YEARS))]
    fig, ax = plt.subplots(figsize=(8.5, 5), dpi=150)
    ax.bar([str(y) for y in YEARS], yearly, color=["red", "orange", "yellow", "green", "blue", "indigo", "violet", "pink"])
    ax.set_ylim(35, 92)  # Truncated Y-axis!
    ax.set_ylabel("Total Profit in 10 core")
    ax.set_title("MISTAKE 2: Truncated Y-Axis, Rainbow Bars & Unclear Units ('10 core')\n2017 looks tiny compared to 2012 because Y-axis starts at 35", fontsize=10.2, fontweight="bold", color="#991B1B")
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_2_truncated_axis_unclear_units.png"), dpi=150)
    plt.close(fig)

    # Mistake 3: Heavy gridlines & zero context
    off = [CHANNEL_UNITS[k][0] for k in CHANNEL_UNITS]
    onl = [CHANNEL_UNITS[k][1] for k in CHANNEL_UNITS]
    fig, ax = plt.subplots(figsize=(8.5, 5), dpi=150)
    x = list(range(len(CHANNEL_UNITS)))
    ax.plot(x, off, color="red", linewidth=3, label="Offline")
    ax.plot(x, onl, color="lime", linewidth=3, label="Online")
    ax.grid(True, color="black", linewidth=1.3)
    ax.set_xticks(x)
    ax.set_xticklabels(list(CHANNEL_UNITS.keys()))  # Overlapping x labels!
    ax.set_title("Units")
    ax.legend()
    ax.text(0.5, 0.85, "MISTAKE 3: Overlapping Labels, Line Chart on Categories & Heavy Grid\nCategories aren't continuous time; x-labels collide", transform=ax.transAxes, ha="center", fontsize=9, color="#991B1B", bbox=dict(fc="#FEE2E2", ec="#991B1B"))
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_3_overlapping_labels_wrong_chart.png"), dpi=150)
    plt.close(fig)


def make_data_photos():
    # Photo 1: Dataset Profile & KPI Snapshot Card from sales.ipynb
    fig, ax = plt.subplots(figsize=(10.5, 5.2), dpi=160)
    ax.axis("off")
    ax.text(0.02, 0.92, "Europe Sales Records (sales.ipynb) — Dataset Profile & KPI Snapshot", fontsize=13.5, fontweight="bold", color=DARK)
    ax.text(0.02, 0.85, "1,330 Rows  |  14 Columns  |  0 Missing Values  |  Jan 1, 2010 – Jul 23, 2017 (2,760 Days)", fontsize=10, color=GRAY)

    kpis = [
        ("Avg Revenue/Order", "$1.28M", BLUE),
        ("Avg Profit/Order", "$377.2K", TEAL),
        ("Avg Units/Order", "4,949", BLUE),
        ("Avg Unit Price", "$264.89", GRAY),
        ("Avg Unit Cost", "$187.25", CORAL),
    ]
    for i, (label, val, col) in enumerate(kpis):
        x0 = 0.02 + i * 0.195
        rect = plt.Rectangle((x0, 0.56), 0.175, 0.22, facecolor="#F9FAFB", edgecolor=col, linewidth=1.8)
        ax.add_patch(rect)
        ax.text(x0 + 0.0875, 0.69, val, ha="center", va="center", fontsize=12.5, fontweight="bold", color=col)
        ax.text(x0 + 0.0875, 0.60, label, ha="center", va="center", fontsize=9, color=GRAY)

    # Summary stats table from Cell 5
    cols = ["Metric", "Count", "Mean", "Min", "Median (50%)", "Max"]
    tdata = [
        ["Units Sold", "1,330", "4,949.11", "2.00", "4,958.00", "9,999.00"],
        ["Unit Price ($)", "1,330", "$264.89", "$9.33", "$154.06", "$668.27"],
        ["Unit Cost ($)", "1,330", "$187.25", "$6.92", "$97.44", "$524.96"],
        ["Total Revenue ($)", "1,330", "$1,280,919", "$503.82", "$761,305", "$6,672,676"],
        ["Total Profit ($)", "1,330", "$377,200", "$130.14", "$273,595", "$1,700,449"],
    ]
    tbl = ax.table(cellText=tdata, colLabels=cols, loc="bottom", bbox=[0.02, 0.04, 0.96, 0.44])
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(8.5)
    for (row_idx, _), cell in tbl.get_celld().items():
        if row_idx == 0:
            cell.set_facecolor(BLUE)
            cell.set_text_props(color="white", fontweight="bold")
        else:
            cell.set_facecolor("#FFFFFF" if row_idx % 2 else "#F3F4F6")
        cell.set_edgecolor("#E5E7EB")

    fig.savefig(os.path.join(DATA_PHOTOS_DIR, "data_photo_1_profile_summary.png"), dpi=160)
    plt.close(fig)

    # Photo 2: Extract 1 original notebook chart from Cell 12 (Total Revenue over the year)
    if os.path.exists(NB_PATH):
        with open(NB_PATH, "r", encoding="utf-8") as f:
            nb = json.load(f)
        for o in nb["cells"][12].get("outputs", []):
            if "data" in o and "image/png" in o["data"]:
                img_bytes = base64.b64decode(o["data"]["image/png"])
                with open(os.path.join(DATA_PHOTOS_DIR, "data_photo_2_original_notebook_plot.png"), "wb") as out_f:
                    out_f.write(img_bytes)
                break


def make_pdf_report(chart_paths, out_pdf):
    with PdfPages(out_pdf) as pdf:
        fig, ax = plt.subplots(figsize=(11, 8.5), dpi=150)
        ax.axis("off")
        ax.text(0.05, 0.92, "Europe Sales Records — Visual Storytelling Report (2010–2017)", fontsize=19, fontweight="bold", color=BLUE)
        ax.text(0.05, 0.87, "Task 22: Data Visualization & Storytelling  |  Source: sales.ipynb (1,330 Orders, 0 Missing Values)", fontsize=10.5, color=GRAY)

        story = [
            ("Executive Summary", "Across 1,330 European orders (Jan 2010 – Jul 2017), average order revenue was $1.28M and average profit\nwas $377.2K (~29.4% margin)."),
            ("1. Multi-Year Profit Trend", "Total profit peaked in 2012 at $87.9M, driven by Cosmetics ($22.5M). 2017 shows partial-year data through July 23."),
            ("2. Top Profit Categories", "Cosmetics ($92.7M), Household ($73.0M), and Office Supplies ($78.0M) generate ~$243.7M combined,\nwhile Fruits ($1.4M) and Beverages ($9.6M) contribute very little profit."),
            ("3. Online vs. Offline Channels", "Online outsells Offline in 7 of 12 categories (led by Beverages: 321K Online vs 292K Offline),\nwhile Office Supplies (358K Offline) and Baby Food (335K Offline) remain strongly Offline."),
            ("4. Recommendations", "Focus marketing on high-margin Cosmetics & Household, expand Online channels for Office Supplies,\nand always annotate partial-year data (2017) to avoid misleading stakeholders."),
        ]
        y = 0.78
        for title, body in story:
            ax.text(0.05, y, title, fontsize=12, fontweight="bold", color=DARK)
            ax.text(0.05, y - 0.045, body, fontsize=10, color="#374151", va="top")
            y -= 0.14
        pdf.savefig(fig)
        plt.close(fig)

        for p in chart_paths:
            img = plt.imread(p)
            fig, ax = plt.subplots(figsize=(11, 6.5), dpi=150)
            ax.imshow(img)
            ax.axis("off")
            plt.tight_layout()
            pdf.savefig(fig)
            plt.close(fig)


def main():
    c1 = os.path.join(SCREENSHOTS_DIR, "chart_1_yearly_profit_trend.png")
    c2 = os.path.join(SCREENSHOTS_DIR, "chart_2_item_type_profit.png")
    c3 = os.path.join(SCREENSHOTS_DIR, "chart_3_channel_units_sold.png")
    c4 = os.path.join(SCREENSHOTS_DIR, "chart_4_top_vs_bottom_trends.png")

    make_chart1_yearly_profit(c1)
    make_chart2_item_profit(c2)
    make_chart3_channel_units(c3)
    make_chart4_top_items_trend(c4)
    make_mistake_screenshots()
    make_data_photos()
    make_pdf_report([c1, c2, c3, c4], os.path.join(BASE_DIR, "Europe_Sales_Visual_Report.pdf"))
    print("task22 visuals and PDF generated successfully!")


if __name__ == "__main__":
    main()
