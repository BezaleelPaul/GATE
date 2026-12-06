# Vector Spaces, Subspaces, Rank-Nullity, Determinant & Orthogonal Projections

- **Syllabus IDs**: `DA-LA-001`, `DA-LA-004`
- **Paper(s)**: DA (also overlaps substantially with CS Engineering Mathematics Linear Algebra)
- **Sources**: `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-004` (MIT 18.06 Gilbert Strang), `SRC-018` (GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> **Section 2: Linear Algebra** — "Vector space, subspaces, linear dependence and independence of vectors, ... determinant, rank, nullity, projections,"

### Unique Syllabus ID(s)
- `DA-LA-001`: Vector space, subspaces, linear dependence and independence of vectors
- `DA-LA-004`: Determinant, rank, nullity, projections

### Prerequisites
- Basic algebra, matrix multiplication, transpose, and Gaussian elimination (row operations).

### Related CS/DA Topics
- **GATE CS & DA Shared Core**: Vector spaces, linear independence, rank, nullity, and determinants are tested heavily in both CS and DA.
- **GATE DA Emphasis**: Orthogonal **projections** ($P = A(A^TA)^{-1}A^T$) are especially critical in DA because they directly underpin **Ordinary Least Squares (OLS) regression** (`DA-ML-001`), **PCA** (`DA-ML-009`), and **Gram–Schmidt orthogonalization**.

---

## B. Fundamentals

### 1. Why Vector Spaces & Projections Exist
In Machine Learning and Data Science, a dataset with $n$ samples and $d$ features is a collection of $n$ points (or $d$ feature columns) in $\mathbb{R}^d$ (or $\mathbb{R}^n$).
- **Vector Spaces & Subspaces**: Tell us which directions/combinations of features are reachable (the **span** / **column space**) and which features are redundant (**linear dependence**).
- **Rank & Nullity**: Measure the *true intrinsic dimensionality* of the data (how many independent features exist) versus how much redundancy (null space) exists.
- **Determinant**: Measures whether a linear transformation collapses space (determinant $= 0$) and by what factor it scales area/volume.
- **Orthogonal Projections**: When a target vector $\mathbf{y}$ cannot be exactly written as a linear combination of feature columns $A\mathbf{x}$, we drop a perpendicular shadow $\mathbf{p} = A\hat{\mathbf{x}}$ onto the subspace $\text{Col}(A)$. That shadow is the closest possible approximation—the foundation of linear regression!

### 2. Core Definitions
- **Vector Space $(V, +, \cdot)$ over a Field $\mathbb{F}$ (usually $\mathbb{R}$)**: A set $V$ equipped with vector addition and scalar multiplication satisfying 8 axioms (closure under $+$ and $\cdot$, associativity, commutativity of $+$, additive identity $\mathbf{0}$, additive inverse $-\mathbf{v}$, distributivity, and $1\cdot \mathbf{v} = \mathbf{v}$).
- **Subspace ($W \subseteq V$)**: A non-empty subset $W$ of $V$ that is itself a vector space under the same operations.
  - **2-Step Subspace Test**: $W$ is a subspace iff (1) $\mathbf{0} \in W$ (non-empty), and (2) $\alpha \mathbf{u} + \beta \mathbf{v} \in W$ for all $\mathbf{u}, \mathbf{v} \in W$ and $\alpha, \beta \in \mathbb{R}$ (closed under linear combinations).
- **Span**: $\text{span}(\mathbf{v}_1, \dots, \mathbf{v}_k) = \{ c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k \mid c_i \in \mathbb{R} \}$ is always a subspace.
- **Linear Independence**: Vectors $\mathbf{v}_1, \dots, \mathbf{v}_k$ are **linearly independent** if the *only* solution to $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0}$ is $c_1 = c_2 = \dots = c_k = 0$. Otherwise, they are **linearly dependent**.
- **Basis & Dimension**: A **basis** of $V$ is a set of vectors that is both *linearly independent* and *spans* $V$. Every basis of $V$ has the same number of vectors, called the **dimension** $\dim(V)$.

