# Systems of Linear Equations & Gaussian Elimination

- **Syllabus IDs**: `CS-EM-LA-002`, `DA-LA-003`
- **Paper(s)**: Shared (`CS` + `DA`)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-004` (MIT 18.06 Linear Algebra, Gilbert Strang)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
- **GATE CS (`CS-EM-LA-002`)**: *"Matrices, determinants, system of linear equations, eigenvalues and eigenvectors, LU decomposition."*
- **GATE DA (`DA-LA-003`)**: *"systems of linear equations and solutions; Gaussian elimination;"*

### Prerequisites
- [01_Matrices_Determinants_Rank.md](./01_Matrices_Determinants_Rank.md) (`CS-EM-LA-001`, `DA-LA-002` — matrix multiplication, rank, determinants).
- For **DA**: [01_Vector_Spaces_and_Subspaces.md](../../GATE_DA/Linear_Algebra/01_Vector_Spaces_and_Subspaces.md) (`DA-LA-001` — linear combinations, span, null space, column space).

### Related CS vs. DA Topics & Depth Distinction
| Aspect | GATE CS (`CS-EM-LA-002`) | GATE DA (`DA-LA-003`) |
| :--- | :--- | :--- |
| **Core Focus** | Rouché–Capelli consistency conditions, homogeneous vs. non-homogeneous systems, parameter $k$ for no/unique/infinite solutions, Gaussian elimination. | All CS core topics **plus** geometric interpretation ($b \in \text{Col}(A)$, solution set as affine subspace $x_p + \text{Null}(A)$), and **least-squares** solutions $A^T A \hat{x} = A^T b$ when $Ax = b$ is inconsistent. |
| **Typical Question Style** | "For what values of $\alpha, \beta$ does the system have infinitely many solutions?" or "Dimension of solution space of $Ax = 0$." | Identifying free vs. pivot variables, rank-nullity applications, projecting $b$ onto $\text{Col}(A)$ for overdetermined systems ($m > n$). |
| **Downstream Links** | [04_Matrix_Decompositions_LU_SVD.md](./04_Matrix_Decompositions_LU_SVD.md) (LU solves $Ax=b$ in $O(n^2)$). | Linear Regression (Normal Equations), Pseudoinverse $A^+ b$ via SVD. |

---

## B. Fundamentals

### 1. What is a System of Linear Equations?
A system of $m$ linear equations in $n$ unknowns $x_1, x_2, \dots, x_n$:
$$\begin{aligned}
a_{11}x_1 + a_{12}x_2 + \dots + a_{1n}x_n &= b_1 \\
a_{21}x_1 + a_{22}x_2 + \dots + a_{2n}x_n &= b_2 \\
&\vdots \\
a_{m1}x_1 + a_{m2}x_2 + \dots + a_{mn}x_n &= b_m
\end{aligned}$$
is written compactly as **$Ax = b$**, where $A \in \mathbb{R}^{m \times n}$ is the **coefficient matrix**, $x \in \mathbb{R}^n$ is the **unknown vector**, and $b \in \mathbb{R}^m$ is the **right-hand side (RHS) vector**.

### 2. Two Geometric Views (Why We Need Both!)
1. **Row Picture (Intersecting Hyperplanes)**: Each equation $a_i^T x = b_i$ defines a line (in $\mathbb{R}^2$), plane (in $\mathbb{R}^3$), or hyperplane (in $\mathbb{R}^n$). A solution $x$ is a point lying on **all** $m$ hyperplanes simultaneously.
   - Two lines in $\mathbb{R}^2$: intersect at 1 point (unique), are parallel (no solution), or coincide (infinitely many).
2. **Column Picture (Linear Combination — Crucial for DA)**:
   $$x_1 a_{\cdot,1} + x_2 a_{\cdot,2} + \dots + x_n a_{\cdot,n} = b$$
   **Question**: *Can we build the target vector $b$ by combining the columns of $A$?*
   - **Yes** $\iff b \in \text{Col}(A)$ $\iff$ the system is **consistent**.
   - **No** $\iff b \notin \text{Col}(A)$ $\iff$ the system is **inconsistent** (no exact solution; in DA, we find the closest approximation $\hat{x}$ via least squares!).

```
Consistent:    b lies INSIDE Col(A)   --> Exact solution(s) exist
Inconsistent:  b lies OUTSIDE Col(A)  --> No exact solution (DA: project b onto Col(A))
```

### 3. Homogeneous vs. Non-Homogeneous Systems
- **Homogeneous ($Ax = 0$)**: Always consistent! Why? Because $x = 0$ (the **trivial solution**) always satisfies $A \cdot 0 = 0$.
- **Non-Homogeneous ($Ax = b$ with $b \neq 0$)**: May be inconsistent, have a unique solution, or have infinitely many solutions.

---

## C. Complete Conceptual Coverage

### 1. Rouché–Capelli Theorem (The Master Consistency Law)
Form the **augmented matrix** $[A \mid b] \in \mathbb{R}^{m \times (n+1)}$ by appending $b$ as the $(n+1)$-th column. Let $r = \text{rank}(A)$ and $r_{\text{aug}} = \text{rank}([A \mid b])$. Notice $r \le r_{\text{aug}} \le r + 1$ always.

| Condition | Consistency | Number of Solutions | Geometric / Subspace Meaning |
| :--- | :--- | :--- | :--- |
| $r < r_{\text{aug}}$ | **Inconsistent** | **0 (No solution)** | $b \notin \text{Col}(A)$; adding $b$ increases column rank by 1. |
| $r = r_{\text{aug}} = n$ | **Consistent** | **Unique solution** | $b \in \text{Col}(A)$, columns of $A$ are linearly independent ($\text{Null}(A) = \{0\}$). |
| $r = r_{\text{aug}} < n$ | **Consistent** | **Infinitely many** | $b \in \text{Col}(A)$, $(n - r)$ **free variables** ($\dim \text{Null}(A) = n - r > 0$). |

**Special Case — Square Matrix ($m = n$)**:
- $\det(A) \neq 0 \iff r = n$: **Unique solution** $x = A^{-1}b$ for *every* $b \in \mathbb{R}^n$.
- $\det(A) = 0 \iff r < n$: Either **no solution** or **infinitely many solutions** (never a unique solution!).

**Special Case — Homogeneous System ($Ax = 0$)**:
- $r = r_{\text{aug}}$ always.
- **Only trivial solution** ($x = 0$) $\iff r = n$ (for square $A$: $\det(A) \neq 0$).
- **Non-trivial solutions exist** $\iff r < n$ (for square $A$: $\det(A) = 0$; for $m < n$ underdetermined systems: *always* has non-trivial solutions!).

### 2. Gaussian Elimination & Gauss–Jordan Elimination
**Elementary Row Operations (EROs)** preserve the solution set of $Ax = b$ (every step is reversible):
1. **Row Swap ($R_i \leftrightarrow R_j$)**: Swap two equations.
2. **Row Scaling ($R_i \leftarrow c R_i, \; c \neq 0$)**: Multiply an equation by a non-zero constant.
3. **Row Replacement ($R_j \leftarrow R_j + c R_i, \; i \neq j$)**: Add a multiple of one equation to another.

**Row Echelon Form (REF)** (output of **Gaussian Elimination**):
1. All zero rows are at the bottom.
2. The first non-zero entry (**pivot**) of each non-zero row is strictly to the right of the pivot in the row above it.
3. All entries *below* a pivot are $0$.
*Then solve by **back-substitution** from bottom row to top.*

**Reduced Row Echelon Form (RREF)** (output of **Gauss–Jordan Elimination**):
- Same as REF, **plus**:
  4. Every pivot is equal to **$1$**.
  5. Every pivot is the **only non-zero entry in its column** (zeros both *above* and *below*!).
- **Uniqueness**: REF is *not* unique, but **RREF of any matrix is strictly unique**!

### 3. Pivot Variables vs. Free Variables & Solution Structure
After reducing $[A \mid b]$ to REF or RREF:
- Columns containing pivots are **pivot columns** $\implies$ corresponding unknowns are **pivot (basic) variables** ($r$ of them).
- Columns without pivots are **free columns** $\implies$ corresponding unknowns are **free variables** ($n - r$ of them).
- **General Solution Structure**:
  $$x = x_p + x_h = x_p + c_1 v_1 + c_2 v_2 + \dots + c_{n-r} v_{n-r}$$
  where $x_p$ is *any* particular solution to $Ax = b$, and $\{v_1, \dots, v_{n-r}\}$ is a basis for the **null space** $\text{Null}(A) = \{x : Ax = 0\}$. Thus, the solution set is an **affine subspace** (a translation of $\text{Null}(A)$ by $x_p$).

### 4. Computational Complexity & Numerical Stability (CS & DA)
- **Gaussian Elimination** on an $n \times n$ system: $\approx \frac{2}{3}n^3$ FLOPs, i.e., **$O(n^3)$** time. Back-substitution takes **$O(n^2)$**.
- **Cramer's Rule**: $x_i = \frac{\det(A_i)}{\det(A)}$ (where $A_i$ replaces column $i$ with $b$). Mathematically elegant for $2 \times 2$ or $3 \times 3$, but computing $(n+1)$ determinants by cofactor expansion takes $O(n!)$—completely unusable in practice!
- **Partial Pivoting**: In floating-point arithmetic, if a pivot $a_{kk}$ is $0$ or very small, dividing by it causes division by zero or catastrophic roundoff amplification. **Partial pivoting** swaps row $k$ with the row below it having the largest $|a_{ik}|$.

### 5. Overdetermined Systems & Least Squares (GATE DA Bridge)
When $m > n$ (more equations/data points than unknowns, e.g., linear regression), $Ax = b$ is usually **inconsistent**. Instead of giving up, DA seeks $\hat{x}$ minimizing the squared Euclidean error $\|Ax - b\|_2^2$:
$$A^T A \hat{x} = A^T b \quad (\text{Normal Equations})$$
If $A$ has full column rank $n$, then $A^T A$ is $n \times n$ symmetric positive definite (invertible!), giving the unique least-squares solution $\hat{x} = (A^T A)^{-1} A^T b$.

---

## D. Mathematical Treatment

### Derivation 1: Why Elementary Row Operations Preserve the Solution Set
Every ERO on $[A \mid b]$ corresponds to left-multiplying $[A \mid b]$ by an **elementary matrix** $E \in \mathbb{R}^{m \times m}$, which is always **invertible**.
- Suppose $Ax = b$. Left-multiplying by $E$ gives $E(Ax) = Eb \implies (EA)x = Eb$.
- Conversely, suppose $(EA)x = Eb$. Left-multiplying by $E^{-1}$ gives $E^{-1}(EA)x = E^{-1}Eb \implies Ax = b$.
Therefore, $\{x : Ax = b\} = \{x : (EA)x = Eb\}$ identically!

### Derivation 2: Why $\text{rank}(A) = \text{rank}([A \mid b])$ Guarantees Consistency
By definition, $\text{rank}(A)$ is the dimension of $\text{Col}(A) = \text{span}\{a_{\cdot,1}, \dots, a_{\cdot,n}\}$.
Adding the column $b$ produces $\text{Col}([A \mid b]) = \text{span}\{a_{\cdot,1}, \dots, a_{\cdot,n}, b\}$.
- If $b \in \text{Col}(A)$, $b$ is a linear combination of the columns of $A$, so adding $b$ does **not** increase the dimension: $\text{rank}([A \mid b]) = \text{rank}(A)$.
- If $b \notin \text{Col}(A)$, $b$ is linearly independent of all columns of $A$, so the dimension increases by $1$: $\text{rank}([A \mid b]) = \text{rank}(A) + 1$.
In RREF, $b \notin \text{Col}(A)$ manifests as a **contradictory pivot row** $[0\; 0\; \dots\; 0 \mid 1]$ (meaning $0 = 1$).

### Derivation 3: Structure of the Solution Set $x = x_p + x_h$
Suppose $x_p$ is one fixed solution ($Ax_p = b$) and $x$ is *any* solution ($Ax = b$).
Subtracting the two equations using linearity of matrix multiplication:
$$A(x - x_p) = Ax - Ax_p = b - b = 0 \implies x - x_p \in \text{Null}(A)$$
Setting $x_h = x - x_p \in \text{Null}(A)$, we get $x = x_p + x_h$.
Conversely, for any $x_h \in \text{Null}(A)$, $A(x_p + x_h) = Ax_p + Ax_h = b + 0 = b$.
Hence the solution set is **uniquely** a single point iff $\text{Null}(A) = \{0\}$ (i.e., $n - r = 0$).

---

## E. Worked Examples

### Example 1 (Beginner): Unique Solution via Gaussian Elimination
Solve:
$$x + y + z = 6, \quad 2x - y + z = 3, \quad x + 2y - z = 2$$

**Solution:**
Form $[A \mid b]$:
$$\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 2 & -1 & 1 & 3 \\ 1 & 2 & -1 & 2 \end{array}\right]$$
1. $R_2 \leftarrow R_2 - 2R_1$, $R_3 \leftarrow R_3 - R_1$:
   $$\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & -3 & -1 & -9 \\ 0 & 1 & -2 & -4 \end{array}\right]$$
2. Swap $R_2 \leftrightarrow R_3$ (avoid fractions!):
   $$\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -2 & -4 \\ 0 & -3 & -1 & -9 \end{array}\right]$$
3. $R_3 \leftarrow R_3 + 3R_2$:
   $$\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -2 & -4 \\ 0 & 0 & -7 & -21 \end{array}\right]$$
Back-substitution:
- $-7z = -21 \implies z = 3$.
- $y - 2(3) = -4 \implies y = 2$.
- $x + 2 + 3 = 6 \implies x = 1$.
Unique solution: $(x, y, z) = (1, 2, 3)$.

### Example 2 (Intermediate): Infinitely Many Solutions ($x_p + x_h$)
Find the complete solution to:
$$\begin{bmatrix} 1 & 2 & -1 & 3 \\ 2 & 4 & -1 & 5 \\ 1 & 2 & 0 & 2 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} = \begin{bmatrix} 4 \\ 7 \\ 3 \end{bmatrix}$$

**Solution:**
1. $R_2 \leftarrow R_2 - 2R_1$, $R_3 \leftarrow R_3 - R_1$:
   $$\left[\begin{array}{cccc|c} 1 & 2 & -1 & 3 & 4 \\ 0 & 0 & 1 & -1 & -1 \\ 0 & 0 & 1 & -1 & -1 \end{array}\right]$$
2. $R_3 \leftarrow R_3 - R_2$, then eliminate above pivot 2 ($R_1 \leftarrow R_1 + R_2$) to get RREF:
   $$\left[\begin{array}{cccc|c} 1 & 2 & 0 & 2 & 3 \\ 0 & 0 & 1 & -1 & -1 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right]$$
- Pivot variables: $x_1, x_3$ ($r = 2$). Free variables: $x_2 = s, \; x_4 = t$ ($4 - 2 = 2$ free parameters).
- Express pivots in terms of free variables:
  $x_3 = -1 + t$, and $x_1 = 3 - 2s - 2t$.
- Vector form ($x = x_p + x_h$):
  $$x = \begin{bmatrix} 3 \\ 0 \\ -1 \\ 0 \end{bmatrix} + s \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix} + t \begin{bmatrix} -2 \\ 0 \\ 1 \\ 1 \end{bmatrix}, \quad s, t \in \mathbb{R}$$

### Example 3 (GATE-Level — CS): Parameter Classification
Find all values of $k$ and $m$ for which the system
$$x + y + z = 3, \quad x + 2y + 2z = 5, \quad x + 2y + kz = m$$
has (i) no solution, (ii) a unique solution, (iii) infinitely many solutions.

**Solution:**
Row-reduce the augmented matrix ($R_2 \leftarrow R_2 - R_1$, $R_3 \leftarrow R_3 - R_1$):
$$\left[\begin{array}{ccc|c} 1 & 1 & 1 & 3 \\ 0 & 1 & 1 & 2 \\ 0 & 1 & k-1 & m-3 \end{array}\right] \xrightarrow{R_3 \leftarrow R_3 - R_2} \left[\begin{array}{ccc|c} 1 & 1 & 1 & 3 \\ 0 & 1 & 1 & 2 \\ 0 & 0 & k-2 & m-5 \end{array}\right]$$
- **Case (ii) Unique solution**: Pivot in col 3 exists $\iff k - 2 \neq 0 \iff k \neq 2$ (for *any* $m \in \mathbb{R}$).
- **Case (i) No solution**: $k - 2 = 0$ AND $m - 5 \neq 0 \iff k = 2, \; m \neq 5$ (gives $0 = m - 5 \neq 0$).
- **Case (iii) Infinitely many solutions**: $k - 2 = 0$ AND $m - 5 = 0 \iff k = 2, \; m = 5$ (gives $0 = 0$, rank $= 2 < 3$).

### Example 4 (GATE-Level — DA): Least-Squares Solution for Inconsistent System
Find the least-squares solution $\hat{x} = [c, d]^T$ to the inconsistent system $x_1 + x_2 = 1$, $x_1 + 2x_2 = 2$, $x_1 + 3x_2 = 2$ (fitting $y = c + dt$ to points $(1,1), (2,2), (3,2)$).

**Solution:**
Here $A = \begin{bmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix}$, $b = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}$.
1. $A^T A = \begin{bmatrix} 3 & 6 \\ 6 & 14 \end{bmatrix}$, $A^T b = \begin{bmatrix} 5 \\ 11 \end{bmatrix}$.
2. Solve $A^T A \hat{x} = A^T b$: $\det(A^T A) = 42 - 36 = 6$.
   $$\hat{x} = \frac{1}{6} \begin{bmatrix} 14 & -6 \\ -6 & 3 \end{bmatrix} \begin{bmatrix} 5 \\ 11 \end{bmatrix} = \frac{1}{6} \begin{bmatrix} 70 - 66 \\ -30 + 33 \end{bmatrix} = \begin{bmatrix} 2/3 \\ 1/2 \end{bmatrix}$$
Residual $e = b - A\hat{x} = [1 - 7/6,\; 2 - 5/3,\; 2 - 13/6]^T = [-1/6,\; 1/3,\; -1/6]^T$. Check: $A^T e = [0, 0]^T$!

---

## F. GATE Problem-Solving Strategies

1. **Square System Parameter Questions**:
   - Step 1: Compute $\det(A)$ first! If $\det(A) \neq 0$, the system ALWAYS has a **unique solution** regardless of $b$.
   - Step 2: Set $\det(A) = 0$ to find the critical parameter values, then plug those values into $[A \mid b]$ and row-reduce to separate **no solution** from **infinitely many**.
2. **Homogeneous $Ax = 0$ Non-Trivial Solution**:
   - For $n \times n$ matrix $A$, non-trivial solution exists $\iff \det(A) = 0$.
   - Number of linearly independent solutions = **nullity** $= n - \text{rank}(A)$.
3. **Comparing Two Systems**:
   - If $Ax = b_1$ has a unique solution, then $A$ has full column rank ($r = n$). Therefore, for *any* other $b_2$, $Ax = b_2$ can NEVER have infinitely many solutions (it has either a unique solution or no solution, and if $A$ is square, it ALWAYS has a unique solution!).
4. **Gaussian Elimination Pivot Trap**:
   - Never divide by a variable expression (like $k - 2$) without first checking the case $k - 2 = 0$ separately!

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Suppose $A$ is a $4 \times 3$ matrix and $Ax = b$ has a unique solution for some $b \in \mathbb{R}^4$. Which of the following MUST be true for a different vector $c \in \mathbb{R}^4$?
(A) $Ax = c$ also has a unique solution
(B) $Ax = c$ has infinitely many solutions
(C) $Ax = c$ has either a unique solution or no solution
(D) $\text{rank}(A) = 4$

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answer: (C)**

Since $Ax = b$ has a unique solution, $r = \text{rank}(A) = n = 3$ (no free variables). For any other $c \in \mathbb{R}^4$, either $c \in \text{Col}(A)$ (unique solution, since $\text{Null}(A) = \{0\}$) or $c \notin \text{Col}(A)$ (no solution).
- **Why (A) is wrong**: $A$ is $4 \times 3$, so $\text{Col}(A)$ is only a 3D subspace of $\mathbb{R}^4$; $c$ might not lie in $\text{Col}(A)$.
- **Why (B) is wrong**: Infinitely many solutions require $r < n = 3$, which is false.
- **Why (D) is wrong**: $\text{rank}(A) \le \min(4, 3) = 3$.
</details>

### Q2. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Consider the homogeneous system $Ax = 0$ where $A \in \mathbb{R}^{5 \times 7}$ has $\text{rank}(A) = 4$. Which of the following statements are TRUE?
(A) The solution space is a subspace of $\mathbb{R}^7$ of dimension $3$
(B) The system $Ax = b$ is consistent for every $b \in \mathbb{R}^5$
(C) Any $4$ linearly independent solutions of $Ax = 0$ form a linearly dependent set
(D) $A^T y = 0$ has a $1$-dimensional solution space in $\mathbb{R}^5$

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answers: (A), (C), (D)**

- **(A) True**: $\dim(\text{Null}(A)) = n - r = 7 - 4 = 3$, and $\text{Null}(A) \subseteq \mathbb{R}^7$.
- **(B) False**: Since $\text{rank}(A) = 4 < 5$, $\text{Col}(A) \neq \mathbb{R}^5$, so there exist $b \in \mathbb{R}^5$ with no solution.
- **(C) True**: Any $4$ vectors in a $3$-dimensional space MUST be linearly dependent!
- **(D) True**: $\dim(\text{Null}(A^T)) = m - r = 5 - 4 = 1$.
</details>

### Q3. [ORIGINAL PRACTICE — NAT, 2 Marks]
For the system
$$x + 2y + 3z = 4, \quad 2x + 5y + 8z = 10, \quad x + 3y + \alpha z = \beta$$
if the system has **infinitely many solutions**, what is the value of $\alpha + \beta$?

<details>
<summary>Solution</summary>

**Correct Answer: $11$**

Row-reduce: $R_2 \leftarrow R_2 - 2R_1$, $R_3 \leftarrow R_3 - R_1$:
$$\left[\begin{array}{ccc|c} 1 & 2 & 3 & 4 \\ 0 & 1 & 2 & 2 \\ 0 & 1 & \alpha - 3 & \beta - 4 \end{array}\right] \xrightarrow{R_3 \leftarrow R_3 - R_2} \left[\begin{array}{ccc|c} 1 & 2 & 3 & 4 \\ 0 & 1 & 2 & 2 \\ 0 & 0 & \alpha - 5 & \beta - 6 \end{array}\right]$$
For infinitely many solutions, row 3 must be all zeros: $\alpha - 5 = 0 \implies \alpha = 5$ and $\beta - 6 = 0 \implies \beta = 6$.
Thus, $\alpha + \beta = 5 + 6 = 11$.
</details>

### Q4. [ORIGINAL PRACTICE — MCQ, 2 Marks]
Suppose $x_1 = [1, 2, 0]^T$ and $x_2 = [2, 1, 1]^T$ are two distinct solutions to $Ax = b$ ($b \neq 0$). Which of the following MUST also be a solution to $Ax = b$?
(A) $x_1 + x_2$
(B) $x_1 - x_2$
(C) $3x_1 - 2x_2$
(D) $2x_1 + x_2$

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answer: (C) $3x_1 - 2x_2$**

An affine combination $\alpha x_1 + \beta x_2$ satisfies $A(\alpha x_1 + \beta x_2) = (\alpha + \beta)b = b$ (for general $b \neq 0$) iff **$\alpha + \beta = 1$**.
Only $3 + (-2) = 1$!
- **Why (A) is wrong**: $A(x_1 + x_2) = 2b \neq b$ (unless $b=0$).
- **Why (B) is wrong**: $A(x_1 - x_2) = 0$ (this is in $\text{Null}(A)$, not a solution to $Ax = b$).
- **Why (D) is wrong**: $A(2x_1 + x_2) = 3b \neq b$.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q49` | CS 2024 | MSQ (2M) | Null Space of Homogeneous Linear System Ax=0 | `A` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q23` | CS 2025 | MSQ (1M) | Consistency of 2x2 Linear System with Parameter k | `A;D` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q20` | CS 2026 | MSQ (1M) | Null Space Vector Implications for Matrix Determinant | `B;D` | `PYQ_DATABASE/CS/CS_2026.md` |
| `DA-2025-Q12` | DA 2025 | MCQ (1M) | Gaussian Elimination Complexity on Upper Triangular Matrix | `B` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q13` | DA 2025 | MCQ (1M) | Row-Stochastic Matrix Eigenvalues & Nullspace | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Rouché–Capelli**:
  - $\text{rank}(A) < \text{rank}([A \mid b]) \implies$ No solution.
  - $\text{rank}(A) = \text{rank}([A \mid b]) = n \implies$ Unique solution.
  - $\text{rank}(A) = \text{rank}([A \mid b]) < n \implies$ Infinitely many solutions ($n - r$ free variables).
- **Homogeneous $Ax = 0$**: Non-trivial solutions $\iff \text{rank}(A) < n$ (for square $A$: $\det(A) = 0$).
- **Solution Space**: $x = x_p + x_h$, $\dim(\text{Null}(A)) = n - \text{rank}(A)$ (Rank-Nullity).
- **Complexity**: Gaussian Elimination is $O(n^3)$; Back-substitution is $O(n^2)$; Cramer's rule is $O(n!)$ (avoid for $n > 3$).
- **Least Squares (DA)**: $A^T A \hat{x} = A^T b$.

### Quick Recall Questions
1. *Can a system with 3 equations and 4 unknowns have a unique solution?* **No!** Since $r \le 3 < 4 = n$, there is always at least $1$ free variable (either 0 or $\infty$ solutions).
2. *Is REF unique?* **No**, but **RREF is unique**.
3. *What is the sum of coefficients in any affine combination of two solutions of $Ax = b$?* **$1$**.

---

## J. Mastery Test (15 Minutes | Max Marks: 8)
*Marking: +1 for 1-mark Qs, +2 for 2-mark Qs; $-1/3$ (1-mark MCQ) or $-2/3$ (2-mark MCQ) negative marking; 0 for MSQ/NAT. Mastery target: $\ge 6.5 / 8$ without notes.*

1. **[1 Mark, NAT]** A homogeneous system $Ax = 0$ has $6$ equations and $8$ unknowns, and $\text{rank}(A) = 5$. What is the maximum number of linearly independent solutions?
2. **[1 Mark, MCQ]** Which elementary row operation changes the determinant of $A$?
   (A) $R_2 \leftarrow R_2 - 5R_1$  (B) $R_1 \leftrightarrow R_3$  (C) Adding a linear combination of $R_1, R_2$ to $R_3$  (D) None of these
3. **[2 Marks, MCQ]** For what value of $k$ does the homogeneous system $(k-1)x + y = 0$, $2x + (k-2)y = 0$ have a non-trivial solution?
   (A) $k = 0$ or $k = 3$  (B) $k = 1$ or $k = 2$  (C) $k = -1$ or $k = 4$  (D) $k = 3$ only
4. **[2 Marks, MSQ]** Let $A$ be a $3 \times 3$ matrix with $\det(A) = 0$. Which of the following are POSSIBLE for $Ax = b$?
   (A) Unique solution  (B) No solution  (C) Infinitely many solutions with 1 free variable  (D) Infinitely many solutions with 2 free variables
5. **[2 Marks, NAT]** Let $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$ and $b = \begin{bmatrix} 1 \\ 3 \\ 4 \end{bmatrix}$. If $\hat{x} = [\hat{x}_1, \hat{x}_2]^T$ is the least-squares solution minimizing $\|Ax - b\|_2$, find $\hat{x}_1 + \hat{x}_2$ (rounded to 2 decimal places).

<details>
<summary>Mastery Test Answer Key & Solutions</summary>

1. **$3$**: $\text{nullity} = n - r = 8 - 5 = 3$.
2. **(B) $R_1 \leftrightarrow R_3$**: Row swap flips the sign of $\det(A)$ ($\times -1$). Row replacement ($R_i \leftarrow R_i + cR_j$) leaves $\det(A)$ unchanged.
3. **(A) $k = 0$ or $k = 3$**: $\det \begin{bmatrix} k-1 & 1 \\ 2 & k-2 \end{bmatrix} = (k-1)(k-2) - 2 = k^2 - 3k = k(k-3) = 0 \implies k = 0, 3$.
4. **(B), (C), (D)**: Since $\det(A) = 0$, $\text{rank}(A) \in \{0, 1, 2\}$. Unique solution ($r=3$) is impossible. If $r=2$, 1 free variable; if $r=1$, 2 free variables; if $b \notin \text{Col}(A)$, no solution.
5. **$2.67$** (exact $8/3$): $A^T A = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix}$, $A^T b = \begin{bmatrix} 8 \\ 11 \end{bmatrix}$. $\hat{x} = \frac{1}{6}\begin{bmatrix} 5 & -3 \\ -3 & 3 \end{bmatrix}\begin{bmatrix} 8 \\ 11 \end{bmatrix} = \frac{1}{6}\begin{bmatrix} 7 \\ 9 \end{bmatrix} = \begin{bmatrix} 7/6 \\ 3/2 \end{bmatrix}$. Sum $= 7/6 + 9/6 = 16/6 = 8/3 \approx 2.67$.
</details>
