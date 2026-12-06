# Module 04: Clustering and Principal Component Analysis (PCA)

## Header Metadata
- **Syllabus IDs**: `DA-ML-008`, `DA-ML-009`
- **Paper(s)**: DA (Data Science and Artificial Intelligence)
- **Sources**: `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-015` (Bishop, *Pattern Recognition and Machine Learning*), `SRC-004` (MIT 18.06 Linear Algebra), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> **6. Machine Learning — Unsupervised Learning:** clustering algorithms, k-means/k-medoid, hierarchical clustering, top-down, bottom-up: single-linkage, multiple-linkage, dimensionality reduction, principal component analysis.

### Unique Syllabus IDs
- **`DA-ML-008`**: Clustering: $k$-Means, $k$-Medoids, Hierarchical (Agglomerative/Divisive, Single/Complete/Average Linkage)
- **`DA-ML-009`**: Dimensionality Reduction & Principal Component Analysis (PCA)

### Prerequisites
- `DA-LA-001` — Vectors, Norms, Euclidean Distance
- `DA-LA-005` — Eigenvalues, Eigenvectors, Spectral Theorem for Symmetric Matrices
- `DA-LA-006` — Singular Value Decomposition (SVD), Orthogonal Projections

### Related CS/DA Topics
- **CS vs DA Distinction**: Exclusive to **GATE DA**. Directly applies `DA-LA-005` and `DA-LA-006` (symmetric eigendecomposition and SVD) to variance maximization and low-rank matrix approximation.

---

## B. Fundamentals

### 1. What is Unsupervised Learning?
In supervised learning, we have labels $y^{(i)}$ telling us the right answer. In **unsupervised learning**, we are given **only** the unlabeled feature matrix:
$$\mathcal{D} = \{x^{(1)}, x^{(2)}, \dots, x^{(n)}\}, \qquad x^{(i)} \in \mathbb{R}^d$$
There is no target $y$. Instead, we want to discover hidden structure in the data:
- **Clustering**: Group similar data points together into coherent clusters.
- **Dimensionality Reduction**: Compress $d$-dimensional data into $k \ll d$ dimensions while preserving as much information (variance) as possible.

### 2. Intuition Behind $k$-Means vs. $k$-Medoids
- **$k$-Means**: Represent each cluster by its **centroid** (arithmetic mean $\mu_j$ of points in the cluster). Note that $\mu_j$ is usually a *synthetic* point, not an actual data point. Sensitive to outliers!
- **$k$-Medoids**: Represent each cluster by a **medoid**—an *actual* data point $m_j \in C_j$ that minimizes the sum of dissimilarities to all other points in $C_j$. Works with **any** distance metric (even non-Euclidean, e.g., $L_1$, cosine, edit distance) and is robust to outliers.

### 3. Intuition Behind Hierarchical Clustering
What if you don't know $k$ in advance, or you want a tree of nested clusters (e.g., evolutionary taxonomy of species)?
**Hierarchical Clustering** builds a binary tree called a **dendrogram**:
- **Bottom-Up (Agglomerative)**: Start with $n$ singleton clusters $\{x^{(1)}\}, \dots, \{x^{(n)}\}$, and repeatedly merge the two closest clusters until 1 cluster remains.
- **Top-Down (Divisive)**: Start with all $n$ points in 1 cluster, and recursively split until $n$ singletons remain.

Cutting the dendrogram horizontally at any height $h$ yields a flat clustering!

### 4. Intuition Behind Principal Component Analysis (PCA)
Suppose you have $d = 1000$ features, many of which are redundant or strongly correlated (e.g., height in cm and height in inches, or pixel intensities of neighboring pixels).
- **Curse of Dimensionality**: High $d$ increases storage, slows algorithms, causes overfitting, and makes Euclidean distances uninformative.
- **PCA** rotates the coordinate axes to align with the directions of **maximum spread (variance)** in the data:
  - **PC1**: Direction of largest variance.
  - **PC2**: Direction of largest remaining variance **orthogonal** to PC1.
  - Dropping the last $d - k$ low-variance axes compresses the data from $\mathbb{R}^d$ to $\mathbb{R}^k$ with minimal information loss!

