# Matrix Decompositions: LU Decomposition & Singular Value Decomposition (SVD)

- **Syllabus IDs**: `CS-EM-LA-004`, `DA-LA-006`
- **Paper(s)**: Shared (`CS` + `DA`)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-004` (MIT 18.06 Linear Algebra, Gilbert Strang), `SRC-015` (Pattern Recognition and Machine Learning, Bishop)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
- **GATE CS (`CS-EM-LA-004`)**: *"Matrices, determinants, system of linear equations, eigenvalues and eigenvectors, LU decomposition."*
- **GATE DA (`DA-LA-006`)**: *"LU decomposition, singular value decomposition."*

### Prerequisites
- [02_Systems_of_Linear_Equations.md](./02_Systems_of_Linear_Equations.md) (`CS-EM-LA-002`, `DA-LA-003` — Gaussian elimination, row operations).
- [03_Eigenvalues_and_Eigenvectors.md](./03_Eigenvalues_and_Eigenvectors.md) (`CS-EM-LA-003`, `DA-LA-005` — Spectral Theorem $A = Q\Lambda Q^T$, orthogonal matrices).

### Related CS vs. DA Topics & Depth Distinction
| Aspect | GATE CS (`CS-EM-LA-004`) | GATE DA (`DA-LA-006`) |
| :--- | :--- | :--- |
| **Core Focus** | **LU Decomposition** ($A = LU$, $PA = LU$, Doolittle/Crout, solving $Ax=b$ via forward/backward substitution, existence conditions, $O(n^3)$ vs $O(n^2)$ complexity). | **LU Decomposition** (same as CS, plus **Cholesky** $A=LL^T$ for SPD) **AND** deep **Singular Value Decomposition (SVD)** ($A = U \Sigma V^T$, singular values $\sigma_i = \sqrt{\lambda_i(A^TA)}$, thin vs. full SVD, rank-$k$ approximation, pseudoinverse $A^+$). |
| **Typical Question Style** | Finding entries of $L$ and $U$, conditions when $A = LU$ fails without row swaps, counting FLOPs for multiple RHS vectors $b_1, \dots, b_k$. | Computing singular values of $2 \times 2$ or $2 \times 3$ matrices, Frobenius/spectral norm via $\sigma_i$, best rank-$1$ approximation, connecting SVD to PCA and least squares. |
| **Downstream Links** | Numerical linear algebra solvers, circuit/FEM solvers. | PCA (dimensionality reduction), Recommender Systems (matrix completion), NLP (LSA), Ridge Regression & Pseudoinverse. |

---

## B. Fundamentals

### 1. Why Factor (Decompose) a Matrix?
Just as factoring an integer ($84 = 2^2 \times 3 \times 7$) reveals its prime structure and makes division/GCD trivial, **matrix decomposition** factors a complex matrix $A$ into a product of simpler matrices (triangular, diagonal, or orthogonal):
- **LU Decomposition ($A = LU$)**: Packages Gaussian elimination into two **triangular** matrices ($L$ lower, $U$ upper). Once factored in $O(n^3)$, solving $Ax = b$ for *any* new right-hand side $b$ takes only **$O(n^2)$**!
- **SVD ($A = U \Sigma V^T$)**: Works for **EVERY** matrix—even **rectangular** ($m \times n$) or **singular/defective** matrices where eigendecomposition $PDP^{-1}$ does not exist! It decomposes any linear map into:
  $$\text{Rotate/Reflect } (V^T) \longrightarrow \text{Stretch/Zero-out along axes } (\Sigma) \longrightarrow \text{Rotate/Reflect } (U)$$

### 2. Visual Intuition of SVD
Consider the unit circle (or sphere) $\|x\|_2 = 1$ in $\mathbb{R}^n$. Multiplying every point on it by $A \in \mathbb{R}^{m \times n}$ maps it to a **hyper-ellipse** in $\mathbb{R}^m$:
- The **right singular vectors** $v_1, \dots, v_n$ are an orthonormal basis in $\mathbb{R}^n$ that map to the **principal semi-axes** of the output ellipse.
- The **left singular vectors** $u_1, \dots, u_m$ are the unit directions of those semi-axes in $\mathbb{R}^m$.
- The **singular values** $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ are the **lengths** of the semi-axes ($A v_i = \sigma_i u_i$).

```
Unit Circle in R^n          V^T (rotate)       Sigma (stretch)        U (rotate)       Ellipse in R^m
   (v1, v2)          --->     aligned     --->   semi-axes      --->  oriented   --->   semi-axes
                               axes              sigma1, sigma2       in R^m            sigma1*u1, sigma2*u2
