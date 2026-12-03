from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_bain_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.33)  # 16:9 Widescreen
    prs.slide_height = Inches(7.5)
    
    # Brand Colors
    CRIMSON = RGBColor(177, 18, 38)     # #B11226
    CHARCOAL = RGBColor(26, 26, 26)     # #1A1A1A
    SLATE = RGBColor(85, 85, 85)        # #555555
    KEYWORD_BG = RGBColor(248, 231, 233) # #F8E7E9
    
    blank_layout = prs.slide_layouts[6]
    
    # ---------------------------------------------------------
    # SLIDE DATA (26 Slides mapped to Funnel/Answer-First flow)
    # ---------------------------------------------------------
    slides_data = [
        # 01 - Title
        {"type": "title", "title": "Architecting High-Fidelity Data: The Preprocessing Transformation Model", "subtitle": "A structural approach to operational data quality, attribute hierarchy, and dimensionality reduction."},
        # 02 - Index
        {"type": "index", "title": "Strategic Knowledge Architecture", "cols": ["1. The Building Blocks of Data", "2. Structuring Dataset Formats", "3. Raw Data Quality Reality", "4. Preprocessing Techniques"]},
        # 03 - Separator 1
        {"type": "separator", "title": "Phase 1: The Building Blocks of Data Objects & Attributes"},
        # 04 - Content: Objects
        {"type": "content", "title": "Data objects represent distinct entities within a systemic environment.", "subtitle": "Objects (tuples/records) are defined by their descriptive attributes.", "col1": "System Inputs\nEntity mapping from real-world to database.", "col2": "Object Architecture\nCustomers, patients, network nodes, or sales transactions.", "col3": "Output Mapping\nRows in tabular structures; nodes in graphical structures.", "keyword": "Exam Recall: Tuple = Object", "lesson": "W2 L1 - Building Blocks", "hw": "Ref: Han & Kamber, Ch 2.1"},
        # 05 - Content: Attributes
        {"type": "content", "title": "Attributes isolate specific, measurable characteristics of a data object.", "subtitle": "Also known as variables, features, fields, or dimensions.", "col1": "Dimensional Space\nEvery attribute adds a dimension to the dataset.", "col2": "Value Assignment\nThe mathematical or categorical observation recorded.", "col3": "Analytical Weight\nDefines the computational complexity of the model.", "keyword": "Feature = Attribute", "lesson": "W2 L1 - Building Blocks", "hw": "Map 5 attributes of a 'Patient' object."},
        # 06 - Content: Categorical
        {"type": "content", "title": "Categorical attributes establish qualitative boundaries without magnitude.", "subtitle": "Divided into Nominal (naming) and Ordinal (ranking).", "col1": "Nominal Attributes\nLabels only. No logical order. (e.g., Hair Color, Zip Code)", "col2": "Ordinal Attributes\nSequential ranking exists, but distance is unknown. (e.g., Grades, Sizes)", "col3": "Statistical Limits\nMean/Median impossible for Nominal; Mode only.", "keyword": "Nominal = Names Only", "lesson": "W2 L1 - Building Blocks", "hw": "Identify 3 ordinal metrics in your current pipeline."},
        # 07 - Content: Numeric
        {"type": "content", "title": "Numeric attributes quantify objects enabling complex statistical operations.", "subtitle": "Divided into Interval (relative) and Ratio (absolute) scales.", "col1": "Interval Scale\nMeasured in equal units; no true zero. (e.g., Temp in Celsius)", "col2": "Ratio Scale\nInherent absolute zero exists. (e.g., Age, Salary, Length)", "col3": "Mathematical Operations\nRatio allows multiplication/division; Interval allows only addition/subtraction.", "keyword": "Absolute Zero = Ratio", "lesson": "W2 L1 - Building Blocks", "hw": "Why is Kelvin a Ratio attribute but Celsius is Interval?"},
        # 08 - Content: Discrete vs Continuous
        {"type": "content", "title": "Attribute granularity dictates the allowable algorithmic transformations.", "subtitle": "Binary attributes are a specialized subset of discrete data.", "col1": "Discrete Space\nFinite or countably infinite set of values. (e.g., Word count)", "col2": "Continuous Space\nReal numbers floating point values. (e.g., Weight, Height)", "col3": "Binary Specialization\nAsymmetric (only 1 state matters) vs Symmetric (both states equal).", "keyword": "Asymmetric Binary = Rare Events", "lesson": "W2 L1 - Building Blocks", "hw": "Ref: Asymmetric binary attributes in fraud detection."},
        # 09 - Separator 2
        {"type": "separator", "title": "Phase 2: Structuring Your World - Diverse Dataset Formats"},
        # 10 - Content: Record Data
        {"type": "content", "title": "Record data architectures standardize entity tracking via relational tables.", "subtitle": "The foundational matrix for traditional enterprise data warehouses.", "col1": "Tabular Matrix\nRows = Objects; Columns = Attributes. Flat structure.", "col2": "Transaction Data\nMarket basket analysis. Each record is a set of items.", "col3": "Data Matrix\nStrictly numeric attributes natively suited for spatial algorithms.", "keyword": "Transaction = Item Sets", "lesson": "W2 L2 - Dataset Formats", "hw": "Design a relational schema for a transaction matrix."},
        # 11 - Content: Document Data
        {"type": "content", "title": "Document data requires vectorization to achieve computational viability.", "subtitle": "Text is unstructured; it must be mapped to a term-frequency space.", "col1": "Term Vectors\nDocuments become objects; words become attributes.", "col2": "Frequency Matrices\nValues represent the frequency of a term in the document.", "col3": "Sparsity Challenge\nHigh dimensionality with mostly zero values across the matrix.", "keyword": "TF-IDF Vectorization", "lesson": "W2 L2 - Dataset Formats", "hw": "Calculate term frequency for a sample 10-word document."},
        # 12 - Content: Graph Data
        {"type": "content", "title": "Graph structures model entity relationships over isolated attribute values.", "subtitle": "Prioritizes connectivity, networks, and interaction pathways.", "col1": "Node Architecture\nEntities are mapped as interconnected vertices.", "col2": "Edge Logic\nRelationships define the vectors (e.g., hyperlinks, social ties).", "col3": "Molecular Application\nMapping chemical structures and sub-graph mining.", "keyword": "Edges = Relationships", "lesson": "W2 L2 - Dataset Formats", "hw": "Ref: PageRank algorithm fundamentals."},
        # 13 - Content: Ordered Data
        {"type": "content", "title": "Ordered data integrates temporal or spatial dimensions as primary keys.", "subtitle": "Time and sequence inherently alter the meaning of the attribute values.", "col1": "Sequential Data\nOrdered events. (e.g., Customer purchase history timeline).", "col2": "Sequence/Genetic\nString sequences without timestamps. (e.g., DNA/RNA chains).", "col3": "Spatial Data\nGeographic mapping; tracking temperature across 2D/3D grids.", "keyword": "Temporal Dependency", "lesson": "W2 L2 - Dataset Formats", "hw": "Review spatial-temporal data limits in APIs."},
        # 14 - Separator 3
        {"type": "separator", "title": "Phase 3: The Reality of Raw Data & Quality Mandates"},
        # 15 - Content: Quality Mandate
        {"type": "content", "title": "Algorithmic output is strictly bounded by input data integrity.", "subtitle": "High quality is defined solely by its fitness for the intended analytical purpose.", "col1": "Accuracy & Completeness\nDoes the system reflect reality without critical missing vectors?", "col2": "Interpretability\nCan the end-user decipher the output schema and definitions?", "col3": "Timeliness\nData degrades; historical latency invalidates current modeling.", "keyword": "Garbage In, Garbage Out", "lesson": "W2 L3 - Data Quality", "hw": "Define 'Fitness for Use' in a specific corporate context."},
        # 16 - Content: Noise vs Outliers
        {"type": "content", "title": "Noise represents systemic error; outliers represent structural anomalies.", "subtitle": "Conflating the two leads to destructive data cleansing.", "col1": "Systemic Noise\nMeasurement error, faulty sensors, or transmission distortion.", "col2": "Outlier Detection\nLegitimate data points that violate expected distribution.", "col3": "Strategic Handling\nNoise is filtered; Outliers are isolated and studied for fraud.", "keyword": "Outlier = Potential Signal", "lesson": "W2 L3 - Data Quality", "hw": "Read: Anomaly Detection vs Noise Reduction."},
        # 17 - Content: Missing Values
        {"type": "content", "title": "Missing data induces structural sparsity that crashes standard models.", "subtitle": "Requires intentional imputation or strategic tuple deletion.", "col1": "Deletion Strategy\nDrop records if target attribute is missing (risks bias).", "col2": "Imputation Logic\nFill with global constant, mean, or median of class.", "col3": "Algorithmic Inference\nUse Bayesian or decision trees to predict the missing value.", "keyword": "Imputation introduces Bias", "lesson": "W2 L3 - Data Quality", "hw": "Compare Mean vs Median imputation robustness."},
        # 18 - Content: Duplication
        {"type": "content", "title": "Redundant data artificially inflates statistical weight and skews training.", "subtitle": "Often caused by merging disparate enterprise systems (e.g., legacy MDM).", "col1": "Exact Duplication\nIdentical tuples easily resolved via distinct/deduplication scripts.", "col2": "Fuzzy Duplication\nSlight spelling variations of the same entity (e.g., Jon vs John).", "col3": "Resolution Matrix\nEntity resolution algorithms map disjointed records to one true ID.", "keyword": "Entity Resolution", "lesson": "W2 L3 - Data Quality", "hw": "Write a basic exact deduplication SQL query."},
        # 19 - Content: Anomaly Detection
        {"type": "content", "title": "Visual and statistical methods isolate pipeline contamination early.", "subtitle": "Proactive detection prevents downstream warehouse corruption.", "col1": "Visual Clustering\nScatter plots immediately reveal unclustered rogue data points.", "col2": "Statistical Bounds\nZ-score thresholds flag values beyond 3 standard deviations.", "col3": "Domain Validation\nBusiness rules flag logical impossibilities (e.g., Age = -5).", "keyword": "Z-Score > 3 = Anomaly", "lesson": "W2 L3 - Data Quality", "hw": "Calculate the Z-score formula manually."},
        # 20 - Separator 4
        {"type": "separator", "title": "Phase 4: Forging High-Quality Insights - Preprocessing"},
        # 21 - Content: Pipeline Overview
        {"type": "content", "title": "Preprocessing transforms raw operational feeds into ML-ready architecture.", "subtitle": "A structured four-step pipeline ensures mathematical viability.", "col1": "Data Cleaning\nResolve noise, outliers, and sparsity. (Fixing the foundation)", "col2": "Data Integration\nMerge schemas and resolve entity conflicts across databases.", "col3": "Reduction & Transformation\nCompress dimensionality and scale attributes uniformly.", "keyword": "Preprocessing Pipeline", "lesson": "W2 L4 - Preprocessing", "hw": "Diagram a 4-step preprocessing ETL flow."},
        # 22 - Content: Integration
        {"type": "content", "title": "Integration synthesizes fragmented data spaces into unified cubes.", "subtitle": "Requires rigorous metadata management and correlation analysis.", "col1": "Schema Unification\nAligning mismatched field names (e.g., cust_id vs customer_number).", "col2": "Redundancy Checks\nCorrelation coefficients identify attributes that duplicate data.", "col3": "Data Value Conflicts\nResolving unit discrepancies (e.g., metric vs imperial metrics).", "keyword": "Correlation != Causation", "lesson": "W2 L4 - Preprocessing", "hw": "Use Pearson correlation to find redundant features."},
        # 23 - Content: Reduction
        {"type": "content", "title": "Dimensionality reduction isolates signals while eliminating redundant noise.", "subtitle": "Decreases computational overhead without sacrificing analytical integrity.", "col1": "Attribute Reduction\nEliminate irrelevant features (Forward Selection/Backward Elimination).", "col2": "Numerosity Reduction\nSampling strategies (Simple Random, Stratified) shrink volume.", "col3": "Data Cube Aggregation\nRoll-up data to higher concepts (e.g., Daily sales -> Monthly).", "keyword": "Curse of Dimensionality", "lesson": "W2 L4 - Preprocessing", "hw": "Define PCA (Principal Component Analysis)."},
        # 24 - Content: Transformation
        {"type": "content", "title": "Normalization scales varying data distributions into unified target spaces.", "subtitle": "Prevents large-magnitude attributes from dominating distance calculations.", "col1": "Min-Max Normalization\nLinearly scales data to a specific range, typically [0.0, 1.0].", "col2": "Z-Score Standardization\nCenters data around a mean of 0 with a standard deviation of 1.", "col3": "Decimal Scaling\nMoves the decimal point based on the maximum absolute value.", "keyword": "v' = (v - min) / (max - min)", "lesson": "W2 L4 - Preprocessing", "hw": "Normalize [10, 20, 30] using Min-Max [0, 1]."},
        # 25 - Content: Discretization
        {"type": "content", "title": "Discretization converts continuous fields into discrete conceptual intervals.", "subtitle": "Generat