---

## C. Complete Conceptual Coverage

### 1. $k$-Means Clustering (`DA-ML-008`)
- **Objective (WCSS / Inertia)**: Partition $\{x^{(1)}, \dots, x^{(n)}\}$ into $k$ disjoint clusters $C_1, \dots, C_k$ to minimize:
  $$J = \sum_{j=1}^k \sum_{x^{(i)} \in C_j} \|x^{(i)} - \mu_j\|_2^2$$
- **Lloyd's Algorithm** (Iterative Alternation):
  1. **Initialize** $k$ centroids $\mu_1, \dots, \mu_k$ (randomly, or via **$k$-means++**).
  2. **Assignment Step**: Assign each $x^{(i)}$ to its nearest centroid:
     $$C_j = \left\{ x^{(i)} : \|x^{(i)} - \mu_j\|_2^2 \le \|x^{(i)} - \mu_l\|_2^2 \ \forall l \right\}$$
  3. **Update Step**: Recompute each centroid as the mean of its assigned points:
     $$\mu_j = \frac{1}{|C_j|} \sum_{x^{(i)} \in C_j} x^{(i)}$$
  4. **Repeat** Steps 2–3 until assignments no longer change.
- **$k$-Means++ Initialization**: Pick the first centroid uniformly at random; pick each subsequent centroid with probability proportional to $D(x)^2$ (squared distance to the nearest already-chosen centroid). Avoids poor local minima!
- **Properties & Limitations**:
  - Finding the global minimum of $J$ is **NP-hard**; Lloyd's algorithm converges to a **local minimum**.
  - Assumes **convex, spherical, roughly equal-sized** clusters; fails on non-convex shapes (e.g., concentric rings, moons) and is sensitive to outliers and feature scales.
  - **Choosing $k$**: **Elbow Method** (plot WCSS vs $k$, look for the "elbow") or **Silhouette Score** $s(i) = \frac{b(i) - a(i)}{\max(a(i), b(i))} \in [-1, 1]$ (where $a(i)$ = mean intra-cluster distance, $b(i)$ = lowest mean inter-cluster distance).
  - **Time Complexity**: $O(t \cdot k \cdot n \cdot d)$ for $t$ iterations.

### 2. $k$-Medoids Clustering (PAM — Partitioning Around Medoids)
- Minimizes $\sum_{j=1}^k \sum_{x^{(i)} \in C_j} d(x^{(i)}, m_j)$ where $m_j \in C_j$ is an actual data point and $d$ is any dissimilarity metric.
- **Swap Step**: Tests swapping a medoid $m_j$ with a non-medoid point $x^{(i)}$ and accepts if total cost decreases.
- More expensive per iteration ($O(k(n-k)^2)$) than $k$-means, but robust to noise/outliers.

### 3. Hierarchical Clustering & Linkage Criteria
In **Agglomerative Clustering**, how do we define distance $D(A, B)$ between two clusters $A$ and $B$?

| Linkage Criterion | Formula $D(A, B)$ | Characteristics |
|---|---|---|
| **Single-Linkage (MIN)** | $\min_{a \in A, b \in B} d(a, b)$ | Can find non-spherical/elongated clusters; suffers from **chaining effect** (sensitive to noise bridges) |
| **Complete-Linkage (MAX)** | $\max_{a \in A, b \in B} d(a, b)$ | Produces compact, spherical clusters; sensitive to outliers |
| **Average-Linkage (UPGMA)** | $\frac{1}{|A||B|} \sum_{a \in A} \sum_{b \in B} d(a, b)$ | Balanced compromise between Single and Complete |
| **Centroid Linkage** | $d(\mu_A, \mu_B)$ | Can exhibit **inversions** (merge height decreases!) |
| **Ward's Linkage** | Increase in total WCSS upon merging $A$ and $B$ | Minimizes within-cluster variance; produces balanced spherical clusters |

