"""
Script 1: Exploratory Data Analysis & Data Cleaning
Project 4 - Data Visualization | DecodeLabs Internship
"""

import pandas as pd
import numpy as np
import os

# ── Paths ────────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "sales_dataset.xlsx")
OUTPUT_PATH = os.path.join(BASE_DIR, "data", "cleaned_sales.csv")

# ── Load ─────────────────────────────────────────────────────────────────────
df = pd.read_excel(DATA_PATH)
print("=" * 60)
print("RAW DATASET OVERVIEW")
print("=" * 60)
print(f"Shape        : {df.shape[0]} rows × {df.shape[1]} columns")
print(f"Date range   : {df['Date'].min().date()} → {df['Date'].max().date()}")
print("\nColumn dtypes:")
print(df.dtypes)
print("\nMissing values:")
print(df.isnull().sum())

# ── Clean ─────────────────────────────────────────────────────────────────────
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")
df["Date"] = pd.to_datetime(df["Date"])
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["MonthName"] = df["Date"].dt.strftime("%b")
df["Quarter"] = df["Date"].dt.to_period("Q").astype(str)
df["Revenue"] = df["Quantity"] * df["UnitPrice"]   # confirm / cross-check with TotalPrice

# Remove cancelled/returned for revenue KPIs (flag kept)
df_active = df[df["OrderStatus"].isin(["Delivered", "Shipped", "Pending"])].copy()

print("\n" + "=" * 60)
print("CLEANED DATASET SUMMARY")
print("=" * 60)
print(f"Active orders     : {len(df_active)}")
print(f"Total Revenue     : ₹{df_active['TotalPrice'].sum():,.2f}")
print(f"Avg Order Value   : ₹{df_active['TotalPrice'].mean():,.2f}")
print(f"Unique Customers  : {df['CustomerID'].nunique()}")
print(f"Unique Products   : {df['Product'].nunique()}")
print(f"\nOrder Status dist :\n{df['OrderStatus'].value_counts()}")
print(f"\nTop Product by Revenue:")
print(df_active.groupby("Product")["TotalPrice"].sum().sort_values(ascending=False))

df.to_csv(OUTPUT_PATH, index=False)
print(f"\n✅ Cleaned data saved → {OUTPUT_PATH}")
