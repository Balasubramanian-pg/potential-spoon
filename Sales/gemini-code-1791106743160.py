from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

# Initialize Presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Color Palette & Styles
BG_COLOR = RGBColor(15, 23, 42)       # Dark Slate / Navy
CARD_BG = RGBColor(30, 41, 59)        # Lighter Slate Card
TEXT_LIGHT = RGBColor(248, 250, 252)  # Off-White
TEXT_MUTED = RGBColor(148, 163, 184)  # Muted Gray
ACCENT_BLUE = RGBColor(56, 189, 248)  # Cyan/Blue Accent

slides_data = [
    {
        "title": "SLIDE 1 | MODULE 6 & 7 | ENSEMBLE FOUNDATIONS",
        "header": "The Power of Many: Foundations of Ensemble Learning & Model Validation",
        "subtitle": "Lazy Learning, Bagging Architectures, and the Bias-Variance Tradeoff",
        "notes": "Transition from singular deterministic models to aggregated stochastic ecosystems. This 40-slide module provides comprehensive coverage of Lazy Learning algorithms (KNN), the mathematical mechanics of Ensemble Learning, and Bagging architectures utilized to stabilize high-variance models. Source: BITS Pilani Digital ML Transcripts (W6_L1_V1-V3, W7_L1_V1-V2)"
    },
    {
        "title": "SLIDE 2 | MODULE 6 & 7 | ANALYTICAL ARCHITECTURE",
        "header": "Analytical Progression & Architecture",
        "bullets": [
            "1. The Eager/Lazy Dichotomy: Paradigms of compilation.",
            "2. K-Nearest Neighbors: Proximity and Voronoi limits.",
            "3. Distance Metrics & Constraints: The Curse of Dimensionality.",
            "4. The Single-Model Flaw: Bias, Variance, and Overfitting.",
            "5. The Resolution: Ensemble Learning and the Wisdom of Crowds.",
            "6. Bagging Architectures: Bootstrap Aggregation mechanics."
        ],
        "notes": "Architecture: The presentation follows the SCR (Situation-Complication-Resolution) framework. We first establish the utility of instance-based models (KNN), explore their vulnerabilities, scale up to the flaws of singular complex models, and resolve these issues via Ensemble aggregation."
    },
    {
        "title": "SLIDE 3 | W6_L1_V1 | EAGER GENERALIZATION",
        "header": "Eager Learning: Compilation Paradigms",
        "bullets": [
            "High Training Latency: Aggressively synthesize raw matrices into rigid predictive rules before discarding historical observations.",
            "Extreme Compression: Architectures like Decision Trees and Neural Networks compress empirical data into overarching generalizations.",
            "Fast Inference: Once compiled, eager models evaluate new test vectors almost instantaneously."
        ],
        "notes": "Context: Eager Learning. 95% of models are eager. They read the textbook, summarize it into a formula, and throw the textbook away. High training latency, extremely fast inference."
    },
    {
        "title": "SLIDE 4 | W6_L1_V1 | LAZY GENERALIZATION",
        "header": "Lazy Learning: Zero Compilation",
        "bullets": [
            "Zero Compilation: Deliberately defers all mathematical modeling until a novel prediction request strictly mandates evaluation.",
            "Bypasses Hypothesis Generation: Completely avoids hypothesis generation during the training phase.",
            "Absolute Memory: Stores the exact empirical dataset arrays as the operational model itself."
        ],
        "notes": "The Paradigm Shift: Lazy learning does zero math upfront. The instances are the model. The algorithm is simply loading data arrays into RAM."
    },
    {
        "title": "SLIDE 5 | W6_L1_V1 | THE ROTE COMPLICATION",
        "header": "The Rote-Learning Complication",
        "bullets": [
            "Primitive Failure: Rote-learning architectures suffer catastrophic inference failure upon encountering entirely novel coordinate permutations.",
            "Example Test Vector: [Cool, Sunny, Fast] yields NULL (No exact historical parity found).",
            "Resilience Destruction: Demanding absolute, multi-dimensional parity destroys algorithmic flexibility."
        ],
        "notes": "Rote Failure: A database lookup is not machine learning. If a single attribute differs from all historical records, rote learning crashes."
    },
    {
        "title": "SLIDE 6 | W6_L1_V1 | PROXIMITY RESOLUTION",
        "header": "K-Nearest Neighbors: Proximity Resolution",
        "bullets": [
            "Core Heuristic: 'Birds of a feather flock together.'",
            "Continuous Approximation: Bypasses absolute parity by evaluating historical class distributions of spatially closest multidimensional coordinates."
        ],
        "notes": "The Core KNN Heuristic: 'Birds of a feather flock together.' If you cannot find an exact match, look for the data points geographically closest to the test vector."
    },
    {
        "title": "SLIDE 7 | W6_L1_V1 | ALGORITHMIC VARIABLES",
        "header": "The Parameter 'K': Defining the Pool",
        "bullets": [
            "K = 1: Evaluates singular closest vector.",
            "K = 3: Evaluates three closest vectors.",
            "K = N: Evaluates entire historical dataset (guarantees underfitting by returning global majority)."
        ],
        "notes": "Defining K: The hyperparameter controlling the size of the voting pool. Setting K=N guarantees underfitting (it simply returns the global majority class)."
    },
    {
        "title": "SLIDE 8 | W6_L1_V2 | OPERATIONAL MECHANICS",
        "header": "KNN 3-Step Inference Pipeline",
        "bullets": [
            "1. Distance Array Calculation: Compute spatial separation between test sample and ALL historical vectors.",
            "2. Proximity Isolation: Sort and extract the K minimum distances.",
            "3. Majority Resolution: Execute democratic or distance-weighted voting amongst the K pool."
        ],
        "notes": "The Bottleneck: Step 1 requires touching every single row in the training dataset. This makes KNN inference excruciatingly slow on massive matrices."
    },
    {
        "title": "SLIDE 9 | W6_L1_V2 | VORONOI GEOMETRY",
        "header": "Voronoi Cell Partitioning ($K=1$)",
        "bullets": [
            "Geometric Partitioning: Partitions the feature space into rigid, immutable Voronoi cells owned by specific training anchors.",
            "Anchor Ownership: Each anchor point 'owns' all spatial area closer to it than any adjacent point, calculated via perpendicular bisectors."
        ],
        "notes": "Voronoi Cells: The anchor point 'owns' all spatial area closer to it than any adjacent point. This is calculated via perpendicular bisectors."
    },
    {
        "title": "SLIDE 10 | W6_L1_V3 | PROXIMITY MATHEMATICS",
        "header": "Distance Metrics & Constraints",
        "bullets": [
            "Euclidean Metric: Calculates absolute vector displacement across continuous numerical dimensions.",
            "Hamming Metric: Evaluates discrete attribute mismatches across nominal categorical dimensions."
        ],
        "notes": "Metric Selection: The algorithm is blind. It only understands the mathematical distance function fed to it."
    },
    {
        "title": "SLIDE 11 | W6_L1_V3 | SCALE DOMINATION",
        "header": "The Scale Domination Flaw",
        "bullets": [
            "Magnitude Disparity: High-magnitude attributes mathematically overpower subtle variations in smaller-scale dimensions (e.g., Income vs. Height).",
            "Remediation: Requires Min-Max normalization or Z-score standardization."
        ],
        "notes": "The Scale Flaw: 100,000 squared entirely eclipses 2.0 squared. Unscaled data destroys KNN. Solution: Min-Max normalization or Z-score standardization."
    },
    {
        "title": "SLIDE 12 | W6_L1_V3 | HYPER-DIMENSIONAL SCALING",
        "header": "The Curse of Dimensionality",
        "bullets": [
            "Exponential Volume Expansion: As dimensions increase, matrix volume expands exponentially.",
            "Density Dilution: Empirical training samples scatter, rendering distance to the nearest neighbor mathematically infinite and meaningless."
        ],
        "notes": "The Curse: You cannot run KNN on 10,000 features. The space is too empty. Resolution mandates PCA compression or feature ablation."
    },
    {
        "title": "SLIDE 13 | W6_L1_V3 | ALGORITHMIC COMPLEXITY",
        "header": "KNN Computational Complexity",
        "bullets": [
            "Time Complexity: O(nd + n log k)",
            "Phase Breakdown: Distance phase (nd) combined with Isolation phase (n log k).",
            "Latency Impact: Exceptionally hostile toward massive matrices during inference."
        ],
        "notes": "Final Equation: High N (samples) or high D (dimensions) crashes the algorithm's viability in latency-sensitive environments."
    },
    {
        "title": "SLIDE 14 | W7_L1_V1 | SINGULAR MODEL VULNERABILITY",
        "header": "Transition to Ensemble Architectures",
        "bullets": [
            "Single-Point Vulnerability: Deploying singular models—whether eager trees or lazy neighbors—inherently exposes predictive architectures to fatal single-point vulnerabilities."
        ],
        "notes": "Transition: We move from individual algorithms to the meta-architectures used to stabilize them. Welcome to Ensemble Learning."
    },
    {
        "title": "SLIDE 15 | W7_L1_V1 | THE SINGULAR ORACLE VULNERABILITY",
        "header": "The Singular Oracle Problem",
        "bullets": [
            "Isolated Oracle: A singular, highly complex predictive model acts as an isolated oracle burdened by unchecked statistical blind spots.",
            "Overfitting Risk: Relying on one classifier guarantees vulnerability to data variance and localized overfitting anomalies."
        ],
        "notes": "The Flaw: Like trusting a single doctor's diagnosis for open-heart surgery. It is statistically safer to seek second opinions."
    },
    {
        "title": "SLIDE 16 | W7_L1_V1 | THE ENSEMBLE MECHANISM",
        "header": "The Wisdom of Crowds",
        "bullets": [
            "Meta-Aggregation: Training multiple distinct classifiers and aggregating predictions systematically smooths out localized errors.",
            "Empirical Resilience: Individual errors cancel out, leaving the strong, shared underlying signal intact."
        ],
        "notes": "Wisdom of Crowds: The errors of individual models cancel each other out, leaving the strong, shared underlying signal intact."
    },
    {
        "title": "SLIDE 17 | W7_L1_V1 | ARCHITECTURAL CONSTRAINTS",
        "header": "Core Design Constraints of Ensembles",
        "bullets": [
            "Algorithmic Diversity: Homogenous (all trees) vs. Heterogenous (SVM + Tree + KNN).",
            "Aggregation Logic: Majority voting (classification) or numerical averaging (regression).",
            "Network Topology: Trained in parallel isolation or sequential dependencies."
        ],
        "notes": "Design Constraints: Every ensemble method simply provides different answers to these three questions."
    },
    {
        "title": "SLIDE 18 | W7_L1_V1 | THE TRADEOFF CURVE",
        "header": "The Bias-Variance Dilemma",
        "bullets": [
            "High Bias: Underfitting (model is too simple to capture patterns).",
            "High Variance: Overfitting (model is overly complex and memorizes noise).",
            "Core Tension: Model instability is dictated mathematically by the tension between these two forces."
        ],
        "notes": "The Core Dilemma: High Bias = Underfitting. High Variance = Overfitting. Bagging and Boosting are specialized tactics to fix these specific regions."
    },
    {
        "title": "SLIDE 19 | W7_L1_V1 | STRATEGIC SPECIALIZATION",
        "header": "Bagging vs. Boosting Specialization",
        "bullets": [
            "Bagging Tactics: Constructs highly complex models and forces them to stabilize, aggressively suppressing High Variance.",
            "Boosting Tactics: Fuses multiple weak, simplistic models to escalate capacity, aggressively suppressing High Bias."
        ],
        "notes": "Strategic Deployment: If your Decision Tree is overfitting, you use Bagging. If your model is underfitting, you use Boosting."
    },
    {
        "title": "SLIDE 20 | W7_L1_V2 | BAGGING INTRODUCTION",
        "header": "Bootstrap Aggregation (Bagging)",
        "bullets": [
            "Methodology Focus: Weaponizing the Bagging methodology against high-variance overfitting in tree-based architectures."
        ],
        "notes": "Transition: Zooming in specifically on Bagging and the mechanics of preventing tree-based rote memorization."
    },
    {
        "title": "SLIDE 21 | W7_L1_V2 | THE DEEP TREE PATHOLOGY",
        "header": "The Pathology of Deep Trees",
        "bullets": [
            "Rote Memorization: Unconstrained deep decision trees perfectly memorize both fundamental patterns and stochastic noise.",
            "Resilience Collapse: Building hyper-specific rulesets on complete datasets destroys empirical performance on unseen vectors."
        ],
        "notes": "Overfitting Review: A tree with infinite depth simply memorizes every row in the database. It is not learning, it is recording."
    },
    {
        "title": "SLIDE 22 | W7_L1_V2 | INFORMATIONAL STARVATION",
        "header": "Informational Starvation via Bagging",
        "bullets": [
            "Restricted Access: No individual classifier is ever permitted to view the entire training matrix.",
            "Forced Generalization: Training on disjoint subsets forces models to generalize on varied data fragments, preventing universal noise memorization."
        ],
        "notes": "The Bagging Solution: If a model never sees the whole picture, it cannot memorize the whole picture. It is forced to generalize."
    },
    {
        "title": "SLIDE 23 | W7_L1_V2 | THE BOOTSTRAPPING PHASE",
        "header": "Phase 1: The Bootstrapping Phase",
        "bullets": [
            "Random Sampling: Strictly employs random sampling with replacement to construct K unique training bags.",
            "Duplicate & Omit: Allows specific data rows to appear multiple times in a bag while others are omitted."
        ],
        "notes": "Bootstrapping Mechanics: Random sampling with replacement is critical. It allows the same data row to appear multiple times in a bag."
    },
    {
        "title": "SLIDE 24 | W7_L1_V2 | MODEL TRAINING",
        "header": "Phase 2: Parallel Model Training",
        "bullets": [
            "Independent Training: Trains independent, unpruned classification engines exclusively on isolated bootstrapped matrices.",
            "Perfect Parallelizability: Because Bag 1 models do not depend on Bag 2 outcomes, training processes deploy simultaneously across distributed CPU cores."
        ],
        "notes": "Computational Speed: Bagging is highly efficient. You can train 500 trees simultaneously on 500 different CPU cores."
    },
    {
        "title": "SLIDE 25 | W7_L1_V2 | THE AGGREGATION PHASE",
        "header": "Phase 3: Statistical Convergence",
        "bullets": [
            "Classification Fusion: Employs Majority Voting mode calculation.",
            "Regression Fusion: Employs Numerical Averaging mean calculation to fuse diverse sub-model outputs."
        ],
        "notes": "Aggregation Logic: If 300 trees predict 'Malignant' and 200 predict 'Benign,' majority voting outputs 'Malignant.'"
    },
    {
        "title": "SLIDE 26 | W7_L1_V2 | BASE ESTIMATOR SELECTION",
        "header": "Why Decision Trees for Bagging?",
        "bullets": [
            "Structural Instability: Unpruned trees exhibit massive variance, making them mathematically ideal base estimators.",
            "Maximum Stabilization Yield: Deploying bagging over models that compile fast but are notoriously unstable maximizes system stabilization."
        ],
        "notes": "Why Trees? Unpruned trees have massive variance. Bagging is a variance-reduction tool. They are a mathematically perfect pairing."
    },
    {
        "title": "SLIDE 27 | W7_L1_V2 | SECURITY IMPLICATIONS",
        "header": "Adversarial Robustness",
        "bullets": [
            "Evasion Resistance: Modifying a single coordinate instantly flips a singular tree, but ensembles require inverting hundreds of models.",
            "Security Benefit: Extremely difficult for targeted adversarial data injections to fool 500 distinct decision trees simultaneously."
        ],
        "notes": "Robustness: A major security benefit. It is very hard to craft an adversarial attack that fools 500 different decision trees simultaneously."
    },
    {
        "title": "SLIDE 28 | W7_L1_V2 | STRUCTURAL REDUNDANCY",
        "header": "The Correlation Problem in Basic Bagging",
        "bullets": [
            "Greedy Identical Splits: If all 500 trees use the exact same root split due to a dominant feature, the ensemble creates clones rather than diverse models.",
            "Branch Redundancy: Identical information-gain searches across overlapping bootstrap bags construct functionally identical hierarchies."
        ],
        "notes": "The Core Problem with Basic Bagging: If all 500 trees use the exact same greedy split at the root node, you don't have 500 models—you have 500 clones."
    },
    {
        "title": "SLIDE 29 | W7_L1_V2 | FORCING DIVERGENCE",
        "header": "Foreshadowing: Forcing Divergence",
        "bullets": [
            "Chaotic Divergence: Systemic algorithms must forcefully inject divergence into tree construction.",
            "Random Forest Evolution: This correlation problem is the exact mathematical mandate that evolves basic bagging into Random Forests."
        ],
        "notes": "Foreshadowing: This correlation problem is the exact reason Random Forests were invented. They randomly block features to force alternative splits."
    },
    {
        "title": "SLIDE 30 | W4_L1_V3 | LOGICAL SPLITTING",
        "header": "Micro-Level: Mechanics of Logical Splitting",
        "bullets": [
            "Transition: Analyzing how an individual tree within a bag decides to construct a branch."
        ],
        "notes": "Transition: Stepping back down to the micro-level. How does an individual tree within the bag decide to construct a branch?"
    },
    {
        "title": "SLIDE 31 | W4_L1_V3 | HOMOGENEITY OBJECTIVE",
        "header": "Pure Nodes & Homogeneity",
        "bullets": [
            "Minimizing Chaos: Tree induction continuously evaluates attribute vectors to mathematically minimize categorical heterogeneity.",
            "Pure Node Objective: Seeking a geographical grouping where every captured tuple belongs strictly to a singular classification boundary."
        ],
        "notes": "The Goal of Splitting: Purity. A 50/50 mixed node offers zero predictive utility. A 100/0 node offers absolute predictive certainty."
    },
    {
        "title": "SLIDE 32 | W4_L1_V3 | CHAOS QUANTIFICATION",
        "header": "Shannon Entropy Calculation",
        "bullets": [
            "Quantifying Chaos: Measures statistical disorder within an evaluated node.",
            "Formula: Entropy = - sum(Pi * log2(Pi))",
            "Scale: Maximum entropy (1.0) at 50/50 split; Minimum entropy (0.0) at absolute purity."
        ],
        "notes": "Entropy: Maximum entropy (1.0) occurs at a perfect 50/50 split in binary classification. Minimum entropy (0.0) indicates absolute purity."
    },
    {
        "title": "SLIDE 33 | W4_L1_V3 | THE SPLITTING MECHANISM",
        "header": "Information Gain (IG)",
        "bullets": [
            "Greedy Selection: Algorithms select the attribute maximizing Information Gain locally.",
            "Uncertainty Reduction: Subtracts weighted average child entropy from parent baseline to execute the steepest uncertainty reduction."
        ],
        "notes": "Information Gain: Entropy is just a measure. IG is the actual operational metric. The greedy algorithm selects the attribute that maximizes IG."
    },
    {
        "title": "SLIDE 34 | W4_L1_V3 | GINI INDEX",
        "header": "Gini Index Alternative",
        "bullets": [
            "Misclassification Probability: Provides a computationally cheaper alternative avoiding complex logarithms.",
            "Formula: Gini = 1 - sum(Pi^2)",
            "Standard Implementation: Default metric used in standard CART implementations."
        ],
        "notes": "Gini vs Entropy: Gini avoids complex logarithmic calculations. It is the default metric used in standard CART classification trees."
    },
    {
        "title": "SLIDE 35 | W4_L1_V3 | IMPURITY METRIC COMPARISON",
        "header": "Impurity Metric Convergence",
        "bullets": [
            "Identical Convergence: Both metrics equal zero at absolute purity and peak at maximum uncertainty (0.5).",
            "Comparative Scale: Entropy peaks at 1.0 while Gini peaks at 0.5."
        ],
        "notes": "Metric Comparison: Both metrics equal zero at absolute purity and peak at maximum uncertainty."
    },
    {
        "title": "SLIDE 36 | W4_L1_V4 | PRUNING INTRODUCTION",
        "header": "Pruning & Preventing Overfitting",
        "bullets": [
            "Recursive Overload: Allowing recursive splitting to proceed unchecked mathematically guarantees structural overfitting."
        ],
        "notes": "Transition: We've established how trees split. Now we must establish how they stop."
    },
    {
        "title": "SLIDE 37 | W4_L1_V4 | MODEL REGULARIZATION",
        "header": "Pre-Pruning Mechanisms",
        "bullets": [
            "Max Depth: Limits vertical hierarchy layers.",
            "Min Samples: Prevents splitting statistically insignificant tuple volumes.",
            "Min Gain: Halts expansion if impurity reduction is negligible."
        ],
        "notes": "Pre-Pruning: Instead of bagging an unpruned tree, you can regularize a single tree. This forces the tree into the sweet spot of the bias-variance curve."
    },
    {
        "title": "SLIDE 38 | W4_L1_V4 | NODAL MASS CONSTRAINTS",
        "header": "The 2-Tuple Nodal Flaw",
        "bullets": [
            "Statistical Insignificance: Nodes processing negligible statistical mass cannot justify sweeping geometric generalizations.",
            "Artifact Modeling: Terminal nodes containing only two tuples represent severe rote memorization of random noise rather than empirical reality."
        ],
        "notes": "The 2-Tuple Flaw: Building a decision boundary based on two data points offers zero statistical confidence. Pruning prevents this."
    },
    {
        "title": "SLIDE 39 | W4_L1_V4 | INTERPRETABILITY VS PERFORMANCE",
        "header": "White-Box Validation & Transparency",
        "bullets": [
            "Instant Auditability: Capacity for instant white-box validation allows human auditors to reverse-engineer specific logic paths.",
            "Regulatory Value: A 92% accurate interpretable tree is often legally preferable to a 94% accurate opaque model in regulated industries."
        ],
        "notes": "Business Value: A 92% accurate, interpretable tree is often legally preferable to a 94% accurate, opaque neural network in regulated industries."
    },
    {
        "title": "SLIDE 40 | MODULE SYNTHESIS | CONCLUSION",
        "header": "Mastering Predictive Architecture",
        "bullets": [
            "Unified Synthesis: Balances singular model transparency against the stabilized power of aggregated crowds.",
            "Empirical Resilience: While lazy proximity metrics and eager hierarchies map reality, bagged ensembles mathematically guarantee resilience against systemic variance."
        ],
        "notes": "Grand Conclusion: We have synthesized Lazy Learning, Bias-Variance, Bagging, and Decision Tree induction into a unified theory of predictive modeling."
    }
]