### 3. Geometric Intuition: The Four Fundamental Subspaces of $A_{m \times n}$
```
Row Space C(A^T)  [dim = r]  ---(A)--->  Column Space C(A)  [dim = r]
  (in R^n)                                 (in R^m)
     | perp                                   | perp
Null Space N(A)   [dim = n-r]              Left Null Space N(A^T) [dim = m-r]
  (in R^n)                                 (in R^m)
```
Every vector $\mathbf{x} \in \mathbb{R}^n$ splits orthogonally into a row-space part and a null-space part ($\mathbf{x} = \mathbf{x}_r + \mathbf{x}_n$). $A$ maps $\mathbf{x}_n$ to $\mathbf{0}$ and maps $\mathbf{x}_r$ invertibly onto $\text{Col}(A)$!

---

## C. Complete Conceptual Coverage

### 1. Subspaces: What Is and Isn't a Subspace in $\mathbb{R}^n$
- **Valid subspaces of $\mathbb{R}^3$**: $\{\mathbf{0}\}$ (dim 0), any line through the origin (dim 1), any plane through the origin (dim 2), $\mathbb{R}^3$ itself (dim 3).
- **NOT subspaces**:
  - Any line/plane **not passing through $\mathbf{0}$** (e.g., $x + y + z = 1$ fails $\mathbf{0} \in W$).
  - Union of two subspaces $W_1 \cup W_2$ (e.g., $x$-axis $\cup$ $y$-axis: $(1,0) + (0,1) = (1,1) \notin W_1 \cup W_2$), unless one contains the other.
  - Note: **Intersection** $W_1 \cap W_2$ and **Sum** $W_1 + W_2 = \{w_1 + w_2\}$ are *always* subspaces!
  - **Dimension Formula for Subspaces**:
    $$\dim(W_1 + W_2) = \dim(W_1) + \dim(W_2) - \dim(W_1 \cap W_2)$$

### 2. Rank and Nullity
For an $m \times n$ matrix $A$:
- **Column Space $\text{Col}(A)$** (or $\mathcal{R}(A)$): Span of columns of $A$, a subspace of $\mathbb{R}^m$.
- **Row Space $\text{Row}(A) = \text{Col}(A^T)$**: Span of rows of $A$, a subspace of $\mathbb{R}^n$.
- **Null Space (Kernel) $\text{Null}(A)$** (or $\mathcal{N}(A)$): $\{\mathbf{x} \in \mathbb{R}^n \mid A\mathbf{x} = \mathbf{0}\}$, a subspace of $\mathbb{R}^n$.
- **Rank $r = \text{rank}(A)$**: Number of pivots in Row Echelon Form (REF) of $A$. Crucially, $\dim(\text{Col}(A)) = \dim(\text{Row}(A)) = r$.
- **Nullity $\nu(A)$**: $\dim(\text{Null}(A)) =$ number of **free variables** (non-pivot columns) $= n - r$.

**Key Rank Inequalities**:
1. $0 \le \text{rank}(A) \le \min(m, n)$.
2. $\text{rank}(A) = \text{rank}(A^T) = \text{rank}(A^TA) = \text{rank}(AA^T)$ (over $\mathbb{R}$).
3. $\text{rank}(AB) \le \min(\text{rank}(A), \text{rank}(B))$.
4. **Sylvester's Inequality**: $\text{rank}(AB) \ge \text{rank}(A) + \text{rank}(B) - n$ (for $A_{m\times n}, B_{n\times p}$).
5. $\text{rank}(A + B) \le \text{rank}(A) + \text{rank}(B)$.

### 3. Determinants (Square Matrices $A_{n \times n}$)
The determinant $\det(A)$ is a scalar function of a square matrix with the following defining & derived properties:
1. $\det(I_n) = 1$.
2. **Row swap**: Swapping two rows multiplies $\det(A)$ by $-1$.
3. **Row scaling**: Multiplying one row by $c$ multiplies $\det(A)$ by $c$. Thus $\det(cA) = c^n \det(A)$.
4. **Row addition**: Adding a multiple of one row to another ($R_i \leftarrow R_i + k R_j$) **does not change** $\det(A)$.
5. **Singularity**: $\det(A) = 0 \iff A$ is singular (non-invertible) $\iff \text{rank}(A) < n \iff$ rows/columns are linearly dependent.
6. **Product & Inverse**: $\det(AB) = \det(A)\det(B)$, $\;\det(A^T) = \det(A)$, $\;\det(A^{-1}) = \frac{1}{\det(A)}$.
7. **Triangular Matrix**: $\det$ is the product of diagonal entries.

