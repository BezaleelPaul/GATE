# GATE DA High-Yield Revision Notes

> **Purpose**: Rapid last-mile revision of GATE Data Science & Artificial Intelligence (DA) distributions, matrix taxonomy, ML model comparisons, AI search/inference tables, and common exam traps.
> **Paired Formula Book**: [`../FORMULA_BOOK/GATE_DA_FORMULA_BOOK.md`](../FORMULA_BOOK/GATE_DA_FORMULA_BOOK.md)

---

## 1. Probability Distribution Summary Table
> *Cross-reference*: [`../SHARED_CONCEPTS/Probability_and_Statistics/03_Standard_Distributions.md`](../SHARED_CONCEPTS/Probability_and_Statistics/03_Standard_Distributions.md), [`../GATE_DA/Probability_and_Statistics/01_CLT_Confidence_Intervals_and_Hypothesis_Testing.md`](../GATE_DA/Probability_and_Statistics/01_CLT_Confidence_Intervals_and_Hypothesis_Testing.md)

| Distribution | Type | Support | Mean | Variance | Key Property / Relationship |
|---|---|---|---|---|---|
| **Bernoulli($p$)** | Discrete | $\{0,1\}$ | $p$ | $p(1-p)$ | Special case of Binomial($1, p$); max variance at $p=0.5$ |
| **Binomial($n,p$)** | Discrete | $\{0,\dots,n\}$ | $np$ | $np(1-p)$ | Sum of $n$ i.i.d. Bernoulli($p$); $\to \text{Pois}(np)$ as $n\to\infty, p\to 0$ |
| **Poisson($\lambda$)** | Discrete | $\{0,1,2,\dots\}$ | $\lambda$ | $\lambda$ | Mean $=$ Variance; additive for independent Poisson RVs |
| **Geometric($p$)** | Discrete | $\{1,2,\dots\}$ | $1/p$ | $(1-p)/p^2$ | Only **discrete** memoryless distribution |
| **Uniform($a,b$)** | Continuous | $[a,b]$ | $(a+b)/2$ | $(b-a)^2/12$ | Constant PDF $1/(b-a)$; max entropy on bounded $[a,b]$ |
| **Exponential($\lambda$)** | Continuous | $[0,\infty)$ | $1/\lambda$ | $1/\lambda^2$ | Only **continuous** memoryless distribution; inter-arrival times of Poisson($\lambda$) |
| **Normal($\mu,\sigma^2$)** | Continuous | $(-\infty,\infty)$ | $\mu$ | $\sigma^2$ | Skewness $= 0$, Kurtosis $= 3$; $68$-$95$-$99.7$ rule |
| **Chi-Square($k$)** | Continuous | $[0,\infty)$ | $k$ | $2k$ | $\sum_{i=1}^k Z_i^2$ ($Z_i \stackrel{\text{iid}}{\sim} N(0,1)$); used in goodness-of-fit & variance tests |
| **Student's $t_\nu$** | Continuous | $(-\infty,\infty)$ | $0$ ($\nu>1$) | $\frac{\nu}{\nu-2}$ ($\nu>2$) | Symmetric, heavier tails than $N(0,1)$; approaches $N(0,1)$ as $\nu \to \infty$ |

---

## 2. Matrix Properties & Taxonomy Table
> *Cross-reference*: [`../SHARED_CONCEPTS/Linear_Algebra/`](../SHARED_CONCEPTS/Linear_Algebra/), [`../GATE_DA/Linear_Algebra/01_Vector_Spaces_and_Subspaces.md`](../GATE_DA/Linear_Algebra/01_Vector_Spaces_and_Subspaces.md)

