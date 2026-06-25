"""
Script 2: Data Visualization — All Charts
Project 4 - DecodeLabs Internship (Batch 2026)

Charts produced (saved to ../charts/):
  01_monthly_revenue_trend.png    – Line chart  (trend over time)
  02_product_revenue_bar.png      – Horizontal bar (compare categories)
  03_order_status_bar.png         – Bar chart (composition of statuses)
  04_payment_method_bar.png       – Bar chart (payment preference)
  05_referral_source_bar.png      – Bar chart (marketing channel)
  06_top_customers_bar.png        – Bar chart (top 10 customers)
  07_revenue_by_quarter.png       – Grouped bar (quarterly + year)
  08_coupon_impact.png            – Bar chart (coupon vs no coupon avg order)
  09_scatter_qty_vs_price.png     – Scatter (quantity vs unit price)
  10_heatmap_product_month.png    – Heatmap (product × month revenue)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os, warnings
warnings.filterwarnings("ignore")

# ── Paths ─────────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "cleaned_sales.csv")
CHART_DIR = os.path.join(BASE_DIR, "charts")
os.makedirs(CHART_DIR, exist_ok=True)

# ── Style: clean, high data-ink ratio (Tufte-inspired) ────────────────────────
plt.rcParams.update({
    "figure.dpi": 150,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#e8e8e8",
    "grid.linewidth": 0.6,
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.titlepad": 12,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
})

# Palette
PRIMARY   = "#1B6CA8"   # insight blue
ACCENT    = "#E05C2B"   # highlight orange
MUTED     = "#9EAAB4"   # grey context
PALETTE_7 = [PRIMARY, ACCENT, "#2EAA6B", "#F5A623", "#8E44AD", MUTED, "#C0392B"]

# ── Load ──────────────────────────────────────────────────────────────────────
df = pd.read_csv(DATA_PATH, parse_dates=["Date"])
df_active = df[df["OrderStatus"].isin(["Delivered", "Shipped", "Pending"])].copy()

fmt_inr = lambda x, _: f"₹{x/1e3:.0f}K" if x >= 1000 else f"₹{x:.0f}"


# ──────────────────────────────────────────────────────────────────────────────
# CHART 01 — Monthly Revenue Trend (Line)
# ──────────────────────────────────────────────────────────────────────────────
monthly = (
    df_active.groupby(df_active["Date"].dt.to_period("M"))["TotalPrice"]
    .sum()
    .reset_index()
)
monthly["Date"] = monthly["Date"].dt.to_timestamp()

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(monthly["Date"], monthly["TotalPrice"], color=PRIMARY, lw=2.2, marker="o",
        markersize=4, zorder=3)
peak_idx = monthly["TotalPrice"].idxmax()
ax.annotate(
    f"Peak ₹{monthly.loc[peak_idx,'TotalPrice']/1e3:.0f}K",
    xy=(monthly.loc[peak_idx, "Date"], monthly.loc[peak_idx, "TotalPrice"]),
    xytext=(10, 15), textcoords="offset points",
    fontsize=9, color=ACCENT, fontweight="bold",
    arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.2),
)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
ax.set_title("Monthly Revenue Trend — Revenue peaks signal seasonal demand spikes")
ax.set_xlabel("Month"); ax.set_ylabel("Revenue (₹)")
fig.tight_layout()
fig.savefig(os.path.join(CHART_DIR, "01_monthly_revenue_trend.png"))
plt.close(); print("✅ Chart 01 saved")


# ──────────────────────────────────────────────────────────────────────────────
# CHART 02 — Revenue by Product (Horizontal Bar)
# ──────────────────────────────────────────────────────────────────────────────
prod_rev = (
    df_active.groupby("Product")["TotalPrice"].sum()
    .sort_values()
)
colors = [ACCENT if p == prod_rev.idxmax() else PRIMARY for p in prod_rev.index]

fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(prod_rev.index, prod_rev.values, color=colors, height=0.55)
for bar, val in zip(bars, prod_rev.values):
    ax.text(val + prod_rev.max() * 0.01, bar.get_y() + bar.get_height() / 2,
            f"₹{val/1e3:.0f}K", va="center", fontsize=9)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
ax.set_title(f"Revenue by Product — {prod_rev.idxmax()} leads total sales")
ax.set_xlabel("Total Revenue (₹)")
ax.set_xlim(0, prod_rev.max() * 1.18)
fig.tight_layout()
fig.savefig(os.path.join(CHART_DIR, "02_product_revenue_bar.png"))
plt.close(); print("✅ Chart 02 saved")


# ──────────────────────────────────────────────────────────────────────────────
# CHART 03 — Order Status Distribution (Bar)
# ──────────────────────────────────────────────────────────────────────────────
status_counts = df["OrderStatus"].value_counts()
c_map = {"Delivered": "#2EAA6B", "Shipped": PRIMARY, "Pending": "#F5A623",
          "Cancelled": ACCENT, "Returned": MUTED}
cols = [c_map.get(s, PRIMARY) for s in status_counts.index]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(status_counts.index, status_counts.values, color=cols, width=0.5)
for bar, val in zip(bars, status_counts.values):
    pct = val / len(df) * 100
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5,
            f"{val}\n({pct:.1f}%)", ha="center", fontsize=9)
ax.set_title("Order Status Distribution — Most orders are successfully delivered")
ax.set_ylabel("Number of Orders")
ax.set_ylim(0, status_counts.max() * 1.2)
fig.tight_layout()
fig.savefig(os.path.join(CHART_DIR, "03_order_status_bar.png"))
plt.close(); print("✅ Chart 03 saved")


# ──────────────────────────────────────────────────────────────────────────────
# CHART 04 — Payment Method Preference (Bar)
# ──────────────────────────────────────────────────────────────────────────────
pay_counts = df["PaymentMethod"].value_counts()

fig, ax = plt.subplots(figsize=(8, 5))
bar_colors = [ACCENT if i == 0 else PRIMARY for i in range(len(pay_counts))]
bars = ax.bar(pay_counts.index, pay_counts.values, color=bar_colors, width=0.5)
for bar, val in zip(bars, pay_counts.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 3,
            str(val), ha="center", fontsize=9, fontweight="bold")
ax.set_title(f"Payment Method Preference — {pay_counts.idxmax()} dominates transactions")
ax.set_ylabel("Number of Orders")
ax.set_ylim(0, pay_counts.max() * 1.15)
fig.tight_layout()
fig.savefig(os.path.join(CHART_DIR, "04_payment_method_bar.png"))
plt.close(); print("✅ Chart 04 saved")


# ──────────────────────────────────────────────────────────────────────────────
# CHART 05 — Referral Source Effectiveness (Bar)
# ──────────────────────────────────────────────────────────────────────────────
ref_rev = df_active.groupby("ReferralSource")["TotalPrice"].sum().sort_values(ascending=False)
ref_cnt = df["ReferralSource"].value_counts()

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
# Left: revenue
col_r = [ACCENT if i == 0 else PRIMARY for i in range(len(ref_rev))]
bars = axes[0].bar(ref_rev.index, ref_rev.values, color=col_r, width=0.5)
for bar, val in zip(bars, ref_rev.values):
    axes[0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 500,
                 f"₹{val/1e3:.0f}K", ha="center", fontsize=9)
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
axes[0].set_title("Revenue by Referral Source")
axes[0].set_ylabel("Revenue (₹)")
# Right: count
col_c = [ACCENT if i == 0 else PRIMARY for i in range(len(ref_cnt))]
bars2 = axes[1].bar(ref_cnt.index, ref_cnt.values, color=col_c, width=0.5)
for bar, val in zip(bars2, ref_cnt.values):
    axes[1].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2,
                 str(val), ha="center", fontsize=9)
axes[1].set_title("Orders by Referral Source")
axes[1].set_ylabel("Number of Orders")
fig.suptitle("Referral Source Analysis — Marketing channel impact on revenue & orders",
             fontsize=12, fontweight="bold", y=1.01)
fig.tight_layout()
fig.savefig(os.path.join(CHART_DIR, "05_referral_source_bar.png"), bbox_inches="tight")
plt.close(); print("✅ Chart 05 saved")


# ──────────────────────────────────────────────────────────────────────────────
# CHART 06 — Top 10 Customers by Revenue (Bar)
# ──────────────────────────────────────────────────────────────────────────────
top_cust = (
    df_active.groupby("CustomerID")["TotalPrice"].sum()
    .nlargest(10)
    .sort_values()
)
fig, ax = plt.subplots(figsize=(9, 5))
col_top = [ACCENT if i == len(top_cust) - 1 else PRIMARY for i in range(len(top_cust))]
ax.barh(top_cust.index, top_cust.values, color=col_top, height=0.55)
for i, val in enumerate(top_cust.values):
    ax.text(val + 200, i, f"₹{val:,.0f}", va="center", fontsize=9)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
ax.set_title("Top 10 Customers by Revenue — High-value segment for retention focus")
ax.set_xlabel("Total Revenue (₹)")
ax.set_xlim(0, top_cust.max() * 1.2)
fig.tight_layout()
fig.savefig(os.path.join(CHART_DIR, "06_top_customers_bar.png"))
plt.close(); print("✅ Chart 06 saved")


# ──────────────────────────────────────────────────────────────────────────────
# CHART 07 — Quarterly Revenue by Year (Grouped Bar)
# ──────────────────────────────────────────────────────────────────────────────
qtr = (
    df_active.groupby(["Year", df_active["Date"].dt.quarter])["TotalPrice"]
    .sum()
    .reset_index()
    .rename(columns={"Date": "Q"})
)
qtr["Q_label"] = "Q" + qtr["Q"].astype(str)
pivot = qtr.pivot(index="Q_label", columns="Year", values="TotalPrice").fillna(0)

x = np.arange(len(pivot))
width = 0.25
years = sorted(pivot.columns)
year_colors = [PRIMARY, ACCENT, "#2EAA6B"]

fig, ax = plt.subplots(figsize=(10, 5))
for i, (yr, col) in enumerate(zip(years, year_colors)):
    offset = (i - len(years) / 2 + 0.5) * width
    bars = ax.bar(x + offset, pivot[yr], width, label=str(yr), color=col, alpha=0.9)
ax.set_xticks(x); ax.set_xticklabels(pivot.index)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
ax.set_title("Quarterly Revenue by Year — Track YoY growth across quarters")
ax.set_ylabel("Revenue (₹)"); ax.legend(title="Year")
fig.tight_layout()
fig.savefig(os.path.join(CHART_DIR, "07_revenue_by_quarter.png"))
plt.close(); print("✅ Chart 07 saved")


# ──────────────────────────────────────────────────────────────────────────────
# CHART 08 — Coupon Impact on Avg Order Value (Bar)
# ──────────────────────────────────────────────────────────────────────────────
coupon_aov = df_active.groupby("CouponCode")["TotalPrice"].mean().sort_values(ascending=False)
col_coup = [ACCENT if i == 0 else PRIMARY for i in range(len(coupon_aov))]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(coupon_aov.index, coupon_aov.values, color=col_coup, width=0.5)
for bar, val in zip(bars, coupon_aov.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 20,
            f"₹{val:,.0f}", ha="center", fontsize=9, fontweight="bold")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
ax.set_title("Coupon Code vs Average Order Value — Discount campaigns drive higher spend")
ax.set_ylabel("Avg Order Value (₹)")
fig.tight_layout()
fig.savefig(os.path.join(CHART_DIR, "08_coupon_impact.png"))
plt.close(); print("✅ Chart 08 saved")


# ──────────────────────────────────────────────────────────────────────────────
# CHART 09 — Quantity vs Unit Price Scatter
# ──────────────────────────────────────────────────────────────────────────────
products = df_active["Product"].unique()
prod_color_map = {p: c for p, c in zip(products, PALETTE_7)}

fig, ax = plt.subplots(figsize=(9, 6))
for prod in products:
    sub = df_active[df_active["Product"] == prod]
    ax.scatter(sub["Quantity"], sub["UnitPrice"],
               color=prod_color_map[prod], alpha=0.55, s=30, label=prod)
ax.set_title("Quantity Ordered vs Unit Price — Higher-priced items ordered in smaller lots")
ax.set_xlabel("Quantity"); ax.set_ylabel("Unit Price (₹)")
ax.legend(title="Product", frameon=True, fontsize=8, title_fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(CHART_DIR, "09_scatter_qty_vs_price.png"))
plt.close(); print("✅ Chart 09 saved")


# ──────────────────────────────────────────────────────────────────────────────
# CHART 10 — Revenue Heatmap: Product × Month
# ──────────────────────────────────────────────────────────────────────────────
month_order = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
heat = (
    df_active.groupby(["Product", "MonthName"])["TotalPrice"].sum()
    .unstack("MonthName")
    .reindex(columns=[m for m in month_order if m in df_active["MonthName"].unique()])
    .fillna(0)
)

fig, ax = plt.subplots(figsize=(14, 5))
sns.heatmap(
    heat / 1000, ax=ax,
    cmap="Blues", annot=True, fmt=".0f",
    linewidths=0.4, linecolor="#e0e0e0",
    cbar_kws={"label": "Revenue (₹K)"},
)
ax.set_title("Revenue Heatmap: Product × Month — Spot seasonality and top-performing combos")
ax.set_xlabel("Month"); ax.set_ylabel("Product")
fig.tight_layout()
fig.savefig(os.path.join(CHART_DIR, "10_heatmap_product_month.png"))
plt.close(); print("✅ Chart 10 saved")

print("\n🎉 All 10 charts saved to:", CHART_DIR)
