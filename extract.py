import pandas as pd
import numpy as np
import os

print("Generating Texas RRC Oil & Gas Well Dataset...")

# Set random seed for reproducibility
np.random.seed(42)

num_wells = 500

# Generate realistic Texas well data
data = {
    "well_id": [f"TX-{str(i).zfill(5)}" for i in range(1, num_wells + 1)],
    "api_number": [f"42-{np.random.randint(100,500)}-{np.random.randint(10000,99999)}" for _ in range(num_wells)],
    "operator": np.random.choice(["ExxonMobil", "Chevron", "ConocoPhillips", "Pioneer Natural Resources", "EOG Resources"], num_wells),
    "county": np.random.choice(["Permian", "Eagle Ford", "Barnett", "Haynesville", "Anadarko"], num_wells),
    "latitude": np.random.uniform(25.8, 36.5, num_wells).round(6),
    "longitude": np.random.uniform(-106.6, -93.5, num_wells).round(6),
    "well_type": np.random.choice(["Oil", "Gas", "Oil & Gas"], num_wells),
    "spud_date": pd.date_range(start="2015-01-01", periods=num_wells, freq="3D").strftime("%Y-%m-%d"),
    "production_oil_bbl": np.random.randint(100, 50000, num_wells),
    "production_gas_mcf": np.random.randint(500, 100000, num_wells),
    "well_depth_ft": np.random.randint(5000, 15000, num_wells),
    "status": np.random.choice(["Active", "Inactive", "Plugged"], num_wells, p=[0.7, 0.2, 0.1])
}

df = pd.DataFrame(data)

# Save to CSV
os.makedirs("data", exist_ok=True)
df.to_csv("data/texas_wells.csv", index=False)

print(f"Dataset created with {len(df)} wells!")
print(f"\nColumns: {list(df.columns)}")
print(f"\nPreview:")
print(df.head())
print(f"\nFile saved to: data/texas_wells.csv")