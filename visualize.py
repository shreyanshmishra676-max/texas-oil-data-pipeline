import pandas as pd
import matplotlib.pyplot as plt
import os

print("=== Day 4: Visualization ===\n")

df = pd.read_csv("data/texas_wells_clean.csv")
os.makedirs("charts", exist_ok=True)

# ---- Chart 1: Total Oil Production by County ----
county = df.groupby("county")["production_oil_bbl"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
county.plot(kind="bar", color="steelblue", edgecolor="black")
plt.title("Total Oil Production by County", fontsize=16)
plt.xlabel("County", fontsize=12)
plt.ylabel("Total Oil Production (BBL)", fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/production_by_county.png")
plt.close()
print("✅ Chart 1 saved: production_by_county.png")

# ---- Chart 2: Top Operators by Total BOE ----
operators = df.groupby("operator")["total_production_boe"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
operators.plot(kind="bar", color="darkorange", edgecolor="black")
plt.title("Top Operators by Total Production (BOE)", fontsize=16)
plt.xlabel("Operator", fontsize=12)
plt.ylabel("Total Production (BOE)", fontsize=12)
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/production_by_operator.png")
plt.close()
print("✅ Chart 2 saved: production_by_operator.png")

# ---- Chart 3: Wells Drilled Per Year ----
yearly = df.groupby("year")["well_id"].count()

plt.figure(figsize=(10, 6))
yearly.plot(kind="line", marker="o", color="green", linewidth=2)
plt.title("Wells Drilled Per Year", fontsize=16)
plt.xlabel("Year", fontsize=12)
plt.ylabel("Number of Wells", fontsize=12)
plt.grid(True)
plt.tight_layout()
plt.savefig("charts/wells_per_year.png")
plt.close()
print("✅ Chart 3 saved: wells_per_year.png")

# ---- Chart 4: Well Type Distribution (Pie Chart) ----
well_types = df["well_type"].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(well_types, labels=well_types.index, autopct="%1.1f%%", startangle=140,
        colors=["#4CAF50", "#2196F3", "#FF9800"])
plt.title("Well Type Distribution", fontsize=16)
plt.tight_layout()
plt.savefig("charts/well_type_distribution.png")
plt.close()
print("✅ Chart 4 saved: well_type_distribution.png")

# ---- Chart 5: Oil vs Gas Production Scatter Plot ----
plt.figure(figsize=(10, 6))
colors = {"Oil": "blue", "Gas": "red", "Oil & Gas": "green"}
for wtype, group in df.groupby("well_type"):
    plt.scatter(group["production_oil_bbl"], group["production_gas_mcf"],
                label=wtype, alpha=0.5, color=colors[wtype])
plt.title("Oil vs Gas Production by Well Type", fontsize=16)
plt.xlabel("Oil Production (BBL)", fontsize=12)
plt.ylabel("Gas Production (MCF)", fontsize=12)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("charts/oil_vs_gas_scatter.png")
plt.close()
print("✅ Chart 5 saved: oil_vs_gas_scatter.png")

print("\n🎉 All 5 charts saved to the charts/ folder!")