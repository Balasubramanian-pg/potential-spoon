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
        "Planned_Imputation_Strategy": "Mode imputation on training split",
        "Planned_Feature_Transformation": "Binary map: normal=0, abnormal=1",
        "Clinical_Relevance": "Pyuria flags acute or chronic renal/urinary tract inflammation"
    },
    {
        "Variable_Name": "pcc",
        "Display_Name": "Pus Cell Clumps",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object",
        "Target_Type": "binary",
        "Units_or_Levels": "[notpresent, present]",
        "Known_Anomalies_Missingness": "~4 missing values",
        "Planned_Imputation_Strategy": "Mode imputation ('notpresent')",
        "Planned_Feature_Transformation": "Binary map: notpresent=0, present=1",
        "Clinical_Relevance": "Aggregate white cell casts signify upper urinary/pyelonephritic injury"
    },
    {
        "Variable_Name": "ba",
        "Display_Name": "Bacteria",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object",
        "Target_Type": "binary",
        "Units_or_Levels": "[notpresent, present]",
        "Known_Anomalies_Missingness": "~4 missing values",
        "Planned_Imputation_Strategy": "Mode imputation ('notpresent')",
        "Planned_Feature_Transformation": "Binary map: notpresent=0, present=1",
        "Clinical_Relevance": "Infection exacerbates rapid loss of renal filtration"
    },
    {
        "Variable_Name": "bgr",
        "Display_Name": "Blood Glucose Random",
        "Variable_Role": "Input Feature",
        "Raw_Type": "float64 / object",
        "Target_Type": "float64",
        "Units_or_Levels": "mg/dL (22 to 490)",
        "Known_Anomalies_Missingness": "~44 missing values; pronounced right skew",
        "Planned_Imputation_Strategy": "Median imputation on train split",
        "Planned_Feature_Transformation": "Log1p transformation + StandardScaler",
        "Clinical_Relevance": "Direct driver of diabetic glomerulosclerosis and microangiopathy"
    },
    {
        "Variable_Name": "bu",
        "Display_Name": "Blood Urea",
        "Variable_Role": "Input Feature",
        "Raw_Type": "float64 / object",
        "Target_Type": "float64",
        "Units_or_Levels": "mg/dL (1.5 to 391)",
        "Known_Anomalies_Missingness": "~19 missing values; severe right skew",
        "Planned_Imputation_Strategy": "Median imputation on train split",
        "Planned_Feature_Transformation": "Log1p transform; used in engineered BUN/Creatinine ratio",
        "Clinical_Relevance": "Protein nitrogen clearance failure indicator (azotemia)"
    },
    {
        "Variable_Name": "sc",
        "Display_Name": "Serum Creatinine",
        "Variable_Role": "Input Feature",
        "Raw_Type": "float64 / object",
        "Target_Type": "float64",
        "Units_or_Levels": "mg/dL (0.4 to 76.0)",
        "Known_Anomalies_Missingness": "~17 missing values; heavy right skew and severe outliers",
        "Planned_Imputation_Strategy": "Median imputation on train split",
        "Planned_Feature_Transformation": "Log1p transform + StandardScaler; BUN/SC ratio",
        "Clinical_Relevance": "Key laboratory biomarker reflecting glomerular filtration rate (GFR)"
    },
    {
        "Variable_Name": "sod",
        "Display_Name": "Serum Sodium",
        "Variable_Role": "Input Feature",
        "Raw_Type": "float64 / object",
        "Target_Type": "float64",
        "Units_or_Levels": "mEq/L (4.5 to 163)",
        "Known_Anomalies_Missingness": "~87 missing values; typographical errors in low values",
        "Planned_Imputation_Strategy": "Median imputation on train split",
        "Planned_Feature_Transformation": "StandardScaler",
        "Clinical_Relevance": "Electrolyte regulation failure reflects advanced tubular damage"
    },
    {
        "Variable_Name": "pot",
        "Display_Name": "Serum Potassium",
        "Variable_Role": "Input Feature",
        "Raw_Type": "float64 / object",
        "Target_Type": "float64",
        "Units_or_Levels": "mEq/L (2.5 to 47.0)",
        "Known_Anomalies_Missingness": "~88 missing values; extreme outliers present",
        "Planned_Imputation_Strategy": "Median imputation on train split",
        "Planned_Feature_Transformation": "RobustScaler or Log1p transform",
        "Clinical_Relevance": "Hyperkalemia is a critical complication of impaired potassium secretion"
    },
    {
        "Variable_Name": "hemo",
        "Display_Name": "Hemoglobin",
        "Variable_Role": "Input Feature",
        "Raw_Type": "float64 / object",
        "Target_Type": "float64",
        "Units_or_Levels": "g/dL (3.1 to 17.8)",
        "Known_Anomalies_Missingness": "~52 missing values",
        "Planned_Imputation_Strategy": "Median imputation on train split",
        "Planned_Feature_Transformation": "StandardScaler",
        "Clinical_Relevance": "Normocytic anemia develops secondary to deficient renal erythropoietin"
    },
    {
        "Variable_Name": "pcv",
        "Display_Name": "Packed Cell Volume",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object (string digits)",
        "Target_Type": "float64",
        "Units_or_Levels": "% (9 to 54)",
        "Known_Anomalies_Missingness": "~70 missing values; string formatting ('\\t43')",
        "Planned_Imputation_Strategy": "Strip whitespace/tabs, cast to float, impute with median",
        "Planned_Feature_Transformation": "StandardScaler",
        "Clinical_Relevance": "Hematocrit surrogate directly corroborating hemoglobin deficit"
    },
    {
        "Variable_Name": "wc",
        "Display_Name": "White Blood Cell Count",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object (string digits)",
        "Target_Type": "float64",
        "Units_or_Levels": "cells/cumm (2200 to 26400)",
        "Known_Anomalies_Missingness": "~105 missing values; string artifacts ('\\t8400')",
        "Planned_Imputation_Strategy": "Strip whitespace/tabs, cast to float, impute with median",
        "Planned_Feature_Transformation": "Log1p transform + StandardScaler",
        "Clinical_Relevance": "Systemic inflammatory state tracking chronic disease burden"
    },
    {
        "Variable_Name": "rc",
        "Display_Name": "Red Blood Cell Count",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object (string digits)",
        "Target_Type": "float64",
        "Units_or_Levels": "millions/cmm (2.1 to 8.0)",
        "Known_Anomalies_Missingness": "~130 missing values; whitespace and tab corruption",
        "Planned_Imputation_Strategy": "Strip whitespace/tabs, cast to float, impute with median",
        "Planned_Feature_Transformation": "StandardScaler",
        "Clinical_Relevance": "Erythrocyte depletion confirms renal anemia syndrome"
    },
    {
        "Variable_Name": "htn",
        "Display_Name": "Hypertension History",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object",
        "Target_Type": "binary",
        "Units_or_Levels": "[yes, no]",
        "Known_Anomalies_Missingness": "~2 missing values; trailing spaces present",
        "Planned_Imputation_Strategy": "Mode imputation ('no')",
        "Planned_Feature_Transformation": "Binary map: no=0, yes=1",
        "Clinical_Relevance": "Major vascular etiology accelerating renal disease progression"
    },
    {
        "Variable_Name": "dm",
        "Display_Name": "Diabetes Mellitus History",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object",
        "Target_Type": "binary",
        "Units_or_Levels": "[yes, no]",
        "Known_Anomalies_Missingness": "~2 missing values; typo anomalies ('\\tyes', ' yes', 'no')",
        "Planned_Imputation_Strategy": "Clean string casing, mode imputation",
        "Planned_Feature_Transformation": "Binary map: no=0, yes=1",
        "Clinical_Relevance": "Primary etiology of diabetic nephropathy (key study variable)"
    },
    {
        "Variable_Name": "cad",
        "Display_Name": "Coronary Artery Disease",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object",
        "Target_Type": "binary",
        "Units_or_Levels": "[yes, no]",
        "Known_Anomalies_Missingness": "~2 missing values; typo anomalies ('\\tno')",
        "Planned_Imputation_Strategy": "Clean string casing, mode imputation ('no')",
        "Planned_Feature_Transformation": "Binary map: no=0, yes=1",
        "Clinical_Relevance": "Cardiovascular comorbidity (Cardiorenal Syndrome interaction)"
    },
    {
        "Variable_Name": "appet",
        "Display_Name": "Appetite Status",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object",
        "Target_Type": "binary",
        "Units_or_Levels": "[good, poor]",
        "Known_Anomalies_Missingness": "~1 missing value",
        "Planned_Imputation_Strategy": "Mode imputation ('good')",
        "Planned_Feature_Transformation": "Binary map: good=0, poor=1",
        "Clinical_Relevance": "Uremic toxicity induces anorexia and metabolic acidosis"
    },
    {
        "Variable_Name": "pe",
        "Display_Name": "Pedal Edema",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object",
        "Target_Type": "binary",
        "Units_or_Levels": "[yes, no]",
        "Known_Anomalies_Missingness": "~1 missing value",
        "Planned_Imputation_Strategy": "Mode imputation ('no')",
        "Planned_Feature_Transformation": "Binary map: no=0, yes=1",
        "Clinical_Relevance": "Sodium/fluid retention symptom due to loss of renal clearance"
    },
    {
        "Variable_Name": "ane",
        "Display_Name": "Anemia Status",
        "Variable_Role": "Input Feature",
        "Raw_Type": "object",
        "Target_Type": "binary",
        "Units_or_Levels": "[yes, no]",
        "Known_Anomalies_Missingness": "~1 missing value",
        "Planned_Imputation_Strategy": "Mode imputation ('no')",
        "Planned_Feature_Transformation": "Binary map: no=0, yes=1",
        "Clinical_Relevance": "Symptomatic presentation of chronic hypoproliferative anemia"
    },
    {
        "Variable_Name": "class",
        "Display_Name": "Renal Disease Status (Target)",
        "Variable_Role": "Target Variable",
        "Raw_Type": "object",
        "Target_Type": "binary int",
        "Units_or_Levels": "[ckd, notckd]",
        "Known_Anomalies_Missingness": "Typo in raw data ('ckd\\t' present in multiple rows)",
        "Planned_Imputation_Strategy": "No imputation; strip whitespace and invalid characters",
        "Planned_Feature_Transformation": "Binary map: notckd=0 (Negative), ckd=1 (Positive/At-Risk)",
        "Clinical_Relevance": "Primary prediction target for classification and odds-ratio analysis"
    }
]
df_dictionary = pd.DataFrame(dictionary_data)

