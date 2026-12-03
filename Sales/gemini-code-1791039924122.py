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
        {"type": "content", "title": "Discretization converts continuous fields into discrete conceptual intervals.", "subtitle": "Generates concept hierarchies essential for decision tree algorithms.", "col1": "Binning Strategies\nSmooth noise by organizing continuous values into localized buckets.", "col2": "Equal-Width Binning\nDivides range into N intervals of equal size. (Susceptible to outliers).", "col3": "Equal-Frequency Binning\nDivides range so each bin contains the same number of tuples.", "keyword": "Concept Hierarchies", "lesson": "W2 L4 - Preprocessing", "hw": "Bin age data into equal-width intervals of 10 years."},
        # 26 - Conclusion
        {"type": "conclusion", "title": "Preprocessing is the critical bridge between raw storage and intelligence.", "subtitle": "Without rigorous reduction, integration, and normalization, algorithms optimize for noise.", "col1": "The Foundation\nKnow your objects and attributes before modeling.", "col2": "The Reality\nRaw data is inherently broken and biased.", "col3": "The Transformation\nArchitect insights through disciplined scaling and reduction.", "keyword": "End of Module", "lesson": "W2 L1-L4 Synthesis", "hw": "Begin Assignment 1: Data Cleansing Pipeline."}
    ]

    # ---------------------------------------------------------
    # HELPER FUNCTIONS FOR BAIN LAYOUT
    # ---------------------------------------------------------
    def apply_font(run, size, bold=False, color=CHARCOAL):
        run.font.name = 'Avenir Next Cyr'
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color

    def add_footer(slide, lesson, hw, num):
        # Crimson separator line
        line = slide.shapes.add_shape(MSO_SHAPE.LINE_INVERSE, Inches(0.5), Inches(6.8), Inches(12.33), Inches(0))
        line.line.color.rgb = CRIMSON
        line.line.width = Pt(1.5)
        
        # Footer text box
        txBox = slide.shapes.add_textbox(Inches(0.5), Inches(6.9), Inches(12.33), Inches(0.4))
        tf = txBox.text_frame
        p = tf.paragraphs[0]
        p.text = f"{lesson}  |  HW: {hw}                                                                                                                                   {num}"
        apply_font(p.runs[0], 10, bold=True, color=SLATE)

    def build_title_slide(slide, data, slide_num):
        tx = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11), Inches(2))
        p = tx.text_frame.paragraphs[0]
        p.text = data["title"]
        apply_font(p.runs[0], 36, bold=True, color=CRIMSON)
        
        sub = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(9), Inches(1))
        p2 = sub.text_frame.paragraphs[0]
        p2.text = data["subtitle"]
        apply_font(p2.runs[0], 18, color=SLATE)
        add_footer(slide, "Course Synthesis", "Review Module Requirements", slide_num)

    def build_separator_slide(slide, data, slide_num):
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = CRIMSON
        tx = slide.shapes.add_textbox(Inches(1), Inches(3), Inches(11), Inches(1.5))
        p = tx.text_frame.paragraphs[0]
        p.text = data["title"]
        apply_font(p.runs[0], 32, bold=True, color=RGBColor(255, 255, 255))
        add_footer(slide, "Module Transition", "Check Syllabus", slide_num)

    def build_content_slide(slide, data, slide_num):
        # Title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12), Inches(0.8))
        pt = title_box.text_frame.paragraphs[0]
        pt.text = data["title"]
        apply_font(pt.runs[0], 24, bold=True, color=CHARCOAL)
        
        # Subtitle
        sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.1), Inches(11), Inches(0.5))
        ps = sub_box.text_frame.paragraphs[0]
        ps.text = data["subtitle"]
        apply_font(ps.runs[0], 14, color=SLATE)

        # 3-Column Grid setup
        cols = [data["col1"], data["col2"], data["col3"]]
        for i, col_text in enumerate(cols):
            x_pos = Inches(0.5 + (i * 4.2))
            
            # Sub-header for column
            split_text = col_text.split('\n')
            h_text = split_text[0]
            b_text = split_text[1] if len(split_text) > 1 else ""

            # Top accent line for grid
            line = slide.shapes.add_shape(MSO_SHAPE.LINE_INVERSE, x_pos, Inches(2.2), Inches(3.8), Inches(0))
            line.line.color.rgb = SLATE
            
            box = slide.shapes.add_textbox(x_pos, Inches(2.4), Inches(3.8), Inches(2.5))
            tf = box.text_frame
            tf.word_wrap = True
            
            ph = tf.paragraphs[0]
            ph.text = h_text.upper()
            apply_font(ph.runs[0], 11, bold=True, color=SLATE)
            
            pb = tf.add_paragraph()
            pb.text = "\n" + b_text
            apply_font(pb.runs[0], 13, color=CHARCOAL)

        # Keyword Exam Badge
        if "keyword" in data:
            kw = slide.shapes.add_textbox(Inches(0.5), Inches(5.5), Inches(4), Inches(0.5))
            kw.fill.solid()
            kw.fill.fore_color.rgb = KEYWORD_BG
            pkw = kw.text_frame.paragraphs[0]
            pkw.text = data["keyword"]
            pkw.alignment = PP_ALIGN.CENTER
            apply_font(pkw.runs[0], 11, bold=True, color=CRIMSON)

        add_footer(slide, data["lesson"], data["hw"], slide_num)

    # ---------------------------------------------------------
    # GENERATOR LOOP
    # ---------------------------------------------------------
    for i, slide_data in enumerate(slides_data):
        slide = prs.slides.add_slide(blank_layout)
        slide_num = str(i + 1).zfill(2)
        
        if slide_data["type"] == "title":
            build_title_slide(slide, slide_data, slide_num)
        elif slide_data["type"] == "separator":
            build_separator_slide(slide, slide_data, slide_num)
        elif slide_data["type"] in ["content", "conclusion", "index"]:
            # Standardizing index/conclusion into the 3-column architecture for visual consistency
            if slide_data["type"] == "index":
                slide_data["subtitle"] = "Navigating the Preprocessing Pipeline"
                slide_data["col1"] = "Part 1 & 2\nData Objects, Attributes, and Formats."
                slide_data["col2"] = "Part 3\nThe Reality of Raw Data and Quality Mandates."
                slide_data["col3"] = "Part 4\nForging Insights via Data Preprocessing."
                slide_data["lesson"] = "Index"
                slide_data["hw"] = "N/A"
            build_content_slide(slide, slide_data, slide_num)

    # Save output
    prs.save('Data_Preprocessing_Master_Deck.pptx')
    print("Presentation generated successfully: Data_Preprocessing_Master_Deck.pptx")

if __name__ == '__main__':
    create_bain_deck()