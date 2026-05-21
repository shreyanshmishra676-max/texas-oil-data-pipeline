import pandas as pd
import numpy as np

print("=== Day 3: Data Analysis ===\n")

# Load cleaned data
df = pd.read_csv("data/texas_wells_clean.csv")
print(f"Loaded {len(df)} active wells\n")

# ---- Analysis 1: Production by County ----
print("--- Top Producing Counties (Average Oil Production) ---")
county_production = df.groupby("county")["production_oil_bbl"].agg(["mean", "sum", "count"])
county_production.columns = ["avg_oil_bbl", "total_oil_bbl", "well_count"]
county_production = county_production.sort_values("total_oil_bbl", ascending=False)
print(county_production.round(2))

# ---- Analysis 2: Production by Operator ----
print("\n--- Top Operators by Total Production ---")
operator_production = df.groupby("operator")["total_production_boe"].agg(["sum", "count"])
operator_production.columns = ["total_boe", "well_count"]
operator_production = operator_production.sort_values("total_boe", ascending=False)
print(operator_production.round(2))

# ---- Analysis 3: Production by Well Type ----
print("\n--- Production by Well Type ---")
welltype = df.groupby("well_type")[["production_oil_bbl", "production_gas_mcf"]].mean().round(2)
print(welltype)

# ---- Analysis 4: Yearly Trend ----
print("\n--- Wells Drilled Per Year ---")
yearly = df.groupby("year")["well_id"].count()
print(yearly)

# ---- Analysis 5: Best performing wells ----
print("\n--- Top 5 Highest Producing Wells ---")
top_wells = df.nlargest(5, "total_production_boe")[["well_id", "operator", "county", "well_type", "total_production_boe"]]
print(top_wells.to_string(index=False))

# Save analysis results
county_production.to_csv("data/county_analysis.csv")
operator_production.to_csv("data/operator_analysis.csv")
print("\n✅ Analysis complete! Results saved to data/ folder")