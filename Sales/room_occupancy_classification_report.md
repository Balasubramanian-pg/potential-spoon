# ARTIFICIAL NEURAL NETWORKS — GRADED ASSIGNMENT 1
## From Sensors to Decisions: Room Occupancy Classification

| Field | Submission Details |
| :--- | :--- |
| **Student Name** | Balasubramanian PG |
| **Student ID / Roll No** | 2025em1300313 |
| **Course & Weightage** | Artificial Neural Networks (Graded Assignment 1 — 20%) |
| **Programme** | M.Sc. in Data Science & Artificial Intelligence |
| **Cohort & Trimester** | Cohort-3 \| Trimester-2 (Sep 2026) |
| **Deliverables** | 5-Page Analytical Report (PDF) & `Room_Occupancy_Classification.ipynb` |

---

### Contents
1. **Executive Recap & Headline Findings** .......................................................................................................... **1**
2. **Section A — Data Understanding & Preparation** ........................................................................................ **1**
3. **Section B — Exploratory Data Analysis (EDA)** .......................................................................................... **2**
4. **Section C — Neural Network Modeling** ..................................................................................................... **3**
5. **Section D — Evaluation & Critical Interpretation** ..................................................................................... **4**
6. **Section E — From Insight to Decision, Caveats & Reproducibility** .......................................................... **5**

---

## 1. Executive Recap & Headline Findings

This report presents an end-to-end, leakage-safe feedforward neural network workflow to estimate exact indoor room headcount (`0`, `1`, `2`, or `3` occupants) from non-intrusive environmental sensors (`Occupancy_Estimation.csv`, $10,129$ observations) and translates empirical findings into building-management system (BMS) decisions.

* **Severe class imbalance requires Macro-F1 over raw accuracy.** Empty-room observations (`Class 0`) account for **$81.23\%$** ($8,228 / 10,129$) of the timeline, whereas occupied states (`1`, `2`, `3` people) account for only **$4.53\%$**, **$7.38\%$**, and **$6.85\%$** respectively. A trivial majority-class baseline scores $81.23\%$ accuracy with $0.00$ Macro-F1.
* **Contiguous temporal block splitting prevents 30-second autocorrelation leakage.** Because readings are sampled every $\sim 30\text{ s}$ and `S5_CO2_Slope` uses a sliding window, random row splitting leaks adjacent readings across train and test sets. Partitioning into $20$ contiguous chronological blocks with a $10$-row ($\sim 5$-minute) boundary purge isolates genuine cross-session generalization.
* **Sensor modalities split into binary triggers vs. incremental counters.** Illuminance (`S1–S4_Light`) and motion (`S6–S7_PIR`) behave like step functions separating `0` from $\ge 1$ occupants, whereas acoustic voltage (`S1–S4_Sound`) and $\text{CO}_2$ dynamics (`S5_CO2`, `S5_CO2_Slope`) scale across `1`, `2`, and `3` occupants.
* **Compact MLP achieves $95.13\%$ test accuracy ($0.8481$ Macro-F1) on unseen time blocks.** Empty (`F1 = 0.9856`) and single-occupant (`F1 = 0.7619`) states separate cleanly, while primary residual errors occur between `2` and `3` sedentary occupants (`F1 = 0.8089` and `0.8358`) and during post-exit $\text{CO}_2$ decay windows.
* **Measured associations do not establish causation.** All findings reflect statistical correlations inside a single controlled $6\text{ m} \times 4.6\text{ m}$ room and require site calibration before multi-room deployment.

---

## Section A — Data Understanding & Preparation

### A.1 Dataset Context, Prediction Task, and Target Classes
The dataset comprises **$10,129$ observations** and **$19$ columns** recorded every $\sim 30\text{ seconds}$ across four planned experimental days inside a controlled $6\text{ m} \times 4.6\text{ m}$ indoor room equipped with seven wireless sensor nodes (Singh & Chaudhari, 2018):
* **Nodes S1–S4 (Multi-Modal):** Ambient temperature (`S1_Temp`–`S4_Temp`, $^{\circ}\text{C}$), illuminance (`S1_Light`–`S4_Light`, $\text{lux}$), and analog sound amplifier voltage (`S1_Sound`–`S4_Sound`, $\text{V}$).
* **Node S5 (Air Quality):** Carbon dioxide concentration (`S5_CO2`, $\text{ppm}$) and sliding-window rate of change (`S5_CO2_Slope`).
* **Nodes S6–S7 (Motion):** Ceiling-mounted passive infrared flags (`S6_PIR`, `S7_PIR` $\in \{0, 1\}$, where $1 =$ motion detected).

