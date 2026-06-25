# Data Analytics Internship — Project 4
## Data Visualization & Storytelling Report
**DecodeLabs | Batch 2026**

---

## 1. Project Overview

**Goal:** Transform raw e-commerce sales data into clear, boardroom-ready visual insights — demonstrating the three core disciplines of the data analyst: the *Architect* (choosing the right chart), the *Editor* (maximizing the data-ink ratio), and the *Storyteller* (structuring a compelling narrative).

**Dataset:** 1,200 orders | 14 columns | 2023-01-01 to 2025-06-30  
**Key Fields:** OrderID, Date, CustomerID, Product, Quantity, UnitPrice, TotalPrice, OrderStatus, PaymentMethod, ReferralSource, CouponCode

---

## 2. Data Cleaning Summary

| Issue | Action Taken |
|---|---|
| 309 missing `CouponCode` values | Filled with `"No Coupon"` |
| Revenue KPIs exclude non-active orders | Filtered out `Cancelled` + `Returned` orders |
| Date features extracted | Added Year, Month, MonthName, Quarter columns |

**Active orders for analysis:** 703 (out of 1,200 total)

---

## 3. Key Performance Indicators (KPIs)

| KPI | Value |
|---|---|
| Total Revenue (active orders) | ₹7,45,088.05 |
| Total Active Orders | 703 |
| Unique Customers | 1,189 |
| Average Order Value (AOV) | ₹1,059.87 |
| Median Order Value | ₹819.50 |
| Cancellation Rate | 20.8% |
| Return Rate | 20.6% |

---

## 4. Business Insights (SCR Framework)

### 4.1 Revenue & Product Performance

**Situation:** Revenue was strongest in 2023 (₹3,30,548) with all 7 product categories performing consistently.

**Complication:** YoY growth declined significantly in 2024 (−9.1%) and data for 2025 is partial (only 6 months). Product revenue is evenly distributed — no single product dominates at more than 16%.

**Resolution:** Focus retention efforts on high-AOV customers. Printers and Chairs (top 2 by revenue) should receive priority restocking and promotions.

---

### 4.2 Order Quality — A Critical Alert

**Situation:** All 5 order statuses are present across 1,200 orders.

**Complication:** Cancellation rate (20.8%) and Return rate (20.6%) together account for **41.4% of all orders** being lost — a major operational red flag. Only 19.2% of orders reach `Delivered` status.

**Resolution:** Immediate investigation needed into cancellation and return root causes. Segmenting cancelled orders by product category and referral source could identify the leakage points.

---

### 4.3 Marketing Channel Effectiveness

| Channel | Orders | Revenue | AOV |
|---|---|---|---|
| Instagram | 163 | ₹1,75,506 | ₹1,077 |
| Google | 140 | ₹1,55,085 | ₹1,108 |
| Email | 142 | ₹1,47,787 | ₹1,041 |
| Facebook | 130 | ₹1,35,117 | ₹1,039 |
| Referral | 128 | ₹1,31,593 | ₹1,028 |

**Insight:** Instagram drives the most orders and highest total revenue. Google brings the highest AOV — meaning Google customers spend more per order. Recommend increasing Google Ads budget for high-value acquisition.

---

### 4.4 Coupon Effectiveness

| Coupon | Avg Order Value |
|---|---|
| SAVE10 | ₹1,122 (highest) |
| FREESHIP | ₹1,060 |
| No Coupon | ₹1,059 |
| WINTER15 | ₹992 |

**Insight:** `SAVE10` drives the highest average basket size. `WINTER15` (the largest % discount) actually correlates with *lower* AOV — customers may cherry-pick cheaper items when given a larger discount.

---

### 4.5 Payment Method Distribution

All 5 payment methods (Online, Cash, Credit Card, Debit Card, Gift Card) have near-equal adoption (~20% each), indicating no friction in the checkout experience.

---

## 5. Visualizations Produced

| # | Chart File | Chart Type | Business Question Answered |
|---|---|---|---|
| 01 | `01_monthly_revenue_trend.png` | Line Chart | When does revenue peak? |
| 02 | `02_product_revenue_bar.png` | Horizontal Bar | Which product drives most revenue? |
| 03 | `03_order_status_bar.png` | Bar Chart | What is the order fulfillment health? |
| 04 | `04_payment_method_bar.png` | Bar Chart | Which payment method dominates? |
| 05 | `05_referral_source_bar.png` | Dual Bar | Which marketing channel performs best? |
| 06 | `06_top_customers_bar.png` | Horizontal Bar | Who are the highest-value customers? |
| 07 | `07_revenue_by_quarter.png` | Grouped Bar | How does revenue grow YoY by quarter? |
| 08 | `08_coupon_impact.png` | Bar Chart | Do coupons increase order value? |
| 09 | `09_scatter_qty_vs_price.png` | Scatter Plot | Is there a quantity–price trade-off? |
| 10 | `10_heatmap_product_month.png` | Heatmap | Which product × month combos peak? |

---

## 6. Design Principles Applied

Following the Project 4 playbook (Tufte-inspired):
- **Zero-baseline axes** on all bar charts — no distortion
- **High data-ink ratio** — no 3D effects, no heavy gridlines, minimal borders
- **Direct labeling** — values annotated on bars (no legend hunting)
- **Spotlight colour** — single accent colour (orange) to highlight the key metric; all others in muted blue/grey
- **Action titles** — every chart title states the insight, not just the topic
- **One slide, one message** — each chart answers one specific business question

---

## 7. Recommendations

1. **Reduce cancellations & returns** (currently 41.4% combined) — investigate product quality, descriptions, and delivery experience
2. **Double down on Instagram + Google** campaigns — highest revenue and AOV respectively
3. **Promote SAVE10 coupon** over WINTER15 — better uplift in basket size
4. **Implement loyalty programme** for top 10 customers — high concentration of spend in few accounts
5. **Q4 seasonal push** — heatmap reveals October–December as peak months for electronics

---

## 8. Project Structure

```
data_analytics_project/
├── data/
│   ├── sales_dataset.xlsx       ← Original raw dataset
│   └── cleaned_sales.csv        ← Cleaned & feature-engineered data
├── scripts/
│   ├── 01_eda_cleaning.py       ← Data exploration & cleaning
│   ├── 02_visualizations.py     ← All 10 chart generation
│   └── 03_kpi_summary.py        ← KPI console report
├── charts/
│   ├── 01_monthly_revenue_trend.png
│   ├── 02_product_revenue_bar.png
│   ├── ... (10 charts total)
│   └── 10_heatmap_product_month.png
├── report/
│   └── Project4_Report.md       ← This report
└── run_all.py                   ← One-click runner
```

---

*Submitted by: [N.Pushpanjali] | DecodeLabs Data Analytics Internship | Batch 2026*
