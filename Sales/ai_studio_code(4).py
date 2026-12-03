import pandas as pd
from ucimlrepo import fetch_ucirepo
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

# -------------------------------------------------------------
# 1. Fetch raw dataset directly from UCI ML Repository
# -------------------------------------------------------------
print("Fetching dataset id=336 from UCI ML Repository...")
ckd = fetch_ucirepo(id=336)

# Features (400 rows x 24 columns) & Target (400 rows x 1 column)
X = ckd.data.features
y = ckd.data.targets

# Combine into a single complete tabular dataframe (400 x 25)
df_raw_complete = pd.concat([X, y], axis=1)
print(f"Data successfully fetched: {df_raw_complete.shape[0]} rows, {df_raw_complete.shape[1]} columns.")

# -------------------------------------------------------------
# 2. Sheet 1: High-Level Dataset Metadata
# -------------------------------------------------------------
metadata_data = {
    "Metadata Field": [
        "Project Title",
        "Apex Problem Statement ID",
        "Target Domain",
        "Primary ML Model",
        "Dataset Name",
        "UCI Dataset ID",
        "Source URL",
        "Total Observations (Rows)",
        "Total Attributes (Columns)",
        "Input Features Count",
        "Target Variable",
        "Target Class Breakdown",
        "Class Balance Status",
        "Data Hygiene State",
        "Document Purpose"
    ],
    "Value / Description": [
        "Diabetic Nephropathy & Chronic Kidney Disease Risk Prediction",
        "N1: Disease Risk Prediction",
        "Healthcare Screening & Insurance Underwriting",
        "Logistic Regression (regularized with calibrated decision threshold)",
        "Chronic Kidney Disease Dataset (UCI Machine Learning Repository)",
        "336",
        "https://archive.ics.uci.edu/dataset/336/chronic+kidney+disease",
        "400 patients",
        "25 (24 features + 1 target)",
        "24 (11 continuous/discrete numeric, 13 nominal/categorical)",
        "class",
        "250 ckd (62.5%), 150 notckd (37.5%)",
        "Moderately imbalanced; addressed via cost-sensitive decision calibration",
        "Raw tabular data containing missing values (?), whitespace, and tab artifacts",
        "Apex Project 1 - Week 2 Data Dictionary Deliverable"
    ]
}
df_metadata = pd.DataFrame(metadata_data)

# -------------------------------------------------------------
# 3. Sheet 2: Clinical Data Dictionary (25 variables)
# -------------------------------------------------------------
dictionary_data = [
    {
        "Variable_Name": "age",
        "Display_Name": "Patient Age",
        "Variable_Role": "Input Feature",
        "Raw_Type": "float64 / object",
        "Target_Type": "float64",
        "Units_or_Levels": "Years (2 to 90)",
        "Known_Anomalies_Missingness": "~9 missing values; recorded as '?' in raw files",
        "Planned_Imputation_Strategy": "Median imputation computed strictly on training partition",
        "Planned_Feature_Transformation": "StandardScaler normalization",
        "Clinical_Relevance": "Age is an independent vascular risk factor; renal filtration declines with age"
    },
    {
        "Variable_Name": "bp",
        "Display_Name": "Blood Pressure",
        "Variable_Role": "Input Feature",
        "Raw_Type": "float64 / object",
        "Target_Type": "float64",
        "Units_or_Levels": "mm Hg (diastolic, 50 to 180)",
        "Known_Anomalies_Missingness": "~12 missing values; physiological outliers present",
        "Planned_Imputation_Strategy": "Training set median imputation",
        "Planned_Feature_Transformation": "StandardScaler; feature in interaction term with age",
        "Clinical_Relevance": "Systemic hypertension causes intraglomerular capillary hypertension"
    },
    {
        "Variable_Name": "sg",
        "Display_Name": "Specific Gravity",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object / float64",
        "Target_Type": "categorical",
        "Units_or_Levels": "[1.005, 1.010, 1.015, 1.020, 1.025]",
        "Known_Anomalies_Missingness": "~47 missing values; discrete physical density measurement",
        "Planned_Imputation_Strategy": "Mode imputation on training split",
        "Planned_Feature_Transformation": "Ordinal encoding or One-Hot Encoding",
        "Clinical_Relevance": "Reflects the kidney's tubular concentrating capacity"
    },
    {
        "Variable_Name": "al",
        "Display_Name": "Albumin",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object / float64",
        "Target_Type": "ordinal / int64",
        "Units_or_Levels": "Dipstick scale: 0, 1, 2, 3, 4, 5",
        "Known_Anomalies_Missingness": "~46 missing values; clinical indicator of protein leak",
        "Planned_Imputation_Strategy": "Mode (0) imputation on train split",
        "Planned_Feature_Transformation": "Ordinal scale preserved as discrete numeric",
        "Clinical_Relevance": "Cardinal biomarker of glomerular barrier disruption (albuminuria)"
    },
    {
        "Variable_Name": "su",
        "Display_Name": "Sugar",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object / float64",
        "Target_Type": "ordinal / int64",
        "Units_or_Levels": "Dipstick scale: 0, 1, 2, 3, 4, 5",
        "Known_Anomalies_Missingness": "~49 missing values",
        "Planned_Imputation_Strategy": "Mode (0) imputation on train split",
        "Planned_Feature_Transformation": "Ordinal scale preserved as discrete numeric",
        "Clinical_Relevance": "Glycosuria indicates blood sugar exceeding renal absorption threshold"
    },
    {
        "Variable_Name": "rbc",
        "Display_Name": "Red Blood Cells (Urine)",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object",
        "Target_Type": "binary",
        "Units_or_Levels": "[normal, abnormal]",
        "Known_Anomalies_Missingness": "~152 missing values (high missingness)",
        "Planned_Imputation_Strategy": "Impute with mode or treat missing as separate indicator",
        "Planned_Feature_Transformation": "Binary map: normal=0, abnormal=1",
        "Clinical_Relevance": "Hematuria indicates structural or inflammatory glomerular damage"
    },
    {
        "Variable_Name": "pc",
        "Display_Name": "Pus Cell (Urine)",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object",
        "Target_Type": "binary",
        "Units_or_Levels": "[normal, abnormal]",
        "Known_Anomalies_Missingness": "~65 missing values",
        "Planned_Imputation_Strategy": "Mode impu