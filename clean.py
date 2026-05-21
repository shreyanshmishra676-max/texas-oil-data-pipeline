import pandas as pd
import numpy as np
import os

print("=== Day 2: Data Cleaning ===\n")

# Load the raw data
df = pd.read_csv("data/texas_wells.csv")
print(f"Raw data loaded: {len(df)} wells")

# ---- Step 1: Check for missing values ----
print("\n--- Missing Values ---")
print(df.isnull().sum())

# ---- Step 2: Remove duplicates ----
before = len(df)
df = df.drop_duplicates()
print(f"\n--- Duplicates Removed: {before - len(df)} ---")

# ---- Step 3: Fix date format ----
df["spud_date"] = pd.to_datetime(df["spud_date"])
df["year"] = df["spud_date"].dt.year
df["month"] = df["spud_date"].dt.month
print("\n--- Date column converted to datetime ✅ ---")

# ---- Step 4: Filter only Active wells ----
df_active = df[df["status"] == "Active"].copy()
print(f"\n--- Active wells only: {len(df_active)} out of {len(df)} ---")

# ---- Step 5: Add a total production column ----
# Convert gas (mcf) to oil equivalent barrels (1 mcf = 0.178 bbl)
df_active["total_production_boe"] = (
    df_active["production_oil_bbl"] + 
    df_active["production_gas_mcf"] * 0.178
).round(2)
print("\n--- Total production (BOE) column added ✅ ---")

# ---- Step 6: Basic statistics ----
print("\n--- Production Statistics ---")
print(df_active[["production_oil_bbl", "production_gas_mcf", "total_production_boe"]].describe().round(2))

# ---- Save cleaned data ----
os.makedirs("data", exist_ok=True)
df_active.to_csv("data/texas_wells_clean.csv", index=False)
print(f"\n✅ Cleaned data saved to: data/texas_wells_clean.csv")
print(f"Final dataset: {len(df_active)} active wells ready for analysis")