| Matrix Type | Defining Condition | Eigenvalues $\lambda$ | Diagonalizable? | Determinant / Invertibility |
|---|---|---|---|---|
| **Symmetric** | $A = A^T$ (real) | All **real** | Always (orthogonally: $Q\Lambda Q^T$) | $\det(A) = \prod \lambda_i$; orthogonal eigenvectors for distinct $\lambda$ |
| **Skew-Symmetric** | $A = -A^T$ (real) | $0$ or **purely imaginary** | Always (over $\mathbb{C}$) | $\text{tr}(A) = 0$; if $n$ is **odd**, $\det(A) = 0$ (singular) |
| **Orthogonal** | $Q^T Q = Q Q^T = I$ | $|\lambda| = 1$ (on unit circle) | Always (over $\mathbb{C}$) | $\det(Q) = \pm 1$; always invertible ($Q^{-1} = Q^T$); preserves $\|Qx\|_2 = \|x\|_2$ |
| **Positive Definite (PD)** | $A=A^T$, $x^T A x > 0\;\forall x\ne 0$ | All $\lambda_i > 0$ | Always | $\det(A) > 0$; all leading principal minors $> 0$; always invertible |
| **Positive Semi-Definite (PSD)** | $A=A^T$, $x^T A x \ge 0\;\forall x$ | All $\lambda_i \ge 0$ | Always | $\det(A) \ge 0$; covariance matrices & $X^T X$ are always PSD |
| **Idempotent** | $A^2 = A$ | Only $0$ or $1$ | Always | $\text{rank}(A) = \text{tr}(A)$; invertible iff $A = I$ |
| **Nilpotent** | $A^k = 0$ for some $k \ge 1$ | All $\lambda_i = 0$ | Only if $A = 0$ | $\det(A) = 0$, $\text{tr}(A) = 0$; never invertible |
| **Involutory** | $A^2 = I$ | Only $+1$ or $-1$ | Always | $\det(A) = \pm 1$; always invertible ($A^{-1} = A$) |

---

## 3. Machine Learning: Bias–Variance & Algorithm Comparison
> *Cross-reference*: [`../GATE_DA/Machine_Learning/`](../GATE_DA/Machine_Learning/)

| Algorithm | Parametric? | Decision Boundary | Needs Feature Scaling? | Bias / Variance Profile | Key Exam Notes |
|---|---|---|---|---|---|
| **OLS Linear Regression** | Yes | Linear | No (for prediction); **Yes** (for GD) | High bias, Low variance | Sensitive to outliers & multicollinearity ($X^T X$ singular) |
| **Ridge ($L_2$) / Lasso ($L_1$)** | Yes | Linear | **Yes** (penalties depend on scale) | $\uparrow \lambda \implies \uparrow$ Bias, $\downarrow$ Variance | Lasso gives **sparse** weights (feature selection); Ridge shrinks smoothly |
| **Logistic Regression** | Yes | Linear (log-odds) | **Yes** (with regularization / GD) | High bias, Low variance | Convex BCE loss; outputs calibrated probabilities |
| **KNN** | **No** (Instance) | Non-linear (Voronoi) | **Yes** (critical for distance) | Small $K$: Low bias, High var <br> Large $K$: High bias, Low var | Curse of dimensionality in high $d$; $O(nd)$ inference |
| **Naive Bayes** | Yes | Linear (Gaussian shared $\Sigma$, Multinomial) | No | High bias, Low variance | Conditional independence assumption; Laplace smoothing avoids $0$ prob |
| **LDA** | Yes | Linear | No | High bias, Low variance | Assumes Gaussian classes with **shared** covariance $\Sigma$; max $C-1$ components |
| **SVM (Linear / Kernel)** | Yes (Linear) / Non-param (RBF) | Linear / Non-linear | **Yes** (critical) | Controlled by $C$ and $\gamma$: <br> $\uparrow C \implies \downarrow$ Bias, $\uparrow$ Variance | Hinge loss; depends only on **Support Vectors**; convex QP |
| **Decision Tree (CART)** | **No** | Axis-aligned rectangles | **No** (invariant to monotonic transforms) | Deep tree: Low bias, **High variance** | Prone to overfitting; pruning / max-depth controls variance |
| **Random Forest (Bagging)** | **No** | Axis-aligned ensemble | **No** | Low bias, **Reduced variance** | Bootstrapped samples + random feature subset ($m \approx \sqrt{p}$) decorrelates trees |
| **Gradient Boosting / AdaBoost** | **No** | Axis-aligned ensemble | **No** | **Reduced bias** (sequential) | Fits residuals/misclassified weights; can overfit if $n\_estimators$ too high |
| **K-Means** | Yes (centroids) | Linear (Voronoi) | **Yes** (Euclidean distance) | — | Assumes spherical, equal-size clusters; sensitive to outliers & init |
| **PCA** | Unsupervised | Linear subspace | **Yes** (standardize if units differ; **always mean-center**) | — | Maximizes projected variance $\equiv$ minimizes reconstruction MSE |

