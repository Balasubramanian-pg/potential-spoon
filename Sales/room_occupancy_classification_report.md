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
* **Contiguous Block Split + Purged Buffer:** The chronologically sorted timeline is divided into **$20$ contiguous blocks** ($\sim 506$ rows / $\sim 4.2\text{ hours}$ per block) and assigned at the block level into **Training ($14$ blocks, $70\%$)**, **Validation ($3$ blocks, $15\%$)**, and **Test ($3$ blocks, $15\%$)** such that all four occupancy classes appear in every split. Whenever adjacent blocks belong to different partitions, **$10$ rows ($\sim 5\text{ minutes}$) on each side of th