for item in slides_data:
    slide = prs.slides.add_slide(blank_layout)
    
    # Background card / panel
    shape = slide.shapes.add_shape(1, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9))
    shape.fill.solid()
    shape.fill.fore_color.rgb = CARD_BG
    shape.line.color.rgb = RGBColor(51, 65, 85)
    
    # Slide Tracker / Category Header
    tb_cat = slide.shapes.add_textbox(Inches(1.2), Inches(1.2), Inches(10.5), Inches(0.5))
    p_cat = tb_cat.text_frame.paragraphs[0]
    p_cat.text = item["title"]
    p_cat.font.size = Pt(11)
    p_cat.font.bold = True
    p_cat.font.color.rgb = ACCENT_BLUE
    
    # Main Slide Header
    tb_head = slide.shapes.add_textbox(Inches(1.2), Inches(1.6), Inches(10.5), Inches(0.8))
    p_head = tb_head.text_frame.paragraphs[0]
    p_head.text = item["header"]
    p_head.font.size = Pt(22)
    p_head.font.bold = True
    p_head.font.color.rgb = TEXT_LIGHT
    
    # Subtitle or Bullets
    tb_body = slide.shapes.add_textbox(Inches(1.2), Inches(2.6), Inches(10.8), Inches(3.8))
    tf = tb_body.text_frame
    tf.word_wrap = True
    
    if "subtitle" in item:
        p_sub = tf.paragraphs[0]
        p_sub.text = item["subtitle"]
        p_sub.font.size = Pt(16)
        p_sub.font.color.rgb = TEXT_MUTED
    elif "bullets" in item:
        for idx, bullet in enumerate(item["bullets"]):
            p = tf.add_paragraph() if idx > 0 else tf.paragraphs[0]
            p.text = bullet
            p.font.size = Pt(14)
            p.font.color.rgb = TEXT_LIGHT
            p.space_after = Pt(12)
            p.level = 0
            
    # Instructor Notes
    if "notes" in item:
        notes_slide = slide.notes_slide
        text_frame = notes_slide.notes_text_frame
        text_frame.text = item["notes"]

prs.save("Foundations_of_Ensemble_Learning.pptx")