### 4. Orthogonal Projections
Let $S \subseteq \mathbb{R}^m$ be a subspace. Any vector $\mathbf{b} \in \mathbb{R}^m$ can be uniquely decomposed as:
$$\mathbf{b} = \mathbf{p} + \mathbf{e}, \quad \text{where } \mathbf{p} \in S \text{ and } \mathbf{e} \perp S \text{ (i.e., } \mathbf{e} \in S^\perp\text{)}$$
Here $\mathbf{p} = \text{proj}_S(\mathbf{b})$ is the **orthogonal projection** of $\mathbf{b}$ onto $S$, and $\mathbf{e} = \mathbf{b} - \mathbf{p}$ is the error vector, which minimizes $\|\mathbf{b} - \mathbf{v}\|_2$ over all $\mathbf{v} \in S$.

---

## D. Mathematical Treatment

### 1. Proof of the Rank–Nullity Theorem
**Theorem**: For any $m \times n$ matrix $A$:
$$\text{rank}(A) + \text{nullity}(A) = n$$

**Derivation**:
Reduce $A$ to Reduced Row Echelon Form (RREF) $R$ via elementary row operations. Elementary row operations are invertible, so $\text{Null}(A) = \text{Null}(R)$ and $\text{rank}(A) = \text{rank}(R)$.
Suppose $R$ has $r$ pivot columns (say indices $p_1, \dots, p_r$) and $n - r$ non-pivot (free) columns (indices $f_1, \dots, f_{n-r}$).
- The $r$ pivot columns of $A$ are linearly independent and span $\text{Col}(A)$, so $\text{rank}(A) = r$.
- In $R\mathbf{x} = \mathbf{0}$, each pivot variable $x_{p_i}$ is uniquely determined as a linear combination of the $n - r$ free variables $x_{f_1}, \dots, x_{f_{n-r}}$.
- Setting one free variable $x_{f_j} = 1$ and all other free variables to $0$ yields $n - r$ **special solutions** $\mathbf{s}_1, \dots, \mathbf{s}_{n-r}$.
- Because each $\mathbf{s}_j$ has a $1$ in position $f_j$ and $0$ in all other free positions $f_k$ ($k \ne j$), they are linearly independent and span $\text{Null}(A)$.
- Hence $\text{nullity}(A) = \dim(\text{Null}(A)) = n - r$, giving $r + (n - r) = n$. $\blacksquare$

### 2. Derivation of Orthogonal Projection Formulas
**Case 1: Projection onto a 1D line spanned by $\mathbf{a} \ne \mathbf{0}$**
We seek $\mathbf{p} = \hat{x}\mathbf{a}$ such that the error $\mathbf{e} = \mathbf{b} - \hat{x}\mathbf{a}$ is orthogonal to $\mathbf{a}$:
$$\mathbf{a}^T (\mathbf{b} - \hat{x}\mathbf{a}) = 0 \implies \mathbf{a}^T\mathbf{b} - \hat{x}(\mathbf{a}^T\mathbf{a}) = 0 \implies \hat{x} = \frac{\mathbf{a}^T\mathbf{b}}{\mathbf{a}^T\mathbf{a}}$$
Thus:
$$\mathbf{p} = \frac{\mathbf{a}^T\mathbf{b}}{\mathbf{a}^T\mathbf{a}}\mathbf{a} = \underbrace{\left(\frac{\mathbf{a}\mathbf{a}^T}{\mathbf{a}^T\mathbf{a}}\right)}_{P}\mathbf{b}$$

**Case 2: Projection onto a $k$-dimensional subspace $S = \text{Col}(A)$** (where $A_{m \times k}$ has linearly independent columns)
We seek $\mathbf{p} = A\hat{\mathbf{x}}$ such that $\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}}$ is orthogonal to *every* column of $A$:
$$A^T(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0} \implies \underbrace{A^T A \hat{\mathbf{x}} = A^T \mathbf{b}}_{\text{Normal Equations}}$$
Because columns of $A$ are linearly independent, $\text{rank}(A^TA) = \text{rank}(A) = k$, so $A^TA$ ($k \times k$) is **invertible**. Solving for $\hat{\mathbf{x}}$:
$$\hat{\mathbf{x}} = (A^TA)^{-1}A^T\mathbf{b}$$
Multiplying by $A$ gives the projection $\mathbf{p} = P\mathbf{b}$ where the **projection matrix** is:
$$P = A(A^TA)^{-1}A^T$$

