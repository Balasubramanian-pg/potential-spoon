    # Week 03 — Data Quality and Issues

    > **Trimester 1 | Data Pre-processing | Week 03**
    >
    > Focus: Identifying, measuring, and resolving data quality problems before modeling.

    ---

    ## Section 1: Data Quality Dimensions (The 6-Core Framework)

    Data quality is measured across six orthogonal dimensions. Each dimension has a **quantitative score**:

    $$
    \text{DQ Score} = \frac{1}{6} \sum_{i=1}^{6} w_i \cdot Q_i(d) \quad \text{where} \quad \sum w_i = 1
    $$

    | Dimension | Definition | Metric Formula |
    |-----------|-----------|----------------|
    | **Completeness** | Presence of required values | $C = \frac{|\text{non-null}|}{|\text{total records}|} \times 100$ |
    | **Uniqueness** | No unintended duplicates | $U = \frac{|\text{distinct}|}{|\text{total}|} \times 100$ |
    | **Validity** | Conforms to domain rules | $V = \frac{|\text{valid}|}{|\text{total}|} \times 100$ |
    | **Accuracy** | Matches ground truth | $A = 1 - \frac{|\text{errors}|}{|\text{sample}|}$ |
    | **Consistency** | Cross-system agreement | $S = \frac{|\text{matching}|}{|\text{compared}|} \times 100$ |
    | **Timeliness** | Data freshness | $T = \max(0, 1 - \frac{t_{\text{now}} - t_{\text{last}}}{t_{\text{max}}})$ |

    ### Mermaid: Quality Assessment Pipeline

    ```mermaid
    flowchart LR
        A[Raw Dataset] --> B[Completeness Check]
        B --> C[Uniqueness Check]
        C --> D[Validity Check]
        D --> E[Accuracy Audit]
        E --> F[Consistency Check]
        F --> G[Timeliness Check]
        G --> H{Score ≥ 85%?}
        H -->|Yes| I[Proceed to Model]
        H -->|No| J[Remediation Loop]
        J --> B
    ```

    ---

    ## Section 2: Missing Values — Mechanisms & Imputation

    ### Missing Data Mechanisms (Rubin's Taxonomy)

    Let $R$ be the missingness indicator and $Y$ the data:

    | Mechanism | Mathematical Condition | Handling Strategy |
    |-----------|----------------------|-------------------|
    | **MCAR** | $P(R|Y_{\text{obs}}, Y_{\text{mis}}) = P(R)$ | Listwise deletion valid |
    | **MAR** | $P(R|Y_{\text{obs}}, Y_{\text{mis}}) = P(R|Y_{\text{obs}})$ | Multiple imputation |
    | **MNAR** | $P(R|Y_{\text{obs}}, Y_{\text{mis}}) = P(R|Y_{\text{mis}})$ | Selection models / pattern-mixture |

    ### Little's MCAR Test

    $$
    \chi^2 = \sum_{j=1}^{k} \frac{(O_j - E_j)^2}{E_j} \sim \chi^2_{(k-1)}
    $$

    where $O_j$ = observed missing pattern frequency, $E_j$ = expected under MCAR.

    ### Imputation Methods

    **Mean/Median Imputation:**
    ```python
    import numpy as np
    import pandas as pd
    from sklearn.impute import SimpleImputer

    # Mean imputation
    mean_imputer = SimpleImputer(strategy='mean')
    X_imputed = mean_imputer.fit_transform(X)

    # Formula: x̂_i = μ for all missing x_i
    # Bias: Var(β̂) underestimated by factor (1 - γ) where γ = missing proportion
    ```

    **KNN Imputation:**
    ```python
    from sklearn.impute import KNNImputer

    # k-nearest neighbors imputation
    knn_imputer = KNNImputer(n_neighbors=5, weights='distance')
    X_knn = knn_imputer.fit_transform(X)

    # Distance-weighted mean of k neighbors:
    # x̂_i = Σ_{j∈N_k(i)} w_j · x_j / Σ w_j
    # where w_j = 1/d(i,j) or exp(-d(i,j)²/2σ²)
    ```

    **MICE (Multiple Imputation by Chained Equations):**
    ```python
    from sklearn.experimental import enable_iterative_imputer
    from sklearn.impute import IterativeImputer

    mice = IterativeImputer(max_iter=10, random_state=42)
    X_mice = mice.fit_transform(X)

    # Iterative process:
    # For each feature j with missing values:
    #   1. Initialize missing with mean
    #   2. Regress Y_j ~ Y_{-j} using observed
    #   3. Predict & add noise: ŷ = Xβ + ε, ε ~ N(0, σ²)
    #   4. Repeat until convergence: |θ^(t) - θ^(t-1)| < ε
    ```

    ### Mermaid: Missing Value Handling Decision Tree

    ```mermaid
    flowchart TD
        A[Detect Missing Values] --> B{Missing % < 5%?}
        B -->|Yes| C[Listwise Deletion]
        B -->|No| D{MCAR Test Pass?}
        D -->|Yes| E[Mean/Median Imputation]
        D -->|No| F{MAR or MNAR?}
        F -->|MAR| G[MICE / KNN Imputation]
        F -->|MNAR| H[Selection Model]
        F -->|Unknown| I[Multiple Imputation + Sensitivity]
        G --> J[Evaluate Imputation Quality]
        H --> J
        I --> J
        E --> J
        C --> J
        J --> K{RMSE_acceptable?}
        K -->|Yes| L[Proceed]
        K -->|No| M[Try Alternative Method]
        M --> G
    ```

    ---

    ## Section 3: Duplicate Data Detection & Deduplication

    ### Exact vs. Fuzzy Duplicates

    **Exact Duplicates:**
    ```python
    # Exact duplicate detection
    import pandas as pd

    df = pd.read_csv('data.csv')

    # Boolean mask for exact duplicates
    duplicates = df.duplicated(keep='first')  # or keep='last', keep=False

    # Count duplicates per key
    dup_count = df.groupby(df.columns.tolist()).size().reset_index(name='count')
    dup_count = dup_count[dup_count['count'] > 1]

    # Remove exact duplicates
    df_clean = df.drop_duplicates()
    ```

    **Fuzzy Duplicates (Record Linkage):**
    ```python
    import recordlinkage
    from recordlinkage.index import Block
    from recordlinkage.compare import Exact, String

    # Create indexer
    indexer = recordlinkage.Index()
    indexer.block('last_name')  # Block on surname to reduce pairs

    # Generate candidate pairs
    candidate_links = indexer.index(df_a, df_b)

    # Comparison step
    compare = recordlinkage.Compare()
    compare.exact('ssn', 'ssn', label='ssn')
    compare.string('first_name', 'first_name', method='jarowinkler', label='name')
    compare.numeric('age', 'age', method='linear', label='age')

    # Compute similarity matrix
    features = compare.compute(candidate_links, df_a, df_b)

    # Classification: sum of similarities > threshold
    matches = features[features.sum(axis=1) > 2.5]
    ```

    ### Probabilistic Record Linkage (Fellegi-Sunter)

    $$
    m_j = P(\text{field match} | M) \quad \text{[matching pair]}
    $$

    $$
    u_j = P(\text{field match} | U) \quad \text{[non-matching pair]}
    $$

    $$
    \text{Weight}_j = \log_2 \left( \frac{m_j}{\nu_j} \right)
    $$

    $$
    \text{Total Weight} = \sum_{j} \text{Weight}_j \quad \begin{cases} > T_{\text{upper}} & \text{Match} \
    < T_{\text{lower}} & \text{Non-match} \
    \text{else} & \text{Clerical review} \end{cases}
    $$

    ---

    ## Section 4: Noise vs. Outliers — Detection & Treatment

    ### Noise Model

    Additive noise model:

    $$
    Y_{\text{obs}} = Y_{\text{true}} + \epsilon, \quad \epsilon \sim \mathcal{N}(0, \sigma^2_{\text{noise}})
    $$

    Signal-to-Noise Ratio (SNR):

    $$
    \text{SNR} = \frac{\sigma^2_{\text{signal}}}{\sigma^2_{\text{noise}}} = \frac{\text{Var}(Y_{\text{true}})}{\text{Var}(\epsilon)}
    $$

    ### Outlier Detection Methods

    **Z-Score Method:**
    ```python
    import numpy as np
    from scipy import stats

    # Z-score outlier detection
    z_scores = np.abs(stats.zscore(data))
    outliers = data[z_scores > 3]  # Beyond 3σ

    # Formula: z_i = (x_i - μ) / σ
    # If |z_i| > threshold (typically 3), flag as outlier
    # Assumes normal distribution: P(|Z| > 3) ≈ 0.003
    ```

    **IQR Method:**
    ```python
    Q1 = np.percentile(data, 25)
    Q3 = np.percentile(data, 75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = data[(data < lower_bound) | (data > upper_bound)]

    # Robust to skewed distributions (no normality assumption)
    ```

    **Isolation Forest:**
    ```python
    from sklearn.ensemble import IsolationForest

    # Isolation Forest: isolates anomalies by recursive partitioning
    iso_forest = IsolationForest(
        n_estimators=100,
        contamination=0.1,  # Expected outlier proportion
        random_state=42
    )

    # Anomaly score: path length in isolation tree
    # Shorter path = more anomalous
    # Score = 2^(-E[h(x)]/c(n)) where c(n) = average path length
    outlier_labels = iso_forest.fit_predict(X)  # -1 = outlier, 1 = inlier
    anomaly_scores = iso_forest.decision_function(X)
    ```

    **Local Outlier Factor (LOF):**
    ```python
    from sklearn.neighbors import LocalOutlierFactor

    lof = LocalOutlierFactor(n_neighbors=20, contamination=0.1)
    outlier_labels = lof.fit_predict(X)

    # LOF score for point p:
    # LOF_k(p) = (Σ lrd_k(o)/lrd_k(p)) / |N_k(p)|
    # where lrd = local reachability density
    # LOF >> 1 → outlier, LOF ≈ 1 → inlier
    ```

    ### Mermaid: Noise vs. Outlier Decision Flow

    ```mermaid
    flowchart TD
        A[Data Point] --> B{Is it a valid extreme?}
        B -->|Yes| C[Keep: Genuine signal]
        B -->|No| D{Is it random error?}
        D -->|Yes| E[Noise: Smooth/Filter]
        D -->|No| F{Is it anomalous?}
        F -->|Yes| G[Outlier: Investigate]
        F -->|No| H[Data Entry Error: Correct]
        G --> I{Impact on model?}
        I -->|High| J[Winsorize / Remove]
        I -->|Low| K[Robust model / Keep]
        E --> L[Moving Average / Median Filter]
        H --> M[Source correction / Imputation]
    ```

    ---

    ## Section 5: Data Validation & Constraint Checking

    ### Constraint Types

    | Constraint | Formula | Example |
    |-----------|---------|---------|
    | **Range** | $x \in [\min, \max]$ | Age $\in [0, 120]$ |
    | **Set** | $x \in \{v_1, v_2, ...\}$ | Gender $\in \{M, F, N/A\}$ |
    | **Pattern** | $x \sim \text{regex}$ | Email: `^[\w.-]+@[\w.-]+\.\w+$` |
    | **Cross-field** | $f(x_1, x_2) = \text{True}$ | `start_date < end_date` |
    | **Referential** | $x \in \text{FK}(\text{table})$ | `dept_id` exists in `departments` |
    | **Statistical** | $P(|z| < 3) = 0.997$ | Z-score within bounds |

    ### Great Expectations Validation
    ```python
    import great_expectations as gx

    context = gx.get_context()
    datasource = context.sources.add_pandas("my_datasource")
    data_asset = datasource.add_dataframe_asset(name="my_data")

    # Define expectations (constraints)
    batch_request = data_asset.build_batch_request(dataframe=df)
    validator = context.get_validator(
        batch_request=batch_request,
        expectation_suite_name="my_suite"
    )

    # Expect column values to be between 0 and 100
    validator.expect_column_values_to_be_between(
        column="score",
        min_value=0,
        max_value=100
    )

    # Expect column values to match regex
    validator.expect_column_values_to_match_regex(
        column="email",
        regex=r"^[\w.-]+@[\w.-]+\.\w+$"
    )

    # Expect column pair values to satisfy condition
    validator.expect_column_pair_values_to_be_equal(
        column_A="total",
        column_B="sum_of_parts"
    )

    # Validate
    result = validator.validate()
    ```

    ### Data Quality Rule Engine
    ```python
    import pandas as pd
    from pandera import Column, DataFrameSchema, Check

    # Define schema with validation rules
    schema = DataFrameSchema({
        "age": Column(int, Check.greater_than_or_equal_to(0), nullable=False),
        "salary": Column(float, Check.greater_than(0), nullable=True),
        "email": Column(str, Check.str_matches(r"^[^@]+@[^@]+\.[^@]+$"), nullable=False),
        "department": Column(str, Check.isin(["HR", "IT", "Sales", "Finance"]), nullable=False),
        "start_date": Column("datetime64[ns]", nullable=False),
        "end_date": Column("datetime64[ns]", nullable=True),
    }, checks=[
        # Cross-column check
        Check(lambda df: df["end_date"] > df["start_date"], 
            element_wise=False, 
            error="end_date must be after start_date")
    ])

    # Validate
    try:
        validated_df = schema.validate(df, lazy=True)
    except Exception as e:
        print(f"Validation errors: {e}")
    ```

    ---

    ## Section 6: Data Profiling & Quality Metrics Dashboard

    ### Automated Profiling
    ```python
    from ydata_profiling import ProfileReport

    # Generate comprehensive data profile
    profile = ProfileReport(
        df, 
        title="Data Quality Profile",
        explorative=True,
        missing_diagrams={'bar': True, 'matrix': True, 'heatmap': True}
    )

    # Key metrics extracted:
    # - Missing cells: n_missing / n_total
    # - Duplicate rows: n_duplicates / n_total  
    # - Memory size: bytes
    # - Variable types: numeric, categorical, datetime, etc.
    profile.to_file("data_quality_report.html")
    ```

    ### Quality Metrics Computation
    ```python
    import pandas as pd
    import numpy as np

    def compute_quality_metrics(df):
        metrics = {}
        n_rows, n_cols = df.shape
        n_cells = n_rows * n_cols

        # Completeness
        missing_cells = df.isnull().sum().sum()
        metrics['completeness'] = (1 - missing_cells / n_cells) * 100

        # Uniqueness
        n_duplicates = df.duplicated().sum()
        metrics['uniqueness'] = (1 - n_duplicates / n_rows) * 100

        # Validity (example: numeric ranges)
        valid_count = 0
        total_checks = 0
        for col in df.select_dtypes(include=[np.number]).columns:
            q1, q3 = df[col].quantile([0.25, 0.75])
            iqr = q3 - q1
            lower, upper = q1 - 3*iqr, q3 + 3*iqr
            valid = df[col].between(lower, upper) | df[col].isnull()
            valid_count += valid.sum()
            total_checks += len(df)
        metrics['validity'] = (valid_count / total_checks) * 100 if total_checks > 0 else 100

        # Consistency (example: cross-column)
        if 'start_date' in df.columns and 'end_date' in df.columns:
            consistent = (df['end_date'] > df['start_date']) | df['end_date'].isnull()
            metrics['consistency'] = consistent.mean() * 100

        # Overall score (weighted average)
        weights = {'completeness': 0.3, 'uniqueness': 0.2, 
                'validity': 0.25, 'consistency': 0.25}
        overall = sum(metrics[k] * weights[k] for k in weights if k in metrics)
        metrics['overall_score'] = overall

        return metrics

    # Usage
    metrics = compute_quality_metrics(df)
    print(f"Data Quality Score: {metrics['overall_score']:.2f}%")
    ```

    ### Mermaid: Quality Metrics Dashboard Architecture

    ```mermaid
    flowchart TB
        subgraph Input["Data Sources"]
            A1[CSV Files]
            A2[SQL Database]
            A3[API Endpoints]
        end

        subgraph Pipeline["Quality Pipeline"]
            B1[Schema Validation]
            B2[Statistical Profiling]
            B3[Anomaly Detection]
            B4[Rule Engine]
        end

        subgraph Metrics["Quality Metrics"]
            C1[Completeness: 94%]
            C2[Uniqueness: 99%]
            C3[Validity: 87%]
            C4[Consistency: 91%]
            C5[Overall: 92.8%]
        end

        subgraph Actions["Remediation Actions"]
            D1[Auto-fix: 45%]
            D2[Flag for Review: 35%]
            D3[Reject: 20%]
        end

        Input --> Pipeline
        Pipeline --> Metrics
        Metrics --> Actions

        style C5 fill:#90EE90
        style C3 fill:#FFB6C1
    ```

    ---

    ## Section 7: Data Cleaning Pipeline Architecture

    ### ETL Quality Pipeline
    ```python
    from sklearn.pipeline import Pipeline
    from sklearn.compose import ColumnTransformer
    from sklearn.preprocessing import StandardScaler
    from sklearn.impute import KNNImputer
    from sklearn.ensemble import IsolationForest
    import pandas as pd

    # Define cleaning pipeline
    class OutlierRemover:
        def __init__(self, contamination=0.05):
            self.detector = IsolationForest(contamination=contamination)

        def fit_transform(self, X, y=None):
            mask = self.detector.fit_predict(X) == 1
            return X[mask]

    class DuplicateRemover:
        def fit_transform(self, X, y=None):
            df = pd.DataFrame(X)
            return df.drop_duplicates().values

    # Full preprocessing pipeline
    preprocessing_pipeline = Pipeline([
        ('deduplicate', DuplicateRemover()),
        ('outlier_removal', OutlierRemover(contamination=0.05)),
        ('impute', KNNImputer(n_neighbors=5)),
        ('scale', StandardScaler())
    ])

    # Execute
    X_clean = preprocessing_pipeline.fit_transform(X_raw)
    ```

    ### Mermaid: Complete Data Quality Pipeline

    ```mermaid
    flowchart LR
        subgraph Ingestion["1. Ingestion"]
            I1[Extract]
            I2[Load Raw]
        end

        subgraph Assessment["2. Assessment"]
            A1[Profile]
            A2[Score Dimensions]
            A3[Flag Issues]
        end

        subgraph Cleaning["3. Cleaning"]
            C1[Deduplicate]
            C2[Handle Missing]
            C3[Treat Outliers]
            C4[Standardize]
        end

        subgraph Validation["4. Validation"]
            V1[Constraint Check]
            V2[Re-score]
            V3{Pass?}
        end

        subgraph Delivery["5. Delivery"]
            D1[Clean Dataset]
            D2[Quality Report]
            D3[Audit Log]
        end

        I1 --> I2 --> A1 --> A2 --> A3 --> C1 --> C2 --> C3 --> C4 --> V1 --> V2 --> V3
        V3 -->|Yes| D1
        V3 -->|No| C1
        D1 --> D2
        D1 --> D3

        style V3 fill:#FFD700
        style D1 fill:#90EE90
    ```

    ---

    ## Section 8: Week 03 Summary & Assessment

    ### Key Formulas Reference

    | Concept | Formula | When to Use |
    |---------|---------|-------------|
    | **Missing Rate** | $\gamma = \frac{n_{\text{missing}}}{n_{\text{total}}}$ | Assess severity |
    | **Imputation Bias** | $\text{Bias}(\hat{\mu}) = \mu_{\text{imputed}} - \mu_{\text{true}}$ | Evaluate method |
    | **Outlier Score (Z)** | $z_i = \frac{x_i - \bar{x}}{s}$ | Univariate normal data |
    | **LOF Score** | $\text{LOF}_k(p) = \frac{\sum_{o \in N_k(p)} \text{lrd}_k(o)}{|N_k(p)| \cdot \text{lrd}_k(p)}$ | Multivariate, density-based |
    | **Record Linkage Weight** | $w = \log_2(\frac{m}{\nu})$ | Fuzzy matching |
    | **Overall DQ** | $\text{DQ} = \sum w_i Q_i$ | Executive reporting |

    ### Assessment Checklist

    ```markdown
    ## Lab 3.1: Explore Data Quality Issues

    ### Task 1: Missing Value Analysis
    - [ ] Compute missing value percentages per column
    - [ ] Identify MCAR/MAR/MNAR patterns
    - [ ] Apply and compare 3 imputation methods
    - [ ] Calculate imputation RMSE: RMSE = √(Σ(x_true - x_imp)²/n)

    ### Task 2: Duplicate Detection
    - [ ] Find exact duplicates using pandas
    - [ ] Implement fuzzy matching on name/address fields
    - [ ] Compute precision/recall of deduplication
    - [ ] Document false positive/negative rates

    ### Task 3: Outlier Investigation
    - [ ] Apply Z-score, IQR, Isolation Forest, LOF
    - [ ] Compare outlier overlap across methods
    - [ ] Determine if outliers are noise or signal
    - [ ] Apply appropriate treatment (remove/winsorize/keep)

    ### Task 4: Validation Rules
    - [ ] Define 10+ business rules for dataset
    - [ ] Implement using Great Expectations or Pandera
    - [ ] Generate validation report
    - [ ] Calculate rule pass/fail percentages

    ### Task 5: Quality Dashboard
    - [ ] Compute 6-dimension quality score
    - [ ] Build visual dashboard (matplotlib/plotly)
    - [ ] Export HTML report
    - [ ] Present actionable recommendations
    ```

    ### Mermaid: Week 03 Knowledge Map

    ```mermaid
    mindmap
    root((Week 03<br/>Data Quality))
        Completeness
        Missing Value Patterns
        Imputation Methods
        MCAR/MAR/MNAR
        Uniqueness
        Exact Duplicates
        Fuzzy Matching
        Record Linkage
        Validity
        Range Checks
        Pattern Matching
        Referential Integrity
        Accuracy
        Ground Truth Comparison
        Error Rate Calculation
        Consistency
        Cross-Field Rules
        Cross-System Sync
        Timeliness
        Freshness Metrics
        Update Frequency
        Noise vs Outliers
        Detection Algorithms
        Treatment Strategies
        Validation
        Rule Engines
        Automated Checks
    ```

    ---

    > **End of Week 03 — Data Quality and Issues**
    >
    > *Next: Week 04 — Data Integration and Transformation*
