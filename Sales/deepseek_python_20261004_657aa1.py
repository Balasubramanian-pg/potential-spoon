import matplotlib.pyplot as plt
import matplotlib.patches as patches

# --- DATA ---
steps = [
    {
        "num": 1,
        "title": "Raw Tabular Data (UCI/Kaggle)",
        "bullets": []
    },
    {
        "num": 2,
        "title": "Data Cleaning & Integrity Check",
        "bullets": [
            "Replace clinical anomalies ('?', 'NaN') with NaN",
            "Correct corrupted string-numeric datatypes",
            "Binary mapping of clinical questionnaires"
        ]
    },
    {
        "num": 3,
        "title": "Missing Value Imputation & Stratification",
        "bullets": [
            "Train/Test Split (Stratified 80/20 — zero test data leakage)",
            "Median/Mode Imputation parameterized strictly on Train partition"
        ]
    },
    {
        "num": 4,
        "title": "Exploratory Data Analysis (EDA)",
        "bullets": [
            "Biomarker distribution checks (skewness, log normality)",
            "Correlation matrix & Multicollinearity screening (VIF)",
            "Clinical risk separation plots"
        ]
    },
    {
        "num": 5,
        "title": "Clinical Feature Engineering",
        "bullets": [
            "Derivation of Mean Arterial Pressure (MAP)",
            "Log transformation of skewed biomarkers (Creatinine, Urea)",
            "Robust Feature Scaling (StandardScaler)"
        ]
    },
    {
        "num": 6,
        "title": "Baseline Logistic Regression",
        "bullets": [
            "L2 regularized fit on clean training set"