- **Complexity**: Naive agglomerative clustering takes $O(n^3)$ time and $O(n^2)$ space (to store the pairwise distance matrix). With priority queues, Single/Complete linkage can run in $O(n^2 \log n)$ or $O(n^2)$ (SLINK).

### 4. Dimensionality Reduction & PCA (`DA-ML-009`)
- **Feature Selection vs. Feature Extraction**:
  - *Selection*: Keep a subset of original features (e.g., drop $x_3, x_7$).
  - *Extraction*: Create new features as combinations of original ones. **PCA** is **linear unsupervised feature extraction**.
- **Mandatory Preprocessing**:
  1. **Mean Centering**: Always subtract the sample mean $\bar{x} = \frac{1}{n}\sum_{i=1}^n x^{(i)}$ from every point: $X_c = X - \mathbf{1}\bar{x}^T$. Without centering, PC1 points toward the mean rather than the direction of maximum variance!
  2. **Standardization (Scaling)**: If features have different units (e.g., age in years vs income in rupees), divide each column by its standard deviation. Otherwise, the feature with the largest numerical scale dominates PC1! (Standardized PCA = eigendecomposition of the **correlation matrix**; unstandardized centered PCA = eigendecomposition of the **covariance matrix**.)
- **Properties of Principal Components**:
  - PCs $v_1, \dots, v_d$ are **orthonormal**: $v_i^T v_j = \delta_{ij}$.
  - Projected features $Z = X_c V_k$ are **uncorrelated** (their covariance matrix is $\text{diag}(\lambda_1, \dots, \lambda_k)$).
  - **Total Variance**: $\sum_{j=1}^d \text{Var}(x_j) = \text{tr}(S) = \sum_{j=1}^d \lambda_j$.
  - **Explained Variance Ratio (EVR)** of the top $k$ components:
    $$\text{EVR}_k = \frac{\sum_{j=1}^k \lambda_j}{\sum_{j=1}^d \lambda_j}$$

---

## D. Mathematical Treatment

### 1. Proof of Monotonic Convergence of $k$-Means
Let $J(C, \mu) = \sum_{j=1}^k \sum_{x \in C_j} \|x - \mu_j\|_2^2$:
1. **Assignment Step** (fixed $\mu$): Each $x^{(i)}$ is assigned to $\arg\min_j \|x^{(i)} - \mu_j\|_2^2$, which strictly minimizes or leaves unchanged each term $\|x^{(i)} - \mu_j\|_2^2$. Thus $J$ cannot increase.
2. **Update Step** (fixed $C$): For each cluster $C_j$, differentiate $f(\mu_j) = \sum_{x \in C_j} \|x - \mu_j\|_2^2$ with respect to $\mu_j$:
   $$\nabla_{\mu_j} f(\mu_j) = -2 \sum_{x \in C_j} (x - \mu_j) = 0 \implies \mu_j = \frac{1}{|C_j|} \sum_{x \in C_j} x$$
   Since the Hessian is $2|C_j| I \succ 0$, the sample mean is the **unique global minimizer** of WCSS for fixed $C_j$. Thus $J$ cannot increase.
3. Since $J \ge 0$ and there are finitely many ($k^n$) partitions of $n$ points, $k$-means **must converge in finitely many iterations**!

