# GATE DA Complete Formula Book (Exam-Ready Reference)

> **Scope**: All 7 GATE Data Science & Artificial Intelligence (DA) sections, with **exact assumptions, validity conditions, and units/dimensions** for every formula.
> **Cross-links**: Mapped to modules in [`../SHARED_CONCEPTS/`](../SHARED_CONCEPTS/), [`../GATE_DA/`](../GATE_DA/), and paired with [`../REVISION_NOTES/GATE_DA_HIGH_YIELD_REVISION.md`](../REVISION_NOTES/GATE_DA_HIGH_YIELD_REVISION.md).

---

## Table of Contents
1. [Section 1: Probability and Statistics](#section-1-probability-and-statistics)
2. [Section 2: Linear Algebra](#section-2-linear-algebra)
3. [Section 3: Calculus and Optimization](#section-3-calculus-and-optimization)
4. [Section 4: Programming, Data Structures and Algorithms](#section-4-programming-data-structures-and-algorithms)
5. [Section 5: Database Management and Warehousing](#section-5-database-management-and-warehousing)
6. [Section 6: Machine Learning](#section-6-machine-learning)
7. [Section 7: Artificial Intelligence](#section-7-artificial-intelligence)

---

## Section 1: Probability and Statistics
> *Cross-reference*: [`../SHARED_CONCEPTS/Probability_and_Statistics/`](../SHARED_CONCEPTS/Probability_and_Statistics/), [`../GATE_DA/Probability_and_Statistics/01_CLT_Confidence_Intervals_and_Hypothesis_Testing.md`](../GATE_DA/Probability_and_Statistics/01_CLT_Confidence_Intervals_and_Hypothesis_Testing.md).

### 1.1 Probability, Random Variables & Moments
| Concept / Formula | Expression | Assumptions / Validity Conditions |
|---|---|---|
| Axioms & Total Probability | $P(A) = \sum_{i=1}^n P(A \mid B_i)P(B_i)$ | $\{B_i\}$ mutually exclusive, exhaustive, $P(B_i) > 0$ |
| Bayes' Theorem | $P(B_i \mid A) = \frac{P(A \mid B_i)P(B_i)}{\sum_j P(A \mid B_j)P(B_j)}$ | $P(A) > 0$ |
| Joint, Marginal & Conditional | $f_X(x) = \int_{-\infty}^\infty f_{X,Y}(x,y)\,dy$; $f_{Y\mid X}(y\mid x) = \frac{f_{X,Y}(x,y)}{f_X(x)}$ | $f_X(x) > 0$; sum instead of integral for discrete RVs |
| Independence | $f_{X,Y}(x,y) = f_X(x)f_Y(y) \iff E[g(X)h(Y)] = E[g(X)]E[h(Y)]$ | For all measurable $g, h$ with finite expectations |
| Law of Total Expectation & Variance | $E[Y] = E[E[Y\mid X]]$; $\text{Var}(Y) = E[\text{Var}(Y\mid X)] + \text{Var}(E[Y\mid X])$ | Finite second moments |
| Covariance & Pearson Correlation | $\text{Cov}(X,Y) = E[(X-\mu_X)(Y-\mu_Y)]$; $\rho_{X,Y} = \frac{\text{Cov}(X,Y)}{\sigma_X \sigma_Y} \in [-1,1]$ | $\sigma_X, \sigma_Y > 0$; $\rho = \pm 1 \iff Y = aX+b$ a.s. |
| Linear Combination Variance | $\text{Var}\left(\sum_{i=1}^n a_i X_i\right) = \sum_{i=1}^n a_i^2 \text{Var}(X_i) + 2\sum_{i<j} a_i a_j \text{Cov}(X_i, X_j)$ | Cross-terms vanish if $X_i$ are pairwise uncorrelated |
| Skewness & Kurtosis | $\gamma_1 = E\left[\left(\frac{X-\mu}{\sigma}\right)^3\right]$; $\kappa = E\left[\left(\frac{X-\mu}{\sigma}\right)^4\right]$ (Excess: $\kappa - 3$) | Normal distribution has $\gamma_1 = 0$, $\kappa = 3$ |
| Chebyshev's & Markov's | $P(X \ge a) \le \frac{E[X]}{a}$ ($X\ge 0, a>0$); $P(|X-\mu| \ge k\sigma) \le \frac{1}{k^2}$ | Finite moments; distribution-free bounds |

### 1.2 Standard Distributions
| Distribution | PMF / PDF | Mean $\mu$ | Variance $\sigma^2$ | Conditions / Key Property |
|---|---|---|---|---|
| Bernoulli($p$) | $p^x(1-p)^{1-x}$, $x\in\{0,1\}$ | $p$ | $p(1-p)$ | $p \in [0,1]$ |
| Binomial($n,p$) | $\binom{n}{k}p^k(1-p)^{n-k}$ | $np$ | $np(1-p)$ | $n$ i.i.d. Bernoulli($p$) trials |
| Poisson($\lambda$) | $\frac{e^{-\lambda}\lambda^k}{k!}$, $k\in\mathbb{Z}_{\ge 0}$ | $\lambda$ | $\lambda$ | $\lambda > 0$; $\text{Pois}(\lambda_1)+\text{Pois}(\lambda_2) \sim \text{Pois}(\lambda_1+\lambda_2)$ if indep. |
| Uniform $U(a,b)$ | $\frac{1}{b-a}$, $x \in [a,b]$ | $\frac{a+b}{2}$ | $\frac{(b-a)^2}{12}$ | $a < b$ |
| Exponential($\lambda$) | $\lambda e^{-\lambda x}$, $x \ge 0$ | $1/\lambda$ | $1/\lambda^2$ | $\lambda > 0$; memoryless; $\min(X_1,\dots,X_n) \sim \text{Exp}(\sum \lambda_i)$ |
| Normal $N(\mu,\sigma^2)$ | $\frac{1}{\sqrt{2\pi}\sigma}\exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$ | $\mu$ | $\sigma^2$ | $\sigma > 0$; closed under affine transforms & indep. sums |
| Chi-Square $\chi^2_k$ | Sum of $k$ i.i.d. $Z_i^2$, $Z_i \sim N(0,1)$ | $k$ | $2k$ | $k \in \mathbb{Z}_{>0}$ degrees of freedom |
| Student's $t_\nu$ | $\frac{Z}{\sqrt{V/\nu}}$, $Z\sim N(0,1), V\sim\chi^2_\nu$ indep. | $0$ ($\nu>1$) | $\frac{\nu}{\nu-2}$ ($\nu>2$) | Heavier tails than Normal; $\to N(0,1)$ as $\nu \to \infty$ |

### 1.3 CLT, Estimation & Hypothesis Testing
| Concept / Formula | Expression | Assumptions / Validity Conditions |
|---|---|---|
| Central Limit Theorem (CLT) | $\frac{\bar{X}_n - \mu}{\sigma / \sqrt{n}} \xrightarrow{d} N(0,1)$ as $n \to \infty$ | $X_1,\dots,X_n$ i.i.d. with finite $\mu$ and $0 < \sigma^2 < \infty$ |
| Sample Variance (Unbiased) | $S^2 = \frac{1}{n-1}\sum_{i=1}^n (X_i - \bar{X})^2$ | $n \ge 2$; $E[S^2] = \sigma^2$ |
| Confidence Interval ($\sigma$ known) | $\bar{X} \pm z_{\alpha/2} \frac{\sigma}{\sqrt{n}}$ | Normal population or large $n$ (CLT) |
| Confidence Interval ($\sigma$ unknown) | $\bar{X} \pm t_{\alpha/2,\, n-1} \frac{S}{\sqrt{n}}$ | Normal population ($n$ small) or large $n$ |
| $z$-test & $t$-test Statistics | $z = \frac{\bar{X} - \mu_0}{\sigma / \sqrt{n}}$; $t = \frac{\bar{X} - \mu_0}{S / \sqrt{n}} \sim t_{n-1}$ | Under $H_0: \mu = \mu_0$ |
| Chi-Square Goodness-of-Fit | $\chi^2 = \sum_{i=1}^k \frac{(O_i - E_i)^2}{E_i} \sim \chi^2_{k - 1 - p}$ | Expected counts $E_i \ge 5$; $p$ = estimated parameters |
| Type I ($\alpha$), Type II ($\beta$), Power | $\alpha = P(\text{Reject } H_0 \mid H_0 \text{ true})$; $\beta = P(\text{Fail to reject } H_0 \mid H_1 \text{ true})$; $\text{Power} = 1 - \beta$ | Reject $H_0$ iff $p\text{-value} \le \alpha$ |

---

## Section 2: Linear Algebra
> *Cross-reference*: [`../SHARED_CONCEPTS/Linear_Algebra/`](../SHARED_CONCEPTS/Linear_Algebra/), [`../GATE_DA/Linear_Algebra/01_Vector_Spaces_and_Subspaces.md`](../GATE_DA/Linear_Algebra/01_Vector_Spaces_and_Subspaces.md).

| Concept / Formula | Expression | Assumptions / Validity Conditions |
|---|---|---|
| Four Fundamental Subspaces ($A \in \mathbb{R}^{m\times n}$, rank $r$) | $\dim C(A) = r$; $\dim N(A) = n-r$; $\dim C(A^T) = r$; $\dim N(A^T) = m-r$ | $C(A^T) \perp N(A)$ in $\mathbb{R}^n$; $C(A) \perp N(A^T)$ in $\mathbb{R}^m$ |
| Orthogonal Projection onto $C(A)$ | $P = A(A^T A)^{-1} A^T$; $\hat{x} = (A^T A)^{-1} A^T b$ | $A$ has **full column rank** ($\text{rank}(A) = n \implies A^T A$ invertible); $P^2 = P = P^T$ |
| Gram–Schmidt Process | $u_k = v_k - \sum_{j=1}^{k-1} \frac{\langle v_k, u_j\rangle}{\langle u_j, u_j\rangle} u_j$; $q_k = \frac{u_k}{\|u_k\|}$ | $\{v_1,\dots,v_k\}$ linearly independent |
| Cauchy–Schwarz & Triangle | $|\langle u, v\rangle| \le \|u\|\|v\|$; $\|u+v\| \le \|u\| + \|v\|$ | Equality in CS iff $u, v$ linearly dependent |
| Spectral Theorem (Symmetric) | $A = Q \Lambda Q^T = \sum_{i=1}^n \lambda_i q_i q_i^T$ | $A \in \mathbb{R}^{n\times n}$, $A = A^T$; $Q$ orthogonal, $\lambda_i \in \mathbb{R}$ |
| Positive Definite (PD / PSD) | PD: $x^T A x > 0\;\forall x \ne 0 \iff$ all $\lambda_i > 0$ (all leading principal minors $> 0$). PSD: $\lambda_i \ge 0$ | Symmetric matrix $A = A^T$ |
| Singular Value Decomposition (SVD) | $A = U \Sigma V^T = \sum_{i=1}^r \sigma_i u_i v_i^T$ | Any $A \in \mathbb{R}^{m\times n}$; $U \in \mathbb{R}^{m\times m}, V \in \mathbb{R}^{n\times n}$ orthogonal; $\sigma_i = \sqrt{\lambda_i(A^T A)} > 0$ |
| Matrix Norms & Condition Number | $\|A\|_F = \sqrt{\sum_{i,j} a_{ij}^2} = \sqrt{\sum_{i=1}^r \sigma_i^2}$; $\|A\|_2 = \sigma_1$; $\kappa_2(A) = \sigma_1 / \sigma_n$ | $\kappa_2(A)$ for invertible $A$; measures sensitivity of $Ax=b$ |

---

## Section 3: Calculus and Optimization
> *Cross-reference*: [`../SHARED_CONCEPTS/Calculus/`](../SHARED_CONCEPTS/Calculus/).

| Concept / Formula | Expression | Assumptions / Validity Conditions |
|---|---|---|
| Gradient & Directional Derivative | $\nabla f(x) = \left[\frac{\partial f}{\partial x_1},\dots,\frac{\partial f}{\partial x_n}\right]^T$; $D_u f(x) = \nabla f(x)^T u$ | $f$ differentiable at $x$; $\|u\|_2 = 1$ |
| Multivariate Taylor (2nd Order) | $f(x+d) \approx f(x) + \nabla f(x)^T d + \frac{1}{2} d^T H_f(x) d$ | $f \in C^2$; $H_{ij} = \frac{\partial^2 f}{\partial x_i \partial x_j}$ (symmetric) |
| Unconstrained Optimality | 1st-order: $\nabla f(x^*) = 0$. 2nd-order: $H(x^*) \succ 0 \implies$ strict local min; $H(x^*) \prec 0 \implies$ strict local max | $f \in C^2$; indefinite $H(x^*)$ (mixed $\pm \lambda_i$) $\implies$ saddle point |
| Convexity Conditions | $f(\theta x + (1-\theta)y) \le \theta f(x) + (1-\theta)f(y)$; 1st-order: $f(y) \ge f(x) + \nabla f(x)^T(y-x)$; 2nd-order: $H_f(x) \succeq 0$ | Convex domain; for convex $f$, any local min is a global min |
| Gradient Descent Update | $x^{(t+1)} = x^{(t)} - \eta \nabla f(x^{(t)})$ | For $L$-smooth convex $f$ ($\|\nabla f(x)-\nabla f(y)\| \le L\|x-y\|$), converges for $0 < \eta < 2/L$ |
| Lagrange Multipliers | $\mathcal{L}(x, \lambda) = f(x) + \sum_{i=1}^m \lambda_i h_i(x)$, $\nabla_x \mathcal{L} = 0$, $h_i(x) = 0$ | Equality constraints $h_i(x)=0$; LICQ regularity |
| KKT Conditions ($\min f(x)$ s.t. $g_i(x)\le 0$) | Stationarity: $\nabla f + \sum \mu_i \nabla g_i = 0$; Primal: $g_i(x)\le 0$; Dual: $\mu_i \ge 0$; Complementary Slackness: $\mu_i g_i(x) = 0$ | Necessary under regularity; sufficient if $f, g_i$ convex |

---

## Section 4: Programming, Data Structures and Algorithms
> *Cross-reference*: [`../GATE_DA/Programming_and_Algorithms/`](../GATE_DA/Programming_and_Algorithms/), [`../SHARED_CONCEPTS/Algorithms_and_DS/`](../SHARED_CONCEPTS/Algorithms_and_DS/).

| Concept / Structure | Time Complexity (Avg / Worst) | Space / Key Invariant |
|---|---|---|
| Python `list` | Index `a[i]`: $O(1)$; `append`: $O(1)$ amort.; `insert(0,x)` / `pop(0)`: $O(n)$; `x in list`: $O(n)$ | Dynamic contiguous array of object references |
| Python `dict` / `set` | Lookup / Insert / Delete: $O(1)$ avg, $O(n)$ worst | Hash table; keys must be hashable (immutable) |
| Binary Search / Mergesort | Binary Search: $O(\log n)$; Mergesort: $\Theta(n \log n)$ worst | Mergesort: $O(n)$ aux space, stable |
| Quicksort | Avg: $\Theta(n \log n)$; Worst: $\Theta(n^2)$ | In-place ($O(\log n)$ stack avg), unstable |
| Binary Heap (`heapq`) | `push` / `pop`: $O(\log n)$; `heapify`: $\Theta(n)$; `peek`: $O(1)$ | Complete binary tree in array |
| BFS / DFS | $O(V + E)$ (adj list); $O(V^2)$ (adj matrix) | BFS gives shortest unweighted path |
| Dijkstra / Bellman-Ford | Dijkstra: $O((V+E)\log V)$ ($w \ge 0$); BF: $O(VE)$ (neg. edges ok) | Shortest paths from single source |

---

## Section 5: Database Management and Warehousing
> *Cross-reference*: [`../SHARED_CONCEPTS/Databases/`](../SHARED_CONCEPTS/Databases/), [`../GATE_DA/Database_Management/01_Data_Transformation_and_Warehousing.md`](../GATE_DA/Database_Management/01_Data_Transformation_and_Warehousing.md).

| Concept / Formula | Expression / Rule | Conditions / Notes |
|---|---|---|
| Relational Algebra Division ($R \div S$) | $\pi_{R-S}(R) - \pi_{R-S}((\pi_{R-S}(R) \times S) - R)$ | $S \subseteq \text{attrs}(R)$; "for all" queries |
| Lossless Join & BCNF/3NF | Lossless iff $(R_1 \cap R_2) \to R_1$ or $R_2$; BCNF: LHS is superkey for all non-trivial FDs | See [`../SHARED_CONCEPTS/Databases/03_Normalization_and_Normal_Forms.md`](../SHARED_CONCEPTS/Databases/03_Normalization_and_Normal_Forms.md) |
| Min-Max Normalization | $x' = \frac{x - \min(x)}{\max(x) - \min(x)} (new\_max - new\_min) + new\_min$ | Maps $[\min, \max] \to [new\_min, new\_max]$; sensitive to outliers |
| Z-Score Standardization | $z = \frac{x - \mu}{\sigma}$ | Mean $0$, std dev $1$ ($\sigma > 0$) |
| Decimal Scaling | $x' = \frac{x}{10^j}$ where $j = \min\{k : \max|x'| < 1\}$ | Preserves relative magnitudes |
| Data Warehouse Schemas | **Star**: 1 Fact table + denormalized Dimension tables <br> **Snowflake**: Normalized Dimension tables | Fact table holds measures + foreign keys to dimensions |
| OLAP Operations | **Roll-up** (aggregate up hierarchy), **Drill-down** (disaggregate), **Slice** (fix 1 dim), **Dice** (subcube on $\ge 2$ dims), **Pivot** (rotate axes) | Multidimensional data cube |

---

## Section 6: Machine Learning
> *Cross-reference*: [`../GATE_DA/Machine_Learning/01_Linear_and_Logistic_Regression.md`](../GATE_DA/Machine_Learning/01_Linear_and_Logistic_Regression.md), [`02_KNN_NaiveBayes_LDA_and_SVM.md`](../GATE_DA/Machine_Learning/02_KNN_NaiveBayes_LDA_and_SVM.md), [`03_Decision_Trees_Model_Eval_and_NN.md`](../GATE_DA/Machine_Learning/03_Decision_Trees_Model_Eval_and_NN.md), [`04_Clustering_and_PCA.md`](../GATE_DA/Machine_Learning/04_Clustering_and_PCA.md).

| Model / Concept | Formula | Assumptions / Validity Conditions |
|---|---|---|
| OLS Linear Regression | $\hat{w} = (X^T X)^{-1} X^T y$; Loss: $\frac{1}{n}\|y - Xw\|_2^2$ | $X^T X$ invertible (full column rank); Gauss–Markov: BLUE under homoscedastic zero-mean uncorrelated errors |
| Ridge ($L_2$) Regression | $\min_w \|y - Xw\|_2^2 + \lambda \|w\|_2^2 \implies \hat{w}_{ridge} = (X^T X + \lambda I)^{-1} X^T y$ | $\lambda > 0 \implies X^T X + \lambda I$ is always invertible (PD) |
| Lasso ($L_1$) Regression | $\min_w \|y - Xw\|_2^2 + \lambda \|w\|_1$ | Produces sparse weights; no closed-form solution in general |
| Logistic Regression | $\hat{p} = \sigma(w^T x) = \frac{1}{1+e^{-w^T x}}$; BCE: $-\frac{1}{n}\sum [y_i \ln \hat{p}_i + (1-y_i)\ln(1-\hat{p}_i)]$ | $\nabla_w \text{BCE} = \frac{1}{n} X^T (\hat{p} - y)$; convex in $w$ |
| Naive Bayes (MAP) | $\hat{y} = \arg\max_c P(Y=c) \prod_{j=1}^d P(X_j = x_j \mid Y = c)$ | Conditional independence of features $X_1,\dots,X_d$ given $Y$ |
| LDA (2-class) | $w \propto \Sigma^{-1}(\mu_1 - \mu_0)$ | Classes $N(\mu_k, \Sigma)$ share **common** covariance $\Sigma$ |
| SVM (Hard / Soft Margin) | $\min_{w,b} \frac{1}{2}\|w\|_2^2 + C\sum_{i=1}^n \xi_i$ s.t. $y_i(w^T x_i + b) \ge 1 - \xi_i$, $\xi_i \ge 0$ | Margin $= \frac{2}{\|w\|_2}$; $y_i \in \{-1, +1\}$; $w = \sum \alpha_i y_i x_i$ (SVs have $\alpha_i > 0$) |
| Decision Tree Impurity | Entropy: $H(S) = -\sum p_c \log_2 p_c$; Gini: $G(S) = 1 - \sum p_c^2$ | $0 \le H(S) \le \log_2 K$; $0 \le G(S) \le 1 - 1/K$ |
| Bias–Variance Decomposition | $E[(y - \hat{f}(x))^2] = \text{Bias}(\hat{f}(x))^2 + \text{Var}(\hat{f}(x)) + \sigma_\epsilon^2$ | Squared error loss; irreducible noise $\text{Var}(\epsilon) = \sigma_\epsilon^2$ |
| Classification Metrics | $\text{Prec} = \frac{TP}{TP+FP}$; $\text{Rec} = \frac{TP}{TP+FN}$; $F_1 = \frac{2 \cdot \text{Prec} \cdot \text{Rec}}{\text{Prec} + \text{Rec}}$ | $F_1$ is harmonic mean of Precision and Recall |
| K-Means Objective | $\min_{\{\mu_k\}} \sum_{k=1}^K \sum_{x_i \in C_k} \|x_i - \mu_k\|_2^2$ | Converges to local minimum; sensitive to scale & initialization |
| PCA | Project onto top-$k$ eigenvectors of sample covariance $S = \frac{1}{n-1} X_c^T X_c$; $\text{Var}(Z_i) = \lambda_i$ | Data $X_c$ must be **mean-centered**; total variance $= \text{tr}(S) = \sum \lambda_i$ |

---

## Section 7: Artificial Intelligence
> *Cross-reference*: [`../GATE_DA/Artificial_Intelligence/01_Search_and_Logic.md`](../GATE_DA/Artificial_Intelligence/01_Search_and_Logic.md), [`02_Reasoning_Under_Uncertainty.md`](../GATE_DA/Artificial_Intelligence/02_Reasoning_Under_Uncertainty.md).

| Concept / Formula | Expression / Rule | Assumptions / Validity Conditions |
|---|---|---|
| Informed Search ($A^*$) | $f(n) = g(n) + h(n)$ | **Admissible**: $0 \le h(n) \le h^*(n)$ (optimal for tree search) <br> **Consistent**: $h(n) \le c(n, n') + h(n')$ (optimal for graph search; implies admissibility) |
| Search Complexity ($b$: branching, $d$: depth, $m$: max depth) | BFS: $O(b^d)$ time & space; DFS: $O(b^m)$ time, $O(bm)$ space; IDS: $O(b^d)$ time, $O(bd)$ space | Finite branching factor $b$ |
| Alpha–Beta Pruning | Best-case nodes: $O(b^{d/2})$ (doubles searchable depth); Worst-case: $O(b^d)$ | Exact same minimax value as unpruned Minimax |
| Resolution Rule | $\frac{A \lor B,\; \neg B \lor C}{A \lor C}$ (FOL: apply MGU $\theta$ to unify complementary literals) | Sound and refutation-complete for CNF |
| Bayesian Network Factorization | $P(X_1, \dots, X_n) = \prod_{i=1}^n P(X_i \mid \text{Parents}(X_i))$ | Directed Acyclic Graph (DAG); local Markov property |
| Markov Blanket | $\text{MB}(X) = \text{Parents}(X) \cup \text{Children}(X) \cup \text{Co-parents of Children}(X)$ | $X \perp \text{All other nodes} \mid \text{MB}(X)$ |
| d-Separation ($A \perp B \mid Z$) | Path is **blocked** if $\exists$ triple: <br>1. Chain $X \to M \to Y$ or Fork $X \leftarrow M \to Y$ with $M \in Z$ <br>2. Collider $X \to M \leftarrow Y$ with $M \notin Z$ and $\text{descendants}(M) \cap Z = \emptyset$ | All paths between $A$ and $B$ must be blocked given $Z$ |