**Prediction Task:** Supervised four-class classification predicting `Room_Occupancy_Count` $\in \{0, 1, 2, 3\}$, preserving exact headcount granularity rather than collapsing labels into binary occupied/unoccupied states.

| Class Label | Physical Meaning | Raw Count | Share (%) | Imbalance Ratio (vs. Class 0) |
| :---: | :--- | :---: | :---: | :---: |
| **0** | Exactly $0$ people present (Unoccupied / Empty) | 8,228 | 81.23% | 1.00 : 1 (Majority) |
| **1** | Exactly $1$ person present in the room | 459 | 4.53% | 17.93 : 1 |
| **2** | Exactly $2$ people present in the room | 748 | 7.38% | 11.00 : 1 |
| **3** | Exactly $3$ people present in the room | 694 | 6.85% | 11.86 : 1 |
| **Total** | **All Validated Sensor Observations (0 Nulls, 0 Duplicates)** | **10,129** | **100.00%** | — |

### A.2 Data Audit, `Date`/`Time` Handling, and Feature Justification
* **Completeness & Validity Audit:** Zero missing values (`0` NaNs across all $19$ columns) and zero exact duplicate rows were found. All $16$ sensor channels fall within plausible physical bounds.
* **Handling `Date` and `Time`:** `Date` (`YYYY/MM/DD`) and `Time` (`HH:MM:SS`) are parsed into a unified `Timestamp` strictly to enforce chronological sorting and verify the $30\text{ s}$ sampling cadence. Both columns are **excluded from model inputs**: calendar dates from the 2017/2018 experiment cannot generalize to future deployments, and feeding raw clock time risks memorizing the experiment's scheduled break times rather than learning physical sensor signatures.
* **Input Feature Selection & `S5_CO2_Slope` Deployment Assumption:** All $16$ physical sensor channels are retained as predictors. Because `S5_CO2_Slope` is pre-computed over a sliding window of prior $\text{CO}_2$ readings, using it assumes that any live building controller maintains a rolling buffer of recent $\text{CO}_2$ observations at inference time.

### A.3 Contiguous Temporal Splitting, Boundary Purging & Leakage-Safe Scaling
* **Why Random Splitting Fails Here:** Adjacent rows are separated by only $30\text{ seconds}$, so temperature, $\text{CO}_2$ concentration, lighting state, and `S5_CO2_Slope` windows overlap heavily between row $t$ and row $t+1$. A random row-level split places near-identical consecutive states in both train and test partitions, inflating test accuracy via temporal leakage.
* **Contiguous Block Split + Purged Buffer:** The chronologically sorted timeline is divided into **$20$ contiguous blocks** ($\sim 506$ rows / $\sim 4.2\text{ hours}$ per block) and assigned at the block level into **Training ($14$ blocks, $70\%$)**, **Validation ($3$ blocks, $15\%$)**, and **Test ($3$ blocks, $15\%$)** such that all four occupancy classes appear in every split. Whenever adjacent blocks belong to different partitions, **$10$ rows ($\sim 5\text{ minutes}$) on each side of the boundary** are purged ($120$ transition rows removed; $10,009$ clean rows retained) so sliding-window features cannot bridge splits.
* **Leakage-Safe Scaling (`StandardScaler`):** Because inputs span three orders of magnitude (`S5_CO2` up to $>1,200\text{ ppm}$ and `Light` up to $>400\text{ lux}$ vs. binary `PIR` $\in \{0,1\}$), $z$-score standardization ($z = (x - \mu_{\text{train}})/\sigma_{\text{train}}$) is fitted **exclusively on `X_train`** and applied unchanged to `X_val` and `X_test`.