**Special Case (Orthonormal Columns $Q$)**: If $A = Q$ has orthonormal columns ($Q^TQ = I_k$), then $P = QQ^T$ and $\mathbf{p} = QQ^T\mathbf{b} = \sum_{i=1}^k (\mathbf{q}_i^T \mathbf{b})\mathbf{q}_i$.

**Properties of any Orthogonal Projection Matrix $P$**:
1. **Symmetric**: $P^T = P$.
2. **Idempotent**: $P^2 = P$ (projecting a shadow onto the same subspace again leaves it unchanged).
3. **Eigenvalues**: Only $0$ and $1$.
4. **Trace = Rank**: $\text{tr}(P) = \text{rank}(P) = \dim(S)$.

### 3. Common Mistakes
- **Writing $P = A(A^TA)^{-1}A^T = A A^{-1}(A^T)^{-1} A^T = I$**: **FATAL ERROR!** $A$ is $m \times k$ (rectangular, $m > k$), so $A^{-1}$ does not exist! You cannot distribute the inverse over a non-square product.
- **Confusing $(cA)$ determinant**: $\det(3A)$ for a $4 \times 4$ matrix is $3^4 \det(A) = 81\det(A)$, **not** $3\det(A)$.
- **Forgetting $\text{rank}(AB) \le \min(\text{rank}(A), \text{rank}(B))$**: Multiplying matrices can *reduce* rank, never increase it.

---

## E. Worked Examples

### Example 1 (Beginner — Linear Independence & Span)
**Problem**: Determine if $\mathbf{v}_1 = (1, 2, 3)^T$, $\mathbf{v}_2 = (2, 4, 6)^T$, $\mathbf{v}_3 = (0, 1, 1)^T$ are linearly independent.

**Solution**:
Notice immediately $\mathbf{v}_2 = 2\mathbf{v}_1$, so $2\mathbf{v}_1 - 1\mathbf{v}_2 + 0\mathbf{v}_3 = \mathbf{0}$ is a non-trivial linear combination. Hence, they are **linearly dependent**. (Dimension of their span is $2$, since $\mathbf{v}_1$ and $\mathbf{v}_3$ are independent.)

---

### Example 2 (Intermediate — Rank & Nullity via RREF)
**Problem**: Find the rank and nullity of $A = \begin{bmatrix} 1 & 2 & 1 & 3 \\ 2 & 4 & 3 & 7 \\ 1 & 2 & 2 & 4 \end{bmatrix}$.

**Solution**:
Perform row operations:
- $R_2 \leftarrow R_2 - 2R_1$: $\begin{bmatrix} 1 & 2 & 1 & 3 \\ 0 & 0 & 1 & 1 \\ 1 & 2 & 2 & 4 \end{bmatrix}$
- $R_3 \leftarrow R_3 - R_1$: $\begin{bmatrix} 1 & 2 & 1 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 1 & 1 \end{bmatrix}$
- $R_3 \leftarrow R_3 - R_2$: $\begin{bmatrix} 1 & 2 & 1 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}$
Pivots are in columns 1 and 3 $\implies \text{rank}(A) = \mathbf{2}$.
Number of columns $n = 4 \implies \text{nullity}(A) = 4 - 2 = \mathbf{2}$.

---

### Example 3 (GATE-Level — Orthogonal Projection onto a 2D Subspace)
**Problem**: Find the projection matrix $P$ onto the column space of $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}$ and project $\mathbf{b} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$.

**Solution**:
1. Compute $A^TA$:
   $$A^TA = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$$
2. Invert $A^TA$ ($\det = 4 - 1 = 3$):
   $$(A^TA)^{-1} = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$$