### 2. Derivation of PCA via Maximum Variance
Let $X_c \in \mathbb{R}^{n \times d}$ be the **mean-centered** data matrix. The sample covariance matrix is:
$$S = \frac{1}{n} X_c^T X_c \in \mathbb{R}^{d \times d} \quad \left(\text{or } \frac{1}{n-1} X_c^T X_c\text{; eigenvectors are identical}\right)$$
Project each centered point $x_c^{(i)}$ onto a unit vector $u \in \mathbb{R}^d$ ($\|u\|_2 = 1$): $z^{(i)} = u^T x_c^{(i)}$.
The sample variance of the projected 1D data is:
$$\text{Var}(z) = \frac{1}{n} \sum_{i=1}^n (u^T x_c^{(i)})^2 = \frac{1}{n} \sum_{i=1}^n u^T x_c^{(i)} (x_c^{(i)})^T u = u^T \left(\frac{1}{n} X_c^T X_c\right) u = u^T S u$$
We want to solve:
$$\max_{u \in \mathbb{R}^d} u^T S u \quad \text{subject to} \quad u^T u = 1$$
Form the Lagrangian:
$$\mathcal{L}(u, \lambda) = u^T S u - \lambda (u^T u - 1)$$
Set $\nabla_u \mathcal{L} = 0$:
$$2Su - 2\lambda u = 0 \implies \boxed{S u = \lambda u}$$
Thus, **$u$ must be an eigenvector of the covariance matrix $S$**, and the projected variance is:
$$u^T S u = u^T (\lambda u) = \lambda (u^T u) = \lambda$$
To maximize variance, we choose $u_1$ as the eigenvector corresponding to the **largest eigenvalue $\lambda_1$** of $S$!
By induction (adding orthogonality constraints $u_j^T u_i = 0$ for $i < j$), the $k$-th principal component is the unit eigenvector $v_k$ corresponding to the $k$-th largest eigenvalue $\lambda_k$.

### 3. PCA via Singular Value Decomposition (SVD)
Computing $S = \frac{1}{n} X_c^T X_c$ explicitly squares the condition number of $X_c$. Numerically, we compute PCA via the **SVD** of $X_c$:
$$X_c = U \Sigma V^T$$
where $U \in \mathbb{R}^{n \times n}$ and $V \in \mathbb{R}^{d \times d}$ are orthogonal matrices, and $\Sigma \in \mathbb{R}^{n \times d}$ has singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$ on its diagonal. Then:
$$S = \frac{1}{n} X_c^T X_c = \frac{1}{n} (V \Sigma^T U^T)(U \Sigma V^T) = V \left(\frac{\Sigma^T \Sigma}{n}\right) V^T$$
Therefore:
1. The **right singular vectors** (columns of $V$) are the **Principal Components** (eigenvectors of $S$).
2. The eigenvalues of $S$ are $\lambda_j = \frac{\sigma_j^2}{n}$ (or $\frac{\sigma_j^2}{n-1}$ for unbiased sample covariance).
3. The $k$-dimensional projection (scores) is:
   $$Z = X_c V_k = U_k \Sigma_k \in \mathbb{R}^{n \times k}$$
4. The reconstructed data in $\mathbb{R}^d$ (which also minimizes the Frobenius reconstruction error $\|X_c - \hat{X}_c\|_F^2$ among all rank-$k$ matrices, by the **Eckart–Young–Mirsky Theorem**) is:
   $$\hat{X}_c = Z V_k^T = X_c V_k V_k^T$$

### 4. Common Mistakes
1. **Forgetting to center data before PCA**: $S = \frac{1}{n} X^T X$ is NOT the covariance matrix unless $\bar{x} = \mathbf{0}$.
2. **Confusing singular values $\sigma_j$ with eigenvalues $\lambda_j$**: Variance along PC $j$ is $\frac{\sigma_j^2}{n}$ (or $\frac{\sigma_j^2}{n-1}$), **not** $\sigma_j$!
3. **Thinking PCA uses class labels**: PCA is **unsupervised**. High-variance directions are not guaranteed to be the best class-separating directions (unlike LDA!).

---

## E. Worked Examples

### Example 1 (Beginner): $k$-Means Clustering (2 Iterations)
**Problem**: Cluster the 1D points $\{1, 2, 4, 8, 10\}$ into $k = 2$ clusters using $k$-means with initial centroids $c_1 = 1$, $c_2 = 4$. Show all iterations until convergence and compute final WCSS.

