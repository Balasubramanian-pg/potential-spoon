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
    \text{SNR} = \frac