---

## 4. Artificial Intelligence: Search & Inference Comparison
> *Cross-reference*: [`../GATE_DA/Artificial_Intelligence/01_Search_and_Logic.md`](../GATE_DA/Artificial_Intelligence/01_Search_and_Logic.md), [`02_Reasoning_Under_Uncertainty.md`](../GATE_DA/Artificial_Intelligence/02_Reasoning_Under_Uncertainty.md)

### 4.1 Search Algorithms ($b$: branching factor, $d$: shallowest goal depth, $m$: max depth, $C^*$: optimal cost, $\epsilon$: min step cost)
| Algorithm | Complete? | Optimal? | Time Complexity | Space Complexity |
|---|---|---|---|---|
| **BFS** | Yes (finite $b$) | Yes (if unit step cost) | $O(b^d)$ | $O(b^d)$ |
| **DFS** | No (infinite/cyclic); Yes (finite DAG) | **No** | $O(b^m)$ | **$O(bm)$** |
| **Iterative Deepening (IDS)** | Yes (finite $b$) | Yes (if unit step cost) | $O(b^d)$ | **$O(bd)$** |
| **Uniform Cost Search (UCS)** | Yes ($\epsilon > 0$) | **Yes** | $O(b^{1 + \lfloor C^*/\epsilon \rfloor})$ | $O(b^{1 + \lfloor C^*/\epsilon \rfloor})$ |
| **Greedy Best-First** | No (graph: Yes if finite) | **No** | $O(b^m)$ | $O(b^m)$ |
| **$A^*$ Search** | Yes ($\epsilon > 0$) | **Yes** (Tree: admissible $h$; Graph: consistent $h$) | Exponential in worst case | Exponential (stores all generated nodes) |
| **$IDA^*$** | Yes ($\epsilon > 0$) | **Yes** (admissible $h$) | Exponential | **$O(bd)$** (linear space!) |
| **Minimax / $\alpha$-$\beta$ Pruning** | Yes (finite tree) | Yes (against optimal opponent) | Minimax: $O(b^m)$; $\alpha$-$\beta$ best: $O(b^{m/2})$ | $O(bm)$ |

### 4.2 Probabilistic Inference in Bayesian Networks
| Method | Exact / Approx | Key Mechanism & Complexity |
|---|---|---|
| **Enumeration** | Exact | Sums out hidden variables naively; $O(n \cdot 2^n)$ (exponential) |
| **Variable Elimination** | Exact | Dynamic programming over factors; complexity exponential in **treewidth** |
| **Rejection Sampling** | Approximate | Samples from prior, discards samples inconsistent with evidence $e$; slow if $P(e)$ is tiny |
| **Likelihood Weighting** | Approximate | Fixes evidence $e$, weights samples by $\prod P(e_i \mid \text{Parents}(e_i))$; degrades if evidence is at leaves |
| **Gibbs Sampling (MCMC)** | Approximate | Samples each non-evidence variable given its **Markov Blanket**; converges to true posterior |

---

## 5. High-Yield GATE DA Exam Traps
1. **Data Leakage**: Scaling (`StandardScaler`), imputation, or PCA **must** be fit on the **training set only**, then applied (`.transform()`) to validation/test sets. Fitting on the full dataset leaks test statistics.
2. **Python Mutable Default Arguments**: `def f(x, lst=[]):` creates `lst` **once** at function definition time, not per call. Use `lst=None` instead.
3. **Python Aliasing vs Copy**: `b = a` copies the reference; `a[:]` or `a.copy()` is a **shallow** copy (nested lists still share references).
4. **p-value Misinterpretation**: $p$-value is $P(\text{data as extreme or more} \mid H_0)$, **NOT** $P(H_0 \text{ is true} \mid \text{data})$.
5. **Correlation $\ne$ Independence**: $\text{Cov}(X,Y) = 0$ does **not** imply independence (e.g., $X \sim U(-1,1), Y = X^2$), **except** when $(X,Y)$ are **jointly Normal**.
6. **Admissible vs Consistent Heuristics**: Every consistent heuristic is admissible, but an admissible heuristic is **not** necessarily consistent (if inconsistent, graph-$A^*$ may need to re-expand closed nodes).