```

---

## C. Complete Conceptual Coverage

### 1. LU Decomposition ($A = LU$ and $PA = LU$)
Given a square matrix $A \in \mathbb{R}^{n \times n}$:
- **Doolittle Factorization (Standard)**: $A = L U$, where $L$ is **unit lower triangular** ($1$'s on the diagonal) and $U$ is **upper triangular** (the row echelon form from Gaussian elimination).
- **Crout Factorization**: $L$ is lower triangular and $U$ is **unit upper triangular** ($1$'s on the diagonal).
- **LDU Factorization**: $A = L D U_{\text{unit}}$, where $L$ and $U_{\text{unit}}$ are both unit triangular and $D = \text{diag}(d_1, \dots, d_n)$ holds the pivots. (For symmetric $A$: $U_{\text{unit}} = L^T$, giving $A = L D L^T$).

**Existence & Pivoting**:
- **Without row swaps ($A = LU$)**: Exists and is unique (when $A$ is invertible) **iff all leading principal minors of $A$ are non-zero** ($\Delta_1 \neq 0, \Delta_2 \neq 0, \dots, \Delta_{n-1} \neq 0$). If a zero pivot is encountered at step $k$, $A = LU$ without row swaps **fails**!
- **With partial pivoting ($PA = LU$)**: For *every* square matrix $A$ (even singular!), there exists a **permutation matrix** $P$ (obtained by swapping rows) such that $PA = LU$.

**Solving $Ax = b$ using $PA = LU$**:
1. Factor $PA = LU$ once: **$\approx \frac{2}{3}n^3$ FLOPs ($O(n^3)$)**.
2. Solve $Ly = Pb$ by **forward substitution**: **$O(n^2)$**.
3. Solve $Ux = y$ by **backward substitution**: **$O(n^2)$**.
*Why this matters in CS/DA*: If you must solve $Ax = b_1, Ax = b_2, \dots, Ax = b_{1000}$ with the same $A$, LU computes the factorization once in $O(n^3)$ and solves all 1000 systems in $O(1000\,n^2)$ instead of $O(1000\,n^3)$!

**Determinant via LU**:
$$\det(A) = (-1)^s \prod_{i=1}^n u_{ii}$$
where $s$ is the number of row swaps in $P$ ($\det(P) = (-1)^s$, $\det(L) = 1$).

### 2. Cholesky Decomposition (Symmetric Positive Definite Special Case — DA)
If $A \in \mathbb{R}^{n \times n}$ is **symmetric positive definite (SPD)** ($A = A^T$ and $x^T A x > 0$), then $A = L D L^T$ has $D \succ 0$. Absorbing $\sqrt{D}$ into $L$ gives:
$$A = \tilde{L} \tilde{L}^T$$
where $\tilde{L}$ is lower triangular with strictly positive diagonal entries. Cholesky costs **$\approx \frac{1}{3}n^3$ FLOPs**—half the cost of LU!

### 3. Singular Value Decomposition (SVD) — GATE DA Core (`DA-LA-006`)
For **any** matrix $A \in \mathbb{R}^{m \times n}$ of rank $r \le \min(m, n)$:
$$A = U \Sigma V^T$$
where:
- **$U \in \mathbb{R}^{m \times m}$** is **orthogonal** ($U^T U = U U^T = I_m$). Its columns $u_1, \dots, u_m$ are the **left singular vectors** (eigenvectors of $A A^T$).
- **$\Sigma \in \mathbb{R}^{m \times n}$** is **rectangular diagonal** with non-negative entries on the main diagonal ordered in descending order:
  $$\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0, \quad \sigma_{r+1} = \dots = \sigma_{\min(m,n)} = 0$$
  These $\sigma_i$ are the **singular values** of $A$.
- **$V \in \mathbb{R}^{n \times n}$** is **orthogonal** ($V^T V = V V^T = I_n$). Its columns $v_1, \dots, v_n$ are the **right singular vectors** (eigenvectors of $A^T A$).

**Full SVD vs. Thin (Reduced/Economy) SVD**:
Since $\sigma_{r+1} = \dots = 0$, the remaining columns of $U$ and $V$ multiply by $0$:
$$A = \sum_{i=1}^r \sigma_i u_i v_i^T = U_r \Sigma_r V_r^T$$
where $U_r \in \mathbb{R}^{m \times r}$, $\Sigma_r \in \mathbb{R}^{r \times r}$ (invertible!), and $V_r \in \mathbb{R}^{n \times r}$.

**Connection to the Four Fundamental Subspaces**:
- $\{u_1, \dots, u_r\}$: Orthonormal basis for $\text{Col}(A)$.
- $\{u_{r+1}, \dots, u_m\}$: Orthonormal basis for $\text{Null}(A^T) = \text{Col}(A)^\perp$.
- $\{v_1, \dots, v_r\}$: Orthonormal basis for $\text{Row}(A) = \text{Col}(A^T)$.
- $\{v_{r+1}, \dots, v_n\}$: Orthonormal basis for $\text{Null}(A)$.

**Norms & Condition Number via SVD**:
- **Spectral Norm (2-norm)**: $\|A\|_2 = \sigma_1$ (largest singular value).
- **Frobenius Norm**: $\|A\|_F = \sqrt{\sum_{i,j} a_{ij}^2} = \sqrt{\text{tr}(A^T A)} = \sqrt{\sum_{i=1}^r \sigma_i^2}$.
- **Condition Number**: $\kappa_2(A) = \frac{\sigma_1}{\sigma_n}$ (for invertible $A$; measures sensitivity of $Ax=b$ to perturbations).

**Low-Rank Approximation (Eckart–Young–Mirsky Theorem)**:
Among all matrices $B \in \mathbb{R}^{m \times n}$ of rank $\le k$ ($k < r$), the **best** approximation to $A$ in both Frobenius norm and Spectral (2-) norm is the truncated SVD:
$$A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$$
with approximation errors $\|A - A_k\|_2 = \sigma_{k+1}$ and $\|A - A_k\|_F = \sqrt{\sum_{i=k+1}^r \sigma_i^2}$.

**Moore–Penrose Pseudoinverse ($A^+$)**:
For any $A = U \Sigma V^T \in \mathbb{R}^{m \times n}$, its pseudoinverse $A^+ \in \mathbb{R}^{n \times m}$ is:
$$A^+ = V \Sigma^+ U^T = \sum_{i=1}^r \frac{1}{\sigma_i} v_i u_i^T$$
where $\Sigma^+$ transposes $\Sigma$ and replaces every non-zero $\sigma_i$ by $1/\sigma_i$ (leaving zeros as $0$).
- $\hat{x} = A^+ b$ always gives the **minimum-norm least-squares solution** to $Ax = b$ (even when $A$ is rank-deficient!).

---

## D. Mathematical Treatment (Derivations from First Principles)

### Derivation 1: Why $L$ Contains the Gaussian Elimination Multipliers
In Gaussian elimination (without row swaps), each step eliminates entries below pivot $k$ by subtracting $l_{ik} = \frac{a_{ik}^{(k)}}{a_{kk}^{(k)}}$ times row $k$ from row $i$ ($i > k$). This is left-multiplication by a **Frobenius elimination matrix** $E_k$ (identity matrix with $-l_{ik}$ in column $k$ below the diagonal).
1. After $n-1$ steps, we reach upper triangular $U$:
   $$E_{n-1} \cdots E_2 E_1 A = U \implies A = (E_1^{-1} E_2^{-1} \cdots E_{n-1}^{-1}) U$$
2. What is $E_k^{-1}$? Undoing "subtract $l_{ik} \times \text{row } k$" is simply "add $+l_{ik} \times \text{row } k$", so $E_k^{-1}$ has **$+l_{ik}$** in column $k$ below the diagonal.
3. Because the columns are ordered $k = 1, 2, \dots, n-1$ from left to right, multiplying $E_1^{-1} E_2^{-1} \cdots E_{n-1}^{-1}$ places each $+l_{ik}$ directly into position $(i, k)$ without any cross-interference! Hence $L = E_1^{-1} \cdots E_{n-1}^{-1}$ is unit lower triangular with entries $l_{ik}$.

### Derivation 2: Constructing SVD from $A^T A$ and $A A^T$
Suppose $A = U \Sigma V^T$. Let's see why $V$ and $U$ *must* be the eigenvectors of $A^T A$ and $A A^T$:
1. Compute $A^T A$:
   $$A^T A = (U \Sigma V^T)^T (U \Sigma V^T) = V \Sigma^T \underbrace{U^T U}_{I_m} \Sigma V^T = V (\Sigma^T \Sigma) V^T$$
   Since $A^T A$ is $n \times n$ symmetric PSD, by the Spectral Theorem it has orthonormal eigenvectors $v_1, \dots, v_n$ (columns of $V$) and real non-negative eigenvalues $\lambda_i = \sigma_i^2 \ge 0$. Thus **$\sigma_i = \sqrt{\lambda_i(A^T A)}$**!
2. Compute $A A^T$:
   $$A A^T = (U \Sigma V^T)(V \Sigma^T U^T) = U (\Sigma \Sigma^T) U^T$$
   So columns of $U$ are orthonormal eigenvectors of $A A^T$ with the same non-zero eigenvalues $\sigma_i^2$.
3. **Critical Alignment Step (Never pick signs independently!)**:
   For $i = 1, \dots, r$ (where $\sigma_i > 0$), once $v_i$ is chosen, $u_i$ is **uniquely determined** by:
   $$u_i = \frac{1}{\sigma_i} A v_i$$
   (Or symmetrically, once $u_i$ is chosen, $v_i = \frac{1}{\sigma_i} A^T u_i$). If you compute $U$ and $V$ separately from $AA^T$ and $A^TA$, an eigenvector sign flip ($-v_i$ instead of $v_i$) will make $U\Sigma V^T \neq A$!

---

## E. Worked Examples

### Example 1 (Beginner — CS/DA): LU Decomposition & Solving $Ax = b$
Factor $A = \begin{bmatrix} 2 & 1 & 1 \\ 4 & -6 & 0 \\ -2 & 7 & 2 \end{bmatrix}$ into $LU$ and solve $Ax = \begin{bmatrix} 5 \\ -2 \\ 9 \end{bmatrix}$.

**Solution:**
1. **Elimination (find $L$ and $U$)**:
   - Step 1 (col 1): $l_{21} = \frac{4}{2} = 2$, $l_{31} = \frac{-2}{2} = -1$.
     $R_2 \leftarrow R_2 - 2R_1$, $R_3 \leftarrow R_3 - (-1)R_1$:
     $$\begin{bmatrix} 2 & 1 & 1 \\ 0 & -8 & -2 \\ 0 & 8 & 3 \end{bmatrix}$$
   - Step 2 (col 2): $l_{32} = \frac{8}{-8} = -1$.
     $R_3 \leftarrow R_3 - (-1)R_2$:
     $$U = \begin{bmatrix} 2 & 1 & 1 \\ 0 & -8 & -2 \\ 0 & 0 & 1 \end{bmatrix}, \quad L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & -1 & 1 \end{bmatrix}$$
2. **Forward Substitution ($Ly = b$)**:
   $y_1 = 5$; $2y_1 + y_2 = -2 \implies y_2 = -12$; $-y_1 - y_2 + y_3 = 9 \implies -5 + 12 + y_3 = 9 \implies y_3 = 2$.
3. **Backward Substitution ($Ux = y$)**:
   $x_3 = 2$; $-8x_2 - 2(2) = -12 \implies x_2 = 1$; $2x_1 + 1 + 2 = 5 \implies x_1 = 1$.
   Solution: $x = [1, 1, 2]^T$.

### Example 2 (Intermediate — CS): $PA = LU$ When a Pivot is Zero
Factor $A = \begin{bmatrix} 0 & 2 & 1 \\ 1 & -2 & -3 \\ -1 & 1 & 2 \end{bmatrix}$ as $PA = LU$.

**Solution:**
Since $a_{11} = 0$, $A = LU$ does not exist without a row swap! Swap $R_1 \leftrightarrow R_2$:
$P = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$, $PA = \begin{bmatrix} 1 & -2 & -3 \\ 0 & 2 & 1 \\ -1 & 1 & 2 \end{bmatrix}$.
- $l_{21} = 0$, $l_{31} = -1 \implies R_3 \leftarrow R_3 + R_1 = [0, -1, -1]$.
- $l_{32} = \frac{-1}{2} = -\frac{1}{2} \implies R_3 \leftarrow R_3 + \frac{1}{2} R_2 = [0, 0, -\frac{1}{2}]$.
$$L = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -1 & -1/2 & 1 \end{bmatrix}, \quad U = \begin{bmatrix} 1 & -2 & -3 \\ 0 & 2 & 1 \\ 0 & 0 & -1/2 \end{bmatrix}$$

### Example 3 (Intermediate — DA): Cholesky Decomposition $A = LL^T$
Find the Cholesky factor $L$ for $A = \begin{bmatrix} 4 & 2 & -2 \\ 2 & 10 & 2 \\ -2 & 2 & 11 \end{bmatrix}$.

**Solution:**
Equating $A = L L^T$ column by column:
- Col 1: $l_{11} = \sqrt{4} = 2$; $l_{21} = \frac{2}{2} = 1$; $l_{31} = \frac{-2}{2} = -1$.
- Col 2: $l_{22} = \sqrt{10 - l_{21}^2} = \sqrt{10 - 1} = 3$; $l_{32} = \frac{2 - l_{31}l_{21}}{l_{22}} = \frac{2 - (-1)(1)}{3} = 1$.
- Col 3: $l_{33} = \sqrt{11 - l_{31}^2 - l_{32}^2} = \sqrt{11 - 1 - 1} = 3$.
$$L = \begin{bmatrix} 2 & 0 & 0 \\ 1 & 3 & 0 \\ -1 & 1 & 3 \end{bmatrix}$$

### Example 4 (GATE-Level — DA): Full SVD, Rank-1 Approximation & Pseudoinverse
Compute the SVD of $A = \begin{bmatrix} 3 & 2 & 2 \\ 2 & 3 & -2 \end{bmatrix}$, its best rank-1 approximation $A_1$, and $A^+$.

**Solution:**
Since $m = 2 < n = 3$, it is faster to diagonalize $A A^T$ ($2 \times 2$):
1. $A A^T = \begin{bmatrix} 3 & 2 & 2 \\ 2 & 3 & -2 \end{bmatrix} \begin{bmatrix} 3 & 2 \\ 2 & 3 \\ 2 & -2 \end{bmatrix} = \begin{bmatrix} 17 & 8 \\ 8 & 17 \end{bmatrix}$.
2. Eigenvalues of $AA^T$: $(17-\lambda)^2 - 64 = 0 \implies 17 - \lambda = \pm 8 \implies \lambda_1 = 25, \; \lambda_2 = 9$.
   Singular values: $\sigma_1 = \sqrt{25} = 5$, $\sigma_2 = \sqrt{9} = 3$.
3. Orthonormal eigenvectors of $AA^T$ (columns of $U$):
   - $\lambda_1 = 25$: $u_1 = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 \\ 1 \end{bmatrix}$.
   - $\lambda_2 = 9$: $u_2 = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 \\ -1 \end{bmatrix}$.
4. Compute $v_1, v_2$ via $v_i = \frac{1}{\sigma_i} A^T u_i$:
   - $v_1 = \frac{1}{5\sqrt{2}} \begin{bmatrix} 3 & 2 \\ 2 & 3 \\ 2 & -2 \end{bmatrix} \begin{bmatrix} 1 \\ 1 \end{bmatrix} = \frac{1}{5\sqrt{2}} \begin{bmatrix} 5 \\ 5 \\ 0 \end{bmatrix} = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}$.
   - $v_2 = \frac{1}{3\sqrt{2}} \begin{bmatrix} 3 & 2 \\ 2 & 3 \\ 2 & -2 \end{bmatrix} \begin{bmatrix} 1 \\ -1 \end{bmatrix} = \frac{1}{3\sqrt{2}} \begin{bmatrix} 1 \\ -1 \\ 4 \end{bmatrix}$.
   - For $v_3 \in \text{Null}(A)$, choose a unit vector orthogonal to $v_1, v_2$: $v_3 = \frac{1}{3} \begin{bmatrix} 2 \\ -2 \\ -1 \end{bmatrix}$.
5. **Best Rank-1 Approximation**:
   $$A_1 = \sigma_1 u_1 v_1^T = 5 \cdot \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix} \cdot \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 & 0 \end{bmatrix} = \begin{bmatrix} 2.5 & 2.5 & 0 \\ 2.5 & 2.5 & 0 \end{bmatrix}$$
   Approximation error: $\|A - A_1\|_2 = \sigma_2 = 3$, $\|A - A_1\|_F = \sigma_2 = 3$.
6. **Pseudoinverse**: $A^+ = \frac{1}{5} v_1 u_1^T + \frac{1}{3} v_2 u_2^T = \frac{1}{45} \begin{bmatrix} 7 & 2 \\ 2 & 7 \\ 10 & -10 \end{bmatrix}$.

---

## F. GATE Problem-Solving Strategies

1. **LU Existence Trap**: Before computing $A = LU$, check $a_{11}$ and $\Delta_2 = a_{11}a_{22} - a_{12}a_{21}$. If either is $0$, $A = LU$ **does not exist without row permutation $P$**.
2. **Symmetric Matrix Singular Values vs. Eigenvalues**:
   - **TRAP!** For a symmetric matrix $A$, singular values are **NOT** $\lambda_i$—they are **$|\lambda_i|$** (sorted descending)! Example: if $A$ has eigenvalues $3, -5$, its singular values are $\sigma_1 = 5, \sigma_2 = 3$.
3. **Shortcut for Rectangular SVD ($m \times n$)**: Always form the **smaller** of $A^T A$ ($n \times n$) or $A A^T$ ($m \times m$) to find $\sigma_i^2$!
4. **Frobenius Norm Shortcut**: $\|A\|_F^2 = \sum \sigma_i^2 = \sum_{i,j} a_{ij}^2$—never compute SVD if only $\sum \sigma_i^2$ is asked!

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
For which value of $k$ does the matrix $A = \begin{bmatrix} 2 & 4 & 1 \\ 3 & k & 2 \\ 1 & 5 & 3 \end{bmatrix}$ fail to have an $LU$ decomposition without row permutations?
(A) $k = 6$
(B) $k = 5$
(C) $k = 0$
(D) $k = 4$

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answer: (A) $k = 6$**

$A = LU$ without row swaps fails when a leading principal minor is $0$:
$\Delta_1 = 2 \neq 0$; $\Delta_2 = 2k - 12 = 0 \implies k = 6$.
- **Why (C) $k = 0$ is wrong**: $\Delta_2 = -12 \neq 0$, so $k=0$ works fine! The pivot at $(2,2)$ after $R_2 \leftarrow R_2 - 1.5 R_1$ is $k - 6$, not $k$.
</details>

### Q2. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Let $A \in \mathbb{R}^{4 \times 3}$ have singular values $\sigma_1 = 6, \sigma_2 = 3, \sigma_3 = 0$. Which of the following statements are TRUE?
(A) $\text{rank}(A) = 2$
(B) $\|A\|_F = 3\sqrt{5}$
(C) The best rank-1 approximation $A_1$ satisfies $\|A - A_1\|_2 = 3$
(D) $A^T A$ is invertible

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answers: (A), (B), (C)**

- **(A) True**: Number of strictly positive singular values $= 2 = \text{rank}(A)$.
- **(B) True**: $\|A\|_F = \sqrt{6^2 + 3^2 + 0^2} = \sqrt{45} = 3\sqrt{5}$.
- **(C) True**: $\|A - A_1\|_2 = \sigma_2 = 3$.
- **(D) False**: $\sigma_3 = 0 \implies \lambda_3(A^T A) = 0$, so $A^T A$ is singular (rank 2).
</details>

### Q3. [ORIGINAL PRACTICE — NAT, 2 Marks]
Let $A = \begin{bmatrix} 4 & 0 \\ 3 & -5 \end{bmatrix}$. Compute $\sigma_1^2 + \sigma_2^2$, where $\sigma_1, \sigma_2$ are the singular values of $A$.

<details>
<summary>Solution</summary>

**Correct Answer: $50$**

Using the Frobenius norm identity: $\sigma_1^2 + \sigma_2^2 = \|A\|_F^2 = 4^2 + 0^2 + 3^2 + (-5)^2 = 16 + 0 + 9 + 25 = 50$.
*(Check via eigenvalues of $A^T A = \begin{bmatrix} 25 & -15 \\ -15 & 25 \end{bmatrix}$: $\lambda = 40, 10 \implies 40 + 10 = 50$.)*
</details>

### Q4. [ORIGINAL PRACTICE — MCQ, 2 Marks]
If $A = LU$ for a $3 \times 3$ matrix $A$, where $L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & 3 & 1 \end{bmatrix}$ and $U = \begin{bmatrix} 3 & 1 & 2 \\ 0 & -2 & 1 \\ 0 & 0 & 4 \end{bmatrix}$, what is $\det(A)$?
(A) $-24$
(B) $24$
(C) $12$
(D) $-8$

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answer: (A) $-24$**

$\det(A) = \det(L)\det(U) = 1 \cdot (3 \times (-2) \times 4) = -24$.
- **Why (B) is wrong**: Dropped the negative sign on $-2$.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q50` | DA 2025 | MSQ (2M) | SVD & Eigenvalues of Sum of Outer Products | `A;B` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **LU**: $A = LU$ ($L$ unit lower, $U$ upper) exists iff all leading principal minors $\Delta_k \neq 0$ ($k < n$). Otherwise use $PA = LU$.
- **Complexity**: LU factorization $O(n^3)$; forward/back substitution $O(n^2)$; Cholesky ($A = LL^T$ for SPD) $\frac{1}{3}n^3$.
- **SVD**: $A_{m\times n} = U_{m\times m} \Sigma_{m\times n} V^T_{n\times n}$, $\sigma_i = \sqrt{\lambda_i(A^T A)}$, $u_i = \frac{1}{\sigma_i} A v_i$.
- **Norms**: $\|A\|_2 = \sigma_1$, $\|A\|_F = \sqrt{\sum \sigma_i^2}$.
- **Rank-$k$ Approximation**: $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$, error $\|A - A_k\|_2 = \sigma_{k+1}$.
- **Pseudoinverse**: $A^+ = V \Sigma^+ U^T = \sum_{i=1}^r \frac{1}{\sigma_i} v_i u_i^T$.

