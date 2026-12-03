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
        box_height,
        boxstyle="round,pad=0.1,rounding_size=0.3",
        edgecolor=box_edge,
        facecolor=box_fill,
        linewidth=2
    )
    ax.add_patch(rect)
    
    # 2. Draw Number Circle
    circle = patches.Circle(
        (x_start + 0.5, y_pos - box_height/2), 
        radius=0.3, 
        facecolor=circle_fill, 
        edgecolor='none'
    )
    ax.add_patch(circle)
    ax.text(
        x_start + 0.5, y_pos - box_height/2, 
        str(step["num"]), 
        ha='center', va='center', 
        color='white', fontsize=14, fontweight='bold'
    )
    
    # 3. Add Title
    ax.text(
        x_start + 1.2, y_pos - 0.35, 
        step["title"], 
        ha='left', va='center', 
        color=text_color, fontsize=12, fontweight='bold'
    )
    
    # 4. Add Bullets (if any)
    if step["bullets"]:
        bullet_text = "\n".join([f"• {b}" for b in step["bullets"]])
        ax.text(
            x_start + 1.2, y_pos - 0.75, 
            bullet_text, 
            ha='left', va='top', 
            color=bullet_color, fontsize=10
        )
    
    # 5. Draw Arrow (if not the last box)
    if i < len(steps) - 1:
        arrow = patches.FancyArrowPatch(
            (x_start + box_width/2, y_pos - box_height - 0.1),
            (x_start + box_width/2, y_pos - spacing + 0.1),
            arrowstyle='->', mutation_scale=20, 
            color=box_edge, linewidth=2
        )
        ax.add_patch(arrow)

# Save the image
plt.savefig('flowchart.png', dpi=300, bbox_inches='tight')
plt.show()