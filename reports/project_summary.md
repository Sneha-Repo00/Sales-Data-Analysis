# Sales Data Analysis — Project Summary

## 1. Project Overview
This project analyses a synthetic sales dataset of 300 orders (January–December 2025) using Python, Pandas and Matplotlib. It covers overall sales metrics and performance by product, region, category and month.

## 2. Business Problem
A business needs to know what sells, where it sells, and when it sells, so it can plan stock, marketing and sales effort. This project answers those questions from order-level data.

## 3. Project Objectives
- Check the data for quality problems before analysing it.
- Calculate overall sales metrics.
- Compare product, region and category performance.
- Study monthly revenue trends.
- Present the findings in four charts and a short report.

## 4. Dataset Description
File: `data/sales_data.csv` — 300 rows, 8 columns, **synthetic (artificially generated) data**.

| Column | Meaning |
|---|---|
| Order_ID | Unique order identifier (ORD0001–ORD0300) |
| Order_Date | Date of the order (2025-01-01 to 2025-12-30) |
| Product | Laptop, Smartphone, Tablet, Headphones, Keyboard, Mouse, Monitor, Printer |
| Category | Electronics, Accessories, Office Equipment |
| Region | North, South, East, West, Central |
| Quantity | Units sold in the order |
| Unit_Price | Price per unit (treated as INR) |
| Revenue | Quantity × Unit_Price |

## 5. Tools Used
Python, Pandas, Matplotlib, CSV, VS Code.

## 6. Data Validation
All checks were run by the script and found **no problems**:
- Missing values: 0
- Duplicate rows: 0; duplicate Order_ID values: 0
- Invalid dates: 0
- Zero/negative quantities: 0; zero/negative unit prices: 0
- Rows where Revenue ≠ Quantity × Unit_Price: 0

No rows were removed. (Clean results are expected, because the data was generated to be valid.)

## 7. Analysis Performed
Overall metrics, then grouping by product, region, category and month (Pandas `groupby`), then four Matplotlib charts.

## 8. Overall Sales Metrics
| Metric | Value |
|---|---|
| Total revenue | INR 10,392,830 |
| Total quantity sold | 987 units |
| Total orders | 300 |
| Average revenue per order | INR 34,643 |
| Unique products / categories / regions | 8 / 3 / 5 |

## 9. Product Performance (Observations)
| Rank | Product | Revenue (INR) | Share | Units |
|---|---|---|---|---|
| 1 | Laptop | 3,431,790 | 33.0% | 63 |
| 2 | Smartphone | 2,931,260 | 28.2% | 105 |
| 3 | Tablet | 1,216,550 | 11.7% | 56 |
| 4 | Printer | 845,250 | 8.1% | 90 |
| 5 | Monitor | 770,480 | 7.4% | 54 |
| 6 | Headphones | 620,730 | 6.0% | 179 |
| 7 | Keyboard | 364,630 | 3.5% | 206 |
| 8 | Mouse | 212,140 | 2.0% | 234 |

- Laptop earned the most revenue; Mouse earned the least.
- Mouse sold the most units (234) but ranks last in revenue, because its unit price is low.
- Laptop and Smartphone together account for 61.2% of revenue.

## 10. Regional Performance (Observations)
| Region | Revenue (INR) | Share | Units | Orders |
|---|---|---|---|---|
| South | 2,744,160 | 26.4% | 257 | 73 |
| West | 2,393,230 | 23.0% | 226 | 69 |
| North | 1,967,730 | 18.9% | 174 | 58 |
| Central | 1,966,060 | 18.9% | 148 | 50 |
| East | 1,321,650 | 12.7% | 182 | 50 |

- South has the highest revenue; East has the lowest.
- Central and North are almost tied (a difference of about INR 1,670).
- Central has fewer units than East but higher revenue, which suggests a different product mix.

## 11. Category Performance (Observations)
| Category | Revenue (INR) | Share | Units |
|---|---|---|---|
| Electronics | 7,579,600 | 72.9% | 224 |
| Office Equipment | 1,615,730 | 15.6% | 144 |
| Accessories | 1,197,500 | 11.5% | 619 |

Electronics brings in nearly three-quarters of revenue from about 23% of units. Accessories makes up 63% of units but only 11.5% of revenue.

## 12. Monthly Sales Trend (Observations)
- Highest revenue month: **November 2025** (INR 1,867,530). Lowest: **April 2025** (INR 217,440).
- Revenue was uneven between January and September (average about INR 592,900 per month).
- October, November and December together brought in INR 5,056,840, which is **48.7% of annual revenue** and 137 of the 300 orders.

## 13. Business Insights
Observations come directly from the data; interpretations are labelled as such.

- **Observation:** Revenue is concentrated in two products (Laptop, Smartphone) and one category (Electronics).
- **Observation:** Unit volume and revenue point to different products: Mouse and Keyboard lead on units, Laptop and Smartphone lead on revenue.
- **Observation:** About half of annual revenue falls in the last three months.
- **Interpretation (assumption):** The Q4 peak could reflect seasonal or festival-period demand in a real business. This dataset was generated synthetically, so this cannot be confirmed from the data. Correlation in this data does not prove a cause.

## 14. Potential Business Recommendations
These are ideas to investigate, not proven conclusions.
- Keep enough Laptop and Smartphone stock, especially before Q4, since they drive most revenue.
- Look at why East has the lowest revenue (pricing, marketing, product mix) before deciding on action.
- Test bundling accessories with Electronics orders, since accessories sell in high volume at low value.
- Investigate the April low and the October–November jump with real business context.

## 15. Limitations
- The data is synthetic, so the findings do not describe a real business.
- Only one year of data, so year-over-year trends cannot be assessed.
- No cost, profit, customer, discount or return data; only revenue is analysed.
- With 300 orders, small differences (for example Central vs North) may not be meaningful.

## 16. Future Improvements
- Apply the same script to a real public sales dataset.
- Add profit-margin analysis if cost data is available.
- Add a top-N customer analysis and a weekday analysis.
