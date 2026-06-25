"""
run_all.py — Master runner for Project 4
Executes all scripts in order:
  1. EDA & Cleaning
  2. Visualizations (10 charts)
  3. KPI Summary
"""

import subprocess, sys, os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
scripts = [
    "scripts/01_eda_cleaning.py",
    "scripts/02_visualizations.py",
    "scripts/03_kpi_summary.py",
]

print("=" * 60)
print("  PROJECT 4: DATA VISUALIZATION — DecodeLabs Internship")
print("=" * 60)

for script in scripts:
    path = os.path.join(BASE_DIR, script)
    print(f"\n▶ Running {script} ...")
    result = subprocess.run([sys.executable, path], capture_output=False)
    if result.returncode != 0:
        print(f"❌ {script} failed with code {result.returncode}")
        sys.exit(1)

print("\n" + "=" * 60)
print("  ✅ ALL SCRIPTS COMPLETE")
print("  📁 Check /charts/ for all 10 visualizations")
print("  📁 Check /data/   for cleaned_sales.csv")
print("  📁 Check /report/ for the final summary report")
print("=" * 60)