**Solution**:
- **Iteration 1**:
  - Distances to $(1, 4)$:
    - $1$: $(0, 3) \to C_1$
    - $2$: $(1, 2) \to C_1$
    - $4$: $(3, 0) \to C_2$
    - $8$: $(7, 4) \to C_2$
    - $10$: $(9, 6) \to C_2$
  - Clusters: $C_1 = \{1, 2\}$, $C_2 = \{4, 8, 10\}$.
  - New centroids: $c_1 = \frac{1+2}{2} = 1.5$, $c_2 = \frac{4+8+10}{3} = \frac{22}{3} \approx 7.333$.
  - WCSS $= (1 - 1.5)^2 + (2 - 1.5)^2 + (4 - 7.333)^2 + (8 - 7.333)^2 + (10 - 7.333)^2 \approx 19.17$.
- **Iteration 2**:
  - Check point $4$: $|4 - 1.5| = 2.5 < |4 - 7.333| = 3.333 \implies$ **$4$ moves to $C_1$!**
  - Clusters: $C_1 = \{1, 2, 4\}$, $C_2 = \{8, 10\}$.
  - New centroids: $c_1 = \frac{1+2+4}{3} = \frac{7}{3} \approx 2.333$, $c_2 = \frac{8+10}{2} = 9.0$.
  - WCSS $= \left(\frac{16}{9} + \frac{1}{9} + \frac{25}{9}\right) + (1^2 + 1^2) = \frac{42}{9} + 2 = \frac{20}{3} \approx \mathbf{6.67}$.
- **Iteration 3**: Assignments do not change ($|4 - 2.333| = 1.667 < |4 - 9| = 5$). **Converged!**

---

### Example 2 (Intermediate): Agglomerative Hierarchical Clustering
**Problem**: Given the pairwise distance matrix for 4 points $A, B, C, D$:
$$D = \begin{array}{c|cccc} & A & B & C & D \\ \hline A & 0 & 2 & 6 & 10 \\ B & 2 & 0 & 5 & 9 \\ C & 6 & 5 & 0 & 4 \\ D & 10 & 9 & 4 & 0 \end{array}$$
Find the merge sequence and merge heights under **Single Linkage** vs **Complete Linkage**.

**Solution**:
1. **Step 1 (Both)**: Minimum distance is $d(A, B) = 2$. Merge $\{A, B\}$ at height **$2$**.
   - Under **Single Linkage** ($\min$):
     - $D(\{A,B\}, C) = \min(6, 5) = 5$
     - $D(\{A,B\}, D) = \min(10, 9) = 9$
     - $D(C, D) = 4$
   - Under **Complete Linkage** ($\max$):
     - $D(\{A,B\}, C) = \max(6, 5) = 6$
     - $D(\{A,B\}, D) = \max(10, 9) = 10$
     - $D(C, D) = 4$
2. **Step 2 (Both)**: Minimum is $d(C, D) = 4$. Merge $\{C, D\}$ at height **$4$**.
3. **Step 3 (Final Merge $\{A, B\}$ with $\{C, D\}$)**:
   - **Single Linkage**: $\min(d(A,C), d(A,D), d(B,C), d(B,D)) = \min(6, 10, 5, 9) = \mathbf{5}$.
   - **Complete Linkage**: $\max(6, 10, 5, 9) = \mathbf{10}$.

---

### Example 3 (GATE-Level): PCA Eigendecomposition, EVR & Reconstruction
**Problem**: A centered 2D dataset has sample covariance matrix $S = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$.
1. Find the principal components $v_1, v_2$ and eigenvalues $\lambda_1, \lambda_2$.
2. What percentage of total variance is explained by PC1?
3. Project the centered point $x = [3, 1]^T$ onto PC1 and reconstruct $\hat{x}$ in $\mathbb{R}^2$.

**Solution**:
1. **Eigenvalues**:
   $$\det(S - \lambda I) = (5 - \lambda)(2 - \lambda) - 4 = \lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1) = 0$$
   So $\lambda_1 = 6$, $\lambda_2 = 1$.