3. Compute $A^T\mathbf{b} = \begin{bmatrix} 1(1)+1(2)+0(3) \\ 0(1)+1(2)+1(3) \end{bmatrix} = \begin{bmatrix} 3 \\ 5 \end{bmatrix}$.
4. $\hat{\mathbf{x}} = (A^TA)^{-1}A^T\mathbf{b} = \frac{1}{3}\begin{bmatrix} 2(3)-1(5) \\ -1(3)+2(5) \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 1 \\ 7 \end{bmatrix}$.
5. Projection $\mathbf{p} = A\hat{\mathbf{x}} = \frac{1}{3}\begin{bmatrix} 1 \\ 1+7 \\ 7 \end{bmatrix} = \mathbf{\begin{bmatrix} 1/3 \\ 8/3 \\ 7/3 \end{bmatrix}}$.
   And $P = A(A^TA)^{-1}A^T = \frac{1}{3}\begin{bmatrix} 2 & 1 & -1 \\ 1 & 2 & 1 \\ -1 & 1 & 2 \end{bmatrix}$.
   (Check: $\text{tr}(P) = \frac{2+2+2}{3} = 2 = \text{rank}(A)$, and $P^T = P$!)

---

### Example 4 (Tricky — Determinant & Rank Parameter)
**Problem**: For what value(s) of $k$ does the matrix $M = \begin{bmatrix} 1 & 2 & 3 \\ 2 & k & 6 \\ 1 & 3 & 4 \end{bmatrix}$ have $\text{nullity}(M) \ge 1$?

**Solution**:
$\text{nullity}(M) \ge 1 \iff \text{rank}(M) < 3 \iff \det(M) = 0$.
Expand along Row 1:
$$\det(M) = 1(4k - 18) - 2(8 - 6) + 3(6 - k) = 4k - 18 - 4 + 18 - 3k = k - 4$$
Setting $\det(M) = 0 \implies \mathbf{k = 4}$. (At $k=4$, Row 2 is $2 \times$ Row 1, so $\text{rank}(M) = 2$ and $\text{nullity}(M) = 1$.)

---

## F. GATE Problem-Solving

### How Questions Are Framed in GATE DA
1. **Rank-Nullity & Subspace Dimension**: Given $A_{m\times n}$ and solution space dimension of $A\mathbf{x}=\mathbf{0}$, find $\text{rank}(A)$ or $\dim(\text{Col}(A^T))$.
2. **Projection Matrix Properties**: Identify whether a matrix $P$ is an orthogonal projection ($P^2=P=P^T$), find its eigenvalues/trace/rank, or project a vector $\mathbf{b}$ onto a 1D/2D subspace.
3. **Determinant Tricks**: Compute $\det(2A^{-1}B^T)$ or find parameter $k$ for infinitely many solutions ($\det(A) = 0$).

### Valid Shortcuts
- **Rank-1 Matrix $A = \mathbf{u}\mathbf{v}^T$**: Always has $\text{rank}(A) = 1$ (if $\mathbf{u}, \mathbf{v} \ne \mathbf{0}$), so $\text{nullity}(A) = n - 1$.
- **Projection onto $S^\perp$**: If $P$ projects onto $S$, then $I - P$ projects onto $S^\perp$, and $\text{tr}(I - P) = m - \dim(S)$.
- **Block Triangular Determinant**: $\det\begin{bmatrix} A & B \\ 0 & D \end{bmatrix} = \det(A)\det(D)$ for square diagonal blocks $A, D$.

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — MCQ]
Let $W = \{ (x, y, z)^T \in \mathbb{R}^3 \mid 2x - y + 3z = 0 \text{ and } x + y - z = 0 \}$. What is the dimension of $W$?
- (A) $0$
- (B) $1$
- (C) $2$
- (D) $3$

**Solution**: **Correct Answer: (B)**.
$W$ is the null space of $A = \begin{bmatrix} 2 & -1 & 3 \\ 1 & 1 & -1 \end{bmatrix}$ ($2 \times 3$). The two rows are not multiples of each other, so $\text{rank}(A) = 2$. By Rank-Nullity, $\dim(W) = \text{nullity}(A) = 3 - 2 = \mathbf{1}$.
- **Why (C) is wrong**: Confusing $\text{rank}(A)=2$ with $\text{nullity}(A)$.
- **Why (A) is wrong**: A homogeneous system with $2$ equations in $3$ unknowns ($m < n$) always has a non-trivial null space ($\dim \ge n - m = 1$).

