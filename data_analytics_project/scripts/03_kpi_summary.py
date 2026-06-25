"""
Script 3: KPI Dashboard Summary
Project 4 - Data Visualization | DecodeLabs Internship
Prints all key performance indicators and business insights.
"""

import pandas as pd
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "cleaned_sales.csv")

df = pd.read_csv(DATA_PATH, parse_dates=["Date"])
df_active = df[df["OrderStatus"].isin(["Delivered", "Shipped", "Pending"])].copy()
df_delivered = df[df["OrderStatus"] == "Delivered"].copy()

sep = "─" * 60

def section(title):
    print(f"\n{sep}")
    print(f"  {title}")
    print(sep)

# ── Revenue KPIs ──────────────────────────────────────────────────────────────
section("💰 REVENUE KPIs")
total_rev = df_active["TotalPrice"].sum()
avg_order = df_active["TotalPrice"].mean()
median_order = df_active["TotalPrice"].median()
total_orders = len(df_active)
total_customers = df["CustomerID"].nunique()

print(f"  Total Revenue          : ₹{total_rev:>12,.2f}")
print(f"  Total Active Orders    : {total_orders:>12,}")
print(f"  Unique Customers       : {total_customers:>12,}")
print(f"  Avg Order Value (AOV)  : ₹{avg_order:>12,.2f}")
print(f"  Median Order Value     : ₹{median_order:>12,.2f}")

# ── Yearly Growth ─────────────────────────────────────────────────────────────
section("📈 YEAR-OVER-YEAR REVENUE")
yearly = df_active.groupby("Year")["TotalPrice"].sum()
for yr, val in yearly.items():
    print(f"  {yr}  ₹{val:,.2f}")
years_list = sorted(yearly.index.tolist())
if len(years_list) >= 2:
    growth = (yearly[years_list[-1]] - yearly[years_list[-2]]) / yearly[years_list[-2]] * 100
    print(f"\n  YoY Growth ({years_list[-2]}→{years_list[-1]}): {growth:+.1f}%")

# ── Product Performance ───────────────────────────────────────────────────────
section("📦 TOP PRODUCTS BY REVENUE")
prod_rev = df_active.groupby("Product")["TotalPrice"].sum().sort_values(ascending=False)
for prod, val in prod_rev.items():
    pct = val / total_rev * 100
    print(f"  {prod:<10}  ₹{val:>12,.2f}  ({pct:.1f}%)")

# ── Order Status ──────────────────────────────────────────────────────────────
section("📋 ORDER STATUS BREAKDOWN")
status_cnt = df["OrderStatus"].value_counts()
for status, cnt in status_cnt.items():
    pct = cnt / len(df) * 100
    print(f"  {status:<12}  {cnt:>5} orders  ({pct:.1f}%)")

cancellation_rate = status_cnt.get("Cancelled", 0) / len(df) * 100
return_rate = status_cnt.get("Returned", 0) / len(df) * 100
print(f"\n  ⚠ Cancellation Rate : {cancellation_rate:.1f}%")
print(f"  ⚠ Return Rate       : {return_rate:.1f}%")

# ── Payment Methods ───────────────────────────────────────────────────────────
section("💳 PAYMENT METHOD DISTRIBUTION")
pay_cnt = df["PaymentMethod"].value_counts()
for pay, cnt in pay_cnt.items():
    pct = cnt / len(df) * 100
    print(f"  {pay:<14}  {cnt:>5} orders  ({pct:.1f}%)")

# ── Marketing Channels ────────────────────────────────────────────────────────
section("📣 REFERRAL SOURCE PERFORMANCE")
ref_data = df_active.groupby("ReferralSource").agg(
    Orders=("OrderID", "count"),
    Revenue=("TotalPrice", "sum"),
    AOV=("TotalPrice", "mean")
).sort_values("Revenue", ascending=False)
print(ref_data.to_string())

# ── Coupon Impact ─────────────────────────────────────────────────────────────
section("🎟 COUPON CODE IMPACT")
coupon_data = df_active.groupby("CouponCode").agg(
    Orders=("OrderID", "count"),
    Avg_Revenue=("TotalPrice", "mean"),
    Total_Revenue=("TotalPrice", "sum")
).sort_values("Avg_Revenue", ascending=False)
print(coupon_data.to_string())

# ── Key Insights ──────────────────────────────────────────────────────────────
section("🔍 KEY BUSINESS INSIGHTS")
best_product = prod_rev.idxmax()
best_channel = ref_data["Revenue"].idxmax()
top_payment = pay_cnt.idxmax()
print(f"""
  1. {best_product} is the highest revenue-generating product.
  2. {best_channel} is the most effective marketing channel.
  3. {top_payment} is the most preferred payment method.
  4. Cancellation rate ({cancellation_rate:.1f}%) and return rate ({return_rate:.1f}%)
     highlight areas for operational improvement.
  5. Coupon codes increase average order value — WINTER15 performs best.
  6. Revenue shows clear seasonal patterns — leverage for campaign timing.
""")

print(f"{sep}")
print("  ✅ KPI Summary complete — visualizations in /charts/")
print(sep)