2. **Eigenvectors**:
   - For $\lambda_1 = 6$: $(S - 6I)v_1 = \begin{bmatrix} -1 & 2 \\ 2 & -4 \end{bmatrix} \begin{bmatrix} a \\ b \end{bmatrix} = 0 \implies a = 2b$.
     Normalize: $v_1 = \frac{1}{\sqrt{5}} \begin{bmatrix} 2 \\ 1 \end{bmatrix}$.
   - For $\lambda_2 = 1$: Orthogonal to $v_1$, so $v_2 = \frac{1}{\sqrt{5}} \begin{bmatrix} -1 \\ 2 \end{bmatrix}$.
3. **Explained Variance Ratio (PC1)**:
   $$\text{EVR}_1 = \frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{6}{6 + 1} = \frac{6}{7} \approx \mathbf{85.71\%}$$
4. **Projection & Reconstruction**:
   - 1D coordinate: $z_1 = v_1^T x = \frac{2(3) + 1(1)}{\sqrt{5}} = \frac{7}{\sqrt{5}} \approx 3.1305$.
   - 2D reconstruction: $\hat{x} = z_1 v_1 = \frac{7}{\sqrt{5}} \cdot \frac{1}{\sqrt{5}} \begin{bmatrix} 2 \\ 1 \end{bmatrix} = \frac{7}{5} \begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 2.8 \\ 1.4 \end{bmatrix}$.
   - Notice reconstruction error $\|x - \hat{x}\|_2^2 = (3 - 2.8)^2 + (1 - 1.4)^2 = 0.04 + 0.16 = 0.20 = (v_2^T x)^2$!

---

## F. GATE Problem-Solving

### How Questions Are Framed in GATE DA
1. **$k$-Means**: Trace 1–2 iterations of Lloyd's algorithm; compute final centroids or WCSS; conceptual questions on local minima / $k$-means++ / outlier sensitivity.
2. **Hierarchical Clustering**: Given a $4 \times 4$ distance matrix, find the dendrogram merge heights under Single, Complete, or Average linkage.
3. **PCA**: Given a $2 \times 2$ or $3 \times 3$ covariance matrix (or singular values $\sigma_i$ of $X_c$), compute eigenvalues, PC directions, explained variance ratio, or 1D projection/reconstruction.

### Valid Shortcuts & Elimination Strategies
- **$2 \times 2$ Eigenvalue shortcut**: $\lambda^2 - \text{tr}(S)\lambda + \det(S) = 0$. Also $\lambda_1 + \lambda_2 = \text{tr}(S)$ (total variance!).
- **Reconstruction error shortcut**: When projecting $n$ points from $\mathbb{R}^d$ to $\mathbb{R}^k$ via PCA, the average squared reconstruction error equals the sum of the dropped eigenvalues: $\sum_{j=k+1}^d \lambda_j$!
- **Single vs Complete height check**: For any merge, $h_{\text{single}} \le h_{\text{average}} \le h_{\text{complete}}$.

### Common Traps
- **Trap 1**: Using $\sigma_j$ instead of $\sigma_j^2$ when computing Explained Variance Ratio from SVD singular values! Always square the singular values: $\text{EVR}_k = \frac{\sum_{j=1}^k \sigma_j^2}{\sum_{j=1}^d \sigma_j^2}$.
- **Trap 2**: Forgetting to normalize eigenvectors to unit length ($\|v\|_2 = 1$) before projecting $z = v^T x$ or reconstructing $\hat{x} = z v$.
- **Trap 3**: Assuming $k$-means is deterministic. Because of random initialization, $k$-means can converge to different local minima across runs.

---

## G. Practice (ORIGINAL PRACTICE)

> All questions below are **ORIGINAL PRACTICE** problems designed for GATE DA preparation.

### Q1 (NAT — PCA Explained Variance from SVD)
A centered data matrix $X_c \in \mathbb{R}^{100 \times 4}$ has singular values $\sigma_1 = 6, \sigma_2 = 4, \sigma_3 = 2, \sigma_4 = 0$. What fraction of the total variance is retained by keeping the top $k = 2$ principal components? (Answer up to 2 decimal places.)