---

### Q2. [ORIGINAL PRACTICE — NAT]
Let $A$ be a $3 \times 3$ matrix with $\det(A) = 4$. Compute $\det(2 A^T A^{-1})$.

**Solution**:
Using $\det(cM) = c^n \det(M)$ for $n=3$, $\det(A^T) = \det(A)$, and $\det(A^{-1}) = 1/\det(A)$:
$$\det(2 A^T A^{-1}) = 2^3 \cdot \det(A^T) \cdot \det(A^{-1}) = 8 \cdot 4 \cdot \frac{1}{4} = \mathbf{8}$$

---

### Q3. [ORIGINAL PRACTICE — MSQ]
Let $P$ be the orthogonal projection matrix onto a $2$-dimensional subspace $S \subset \mathbb{R}^5$. Which of the following statements MUST be true?
- (A) $P^2 = P$
- (B) $\text{tr}(P) = 2$
- (C) $P$ is invertible
- (D) $\text{rank}(I_5 - P) = 3$

**Solution**: **Correct Answers: (A), (B), (D)**.
- **(A) True**: Every projection matrix is idempotent ($P^2 = P$).
- **(B) True**: $\text{tr}(P) = \text{rank}(P) = \dim(S) = 2$.
- **(C) False**: $\text{rank}(P) = 2 < 5$, so $P$ is singular (not invertible).
- **(D) True**: $I_5 - P$ is the orthogonal projection onto $S^\perp$, which has dimension $5 - 2 = 3$, so $\text{rank}(I_5 - P) = 3$.

---

### Q4. [ORIGINAL PRACTICE — NAT]
Let $\mathbf{u} = (1, 1, 1)^T \in \mathbb{R}^3$. If $P$ is the $3 \times 3$ orthogonal projection matrix onto $\text{span}(\mathbf{u})$, what is the sum of all $9$ entries of $P$?

**Solution**:
$$P = \frac{\mathbf{u}\mathbf{u}^T}{\mathbf{u}^T\mathbf{u}} = \frac{1}{3}\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}$$
Sum of all $9$ entries $= 9 \times \frac{1}{3} = \mathbf{3}$.

---

### Q5. [ORIGINAL PRACTICE — MCQ]
Let $A$ be a $4 \times 6$ matrix and $B$ be a $6 \times 3$ matrix such that $\text{rank}(A) = 3$ and $\text{rank}(B) = 2$. What is the maximum possible rank of $AB$?
- (A) $1$
- (B) $2$
- (C) $3$
- (D) $4$

