import os
import sys
import pandas as pd

print("==========================================================")
print("   HEALTHCARE ELT PIPELINE - MULTI-SOURCE US DATA RUNNER   ")
print("==========================================================")

os.makedirs("include/data", exist_ok=True)

# Step 1: Ingestion from Multiple Sources
print("\n[Step 1/4] Ingesting Multi-Source Healthcare Data...")

# A. California HCAI Hospice Data
excel_file = "hospice-demographics-18-23-dataset.xlsx"
df_hospice = pd.read_excel(excel_file)
df_hospice.to_parquet("include/data/staged_hospice_demographics.parquet", index=False)
print(f"  [1] California HCAI Hospice: {len(df_hospice)} records extracted.")

# B. openFDA Adverse Events
from include.scripts.api_fetcher import (
    fetch_openfda_adverse_events,
    fetch_openfda_recalls,
    fetch_cdc_chronic_disease_indicators,
    fetch_disease_surveillance_data
)

df_fda_events = fetch_openfda_adverse_events(limit=100)
df_fda_events.to_parquet("include/data/staged_fda_events.parquet", index=False)
print(f"  [2] openFDA Adverse Events: {len(df_fda