**Solution**:
- Eigenvalues are proportional to $\sigma_j^2$: $\{36, 16, 4, 0\}$.
- Total $= 36 + 16 + 4 + 0 = 56$.
- Top $2 = 36 + 16 = 52$.
- Fraction $= \frac{52}{56} = \frac{13}{14} \approx \mathbf{0.93}$ (or $92.86\%$).
*(Trap: $\frac{6+4}{6+4+2+0} = \frac{10}{12} = 0.83$ is WRONG because it forgets to square $\sigma_j$!)*

---

### Q2 (MCQ — Clustering Comparison)
Which clustering algorithm is **most** susceptible to the "chaining effect" (merging two distinct clusters because of a thin bridge of noisy points between them)?
- (A) $k$-Means
- (B) Complete-linkage hierarchical clustering
- (C) Single-linkage hierarchical clustering
- (D) $k$-Medoids

**Solution**: **Correct Answer: (C)**.
- Single linkage merges based on the *minimum* pairwise distance $\min_{a \in A, b \in B} d(a,b)$, so a single chain of close points bridges distant clusters. Complete linkage (B) uses $\max$, preventing chaining.

---

### Q3 (MSQ — Multiple Select)
Which of the following statements about $k$-Means and PCA are **TRUE**?
- (A) In $k$-means, the WCSS objective monotonically decreases (or stays constant) at every iteration of Lloyd's algorithm.
- (B) Principal components obtained from PCA are mutually orthogonal.
- (C) If we standardize features before PCA, we are effectively diagonalizing the correlation matrix instead of the covariance matrix.
- (D) $k$-means is guaranteed to find the global minimum of WCSS if run for enough iterations.

**Solution**: **Correct Answers: (A), (B), (C)**.
- **(A), (B), (C) are TRUE**.
- **(D) is FALSE**: Lloyd's algorithm only guarantees convergence to a **local** minimum, not the global minimum.

---

### Q4 (NAT — PCA Reconstruction Error)
A centered 3D dataset has covariance matrix eigenvalues $\lambda_1 = 10, \lambda_2 = 4, \lambda_3 = 1$. If the data is projected onto the top $k = 2$ principal components and then reconstructed back to $\mathbb{R}^3$, what is the average squared reconstruction error $\frac{1}{n}\sum_{i=1}^n \|x_c^{(i)} - \hat{x}_c^{(i)}\|_2^2$?

**Solution**:
- The average squared reconstruction error equals the sum of the discarded eigenvalues: $\lambda_3 = \mathbf{1}$.

---

### Q5 (MCQ — $k$-Medoids vs $k$-Means)
Why is $k$-medoids preferred over $k$-means when clustering data with severe outliers or non-Euclidean (e.g., edit distance) dissimilarities?
- (A) $k$-medoids has lower time complexity than $k$-means.
- (B) $k$-medoids restricts cluster centers to actual data points and minimizes sum of dissimilarities rather than squared Euclidean distances.
- (C) $k$-medoids does not require specifying $k$ in advance.
- (D) $k$-medoids always finds the global optimum.

