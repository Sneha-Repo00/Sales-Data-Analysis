"""
Sales Data Analysis
-------------------
Beginner-friendly analysis of a synthetic sales dataset using Pandas and Matplotlib.

Run from the project folder with:
    python analysis/sales_analysis.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save charts to files without opening a window
import matplotlib.pyplot as plt
import matplotlib.ticker
import pandas as pd

# ----------------------------------------------------------------------
# Paths (relative to the project folder, so it works from anywhere)
# ----------------------------------------------------------------------
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "sales_data.csv"
CHART_DIR = PROJECT_DIR / "visualizations"
CHART_DIR.mkdir(exist_ok=True)

# Make terminal tables show every row/column
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", None)

CURRENCY = "INR"  # amounts in the dataset are treated as Indian Rupees


def heading(title):
    """Print a section heading."""
    print("\n" + "=" * 40)
    print(title)
    print("=" * 40)


def money(value):
    """Format a number as money, e.g. 'INR 1,234,567'."""
    return f"{CURRENCY} {value:,.0f}"


# ======================================================================
# A. LOAD THE DATASET
# ======================================================================
heading("SALES DATA ANALYSIS")

df = pd.read_csv(DATA_FILE)

print("\n--- First 10 records ---")
print(df.head(10).to_string(index=False))
print(f"\nDataset dimensions (rows, columns): {df.shape}")
print(f"Column names: {list(df.columns)}")
print("\n--- Data types ---")
print(df.dtypes)
print("\n--- Summary statistics ---")
print(df.describe())

# ======================================================================
# B. DATA QUALITY CHECKS
# ======================================================================
heading("DATA QUALITY CHECKS")

# 1. Missing values
missing = df.isnull().sum()
print("Missing values per column:")
print(missing.to_string())
print(f"-> Total missing values: {missing.sum()}")

# 2. Duplicate rows and duplicate Order_IDs
print(f"\nDuplicate records (entire row): {df.duplicated().sum()}")
print(f"Duplicate Order_ID values: {df['Order_ID'].duplicated().sum()}")

# 3. Invalid dates (errors='coerce' turns bad dates into NaT)
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
invalid_dates = df["Order_Date"].isnull().sum()
print(f"Invalid dates: {invalid_dates}")

# 4. Negative / zero quantities and invalid unit prices
bad_qty = (df["Quantity"] <= 0).sum()
bad_price = (df["Unit_Price"] <= 0).sum()
print(f"Quantities that are zero or negative: {bad_qty}")
print(f"Unit prices that are zero or negative: {bad_price}")

# 5. Revenue should equal Quantity x Unit_Price
mismatch = (df["Revenue"] != df["Quantity"] * df["Unit_Price"]).sum()
print(f"Rows where Revenue != Quantity x Unit_Price: {mismatch}")

# Simple cleaning, only if something was found
rows_before = len(df)
df = df.drop_duplicates()
df = df.dropna()
df = df[(df["Quantity"] > 0) & (df["Unit_Price"] > 0)]
df = df.drop_duplicates(subset="Order_ID")
rows_removed = rows_before - len(df)
if rows_removed == 0:
    print("\nResult: data is clean. No rows needed to be removed.")
else:
    print(f"\nResult: cleaning removed {rows_removed} problem rows.")

# ======================================================================
# C. OVERALL SALES METRICS
# ======================================================================
total_revenue = df["Revenue"].sum()
total_quantity = df["Quantity"].sum()
total_orders = df["Order_ID"].nunique()
avg_revenue_per_order = total_revenue / total_orders
n_products = df["Product"].nunique()
n_categories = df["Category"].nunique()
n_regions = df["Region"].nunique()

heading("DATASET OVERVIEW")
print(f"Total Records: {len(df)}")
print(f"Unique Orders: {total_orders}")
print(f"Unique Products: {n_products}")
print(f"Unique Categories: {n_categories}")
print(f"Unique Regions: {n_regions}")

heading("SALES SUMMARY")
print(f"Total Revenue: {money(total_revenue)}")
print(f"Total Quantity Sold: {total_quantity:,}")
print(f"Average Revenue Per Order: {money(avg_revenue_per_order)}")

# ======================================================================
# D. PRODUCT ANALYSIS
# ======================================================================
product_stats = (
    df.groupby("Product")
    .agg(Total_Quantity=("Quantity", "sum"), Total_Revenue=("Revenue", "sum"))
    .sort_values("Total_Revenue", ascending=False)
)
product_stats["Revenue_Rank"] = product_stats["Total_Revenue"].rank(ascending=False).astype(int)

top_product = product_stats["Total_Revenue"].idxmax()
low_product = product_stats["Total_Revenue"].idxmin()
most_sold_product = product_stats["Total_Quantity"].idxmax()

heading("PRODUCT ANALYSIS")
print("Revenue by Product (ranked):")
print(product_stats[["Total_Revenue", "Revenue_Rank"]].to_string())
print("\nQuantity by Product:")
print(product_stats["Total_Quantity"].sort_values(ascending=False).to_string())
print(f"\nHighest Revenue Product: {top_product} ({money(product_stats.loc[top_product, 'Total_Revenue'])})")
print(f"Lowest Revenue Product: {low_product} ({money(product_stats.loc[low_product, 'Total_Revenue'])})")
print(f"Most Sold Product (by quantity): {most_sold_product} ({product_stats.loc[most_sold_product, 'Total_Quantity']} units)")

# ======================================================================
# E. REGIONAL ANALYSIS
# ======================================================================
region_stats = (
    df.groupby("Region")
    .agg(Total_Quantity=("Quantity", "sum"), Total_Revenue=("Revenue", "sum"))
    .sort_values("Total_Revenue", ascending=False)
)
region_stats["Revenue_Rank"] = region_stats["Total_Revenue"].rank(ascending=False).astype(int)
top_region = region_stats["Total_Revenue"].idxmax()

heading("REGIONAL ANALYSIS")
print("Revenue by Region (ranked):")
print(region_stats[["Total_Revenue", "Total_Quantity", "Revenue_Rank"]].to_string())
print(f"\nHighest Revenue Region: {top_region} ({money(region_stats.loc[top_region, 'Total_Revenue'])})")

# ======================================================================
# F. CATEGORY ANALYSIS
# ======================================================================
category_stats = (
    df.groupby("Category")
    .agg(Total_Quantity=("Quantity", "sum"), Total_Revenue=("Revenue", "sum"))
    .sort_values("Total_Revenue", ascending=False)
)
category_stats["Revenue_Share_%"] = (category_stats["Total_Revenue"] / total_revenue * 100).round(2)
top_category = category_stats["Total_Revenue"].idxmax()

heading("CATEGORY ANALYSIS")
print("Revenue by Category:")
print(category_stats.to_string())
print(f"\nHighest Revenue Category: {top_category} ({money(category_stats.loc[top_category, 'Total_Revenue'])})")

# ======================================================================
# G. MONTHLY SALES ANALYSIS
# ======================================================================
# Period "YYYY-MM" sorts chronologically (not alphabetically by month name)
df["Year_Month"] = df["Order_Date"].dt.to_period("M")
monthly_stats = (
    df.groupby("Year_Month")
    .agg(
        Monthly_Revenue=("Revenue", "sum"),
        Monthly_Quantity=("Quantity", "sum"),
        Order_Count=("Order_ID", "nunique"),
    )
    .sort_index()
)
top_month = monthly_stats["Monthly_Revenue"].idxmax()

heading("MONTHLY SALES ANALYSIS")
print("Monthly Revenue / Quantity / Orders (chronological):")
print(monthly_stats.to_string())
print(f"\nHighest Revenue Month: {top_month} ({money(monthly_stats.loc[top_month, 'Monthly_Revenue'])})")

# ======================================================================
# VISUALIZATIONS
# ======================================================================
def bar_chart(series, title, xlabel, filename, color, rotate=0):
    """Draw a simple bar chart and save it as a PNG."""
    fig, ax = plt.subplots(figsize=(9, 5.5))
    bars = ax.bar(series.index.astype(str), series.values, color=color)
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(f"Revenue ({CURRENCY})")
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v / 1e6:.1f}M"))
    plt.setp(ax.get_xticklabels(), rotation=rotate, ha="right" if rotate else "center")
    # Show the value on top of each bar
    ax.bar_label(bars, labels=[f"{v / 1e6:.2f}M" for v in series.values], padding=3, fontsize=9)
    ax.set_ylim(0, series.max() * 1.12)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(CHART_DIR / filename, dpi=150)
    plt.close(fig)
    return (CHART_DIR / filename).exists()


status = {}

# Chart 1: Revenue by Product
status["Revenue by Product Chart"] = bar_chart(
    product_stats["Total_Revenue"], "Revenue by Product", "Product",
    "revenue_by_product.png", "#4C72B0", rotate=30)

# Chart 2: Revenue by Region
status["Revenue by Region Chart"] = bar_chart(
    region_stats["Total_Revenue"], "Revenue by Region", "Region",
    "revenue_by_region.png", "#55A868")

# Chart 3: Monthly Sales Trend (line chart)
fig, ax = plt.subplots(figsize=(10, 5.5))
month_labels = [p.strftime("%b %Y") for p in monthly_stats.index]
ax.plot(month_labels, monthly_stats["Monthly_Revenue"], marker="o", color="#C44E52", linewidth=2)
ax.set_title("Monthly Sales Trend", fontsize=14, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel(f"Revenue ({CURRENCY})")
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v / 1e6:.2f}M"))
plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
ax.grid(linestyle="--", alpha=0.4)
fig.tight_layout()
fig.savefig(CHART_DIR / "monthly_sales_trend.png", dpi=150)
plt.close(fig)
status["Monthly Sales Trend Chart"] = (CHART_DIR / "monthly_sales_trend.png").exists()

# Chart 4: Revenue by Category
status["Revenue by Category Chart"] = bar_chart(
    category_stats["Total_Revenue"], "Revenue by Category", "Category",
    "revenue_by_category.png", "#8172B2")

heading("VISUALIZATION STATUS")
for name, ok in status.items():
    print(f"{name}: {'Saved' if ok else 'FAILED'}")

print("\n" + "=" * 40)
print("Analysis complete. Charts are in the 'visualizations' folder.")
print("=" * 40)