# -------------------------------------------------------------
# 4. Save to Excel with Professional Formatting
# -------------------------------------------------------------
excel_filename = r"C:\Users\ASUS\Downloads\chronic+kidney+disease\Chronic_Kidney_Disease\Chronic_Kidney_Disease\Apex_Project.xlsx"
print(f"Writing to Excel workbook: '{excel_filename}'...")

with pd.ExcelWriter(excel_filename, engine="openpyxl") as writer:
    df_metadata.to_excel(writer, sheet_name="Dataset_Overview", index=False)
    df_dictionary.to_excel(writer, sheet_name="Data_Dictionary", index=False)
    df_raw_complete.to_excel(writer, sheet_name="Raw_Dataset", index=False)
    
    wb = writer.book
    
    # Styling specifications
    header_fill = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    cell_border = Border(
        left=Side(style='thin', color='E0E0E0'),
        right=Side(style='thin', color='E0E0E0'),
        top=Side(style='thin', color='E0E0E0'),
        bottom=Side(style='thin', color='E0E0E0')
    )
    
    for ws in wb.worksheets:
        ws.views.sheetView[0].showGridLines = True
        ws.freeze_panes = "A2"  # Freeze top row
        
        # Style header row
        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        
        # Format body cells and auto-adjust column widths
        for col in ws.columns:
            max_len = 0
            col_letter = col[0].column_letter
            for cell in col:
                if cell.row != 1:
                    cell.border = cell_border
                    cell.alignment = Alignment(vertical="center")
                val_str = str(cell.value or '')
                if len(val_str) > max_len:
                    max_len = len(val_str)
            
            # Bound column widths between 12 and 45 characters
            ws.column_dimensions[col_letter].width = min(max(max_len + 3, 12), 45)

print("Workbook generated successfully!")
print("Sheets included:")
print("  1. 'Dataset_Overview' - Project & metadata summary")
print("  2. 'Data_Dictionary'  - Attribute-level clinical mappings")
print(f"  3. 'Raw_Dataset'      - Complete raw data ({df_raw_complete.shape[0]} rows x {df_raw_complete.shape[1]} columns)")