**Solution**: **Correct Answer: (B)**.
$\text{rank}(AB) \le \min(\text{rank}(A), \text{rank}(B)) = \min(3, 2) = 2$.
- **Why (C) is wrong**: $\text{rank}(AB)$ cannot exceed $\text{rank}(B) = 2$.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q25` | DA 2025 | MSQ (1M) | Orthonormal Basis & Linear Independence in R^n | `B;D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q28` | DA 2025 | MSQ (1M) | Rank-1 Update Matrix I + xx^T Eigenvalues & Invertibility | `A;B` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q37` | DA 2025 | MCQ (2M) | Rank of Matrix Satisfying A^3 = A | `D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q38` | DA 2025 | MCQ (2M) | Gram Matrix Positive Definiteness | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q22` | DA 2026 | MCQ (1M) | Intersection of Ball and 2D Subspace in R^3 | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q52` | DA 2026 | MSQ (2M) | Centering Matrix Properties (Symmetric, Idempotent, Projection) | `A;D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Formula & Property Sheet
- **Subspace Test**: $\mathbf{0} \in W$ and $\alpha \mathbf{u} + \beta \mathbf{v} \in W$.
- **Rank–Nullity**: $\text{rank}(A) + \text{nullity}(A) = n$ (for $A_{m \times n}$).
- **Subspace Sum**: $\dim(W_1 + W_2) = \dim(W_1) + \dim(W_2) - \dim(W_1 \cap W_2)$.
- **Determinant**: $\det(cA_{n \times n}) = c^n \det(A)$; $\det(A^{-1}) = 1/\det(A)$; $\det(A) = 0 \iff \text{rank}(A) < n$.
- **Projection onto $\text{Col}(A)$**: $P = A(A^TA)^{-1}A^T$, $\;\mathbf{p} = P\mathbf{b}$, $\;P^2 = P = P^T$, $\;\text{tr}(P) = \text{rank}(P)$.

### Quick Recall Questions
1. **Can a $5 \times 3$ matrix have nullity $0$?** Yes, if $\text{rank}(A) = 3$ (full column rank).
2. **What is the projection of $\mathbf{b} = (3, 0, 3)^T$ onto $\mathbf{a} = (1, 2, 2)^T$?** $\frac{\mathbf{a}^T\mathbf{b}}{\mathbf{a}^T\mathbf{a}}\mathbf{a} = \frac{3+0+6}{1+4+4}(1,2,2)^T = (1, 2, 2)^T$.

---

## J. Mastery Test
**Instructions**: 5 questions | 15 minutes | Total Marks: 8 (Q1–Q2: 1 mark, $-1/3$ for MCQ; Q3–Q5: 2 marks, $-2/3$ for MCQ, $0$ for MSQ/NAT). **Target**: $\ge 6.5 / 8$ without notes.

1. **[1 Mark — MCQ]** Which subset of $\mathbb{R}^2$ is a subspace?
   - (A) $\{(x, y) \mid x + y = 1\}$
   - (B) $\{(x, y) \mid x^2 + y^2 = 0\}$
   - (C) $\{(x, y) \mid x \ge 0, y \ge 0\}$
   - (D) $\{(x, y) \mid xy = 0\}$
2. **[1 Mark — NAT]** If $A$ is a $5 \times 7$ matrix with $\text{nullity}(A) = 3$, what is $\text{rank}(A^T)$?
3. **[2 Marks — NAT]** Find the Euclidean norm $\|\mathbf{e}\|_2$ of the error vector when $\mathbf{b} = (3, 0, 3)^T$ is projected orthogonally onto $\mathbf{a} = (1, 2, 2)^T$.
4. **[2 Marks — MCQ]** If $A$ and $B$ are $3 \times 3$ matrices with $\det(A) = 2$ and $\det(B) = -3$, what is $\det(3 A^{-1} B^2)$?
   - (A) $27/2$ (B) $243/2$ (C) $-243/2$ (D) $81/2$
5. **[2 Marks — MSQ]** Which of the following are always true for any real $m \times n$ matrix $A$?
   - (A) $\text{rank}(A^TA) = \text{rank}(A)$
   - (B) $\text{Null}(A^TA) = \text{Null}(A)$
   - (C) $\text{Col}(A) = \text{Row}(A)$
   - (D) $\dim(\text{Row}(A)) + \dim(\text{Null}(A)) = n$

### Answer Key & Solutions
1. **(B)**: $\{(0,0)\}$ is the zero subspace. (A) misses $\mathbf{0}$; (C) is not closed under negative scalars; (D) is $x$-axis $\cup$ $y$-axis, not closed under addition.
2. **$4$**: $\text{rank}(A) = 7 - 3 = 4$, and $\text{rank}(A^T) = \text{rank}(A) = 4$.
3. **$3$**: $\mathbf{p} = \frac{9}{9}(1,2,2)^T = (1,2,2)^T$. Error $\mathbf{e} = \mathbf{b} - \mathbf{p} = (2, -2, 1)^T$, so $\|\mathbf{e}\|_2 = \sqrt{4 + 4 + 1} = 3$.
4. **(B)**: $\det(3 A^{-1} B^2) = 3^3 \cdot \frac{1}{\det(A)} \cdot (\det(B))^2 = 27 \cdot \frac{1}{2} \cdot (-3)^2 = \frac{243}{2}$.
5. **(A), (B), (D)**: Over $\mathbb{R}$, $A^TA\mathbf{x}=\mathbf{0} \iff \mathbf{x}^TA^TA\mathbf{x} = \|A\mathbf{x}\|_2^2 = 0 \iff A\mathbf{x}=\mathbf{0}$, so $\text{Null}(A^TA)=\text{Null}(A)$ and ranks match. (C) is false ($\text{Col}(A) \subseteq \mathbb{R}^m$ while $\text{Row}(A) \subseteq \mathbb{R}^n$).
