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
            "L2 regularized fit on clean training set",
            "Coefficient & Log-Odds Extraction (95% CI)"
        ]
    },
    {
        "num": 7,
        "title": "Model Refinement & Experimentation",
        "bullets": [
            "L1 (Lasso) vs. L2 (Ridge) vs. Elastic-Net penalty evaluation",
            "Handling class imbalance (balanced class weighting)"
        ]
    },
    {
        "num": 8,
        "title": "Evaluation, Calibration & Decision Boundary Tuning",
        "bullets": [
            "ROC-AUC, PR-AUC, Sensitivity, Specificity, Brier Score",
            "Custom Decision-Threshold optimization based on Cost Penalty"
        ]
    },
    {
        "num": 9,
        "title": "Business & Underwriting Translation",
        "bullets": [
            "Conversion into Risk Stratification Scorecard for Stakeholders"
        ]
    }
]

# --- SETUP FIGURE ---
fig, ax = plt.subplots(figsize=(10, 16))
ax.set_xlim(0, 10)
ax.set_ylim(0, 20)
ax.axis('off') # Hide axes

# Colors
box_fill = '#EBF5FF'       # Light blue background
box_edge = '#5B9BD5'       # Blue border
circle_fill = '#2E75B6'    # Darker blue for numbers
text_color = '#1F4E79'     # Dark blue text
bullet_color = '#333333'   # Dark gray text

# Dimensions
box_width = 8.5
box_height = 1.5
start_y = 18.5
spacing = 2.0
x_start = 0.75

# --- DRAW BOXES AND TEXT ---
for i, step in enumerate(steps):
    y_pos = start_y - (i * spacing)
    
    # 1. Draw Rounded Rectangle
    rect = patches.FancyBboxPatch(
        (x_start, y_pos - box_height), 
        box_width, 
        box