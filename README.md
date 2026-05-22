# Texas Oil & Gas Well Data Pipeline

A complete data pipeline project built using Python that extracts, cleans, analyzes, and visualizes Texas oil & gas well production data from the Railroad Commission of Texas (RRC).

---

## Project Overview

This project simulates a real-world data engineering pipeline with the following stages:

| Stage | Script | Description |
|-------|--------|-------------|
| Extraction | `extract.py` | Generates a structured dataset of 500 Texas oil & gas wells |
| Cleaning | `clean.py` | Cleans, parses, and filters data to 367 active wells |
| Analysis | `analyze.py` | Aggregates production data by county, operator, and well type |
| Visualization | `visualize.py` | Produces 5 charts showing production trends and distributions |

---

## Key Findings

- **Top County:** Anadarko with 1,932,624 BBL total oil production
- **Top Operator:** Chevron with 2,615,819 BOE total production
- **Peak Drilling Year:** 2016-2017 with 92 wells drilled per year
- **Best Well:** TX-00393 (Chevron, Permian Basin) at 65,571 BOE

---

## Tech Stack

- Python 3.14
- Pandas
- Matplotlib
- NumPy
- Git & GitHub

---

## Project Structure# texas-oil-data-pipeline
Python-based data pipeline project for extracting, cleaning, analyzing, and visualizing Texas RRC oil &amp; gas well production data.

texas-oil-data-pipeline/
│
├── extract.py           # Data extraction script
├── clean.py             # Data cleaning script
├── analyze.py           # Data analysis script
├── visualize.py         # Data visualization script
│
├── data/
│   ├── texas_wells.csv          # Raw dataset
│   ├── texas_wells_clean.csv    # Cleaned dataset
│   ├── county_analysis.csv      # County-level analysis
│   └── operator_analysis.csv    # Operator-level analysis
│
└── charts/
├── production_by_county.png
├── production_by_operator.png
├── wells_per_year.png
├── well_type_distribution.png
└── oil_vs_gas_scatter.png

---

## Pipeline Concepts Demonstrated

- **Data Ingestion** — sourcing and loading raw data
- **Parsing** — converting date strings to datetime format
- **Data Wrangling** — handling nulls, duplicates, filtering
- **Normalization** — converting gas (MCF) to oil equivalent (BOE)
- **Feature Engineering** — creating total_production_boe column
- **Aggregation** — GroupBy operations for county and operator analysis
- **Trend Analysis** — yearly drilling patterns
- **Data Visualization** — bar charts, line graphs, pie charts, scatter plots

---

*Project developed as part of a data engineering internship assessment.*