### Quick Recall Questions
1. *Does every square matrix have an $LU$ decomposition without row swaps?* **No** (needs non-zero leading principal minors), *but every square matrix has $PA = LU$*.
2. *Does every matrix (even rectangular) have an SVD?* **Yes!**
3. *If $A$ is symmetric with eigenvalues $2, -7$, what are its singular values?* **$7, 2$** (absolute values, descending).

---

## J. Mastery Test (15 Minutes | Max Marks: 8)
*Marking: +1 for 1-mark Qs, +2 for 2-mark Qs; $-1/3$ (1-mark MCQ) or $-2/3$ (2-mark MCQ) negative marking; 0 for MSQ/NAT. Mastery target: $\ge 6.5 / 8$ without notes.*

1. **[1 Mark, MCQ]** Which decomposition is half the computational cost of LU and applies specifically to symmetric positive definite matrices?
   (A) $PA = LU$  (B) SVD  (C) Cholesky ($A = LL^T$)  (D) QR
2. **[1 Mark, NAT]** Let $A$ be a $3 \times 3$ symmetric matrix with eigenvalues $4, -6, 2$. What is the spectral norm $\|A\|_2$?
3. **[2 Marks, MCQ]** Suppose we have factored $A = LU$ for a $1000 \times 1000$ invertible matrix $A$. What is the time complexity to solve $Ax = b$ for $10$ different vectors $b_1, \dots, b_{10}$ (excluding the initial factorization)?
   (A) $O(10 \cdot n^3)$  (B) $O(n^3)$  (C) $O(10 \cdot n^2)$  (D) $O(n)$
