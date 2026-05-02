# ============================================================
# PROJECT 1: Delhi AQI Dataset Analysis (Simple Terminal Version)
# ============================================================

import pandas as pd

# ---------- Step 1: Load the CSV ----------
df = pd.read_csv("delhi_ncr_aqi_dataset.csv")
print("✅ Dataset loaded successfully!\n")

# ---------- Step 2: Basic Info ----------
print("===== First 5 Rows =====")
print(df.head())

print("\n===== Last 5 Rows =====")
print(df.tail())

print("\n===== Shape (Rows, Columns) =====")
print(df.shape)

print("\n===== Column Names =====")
print(df.columns.tolist())

print("\n===== Data Types =====")
print(df.dtypes)

print("\n===== Summary Statistics =====")
print(df.describe())

print("\n===== Missing Values =====")
print(df.isnull().sum())

# ---------- Step 3: Simple Analysis ----------
print("\n===== Total Records =====")
print(len(df), "rows")

# If AQI column exists, show min, max, average
if "AQI" in df.columns:
    print("\n===== AQI Statistics =====")
    print(f"Average AQI : {df['AQI'].mean():.2f}")
    print(f"Maximum AQI : {df['AQI'].max()}")
    print(f"Minimum AQI : {df['AQI'].min()}")

# Show unique cities (if city column exists)
for col in df.columns:
    if "city" in col.lower():
        print(f"\n===== Unique Cities in '{col}' =====")
        print(df[col].unique())
        break

print("\n🎉 Analysis complete!")