**Solution**: **Correct Answer: (B)**.
- (A) is false ($k$-medoids is slower), (C) is false (still requires $k$), (D) is false (also heuristic).

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q30` | DA 2025 | MSQ (1M) | Hierarchical Clustering Dissimilarity (Single/Complete Linkage) | `B;D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q60` | DA 2025 | NAT (2M) | PCA Variance Explained & Covariance Eigenvalues | `100 to 100` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q11` | DA 2026 | MCQ (1M) | Orthogonality of Principal Components in PCA | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q23` | DA 2026 | MSQ (1M) | Matching ML Tasks to Algorithms | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q36` | DA 2026 | MCQ (2M) | Hierarchical Agglomerative Clustering with Manhattan Distance | `D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Formula Sheet
- **$k$-Means WCSS**: $J = \sum_{j=1}^k \sum_{x \in C_j} \|x - \mu_j\|_2^2$.
- **Linkage**: Single $= \min d(a,b)$; Complete $= \max d(a,b)$; Average $= \frac{1}{|A||B|}\sum d(a,b)$.
- **PCA**: $S = \frac{1}{n} X_c^T X_c$; $S v_j = \lambda_j v_j$; SVD $X_c = U\Sigma V^T \implies \lambda_j = \sigma_j^2 / n$.
- **EVR**: $\frac{\sum_{j=1}^k \lambda_j}{\sum_{j=1}^d \lambda_j}$; **Reconstruction Error**: $\sum_{j=k+1}^d \lambda_j$.

### Quick Recall Questions
1. **Why must data be mean-centered before PCA?**
   *Answer*: So that $\frac{1}{n}X_c^T X_c$ equals the covariance matrix and PC1 captures maximum variance rather than pointing toward the dataset mean.
2. **What is the difference between agglomerative and divisive clustering?**
   *Answer*: Agglomerative is bottom-up ($n$ singletons $\to 1$ cluster); divisive is top-down ($1$ cluster $\to n$ singletons).
3. **Can centroid linkage produce dendrogram inversions?**
   *Answer*: Yes, merge heights can occasionally decrease in centroid linkage (unlike single, complete, average, and Ward's linkage).

---

## J. Mastery Test (Timed: 15 Minutes | 10 Marks)

**Q1 (1M, MCQ)**: Which hierarchical linkage method is **guaranteed** to have merge heights $h_1 \le h_2 \le \dots \le h_{n-1}$ (monotonicity, no inversions) and tends to produce compact spherical clusters?
- (A) Single linkage &nbsp; (B) Complete linkage &nbsp; (C) Centroid linkage &nbsp; (D) Both (A) and (B)

**Q2 (1M, NAT)**: A 2D dataset has covariance matrix $S = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$. What is the fraction of total variance explained by the first principal component? (To 2 decimal places.)

**Q3 (2M, MSQ)**: Which of the following are **TRUE** about PCA?
- (A) PCA is sensitive to the scaling of individual features.
- (B) Projected coordinates $Z = X_c V_k$ have zero correlation with each other.
- (C) PCA always improves classification accuracy compared to using all original features.
- (D) The top $k$ principal components minimize squared reconstruction error among all rank-$k$ linear projections.

**Q4 (2M, NAT)**: Four 1D points $\{0, 2, 10, 12\}$ are grouped into $C_1 = \{0, 2\}$ and $C_2 = \{10, 12\}$. What is the total WCSS?

**Q5 (2M, MCQ)**: In $k$-means++, how is the next initial centroid chosen?
- (A) Uniformly at random from remaining points
- (B) With probability proportional to $D(x)^2$, the squared distance to the nearest existing centroid
- (C) Always the point farthest from the global mean
- (D) Always the median of each feature

**Q6 (2M, NAT)**: A $3 \times 3$ covariance matrix has trace $12$ and two of its eigenvalues are $7$ and $4$. If we keep only PC1 ($k=1$), what is the average squared reconstruction error?

### Answer Key & Solutions
1. **(D)** Both Single and Complete linkage satisfy monotonicity (no inversions); Centroid linkage can have inversions.
2. **0.75**: Eigenvalues are $3$ and $1$, so $\text{EVR}_1 = \frac{3}{3+1} = \mathbf{0.75}$.
3. **(A), (B), (D)**: (C) is false because PCA is unsupervised and may discard low-variance directions that happen to separate classes!
4. **4**: $\mu_1 = 1 \implies (0-1)^2 + (2-1)^2 = 2$; $\mu_2 = 11 \implies (10-11)^2 + (12-11)^2 = 2$. Total WCSS $= 2 + 2 = \mathbf{4}$.
5. **(B)** Probability proportional to $D(x)^2$.
6. **5**: $\lambda_1 + \lambda_2 + \lambda_3 = \text{tr}(S) = 12 \implies \lambda_3 = 12 - 7 - 4 = 1$. Discarded eigenvalues when keeping PC1 ($7$) are $\lambda_2 + \lambda_3 = 4 + 1 = \mathbf{5}$.

**Mastery Criteria**: Score $\ge 8/10$ without notes to mark `DA-ML-008` and `DA-ML-009` mastered.