4. **[2 Marks, MSQ]** Let $A \in \mathbb{R}^{m \times n}$ have SVD $A = U \Sigma V^T$ with rank $r$. Which of the following are ALWAYS true?
   (A) $A^+ A$ is an orthogonal projection matrix onto $\text{Row}(A)$
   (B) $A A^+$ is an orthogonal projection matrix onto $\text{Col}(A)$
   (C) $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$
   (D) $U = V$ whenever $m = n$
5. **[2 Marks, NAT]** Compute the **larger** singular value $\sigma_1$ of $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$.

<details>
<summary>Mastery Test Answer Key & Solutions</summary>

1. **(C) Cholesky**: $A = LL^T$ requires $\approx \frac{1}{3}n^3$ FLOPs vs. $\frac{2}{3}n^3$ for LU.
2. **$6$**: For symmetric $A$, $\sigma_i = |\lambda_i|$, so singular values are $6, 4, 2$, and $\|A\|_2 = \sigma_1 = 6$.
3. **(C) $O(10 \cdot n^2)$**: Each $b_i$ requires one forward substitution ($O(n^2)$) and one backward substitution ($O(n^2)$).
4. **(A), (B), (C)**:
   - $A^+ A = V_r V_r^T$ (orthogonal projection onto $\text{Row}(A)$); $A A^+ = U_r U_r^T$ (onto $\text{Col}(A)$).
   - (D) is false: $U = V$ only when $A$ is symmetric PSD!
5. **$3$**: $A$ is symmetric with eigenvalues $1+2=3$ and $1-2=-1$, so singular values are $|3|=3$ and $|-1|=1$. Thus $\sigma_1 = 3$.
</details>