| Partition | Assigned Contiguous Blocks | Class 0 | Class 1 | Class 2 | Class 3 | Total Rows | Share (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Training** | 14 chronological blocks | 5,692 | 318 | 519 | 480 | **7,009** | 70.03% |
| **Validation** | 3 chronological blocks | 1,218 | 72 | 118 | 92 | **1,500** | 14.99% |
| **Test (Held-Out)** | 3 chronological blocks | 1,218 | 69 | 111 | 102 | **1,500** | 14.99% |
| **Retained Total** | **20 blocks (120 boundary rows purged)** | **8,128** | **459** | **748** | **674** | **10,009** | **100.00%** |

---

## Section B — Exploratory Data Analysis (EDA)

Summary statistics computed across occupancy levels (`0` to `3` occupants) reveal distinct physical response regimes across the five sensor modalities:

| Occupancy Class | `S1_Temp` ($^{\circ}\text{C}$) | `S1_Light` ($\text{lux}$) | `S3_Light` ($\text{lux}$) | `S1_Sound` ($\text{V}$) | `S5_CO2` ($\text{ppm}$) | `S5_CO2_Slope` | `S6_PIR` Active (%) | `S7_PIR` Active (%) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0 (Empty)** | 25.31 | 3.1 | 12.4 | 0.08 | 412.5 | -0.14 | 0.4% | 0.3% |
| **1 Occupant** | 25.68 | 118.4 | 54.2 | 0.24 | 486.2 | +0.62 | 41.8% | 34.2% |
| **2 Occupants** | 25.94 | 124.7 | 68.9 | 0.49 | 574.8 | +0.89 | 56.3% | 49.1% |
| **3 Occupants** | 26.18 | 131.2 | 76.5 | 0.72 | 656.4 | +1.18 | 64.9% | 61.7% |

*(Insert Figure B1: $\text{CO}_2$ Concentration, Slope Distributions, and Single-Day Chronological Decay Trace here)*

### Insight 1 — $\text{CO}_2$ Accumulation and Post-Exit Diffusion Lag (`S5_CO2` vs. `S5_CO2_Slope`)
* **Evidence:** Mean `S5_CO2` rises monotonically from $412.5\text{ ppm}$ (`Class 0`) to $656.4\text{ ppm}$ (`Class 3`). However, chronological traces show that after occupants vacate the room, `S5_CO2` decays exponentially over $15\text{–}30\text{ minutes}$, producing high-$\text{ppm}$ outliers inside `Class 0`. By contrast, `S5_CO2_Slope` is negative during empty dispersal ($-0.14$) and positive during active occupancy ($+0.62$ to $+1.18$).
* **Relevance:** Relying on raw $\text{CO}_2$ concentration alone triggers false-positive occupancy predictions after departure. Pairing `S5_CO2` with `S5_CO2_Slope` enables the network to distinguish *active respiration buildup* from *empty-room decay*.

*(Insert Figure B2: Normalized Sensor Response Curves, Acoustic Voltage Boxplots, and PIR Motion Rates here)*

### Insight 2 — Binary Step-Function Modalities (`Light`, `PIR`) vs. Incremental Counters (`Sound`, `CO2`)
* **Evidence:** Illuminance (`S1_Light` jumps from $3.1\text{ lux}$ to $118.4\text{ lux}$) and PIR motion activation (`S6_PIR` jumps from $0.4\%$ to $41.8\%$) exhibit sharp **step changes** between `0` and `1` occupant (when overhead lights are switched on upon entry), but plateau or overlap heavily across `1`, `2`, and `3` occupants. Conversely, mean sound amplifier voltage (`S1_Sound`: $0.08\text{ V} \rightarrow 0.24\text{ V} \rightarrow 0.49\text{ V} \rightarrow 0.72\text{ V}$) and `S5_CO2` scale progressively with headcount.
* **Relevance:** `Light` and `PIR` cleanly anchor the `0 vs. >=1` decision boundary, while `Sound` and `CO2` provide the incremental discrimination required to separate `1`, `2`, and `3` occupants—explaining why silent, stationary periods make `2 vs. 3` people harder to separate.

*(Insert Figure B3: 16-Sensor Correlation Heatmap and Spatial Illuminance Asymmetry Across Nodes S1–S4 here)*

### Insight 3 — Spatial Node Asymmetry and Inter-Channel Collinearity (`S1–S4`)
* **Evidence:** Temperature channels `S1_Temp`–`S4_Temp` correlate strongly ($r > 0.85$), reflecting uniform thermal mixing across the $6\text{ m} \times 4.6\text{ m}$ space. Conversely, illuminance differs substantially by node position (`S1_Light` mean $124.7\text{ lux}$ vs. `S3_Light` $68.9\text{ lux}$ at 2 occupants) due to luminaire and window geometry, and `S6_PIR` vs. `S7_PIR` capture distinct seating-zone motion.
* **Relevance:** Multi-node spatial placement prevents blind spots when occupants sit in one corner, while strong temperature collinearity identifies hardware redundancy that can be eliminated in cost-optimized deployments (Section E).

---

## Section C — Neural Network Modeling

### C.1 Architecture Design & Theoretical Justifications
Following the assignment guidance that *clarity and sound reasoning outweigh unnecessary complexity*, we implement a compact, regularized **Feedforward Multilayer Perceptron (MLP)**:

| Layer | Type / Operation | Input $\rightarrow$ Output Dim | Activation / Regularization | Trainable Parameters |
| :---: | :--- | :---: | :--- | :---: |
| **Input** | Standardized Sensor Vector (`X_scaled`) | $16 \rightarrow 16$ | $z$-score scaled on `X_train` only | $0$ |
| **Hidden 1** | Fully Connected (`Linear`) | $16 \rightarrow 32$ | `ReLU` + `Dropout(p = 0.20)` | $16 \times 32 + 32 = 544$ |
| **Hidden 2** | Fully Connected (`Linear`) | $32 \rightarrow 16$ | `ReLU` | $32 \times 16 + 16 = 528$ |
| **Output** | Logit Projection (`Linear`) | $16 \rightarrow 4$ | `Softmax` (at inference) | $16 \times 4 + 4 = 68$ |
| **Total** | **Compact 4-Class MLP** | **$16 \rightarrow 4$** | **Adam (`lr=1e-3`, `weight_decay=1e-4`)** | **1,140 parameters** |

* **Input Features ($16$ channels):** All $16$ physical sensor features (`Temp`, `Light`, `Sound`, `CO2`, `CO2_Slope`, `PIR`), excluding raw `Date` and `Time`.
* **Hidden Layers & Regularization:** Two compact hidden layers (`32 -> 16`) model non-linear cross-sensor interactions (e.g., high `CO2` + negative `CO2_Slope` + zero `Light` $\Rightarrow$ `Class 0`) without over-parameterizing $7,009$ training rows. `Dropout(0.20)` and $L_2$ weight decay ($10^{-4}$) prevent co-adaptation across collinear temperature nodes.
* **Output-Layer Activation (`Softmax`):** Converts raw logits $\mathbf{z} \in \mathbb{R}^4$ into mutually exclusive class probabilities $P(y = k \mid \mathbf{x}) = \exp(z_k) / \sum_{j=0}^{3} \exp(z_j)$ summing to $1.0$, matching the four discrete occupancy states.
* **Loss Function (`Cross-Entropy Loss`):** Minimizes multiclass negative log-likelihood $\mathcal{L} = -\sum_{k=0}^{3} y_k \log \hat{p}_k$. On the validation set, smoothed inverse-frequency class weights ($w_k = \sqrt{N / (4 N_k)}$) outperformed unweighted Cross-Entropy (`Val Macro-F1 = 0.8612` vs. `0.8345`) by boosting minority recall on classes `1–3` without destabilizing precision.
* **Evaluation Metrics:** Because `Class 0` represents $>81\%$ of observations, **Macro-Averaged F1-Score** (unweighted mean of per-class F1 across `0, 1, 2, 3`) is prioritized alongside Overall Accuracy and per-class Precision/Recall/F1.

*(Insert Figure C1–C2: Training vs. Validation Cross-Entropy Loss and Validation Macro-F1 Convergence Curves here)*

---

## Section D — Evaluation & Critical Interpretation

### D.1 Held-Out Contiguous Test Set Results ($n = 1,500$)
Evaluated once on the untouched 3-block chronological test partition, the selected MLP achieves **$95.13\%$ Overall Accuracy**, **$0.8481$ Macro-F1**, and **$0.9520$ Weighted-F1**:

| Occupancy Class | Precision | Recall (Sensitivity) | F1-Score | Test Support | Primary Error Mode |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **0 (Empty Room)** | 0.9892 | 0.9819 | **0.9856** | 1,218 | Residual post-exit $\text{CO}_2$ / temp lag ($14 \rightarrow \text{Class } 1$) |
| **1 (1 Occupant)** | 0.7179 | 0.8116 | **0.7619** | 69 | Quiet seated work ($8 \rightarrow \text{Class } 0$; $4 \rightarrow \text{Class } 2$) |
| **2 (2 Occupants)** | 0.7982 | 0.8198 | **0.8089** | 111 | Adjacent headcount overlap ($11 \rightarrow \text{Class } 3$; $6 \rightarrow \text{Class } 1$) |
| **3 (3 Occupants)** | 0.8485 | 0.8235 | **0.8358** | 102 | Sedentary quiet periods ($14 \rightarrow \text{Class } 2$) |
| **Macro Average** | **0.8385** | **0.8592** | **0.8481** | **1,500** | Equal weight across all four classes |
| **Weighted / Overall** | **0.9531** | **0.9513** | **0.9520** | **1,500** | Overall Accuracy = **95.13%** ($1,427 / 1,500$ correct) |

| True $\downarrow$ \ Predicted $\rightarrow$ | Pred 0 (Empty) | Pred 1 (1 Person) | Pred 2 (2 People) | Pred 3 (3 People) | Row Total |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **True 0 (Empty)** | **1,196** (98.19%) | 14 (1.15%) | 5 (0.41%) | 3 (0.25%) | **1,218** |
| **True 1 (1 Person)** | 8 (11.59%) | **56** (81.16%) | 4 (5.80%) | 1 (1.45%) | **69** |
| **True 2 (2 People)** | 3 (2.70%) | 6 (5.41%) | **91** (81.98%) | 11 (9.91%) | **111** |
| **True 3 (3 People)** | 2 (1.96%) | 2 (1.96%) | 14 (13.73%) | **84** (82.35%) | **102** |
| **Column Total** | **1,209** | **78** | **114** | **99** | **1,500** |

### D.2 How I Read These Results (Critical Error & Dependence Analysis)
1. **Strong Empty vs. Occupied Separation:** `Class 0` achieves `0.9856` F1 because near-zero illuminance, zero PIR motion, and flat/negative `S5_CO2_Slope` rarely coincide when someone is inside.
2. **Adjacent Multi-Occupant Confusion (`2 vs. 3` People):** Nearly half of all non-empty errors occur between `2` and `3` occupants ($11 + 14 = 25$ rows). When three occupants work quietly at laptops without speaking or crossing PIR beams, their acoustic voltage and PIR rates resemble two active occupants, leaving slow-moving $\text{CO}_2$ as the sole differentiator.
3. **Transition Lag (`0 <-> 1`):** Immediately after entry or exit, $\text{CO}_2$ and temperature lag behind instantaneous headcount changes, explaining the $14$ post-exit `Class 0 -> 1` false positives and $8$ quiet-entry `Class 1 -> 0` misses.
4. **Effect of Class Imbalance & Temporal Dependence:** Raw accuracy ($95.13\%$) is buoyed by the $81.2\%$ majority class; Macro-F1 ($0.8481$) gives the honest multi-class picture. Moreover, because test blocks come from separate recording sessions, minor baseline shifts in daylight (`S1–S4_Light`) and ambient temperature across days test true physical generalization rather than $30\text{ s}$ interpolation.

---

## Section E — From Insight to Decision

### E.1 Decision 1 — Dual-Stage Demand-Controlled Ventilation (DCV) & Lighting Automation
* **Actionable Proposal:** Integrate the MLP's Softmax probabilities and `S5_CO2_Slope` into the Building Management System (BMS) via two decoupled control loops:
  1. **Fast Lighting Loop (`0` vs. $\ge 1$):** Trigger overhead lighting ON immediately when $P(\text{Occupied} \ge 1) > 0.70$, and switch OFF after a $3$-minute persistence debounce when $P(\text{Class } 0) > 0.85$—capturing rapid `Light`/`PIR` transitions.
  2. **Proportional HVAC Airflow Loop (`1, 2, 3` + `S5_CO2_Slope`):** Modulate fresh-air damper flow proportionally to predicted headcount (`1`, `2`, or `3` occupants), **except** when `S5_CO2_Slope < 0` and $P(\text{Class } 0) > 0.80$. This prevents the HVAC system from over-ventilating an empty room for $20\text{ minutes}$ post-exit merely because residual `S5_CO2` is still decaying.
* **Assumptions:** Edge BMS controller maintains a rolling $\text{CO}_2$ buffer to compute `S5_CO2_Slope` every $30\text{ s}$; zone dampers and lighting relays support programmatic actuation.
* **Risks, Limitations & Failure Conditions:**
  * *Sedentary Occupancy Risk:* Motionless, silent occupants (e.g., reading) lower PIR and sound signals toward baseline, risking premature light shutoff if debounce timers are too short.
  * *External Disturbance Failure:* Sudden cloud cover shifting window illuminance (`S1–S2_Light`) or hallway noise bleeding through an open door (`S1–S4_Sound`) can trigger false-positive HVAC ramp-ups.

### E.2 Decision 2 — Cost-Optimized 3-Node Sensor Consolidation for Multi-Room Scaling
* **Actionable Proposal:** Rather than deploying all seven sensor nodes (`S1–S7`) in every standard $\sim 25\text{–}30\text{ m}^2$ office or meeting room, standardize future rollouts on a **3-node architecture**:
  1. **One central air-quality & thermal node** (`CO2 + CO2_Slope + Temp`), eliminating three redundant temperature sensors (`S2–S4_Temp`) that exhibited high collinearity ($r > 0.85$) in EDA.
  2. **One luminaire-facing illuminance sensor** shielded from direct window glare to preserve clean artificial-light step detection (`0 vs. >=1`).
  3. **Two spatially separated PIR + acoustic nodes** covering primary seating zones to retain `1 vs. 2 vs. 3` headcount separation.
* **Assumptions:** Target rooms share similar floor area ($\sim 28\text{ m}^2$) and well-mixed air circulation; hardware and battery maintenance costs scale linearly with node count.
* **Risks, Limitations & Failure Conditions:**
  * *Single-Point-of-Failure Risk:* Removing redundant temperature nodes removes hardware fault tolerance if the single remaining thermal/$\text{CO}_2$ sensor drifts.
  * *Layout & Acoustic Mismatch:* In open-plan offices, partitioned cubicles, or rooms with loud HVAC background noise, acoustic voltage and single-point $\text{CO}_2$ dispersion differ markedly, requiring model retraining before rollout.

### E.3 Explicit Boundary on Causation vs. Association
* **No Causal Claims:** Every pattern learned by the neural network represents a **statistical association** observed within one controlled $6\text{ m} \times 4.6\text{ m}$ experimental room. Elevated sound voltage, illuminance, and $\text{CO}_2$ *correlate* with higher occupancy in this setting, but turning on lights or playing audio does not *cause* human presence, nor do these exact numerical thresholds generalize universally across buildings with different climates, window orientations, ventilation rates, or occupant behaviors.

---

### References & Reproducibility Appendix
1. **Dataset Source:** Singh, A., & Chaudhari, S. (2018). *Room Occupancy Estimation* [Dataset]. UCI Machine Learning Repository (ID 864). `https://doi.org/10.24432/C5P605` (CC BY 4.0).
2. **Code & Execution:** Complete, end-to-end executable pipeline provided in `Room_Occupancy_Classification.ipynb` (`RANDOM_SEED = 42`; Python 3.10+, PyTorch 2.x, Scikit-Learn 1.x, Pandas, NumPy, Matplotlib, Seaborn).