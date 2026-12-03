# Sales Data Analysis

A beginner-friendly Data Analytics project that analyses a synthetic sales dataset with **Python, Pandas and Matplotlib**.

## Project Overview
The script loads 300 sales orders from a CSV file, checks data quality, calculates sales metrics, and creates four charts and a printed report in the terminal.

## Business Problem
Businesses need to know which products sell best, which regions perform well, which categories bring in revenue, and how sales change over time. Sales analysis helps with stock planning, marketing and sales targets.

## Project Objectives
- Load and inspect the dataset
- Check data quality (missing values, duplicates, invalid values, revenue consistency)
- Calculate overall sales metrics
- Analyse product, region, category and monthly performance
- Create four visualizations
- Summarise findings in a report

## Technologies Used
Python, Pandas, Matplotlib, CSV, VS Code.

## Dataset Description
`data/sales_data.csv` — 300 synthetic orders from 2025-01-01 to 2025-12-30.

| Column | Description |
|---|---|
| Order_ID | Unique order ID (ORD0001 ...) |
| Order_Date | Date of the order (YYYY-MM-DD) |
| Product | Laptop, Smartphone, Tablet, Headphones, Keyboard, Mouse, Monitor, Printer |
| Category | Electronics, Accessories, Office Equipment |
| Region | North, South, East, West, Central |
| Quantity | Units sold in the order |
| Unit_Price | Price per unit (treated as INR) |
| Revenue | Quantity × Unit_Price |

## Project Structure
```
Sales_Data_Analysis/
├── data/
│   └── sales_data.csv
├── analysis/
│   └── sales_analysis.py
├── visualizations/
│   ├── revenue_by_product.png
│   ├── revenue_by_region.png
│   ├── monthly_sales_trend.png
│   └── revenue_by_category.png
├── reports/
│   └── project_summary.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation Instructions
Open the project folder in VS Code, open a terminal (**Terminal → New Terminal**) and run these in PowerShell:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

If PowerShell blocks activation with a "running scripts is disabled" error, run this once and activate again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

## Execution Instructions
```powershell
python analysis/sales_analysis.py
```

When the script runs it will:
1. Load the CSV and show the first 10 rows, shape, column names, data types and summary statistics.
2. Run data quality checks and clean the data only if problems are found.
3. Calculate overall, product, regional, category and monthly results and print them.
4. Save four PNG charts into `visualizations/` (existing files are overwritten).

## Visualizations
| Chart | Type | Shows |
|---|---|---|
| `revenue_by_product.png` | Bar | Revenue of each product |
| `revenue_by_region.png` | Bar | Revenue of each region |
| `monthly_sales_trend.png` | Line | Revenue for each month |
| `revenue_by_category.png` | Bar | Revenue of each category |

## Business Insights
Results from the generated dataset (also in `reports/project_summary.md`):
- Total revenue is INR 10,392,830 from 300 orders (average INR 34,643 per order).
- **Laptop** earns the most revenue (33.0%); **Mouse** earns the least (2.0%) but sells the most units (234).
- **South** is the top region (INR 2,744,160); **East** is the lowest.
- **Electronics** is the top category with 72.9% of revenue.
- **November 2025** is the best month; October–December together make up 48.7% of annual revenue.

## Limitations
- The dataset is **synthetic**, so insights do not describe a real business.
- One year of data and revenue only (no costs or profit).

## Future Improvements
- Use a real public sales dataset.
- Add profit analysis if cost data is available.
- Add customer-level or weekday analysis.
