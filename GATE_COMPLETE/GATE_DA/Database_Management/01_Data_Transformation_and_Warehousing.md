# Data Types, Transformation & Data Warehousing Models

- **Syllabus IDs**: `DA-DBW-004`, `DA-DBW-005`
- **Paper(s)**: DA (Data Science & Artificial Intelligence)
- **Sources**: `SRC-002` (GATE 2027 DA Official Syllabus), Han/Kamber/Pei *Data Mining: Concepts and Techniques*, `SRC-008` (Silberschatz Database System Concepts), `SRC-018` (GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> **Section 5: Database Management and Warehousing** — "data types, data transformation such as normalization, discretization, sampling, compression; data warehouse modelling: schema for multidimensional data models, concept hierarchies, measures: categorization and computations."

### Unique Syllabus ID(s)
- `DA-DBW-004`: Data types, data transformation (normalization, discretization, sampling, compression)
- `DA-DBW-005`: Data warehouse modelling (schemas for multidimensional data models, concept hierarchies, measures: categorization and computations)

### Prerequisites
- `DA-PS-003`: Descriptive statistics (mean, standard deviation, median, IQR).
- `DA-DBW-001`: ER model and relational schema basics.

### Related CS/DA Topics
- **GATE CS** covers relational databases, SQL, normalization (1NF–BCNF), and indexing (`CS-DB`), but **does not** cover data preprocessing transformations or multidimensional data warehousing. This module is **DA-specific**.
- Connects directly to `DA-ML` (feature scaling for k-NN/SVM/Gradient Descent) and `DA-LA` (PCA for dimensionality reduction/compression).

---

## B. Fundamentals

### 1. Why Data Transformation & Warehousing Exist
Raw operational data (from OLTP databases like billing or e-commerce) is messy, high-dimensional, and optimized for fast row-level transactions—not analytics.
- **Data Transformation (`DA-DBW-004`)**: Prepares raw attributes for ML and mining:
  - *Scale mismatch*: Income ($\sim 10^6$) dominates Age ($\sim 30$) in Euclidean distance ($k$-NN, $k$-means) unless normalized.
  - *Continuous $\to$ Discrete*: Decision trees or association rules often need binned categories (**discretization**).
  - *Volume*: Massive tables are scaled down via **sampling** or **compression**.
- **Data Warehousing (`DA-DBW-005`)**: An **OLAP** (Online Analytical Processing) repository that is *subject-oriented, integrated, time-variant, and non-volatile*. Instead of normalized 3NF tables with expensive multi-way joins, it uses **multidimensional schemas** (fact + dimension tables) to answer aggregate queries ("total revenue by quarter and region") in milliseconds.

### 2. Data Types (Stevens' NOIR Scale)
| Type | Properties | Valid Operations | Examples |
| :--- | :--- | :--- | :--- |
| **Nominal** (Categorical) | Distinct labels, no order | $=, \ne$, mode, $\chi^2$ | Eye color, PIN code, Student ID |
| **Ordinal** | Meaningful ranking, unequal intervals | $=, \ne, <, >$, median, percentile | Grades (A/B/C), Likert scale (Low/Med/High) |
| **Interval** | Meaningful differences, **no true zero** | $+, -$, mean, std dev (ratios invalid!) | Temperature ($^\circ\text{C}, ^\circ\text{F}$), Calendar dates |
| **Ratio** | Meaningful differences **and true zero** | $+, -, \times, /$, geometric mean | Age, Weight, Income, Kelvin temp, Counts |

*(Classic trap: $20^\circ\text{C}$ is **NOT** "twice as hot" as $10^\circ\text{C}$ because $0^\circ\text{C}$ is arbitrary—Interval scale!)*

---

## C. Complete Conceptual Coverage

### 1. Data Transformation (`DA-DBW-004`)
1. **Normalization (Feature Scaling)**:
   - **Min–Max Normalization**: Linearly maps $[A_{\min}, A_{\max}]$ to $[v_{\min}, v_{\max}]$ (commonly $[0, 1]$). Preserves relative distances but is **sensitive to outliers**.
   - **Z-Score (Standardization)**: Centers at mean $0$ with std dev $1$. Better when min/max are unknown or outliers exist (though mean/std are still affected by extreme outliers).
   - **Robust Scaling**: Uses median and IQR ($\frac{v - \text{median}}{\text{IQR}}$)—resistant to outliers.
   - **Decimal Scaling**: Moves decimal point by $j$ places so $\max |v'| < 1$.
2. **Discretization (Binning)**:
   - **Equal-Width (Distance) Partitioning**: Divides range $[A_{\min}, A_{\max}]$ into $k$ intervals of width $W = \frac{A_{\max} - A_{\min}}{k}$. Sensitive to outliers/skew.
   - **Equal-Frequency (Depth) Partitioning**: Each of the $k$ bins contains $\approx N/k$ data points.
   - **Smoothing**: Bin means, bin medians, or bin boundaries.
   - **Supervised Discretization**: Entropy-based splitting (uses class labels to find optimal cut points).
3. **Sampling (Data Reduction)**:
   - **SRSWOR** (Simple Random Sample Without Replacement): Each tuple chosen with prob $1/N$; no duplicates.
   - **SRSWR** (With Replacement): Tuples can repeat.
   - **Stratified Sampling**: Partition population into homogeneous strata (e.g., age groups), then sample proportionally from each—essential for **imbalanced classes**!
   - **Cluster Sampling**: Partition into clusters (e.g., cities), randomly select entire clusters.
4. **Compression**:
   - **Lossless**: Original data recovered exactly (Run-Length Encoding, Huffman, Dictionary/LZ77).
   - **Lossy**: Approximate reconstruction with smaller size (PCA, Discrete Wavelet Transform (DWT), quantization).

### 2. Multidimensional Data Warehouse Modelling (`DA-DBW-005`)
- **Fact Table**: Central table storing quantitative **measures** (e.g., `sales_amount`, `units_sold`) and foreign keys to dimension tables. Usually very large (millions/billions of rows).
- **Dimension Tables**: Descriptive context (`Time`, `Product`, `Store`, `Customer`). Smaller, often denormalized.

**Three Core Schemas**:
1. **Star Schema**: One central **Fact Table** connected directly to **denormalized Dimension Tables** (looks like a star).
   - *Pros*: Fastest query performance (fewer joins). *Cons*: Redundancy in dimension tables.
2. **Snowflake Schema**: Dimension tables are **normalized** into sub-dimension tables (e.g., `Product` $\to$ `Category` $\to$ `Department`).
   - *Pros*: Saves storage, avoids update anomalies. *Cons*: More joins $\implies$ slower OLAP queries.
3. **Fact Constellation (Galaxy Schema)**: **Multiple Fact Tables** share common (conformed) dimension tables (e.g., `Sales_Fact` and `Shipping_Fact` both share `Time` and `Product`).

```
Star Schema:                   Snowflake Schema:
  [Time]     [Store]             [Time]     [Store]--[City]--[Country]
     \         /                    \         /
      [ FACT ]                       [ FACT ]
     /         \                    /         \
[Product]   [Customer]       [Product]--[Cat]  [Customer]
```

### 3. Concept Hierarchies & OLAP Operations
- **Concept Hierarchy**: Defines a sequence of mappings from low-level concepts to higher-level concepts.
  - *Schema Hierarchy*: `street < city < state < country` (total/partial order on attributes).
  - *Set-Grouping Hierarchy*: Grouping numeric ranges, e.g., `{0..19} < young`, `{20..59} < adult`.
- **OLAP Operations on a Data Cube**:
  - **Roll-up (Drill-up)**: Aggregates data by climbing up a concept hierarchy (e.g., `city` $\to$ `state`) or dropping a dimension.
  - **Drill-down**: Navigates from less detailed to more detailed data (stepping down a hierarchy or adding a dimension).
  - **Slice**: Selects *one* value on a single dimension, reducing cube dimensionality by 1 (e.g., `time = "Q1"`).
  - **Dice**: Defines a subcube by selecting ranges on *two or more* dimensions.
  - **Pivot (Rotate)**: Reorients the cube axes for visualization.

### 4. Measures: Categorization & Computations
A **measure** $f$ is categorized by how it can be computed across partitions of data:
1. **Distributive Measure**: Can be computed in a distributed manner: partition data into $k$ subsets, compute $f$ on each subset, and combine those $k$ results using a function $g$ to get the exact global $f$.
   - *Examples*: `COUNT()`, `SUM()`, `MIN()`, `MAX()`.
   - *(e.g., $\text{SUM}(\text{all}) = \text{SUM}(\text{SUM}(S_1), \dots, \text{SUM}(S_k))$.)*
2. **Algebraic Measure**: Can be computed by an algebraic function with **$M$ arguments** (where $M$ is a *bounded constant*), each of which is a **distributive** measure.
   - *Examples*: `AVG()` ($= \text{SUM}/\text{COUNT}$, $M=2$), `STDDEV()`, `VARIANCE()`, `MIN_N()`, `MAX_N()`.
3. **Holistic Measure**: **No** constant bound $M$ on the storage size needed to describe a sub-aggregate; cannot be computed from fixed-size summaries of partitions.
   - *Examples*: `MEDIAN()`, `MODE()`, `RANK()`, `PERCENTILE()`.

---

## D. Mathematical Treatment

### 1. Normalization Formulas
Let attribute $A$ have values $\{v_1, \dots, v_n\}$ with $\min_A$, $\max_A$, mean $\mu_A$, and std dev $\sigma_A$:
1. **Min–Max Normalization** to $[v_{\min}, v_{\max}]$:
   $$v_i' = \frac{v_i - \min_A}{\max_A - \min_A}(v_{\max} - v_{\min}) + v_{\min}$$
   *(For $[0, 1]$, this simplifies to $v_i' = \frac{v_i - \min_A}{\max_A - \min_A}$.)*
2. **Z-Score Normalization**:
   $$v_i' = \frac{v_i - \mu_A}{\sigma_A}$$
3. **Decimal Scaling**:
   $$v_i' = \frac{v_i}{10^j}, \quad \text{where } j \text{ is the smallest integer such that } \max_i |v_i'| < 1$$

### 2. Number of Cuboids in a Data Cube Lattice
- For $n$ dimensions with **no** concept hierarchies (each dimension has 1 base level + `ALL`):
  $$\text{Total Cuboids} = 2^n$$
- For $n$ dimensions where dimension $i$ has $L_i$ levels in its concept hierarchy (excluding `ALL`):
  $$\text{Total Cuboids} = \prod_{i=1}^n (L_i + 1)$$

### 3. Common Mistakes
- **Classifying `AVG` as Distributive**: `AVG` is **Algebraic**, not distributive! Knowing only `AVG(S_1) = 10` and `AVG(S_2) = 20` is *not* enough unless you also know `COUNT(S_1)` and `COUNT(S_2)` (or `SUM` and `COUNT`).
- **Forgetting `+ 1` for `ALL` in Cuboid Count**: A 3-level hierarchy (`day < month < year`) gives $3 + 1 = 4$ states per dimension (`day, month, year, ALL`).
- **Z-score population vs. sample std dev**: In data mining/ML (e.g., `sklearn.preprocessing.StandardScaler`), $\sigma_A$ uses $N$ (`ddof=0`), whereas some statistics texts use $N-1$ (`ddof=1`). Always check context.

---

## E. Worked Examples

### Example 1 (Beginner — Normalization)
**Problem**: Given $X = [10, 20, 30, 40, 50]$, normalize $v = 40$ using:
(a) Min–Max to $[0, 1]$, (b) Min–Max to $[-1, 1]$, (c) Z-score (population $\sigma$), (d) Decimal scaling.

**Solution**:
- (a) $\frac{40 - 10}{50 - 10} = \frac{30}{40} = \mathbf{0.75}$.
- (b) $0.75 \times (1 - (-1)) + (-1) = 1.5 - 1 = \mathbf{0.5}$.
- (c) $\mu = 30$, $\sigma = \sqrt{\frac{(-20)^2 + (-10)^2 + 0 + 10^2 + 20^2}{5}} = \sqrt{\frac{1000}{5}} = \sqrt{200} \approx 14.142$.
  $z = \frac{40 - 30}{\sqrt{200}} = \frac{10}{10\sqrt{2}} = \frac{1}{\sqrt{2}} \approx \mathbf{0.7071}$.
- (d) $\max |v| = 50$. Smallest $j$ with $50 / 10^j < 1$ is $j = 2$ ($10^2 = 100$). So $40 / 100 = \mathbf{0.4}$.

---

### Example 2 (Intermediate — Equal-Width vs. Equal-Frequency Binning)
**Problem**: Partition sorted data `[4, 8, 15, 21, 21, 24, 25, 28, 34]` ($N=9$) into $k = 3$ bins using (a) Equal-Width and (b) Equal-Frequency, then smooth by bin means.

**Solution**:
(a) **Equal-Width**: $W = \frac{34 - 4}{3} = 10$. Intervals: $[4, 14),\; [14, 24),\; [24, 34]$.
   - Bin 1: `[4, 8]` (mean $= 6$)
   - Bin 2: `[15, 21, 21]` (mean $= 19$)
   - Bin 3: `[24, 25, 28, 34]` (mean $= 27.75$)
(b) **Equal-Frequency**: $N/k = 9/3 = 3$ items per bin.
   - Bin 1: `[4, 8, 15]` (mean $= 9$)
   - Bin 2: `[21, 21, 24]` (mean $= 22$)
   - Bin 3: `[25, 28, 34]` (mean $= 29$)

---

### Example 3 (GATE-Level — Data Cube Cuboid Count)
**Problem**: A data warehouse has 3 dimensions: `Time` (`day < month < year`, $L_1=3$), `Location` (`city < state`, $L_2=2$), and `Product` (`item < category`, $L_3=2$). How many total cuboids exist in the data cube?

**Solution**:
$$\text{Total Cuboids} = (L_1 + 1)(L_2 + 1)(L_3 + 1) = (3 + 1)(2 + 1)(2 + 1) = 4 \times 3 \times 3 = \mathbf{36}$$

---

## F. GATE Problem-Solving

### Common Question Patterns
1. **NOIR Classification**: Identify whether an attribute (e.g., Zip Code, Temperature in $^\circ\text{C}$, GPA) is Nominal, Ordinal, Interval, or Ratio.
2. **Measure Categorization**: Classify `MEDIAN`, `AVG`, `STDDEV`, `MAX`, `MODE`, `COUNT` as Distributive, Algebraic, or Holistic.
3. **Schema Comparison**: Star vs. Snowflake vs. Fact Constellation (normalization, join count, multiple fact tables).
4. **Normalization NAT**: Compute exact Min–Max, Z-score, or Decimal-scaled value.

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — MCQ]
Which of the following is an **Interval** scale attribute (and NOT Ratio)?
- (A) Number of items purchased
- (B) Customer ID
- (C) Temperature in Celsius ($^\circ\text{C}$)
- (D) Salary in INR

**Solution**: **Correct Answer: (C)**.
Celsius has equal intervals ($10^\circ\text{C}$ difference means the same everywhere) but **no true zero** ($0^\circ\text{C}$ does not mean absence of heat), so ratios are meaningless.
- **Why (A), (D) are wrong**: Both have true zeros (Ratio scale).
- **Why (B) is wrong**: Customer ID is Nominal (no order or arithmetic).

---

### Q2. [ORIGINAL PRACTICE — MSQ]
Which of the following aggregate measures are **Holistic**?
- (A) `MEDIAN`
- (B) `VARIANCE`
- (C) `MODE`
- (D) `MAX`

**Solution**: **Correct Answers: (A), (C)**.
- **(A) `MEDIAN`** and **(C) `MODE`** require global sorting/frequency counts over all data; no bounded-size summary per partition suffices $\implies$ Holistic.
- **(B) `VARIANCE`** is **Algebraic** (computable from 3 distributive measures: $\text{COUNT}, \sum x_i, \sum x_i^2$).
- **(D) `MAX`** is **Distributive**.

---

### Q3. [ORIGINAL PRACTICE — NAT]
An attribute has minimum value $20$ and maximum value $100$. Using Min–Max normalization, a value $v = 60$ is mapped to the range $[1, 5]$. What is the normalized value $v'$?

**Solution**:
$$v' = \frac{60 - 20}{100 - 20}(5 - 1) + 1 = \frac{40}{80}(4) + 1 = 0.5 \times 4 + 1 = \mathbf{3}$$

---

### Q4. [ORIGINAL PRACTICE — MCQ]
In a **Snowflake Schema**, compared to a **Star Schema** for the same data warehouse:
- (A) Dimension tables are normalized, reducing redundancy but requiring more joins.
- (B) Fact tables are eliminated and replaced by dimension hierarchies.
- (C) Query execution is always faster due to fewer tables.
- (D) Multiple fact tables must share a single un-normalized dimension table.

**Solution**: **Correct Answer: (A)**.
Snowflake normalizes dimension tables into sub-tables, saving space at the cost of extra joins during OLAP queries. (D) describes a Fact Constellation (Galaxy) schema.

---

### Q5. [ORIGINAL PRACTICE — NAT]
A data cube has $4$ dimensions without any concept hierarchies. How many cuboids (including the base cuboid and the apex 0-D cuboid) are in this data cube?

**Solution**:
$$\text{Cuboids} = 2^4 = \mathbf{16}$$

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q46` | DA 2025 | MCQ (2M) | OLAP Fact Table & Cuboid Cardinality | `D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q18` | DA 2026 | MCQ (1M) | OLAP Data Cube Operations (Slice/Dice/Roll-up/Drill-down) | `D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q43` | DA 2026 | MCQ (2M) | Concept Hierarchies & Total Data Cuboids | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary
- **NOIR**: Nominal ($=$), Ordinal ($<$), Interval ($+,-$, no true 0), Ratio ($\times,/$, true 0).
- **Normalization**: Min–Max $\frac{v-\min}{\max-\min}$; Z-score $\frac{v-\mu}{\sigma}$; Decimal $v / 10^j$.
- **Schemas**: Star (denormalized dims, fast), Snowflake (normalized dims, less space), Fact Constellation (multiple fact tables).
- **Measures**: Distributive (`COUNT, SUM, MIN, MAX`), Algebraic (`AVG, STDDEV, VAR`), Holistic (`MEDIAN, MODE, RANK`).

### Quick Recall Questions
1. **Which OLAP operation climbs up a concept hierarchy?** Roll-up (Drill-up).
2. **Which sampling method prevents minority classes from being missed?** Stratified sampling.

---

## J. Mastery Test
**Instructions**: 5 questions | 15 minutes | Total Marks: 8 (Q1–Q2: 1 mark, $-1/3$ for MCQ; Q3–Q5: 2 marks, $-2/3$ for MCQ, $0$ for MSQ/NAT). **Target**: $\ge 6.5 / 8$ without notes.

1. **[1 Mark — MCQ]** Which measure is **Algebraic** (neither Distributive nor Holistic)?
   - (A) `SUM` (B) `AVG` (C) `MEDIAN` (D) `MIN`
2. **[1 Mark — NAT]** For the dataset `[-45, 12, 85, -90]`, what is the value of $j$ in Decimal Scaling normalization?
3. **[2 Marks — MCQ]** Moving from `Quarter` to `Month` in a `Time` dimension is an example of which OLAP operation?
   - (A) Roll-up (B) Drill-down (C) Slice (D) Pivot
4. **[2 Marks — NAT]** A data warehouse has 2 dimensions: `D1` with 4 hierarchy levels and `D2` with 2 hierarchy levels. How many total cuboids exist?
5. **[2 Marks — MSQ]** Which statements about data transformation are **TRUE**?
   - (A) Min–Max normalization preserves the shape of the original distribution (up to linear scaling).
   - (B) Equal-frequency binning is generally more robust to skewed data than equal-width binning.
   - (C) PCA is a lossless compression technique.
   - (D) A Fact Constellation schema allows multiple fact tables to share dimension tables.

### Answer Key & Solutions
1. **(B)**: `AVG = SUM / COUNT` (algebraic combination of 2 distributive measures).
2. **$2$**: $\max |v| = 90$. $90 / 10^2 = 0.9 < 1$, so $j = 2$.
3. **(B)**: Moving to finer granularity (`Quarter` $\to$ `Month`) is **Drill-down**.
4. **$15$**: $(4 + 1)(2 + 1) = 5 \times 3 = 15$.
5. **(A), (B), (D)**: (C) is false because PCA drops lower-variance principal components, making it **lossy** compression.
