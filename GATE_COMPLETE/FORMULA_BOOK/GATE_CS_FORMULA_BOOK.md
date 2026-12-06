# GATE CS Complete Formula Book (Exam-Ready Reference)

> **Scope**: All 10 GATE Computer Science & Information Technology (CS) sections, with **exact validity conditions, assumptions, and units** for every formula.
> **Cross-links**: Mapped to modules in [`../SHARED_CONCEPTS/`](../SHARED_CONCEPTS/), [`../GATE_CS/`](../GATE_CS/), and paired with [`../REVISION_NOTES/GATE_CS_HIGH_YIELD_REVISION.md`](../REVISION_NOTES/GATE_CS_HIGH_YIELD_REVISION.md).

---

## Table of Contents
1. [Section 1: Engineering Mathematics](#section-1-engineering-mathematics)
   - [1.1 Discrete Mathematics](#11-discrete-mathematics)
   - [1.2 Linear Algebra](#12-linear-algebra)
   - [1.3 Calculus](#13-calculus)
   - [1.4 Probability & Statistics](#14-probability--statistics)
2. [Section 2: Digital Logic](#section-2-digital-logic)
3. [Section 3: Computer Organization and Architecture (COA)](#section-3-computer-organization-and-architecture-coa)
4. [Section 4: Programming and Data Structures](#section-4-programming-and-data-structures)
5. [Section 5: Algorithms](#section-5-algorithms)
6. [Section 6: Theory of Computation (TOC)](#section-6-theory-of-computation-toc)
7. [Section 7: Compiler Design](#section-7-compiler-design)
8. [Section 8: Operating Systems (OS)](#section-8-operating-systems-os)
9. [Section 9: Databases (DBMS)](#section-9-databases-dbms)
10. [Section 10: Computer Networks (CN)](#section-10-computer-networks-cn)

---

## Section 1: Engineering Mathematics

### 1.1 Discrete Mathematics
> *Cross-reference*: [`../GATE_CS/Theory_of_Computation/`](../GATE_CS/Theory_of_Computation/) (sets/graphs/logic foundations).

#### Propositional & First-Order Logic
| Concept / Formula | Expression | Validity Conditions / Notes |
|---|---|---|
| Implication equivalence | $p \to q \equiv \neg p \lor q$ | Classical two-valued logic |
| Contrapositive | $p \to q \equiv \neg q \to \neg p$ | Always equivalent; converse ($q \to p$) and inverse ($\neg p \to \neg q$) are **not** |
| Biconditional | $p \leftrightarrow q \equiv (p \to q) \land (q \to p) \equiv (p \land q) \lor (\neg p \land \neg q)$ | True iff $p, q$ have identical truth values |
| De Morgan's Laws | $\neg(p \land q) \equiv \neg p \lor \neg q$; $\neg(p \lor q) \equiv \neg p \land \neg q$ | Extends to finite conjunctions/disjunctions |
| Quantifier Negation | $\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)$; $\neg \exists x\, P(x) \equiv \forall x\, \neg P(x)$ | Non-empty domain of discourse $D$ |
| Quantifier Distribution | $\forall x (P(x) \land Q(x)) \equiv \forall x P(x) \land \forall x Q(x)$ | **Does NOT** distribute $\forall$ over $\lor$ or $\exists$ over $\land$ |
| Number of Boolean functions | $2^{2^n}$ | Over $n$ Boolean variables ($n \ge 0$) |

#### Sets, Relations, Functions & Combinatorics
| Concept / Formula | Expression | Validity Conditions / Units |
|---|---|---|
| Inclusion-Exclusion (2 sets) | $|A \cup B| = |A| + |B| - |A \cap B|$ | Finite sets |
| Inclusion-Exclusion ($n$ sets) | $\left|\bigcup_{i=1}^n A_i\right| = \sum |A_i| - \sum_{i<j}|A_i \cap A_j| + \dots + (-1)^{n-1}|A_1 \cap \dots \cap A_n|$ | Finite sets |
| Relations on set $A$ ($|A|=n$) | Total: $2^{n^2}$; Reflexive: $2^{n^2-n}$; Irreflexive: $2^{n^2-n}$; Symmetric: $2^{n(n+1)/2}$; Antisymmetric: $2^n \cdot 3^{n(n-1)/2}$; Asymmetric: $3^{n(n-1)/2}$ | $n \ge 0$; asymmetric = irreflexive + antisymmetric |
| Equivalence Relations on $n$ elements | Bell number $B_n = \sum_{k=0}^n S(n,k)$, where $B_0=1, B_1=1, B_2=2, B_3=5, B_4=15, B_5=52$ | Bijection with partitions of $n$-element set |
| Stirling Numbers (2nd kind) | $S(n,k) = \frac{1}{k!} \sum_{j=0}^k (-1)^{k-j} \binom{k}{j} j^n$ | Number of ways to partition $n$ distinct items into $k$ non-empty unlabeled boxes ($1 \le k \le n$) |
| Surjective Functions ($|A|=m, |B|=n$) | $n! \cdot S(m,n) = \sum_{j=0}^n (-1)^{n-j} \binom{n}{j} j^m$ | $m \ge n \ge 1$; $0$ if $m < n$ |
| Derangements ($D_n$) | $D_n = n! \sum_{i=0}^n \frac{(-1)^i}{i!} \approx \left\lfloor \frac{n!}{e} + \frac{1}{2} \right\rfloor$ | Permutations with **no** fixed points ($n \ge 1$); $D_0=1, D_1=0, D_2=1, D_3=2, D_4=9$ |
| Catalan Numbers ($C_n$) | $C_n = \frac{1}{n+1}\binom{2n}{n}$ | Counts valid $n$-pair parentheses, full binary trees with $n+1$ leaves, unlabeled BSTs with $n$ nodes |
| Stars & Bars (weak compositions) | $\binom{n + r - 1}{r - 1}$ | Non-negative integer solutions to $x_1 + \dots + x_r = n$ ($n \ge 0, r \ge 1$) |
| Generalized Pigeonhole Principle | At least $\lceil N / k \rceil$ objects in one box | $N$ objects placed into $k$ boxes ($k \ge 1$) |

#### Graph Theory & Group Theory
| Concept / Formula | Expression | Validity Conditions / Units |
|---|---|---|
| Handshaking Lemma | $\sum_{v \in V} \deg(v) = 2|E|$ | Any finite undirected graph (loops contribute $2$ to $\deg(v)$) |
| Directed Graph Degree Sum | $\sum_{v \in V} \deg^+(v) = \sum_{v \in V} \deg^-(v) = |E|$ | Any finite directed graph |
| Euler's Planar Formula | $v - e + f = 2$ (connected); $v - e + f = c + 1$ ($c$ components) | Connected planar graph embedded in plane without edge crossings; $f$ includes outer face |
| Planar Edge Bounds | $e \le 3v - 6$ (general); $e \le 2v - 4$ (triangle-free / bipartite) | Simple planar graph with $v \ge 3$ |
| Tree Edge Count | $|E| = |V| - 1$ (forest with $k$ components: $|E| = |V| - k$) | Finite acyclic connected graph ($|V| \ge 1$) |
| Cayley's Formula | $n^{n-2}$ | Number of labeled spanning trees of $K_n$ ($n \ge 2$) |
| Chromatic Number $\chi(G)$ | $\chi(K_n)=n$; $\chi(C_{2k})=2$; $\chi(C_{2k+1})=3$; $\chi(G) \le \Delta(G) + 1$ | Brooks' Theorem: $\chi(G) \le \Delta(G)$ if connected and neither $K_n$ nor odd cycle |
| Eulerian Circuit / Path | Circuit iff connected & all degrees even; Path iff connected & $0$ or $2$ odd-degree vertices | Undirected graph (ignoring isolated vertices) |
| Dirac's Theorem (Hamiltonian) | $\deg(v) \ge n/2$ for all $v \in V$ | Simple graph with $n \ge 3$ (sufficient, not necessary) |
| Lagrange's Theorem | $|H|$ divides $|G|$; $\text{ord}(a)$ divides $|G|$ | Finite group $G$, subgroup $H \le G$, $a \in G$ |
| Cyclic Group Generators | $\phi(n) = n \prod_{p \mid n} \left(1 - \frac{1}{p}\right)$ | Number of generators of cyclic group $\mathbb{Z}_n$ ($n \ge 1$) |

---

### 1.2 Linear Algebra
> *Cross-reference*: [`../SHARED_CONCEPTS/Linear_Algebra/01_Matrices_Determinants_Rank.md`](../SHARED_CONCEPTS/Linear_Algebra/01_Matrices_Determinants_Rank.md), [`02_Systems_of_Linear_Equations.md`](../SHARED_CONCEPTS/Linear_Algebra/02_Systems_of_Linear_Equations.md), [`03_Eigenvalues_and_Eigenvectors.md`](../SHARED_CONCEPTS/Linear_Algebra/03_Eigenvalues_and_Eigenvectors.md), [`04_Matrix_Decompositions_LU_SVD.md`](../SHARED_CONCEPTS/Linear_Algebra/04_Matrix_Decompositions_LU_SVD.md).

| Concept / Formula | Expression | Validity Conditions / Notes |
|---|---|---|
| Determinant Scaling | $\det(cA) = c^n \det(A)$ | $A \in \mathbb{R}^{n \times n}$, scalar $c$ |
| Determinant Product & Inverse | $\det(AB) = \det(A)\det(B)$; $\det(A^{-1}) = 1/\det(A)$ | $A, B \in \mathbb{R}^{n \times n}$; inverse requires $\det(A) \ne 0$ |
| Rank Bounds | $\text{rank}(AB) \le \min(\text{rank}(A), \text{rank}(B))$; $\text{rank}(A+B) \le \text{rank}(A)+\text{rank}(B)$ | Compatible dimensions |
| Rank-Nullity Theorem | $\text{rank}(A) + \text{nullity}(A) = n$ | $A \in \mathbb{R}^{m \times n}$ ($n$ = number of columns) |
| Rouché–Capelli Theorem | $Ax=b$ is consistent iff $\text{rank}(A) = \text{rank}([A \mid b]) = r$. Unique iff $r = n$; infinite iff $r < n$ | $A \in \mathbb{R}^{m \times n}$, $b \in \mathbb{R}^m$ |
| Homogeneous System $Ax=0$ | Non-trivial solutions exist iff $\text{rank}(A) < n$ (for square $A$: iff $\det(A)=0$) | Always consistent ($x=0$ is trivial solution) |
| Characteristic Equation | $\det(A - \lambda I) = 0$ | $A \in \mathbb{R}^{n \times n}$ |
| Trace & Determinant via Eigenvalues | $\text{tr}(A) = \sum_{i=1}^n \lambda_i$; $\det(A) = \prod_{i=1}^n \lambda_i$ | Counting algebraic multiplicity over $\mathbb{C}$ |
| Eigenvalues of $f(A)$ | If $Ax = \lambda x$, then $A^k x = \lambda^k x$, $A^{-1}x = \lambda^{-1}x$ ($\lambda \ne 0$), $(A+cI)x = (\lambda+c)x$ | $A$ square; $A^{-1}$ requires $\det(A) \ne 0$ |
| Cayley–Hamilton Theorem | $p(A) = 0$ where $p(\lambda) = \det(A - \lambda I)$ | Every square matrix over $\mathbb{R}$ or $\mathbb{C}$ |
| Symmetric / Hermitian Matrices | Eigenvalues are **real**; eigenvectors for distinct $\lambda$ are **orthogonal** | $A = A^T$ (real) or $A = A^*$ (complex) |
| Orthogonal Matrix | $Q^T Q = Q Q^T = I \implies Q^{-1} = Q^T$, $|\det(Q)| = 1$, $|\lambda_i| = 1$ | Real square matrix |
| LU Decomposition | $A = LU$ exists without row swaps iff all leading principal minors $\Delta_1, \dots, \Delta_{n-1} \ne 0$ | $A$ square; $PA = LU$ always exists |

---

### 1.3 Calculus
> *Cross-reference*: [`../SHARED_CONCEPTS/Calculus/01_Limits_Continuity_Differentiability.md`](../SHARED_CONCEPTS/Calculus/01_Limits_Continuity_Differentiability.md), [`02_Mean_Value_Theorem_and_Taylor_Series.md`](../SHARED_CONCEPTS/Calculus/02_Mean_Value_Theorem_and_Taylor_Series.md), [`03_Maxima_Minima_and_Optimization.md`](../SHARED_CONCEPTS/Calculus/03_Maxima_Minima_and_Optimization.md).

| Concept / Formula | Expression | Validity Conditions / Notes |
|---|---|---|
| Standard Limits | $\lim_{x\to 0}\frac{\sin x}{x}=1$; $\lim_{x\to 0}\frac{e^x-1}{x}=1$; $\lim_{x\to\infty}\left(1+\frac{a}{x}\right)^x = e^a$ | $x$ in **radians** for trig limits |
| L'Hôpital's Rule | $\lim_{x\to c}\frac{f(x)}{g(x)} = \lim_{x\to c}\frac{f'(x)}{g'(x)}$ | Indeterminate form $0/0$ or $\infty/\infty$; $f,g$ differentiable near $c$, $g'(x)\ne 0$, RHS limit exists |
| Rolle's Theorem | $\exists c \in (a,b)$ such that $f'(c) = 0$ | $f$ continuous on $[a,b]$, differentiable on $(a,b)$, $f(a)=f(b)$ |
| Lagrange's MVT | $\exists c \in (a,b)$ such that $f'(c) = \frac{f(b)-f(a)}{b-a}$ | $f$ continuous on $[a,b]$, differentiable on $(a,b)$ |
| Taylor's Series (around $a$) | $f(x) = \sum_{k=0}^n \frac{f^{(k)}(a)}{k!}(x-a)^k + \frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}$ | $f \in C^{n+1}$ between $a$ and $x$; $\xi$ strictly between $a$ and $x$ |
| 2nd Derivative Test (1D) | $f'(c)=0$: $f''(c)>0 \implies$ local min; $f''(c)<0 \implies$ local max | $f''$ exists at $c$; $f''(c)=0$ is inconclusive |
| Leibniz Integral Rule | $\frac{d}{dx}\int_{u(x)}^{v(x)} f(t)\,dt = f(v(x))v'(x) - f(u(x))u'(x)$ | $f$ continuous; $u, v$ differentiable |

---

### 1.4 Probability & Statistics
> *Cross-reference*: [`../SHARED_CONCEPTS/Probability_and_Statistics/01_Probability_Axioms_and_Bayes.md`](../SHARED_CONCEPTS/Probability_and_Statistics/01_Probability_Axioms_and_Bayes.md), [`02_Random_Variables_and_Expectation.md`](../SHARED_CONCEPTS/Probability_and_Statistics/02_Random_Variables_and_Expectation.md), [`03_Standard_Distributions.md`](../SHARED_CONCEPTS/Probability_and_Statistics/03_Standard_Distributions.md).

| Concept / Formula | Expression | Validity Conditions / Notes |
|---|---|---|
| Conditional Probability | $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ | $P(B) > 0$ |
| Bayes' Theorem | $P(B_i \mid A) = \frac{P(A \mid B_i)P(B_i)}{\sum_{j=1}^n P(A \mid B_j)P(B_j)}$ | $\{B_j\}$ partitions sample space $\Omega$, $P(A)>0$ |
| Expectation & Variance | $E[aX+b] = aE[X]+b$; $\text{Var}(X) = E[X^2] - (E[X])^2$; $\text{Var}(aX+b) = a^2\text{Var}(X)$ | Finite first/second moments |
| Sum of Variances | $\text{Var}(X+Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X,Y)$ | $\text{Cov}(X,Y) = E[XY] - E[X]E[Y]$ ($=0$ if independent) |
| Markov's Inequality | $P(X \ge a) \le \frac{E[X]}{a}$ | $X \ge 0$ a.s., $a > 0$ |
| Chebyshev's Inequality | $P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$ | Finite $\mu, \sigma > 0$, $k > 0$ |
| Binomial $B(n,p)$ | $P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}$; $\mu = np$, $\sigma^2 = np(1-p)$ | $n$ independent Bernoulli($p$) trials, $k \in \{0,\dots,n\}$ |
| Poisson $\text{Pois}(\lambda)$ | $P(X=k)=\frac{e^{-\lambda}\lambda^k}{k!}$; $\mu = \lambda$, $\sigma^2 = \lambda$ | $\lambda > 0$, $k \in \{0,1,2,\dots\}$ |
| Geometric $\text{Geom}(p)$ | $P(X=k)=(1-p)^{k-1}p$; $\mu = 1/p$, $\sigma^2 = (1-p)/p^2$ | $k \in \{1,2,\dots\}$ (trial of 1st success); memoryless |
| Uniform $U(a,b)$ (Cont.) | $f(x)=\frac{1}{b-a}$; $\mu = \frac{a+b}{2}$, $\sigma^2 = \frac{(b-a)^2}{12}$ | $a \le x \le b$ ($a < b$) |
| Exponential $\text{Exp}(\lambda)$ | $f(x)=\lambda e^{-\lambda x}$; $F(x)=1-e^{-\lambda x}$; $\mu = 1/\lambda$, $\sigma^2 = 1/\lambda^2$ | $x \ge 0$, $\lambda > 0$; memoryless: $P(X > s+t \mid X > s) = P(X > t)$ |
| Normal $N(\mu, \sigma^2)$ | $Z = \frac{X-\mu}{\sigma} \sim N(0,1)$; $P(|X-\mu|\le \sigma)\approx 0.6827$, $2\sigma\approx 0.9545$, $3\sigma\approx 0.9973$ | $\sigma > 0$, $x \in \mathbb{R}$ |

---

## Section 2: Digital Logic
> *Cross-reference*: [`../GATE_CS/Digital_Logic/01_Boolean_Algebra_and_Minimization.md`](../GATE_CS/Digital_Logic/01_Boolean_Algebra_and_Minimization.md), [`02_Combinational_Circuits.md`](../GATE_CS/Digital_Logic/02_Combinational_Circuits.md), [`03_Sequential_Circuits.md`](../GATE_CS/Digital_Logic/03_Sequential_Circuits.md), [`04_Number_Representation_and_Arithmetic.md`](../GATE_CS/Digital_Logic/04_Number_Representation_and_Arithmetic.md).

| Concept / Formula | Expression | Validity Conditions / Units |
|---|---|---|
| Consensus Theorem | $XY + X'Z + YZ = XY + X'Z$ | Boolean algebra |
| Self-Dual Functions | Number of self-dual functions of $n$ vars $= 2^{2^{n-1}}$ | $f(x_1,\dots,x_n) = \overline{f(\bar{x}_1,\dots,\bar{x}_n)}$ ($n \ge 1$) |
| Minimum 2-input NAND/NOR counts | NOT: 1; AND: 2 (NAND) / 3 (NOR); OR: 3 (NAND) / 2 (NOR); XOR: 4 (NAND) / 5 (NOR) | Using 2-input gates only |
| Ripple-Carry Adder Delay | $t_{RCA} = n \cdot t_{FA}$ (or $(2n) \cdot t_{gate}$ for $n$-bit carry) | $n$-bit addition; sequential carry propagation (seconds) |
| Carry-Lookahead Adder (CLA) | $G_i = A_i B_i$, $P_i = A_i \oplus B_i$, $C_{i+1} = G_i + P_i C_i$ | $O(1)$ carry levels (2-level SOP per carry bit), $O(n^2)$ gates |
| Flip-Flop Characteristic Eqns | D: $Q^+ = D$; T: $Q^+ = T \oplus Q$; SR: $Q^+ = S + R'Q$ ($SR=0$); JK: $Q^+ = JQ' + K'Q$ | Valid on active clock edge |
| Max Clock Frequency | $T_{clk} \ge t_{c-q} + t_{comb,max} + t_{setup} - t_{skew}$; $f_{max} = 1/T_{clk,min}$ | $t_{skew} = t_{clk,dest} - t_{clk,src}$ (seconds, Hz) |
| Hold Time Constraint | $t_{c-q,min} + t_{comb,min} \ge t_{hold} + t_{skew}$ | Prevents race-through on same clock edge (seconds) |
| Mod-$N$ Counter Flip-Flops | $k = \lceil \log_2 N \rceil$ flip-flops; unused states $= 2^k - N$ | $N \ge 2$ |
| Ripple Counter Frequency | $f_{out} = f_{clk} / 2^k$ (after $k$ stages); $T_{clk} \ge k \cdot t_{pd,FF}$ | $k$-bit asynchronous ripple counter (Hz, seconds) |
| 2's Complement Range ($n$-bit) | $[-2^{n-1},\; 2^{n-1} - 1]$ | Signed $n$-bit integer ($n \ge 1$); unique zero |
| 2's Complement Overflow | $\text{Overflow} = C_{in,MSB} \oplus C_{out,MSB}$ | Signed addition of two $n$-bit numbers |
| IEEE 754 Single Precision (32-bit) | $(-1)^S \times (1.M)_2 \times 2^{E - 127}$ | $1$ sign, $8$ exp (bias $127$), $23$ mantissa; $E \in [1,254]$ normal |
| IEEE 754 Double Precision (64-bit) | $(-1)^S \times (1.M)_2 \times 2^{E - 1023}$ | $1$ sign, $11$ exp (bias $1023$), $52$ mantissa; $E \in [1,2046]$ normal |

---

## Section 3: Computer Organization and Architecture (COA)
> *Cross-reference*: [`../GATE_CS/COA/01_Instruction_Set_and_Addressing_Modes.md`](../GATE_CS/COA/01_Instruction_Set_and_Addressing_Modes.md), [`02_ALU_and_Control_Unit.md`](../GATE_CS/COA/02_ALU_and_Control_Unit.md), [`03_Memory_Hierarchy_and_Cache.md`](../GATE_CS/COA/03_Memory_Hierarchy_and_Cache.md), [`04_IO_Interface_and_Pipelining.md`](../GATE_CS/COA/04_IO_Interface_and_Pipelining.md).

| Concept / Formula | Expression | Validity Conditions / Units |
|---|---|---|
| CPU Execution Time | $T_{CPU} = IC \times CPI \times T_{clk} = \frac{IC \times CPI}{f_{clk}}$ | $IC$: instruction count; $T_{clk}$ in sec, $f_{clk}$ in Hz |
| Amdahl's Law | $S_{overall} = \frac{1}{(1 - f) + f / S_{enhanced}}$ | $f \in [0,1]$ is fraction of original time enhanced |
| Cache Address Split | $\text{Physical Addr Bits } A = \text{Tag} + \text{Index} + \text{Block Offset}$ | Byte-addressable memory of size $2^A$ bytes |
| Block Offset & Index Bits | $\text{Offset} = \log_2(\text{Block Size in bytes})$; $\text{Index} = \log_2(\text{Number of Sets})$ | Number of sets $= \frac{\text{Cache Size}}{\text{Block Size} \times \text{Associativity } k}$ |
| Tag Directory Size | $\text{Total Sets} \times k \times (\text{Tag bits} + \text{Valid} + \text{Dirty} + \text{Replacement bits})$ | Bits; Dirty bit only in write-back caches |
| Average Memory Access Time | **Hierarchical**: $T_{avg} = h T_c + (1-h)(T_c + T_m)$ <br> **Simultaneous**: $T_{avg} = h T_c + (1-h) T_m$ | $h \in [0,1]$ hit ratio; $T_c, T_m$ in ns/cycles |
| Ideal Pipeline Speedup | $S = \frac{k \cdot n}{k + n - 1} \xrightarrow{n \to \infty} k$ | $k$ stages, $n$ instructions, equal stage delays, no stalls |
| Non-Ideal Pipeline Cycle Time | $T_{pipe} = \max_i(t_i) + t_{latch}$; $S = \frac{T_{non-pipe}}{T_{pipe} \times (1 + \text{stall cycles/inst})}$ | $t_{latch}$ = inter-stage register delay (ns) |
| Disk Access Time | $T_{access} = T_{seek} + T_{avg\_rot} + T_{transfer}$, where $T_{avg\_rot} = \frac{1}{2 \times \text{RPS}}$ | $T_{transfer} = \frac{\text{Bytes}}{\text{Track Capacity} \times \text{RPS}}$ (seconds) |

---

## Section 4: Programming and Data Structures
> *Cross-reference*: [`../GATE_CS/Programming_and_Data_Structures/`](../GATE_CS/Programming_and_Data_Structures/), [`../SHARED_CONCEPTS/Algorithms_and_DS/`](../SHARED_CONCEPTS/Algorithms_and_DS/).

| Concept / Formula | Expression | Validity Conditions / Notes |
|---|---|---|
| C Pointer Arithmetic | `(char*)p + k` $\to +k$ bytes; `(T*)p + k` $\to +k \cdot \text{sizeof}(T)$ bytes | Valid within same array (or one-past-end) |
| 2D Array Row-Major Address | $\text{Addr}(A[i][j]) = \text{Base} + (i \cdot C + j) \cdot \text{sizeof}(T)$ | $0 \le i < R$, $0 \le j < C$ (0-indexed C array) |
| Circular Queue (size $N$) | Empty: $F == R$; Full: $(R + 1) \bmod N == F$ (capacity $N-1$); Count $= (R - F + N) \bmod N$ | Using one sentinel slot |
| Binary Tree Leaf-Internal Identity | $n_0 = n_2 + 1$ (leaves = degree-2 nodes $+ 1$) | Any non-empty binary tree |
| Binary Tree Height Bounds | Nodes $n$: $h+1 \le n \le 2^{h+1}-1$ (root at height $0$); Leaves $L \le 2^h$ | Height $h \ge 0$ |
| AVL Tree Min Nodes | $N(h) = N(h-1) + N(h-2) + 1$, $N(0)=1, N(1)=2 \implies h < 1.44 \log_2(n+2) - 0.328$ | Root at height $0$ |
| Binary Heap Array Indexing | Parent$(i) = \lfloor (i-1)/2 \rfloor$; Left$(i) = 2i+1$; Right$(i) = 2i+2$ | 0-indexed array; `build_heap` takes $\Theta(n)$ |
| Hashing (Chaining) | Unsuccessful: $\Theta(1 + \alpha)$; Successful: $\Theta(1 + \alpha/2)$ | Load factor $\alpha = n/m$, Simple Uniform Hashing |
| Hashing (Open Addressing, $\alpha < 1$) | Unsuccessful: $\le \frac{1}{1-\alpha}$; Successful: $\le \frac{1}{\alpha}\ln\frac{1}{1-\alpha}$ | Uniform hashing assumption, $\alpha = n/m < 1$ |

---

## Section 5: Algorithms
> *Cross-reference*: [`../GATE_CS/Algorithms/`](../GATE_CS/Algorithms/), [`../SHARED_CONCEPTS/Algorithms_and_DS/`](../SHARED_CONCEPTS/Algorithms_and_DS/).

| Concept / Formula | Expression | Validity Conditions / Notes |
|---|---|---|
| Master Theorem ($T(n) = aT(n/b) + f(n)$) | Let $c_{crit} = \log_b a$. <br>1. $f(n) = O(n^{c_{crit}-\epsilon}) \implies \Theta(n^{c_{crit}})$ <br>2. $f(n) = \Theta(n^{c_{crit}} \log^k n) \implies \Theta(n^{c_{crit}} \log^{k+1} n)$ ($k \ge 0$) <br>3. $f(n) = \Omega(n^{c_{crit}+\epsilon})$ & $af(n/b) \le c f(n)$ ($c<1$) $\implies \Theta(f(n))$ | $a \ge 1, b > 1$, $\epsilon > 0$; Case 3 requires regularity condition |
| Comparison Sort Lower Bound | $\lceil \log_2(n!) \rceil = \Omega(n \log n)$ comparisons | Worst-case / average-case deterministic comparison sort |
| Matrix Chain Multiplication | $m[i,j] = \min_{i \le k < j} (m[i,k] + m[k+1,j] + p_{i-1}p_k p_j)$ | $O(n^3)$ time, $O(n^2)$ space; $n$ matrices |
| Bellman-Ford / Floyd-Warshall | BF: $O(VE)$; FW: $O(V^3)$ | Handles negative edges; fails only if negative-weight cycle reachable |
| Dijkstra (Binary Heap) | $O((V+E)\log V)$ | **Requires non-negative edge weights** ($w(u,v) \ge 0$) |
| Kruskal / Prim (Binary Heap) | Kruskal: $O(E \log E)$; Prim: $O((V+E)\log V)$ | Connected undirected weighted graph |

---

## Section 6: Theory of Computation (TOC)
> *Cross-reference*: [`../GATE_CS/Theory_of_Computation/01_Finite_Automata_and_Regular_Languages.md`](../GATE_CS/Theory_of_Computation/01_Finite_Automata_and_Regular_Languages.md), [`02_CFG_PDA_and_CFL.md`](../GATE_CS/Theory_of_Computation/02_CFG_PDA_and_CFL.md), [`03_Turing_Machines_and_Undecidability.md`](../GATE_CS/Theory_of_Computation/03_Turing_Machines_and_Undecidability.md).

| Concept / Formula | Expression / Rule | Validity Conditions / Notes |
|---|---|---|
| NFA to DFA State Bound | Max $2^n$ states | $n$-state NFA (without or with $\epsilon$-transitions) |
| Arden's Lemma | $R = Q + RP \implies R = QP^*$ | $\epsilon \notin P$ (if $\epsilon \in P$, solution is not unique) |
| Myhill–Nerode Theorem | $L$ is regular iff index of $\equiv_L$ (number of equivalence classes) is **finite**; min DFA states $= \text{index}(\equiv_L)$ | Necessary and sufficient for regularity |
| Pumping Lemma (Regular) | $\exists p \ge 1, \forall w \in L (|w|\ge p), w = xyz$ with $|xy|\le p, |y|\ge 1, xy^iz \in L \;\forall i \ge 0$ | Necessary condition only (used to prove **non-regularity**) |
| Pumping Lemma (CFL) | $\exists p \ge 1, \forall z \in L (|z|\ge p), z = uvwxy$ with $|vwx|\le p, |vx|\ge 1, uv^iwx^iy \in L \;\forall i \ge 0$ | Necessary condition only (used to prove **non-CFL**) |
| CNF Derivation Length | Generating $w \in L(G)$ ($|w|=n \ge 1$) takes exact $2n - 1$ steps in CNF | CFG in Chomsky Normal Form ($A \to BC \mid a$) |
| Rice's Theorem | Any non-trivial **semantic** property of $L(M)$ is undecidable | Property depends only on $L(M)$, not on TM encoding $M$ |

---

## Section 7: Compiler Design
> *Cross-reference*: [`../GATE_CS/Compiler_Design/01_Lexical_Analysis_and_Parsing.md`](../GATE_CS/Compiler_Design/01_Lexical_Analysis_and_Parsing.md), [`02_SDT_Runtime_and_ICG.md`](../GATE_CS/Compiler_Design/02_SDT_Runtime_and_ICG.md), [`03_Optimization_and_Data_Flow.md`](../GATE_CS/Compiler_Design/03_Optimization_and_Data_Flow.md).

| Concept / Formula | Expression / Rule | Validity Conditions / Notes |
|---|---|---|
| Left Recursion Elimination | $A \to A\alpha \mid \beta \implies A \to \beta A',\; A' \to \alpha A' \mid \epsilon$ | $\alpha$ does not derive $\epsilon$ |
| LL(1) Condition | For $A \to \alpha \mid \beta$: $\text{FIRST}(\alpha) \cap \text{FIRST}(\beta) = \emptyset$; if $\alpha \Rightarrow^* \epsilon$, $\text{FIRST}(\beta) \cap \text{FOLLOW}(A) = \emptyset$ | Necessary and sufficient for LL(1) grammar |
| Parser Power Hierarchy | $\text{LR(0)} \subset \text{SLR(1)} \subset \text{LALR(1)} \subset \text{LR(1)}$; $\text{LL(1)} \subset \text{LR(1)}$ | LALR(1) and SLR(1) have same number of states as LR(0) |
| Live Variable Analysis (Backward) | $\text{IN}[B] = \text{use}_B \cup (\text{OUT}[B] - \text{def}_B)$; $\text{OUT}[B] = \bigcup_{S \in \text{succ}(B)} \text{IN}[S]$ | May analysis (meet $= \bigcup$) |
| Reaching Definitions (Forward) | $\text{OUT}[B] = \text{gen}_B \cup (\text{IN}[B] - \text{kill}_B)$; $\text{IN}[B] = \bigcup_{P \in \text{pred}(B)} \text{OUT}[P]$ | May analysis (meet $= \bigcup$) |
| Available Expressions (Forward) | $\text{OUT}[B] = \text{e\_gen}_B \cup (\text{IN}[B] - \text{e\_kill}_B)$; $\text{IN}[B] = \bigcap_{P \in \text{pred}(B)} \text{OUT}[P]$ | Must analysis (meet $= \bigcap$, $\text{IN}[\text{Entry}] = \emptyset$) |

---

## Section 8: Operating Systems (OS)
> *Cross-reference*: [`../GATE_CS/Operating_Systems/01_Processes_Threads_and_Scheduling.md`](../GATE_CS/Operating_Systems/01_Processes_Threads_and_Scheduling.md), [`02_Synchronization_and_Deadlock.md`](../GATE_CS/Operating_Systems/02_Synchronization_and_Deadlock.md), [`03_Memory_Management_and_Virtual_Memory.md`](../GATE_CS/Operating_Systems/03_Memory_Management_and_Virtual_Memory.md), [`04_File_Systems.md`](../GATE_CS/Operating_Systems/04_File_Systems.md).

| Concept / Formula | Expression | Validity Conditions / Units |
|---|---|---|
| CPU Scheduling Metrics | $TAT = CT - AT$; $WT = TAT - BT$; $RT = \text{FirstRun} - AT$ | Time units (ms/s); non-negative |
| Little's Law | $L = \lambda \cdot W$ | Steady-state queue; $L$: avg items, $\lambda$: arrival rate, $W$: avg wait |
| Deadlock-Free Resource Bound | $R \ge \sum_{i=1}^n (M_i - 1) + 1$ | $n$ processes, process $i$ needs max $M_i \ge 1$ identical resources |
| Paging Address Split | $\text{Logical Addr} = p \text{ (page \#)} + d \text{ (offset)}$; $\text{Pages} = \frac{\text{VAS}}{\text{Page Size}}$ | Offset $d = \log_2(\text{Page Size})$ |
| Page Table Size | $\text{Number of PTEs} \times \text{PTE Size}$ | Single-level per-process page table (bytes) |
| TLB Effective Access Time | $EAT = h(t_{TLB} + t_m) + (1-h)(t_{TLB} + (L+1)t_m)$ | $h$: TLB hit ratio; $L$: page table levels ($L=1$ for single-level) |
| Page Fault EAT | $EAT = (1-p) \cdot t_{mem} + p \cdot t_{pf}$ | $p \in [0,1]$ page fault rate; $t_{pf}$ includes swap/disk service (ns/ms) |
| Unix Inode Max File Size | $(D + I_1 + I_2 + I_3) \times B$, where $I_1 = B/P$, $I_2 = (B/P)^2$, $I_3 = (B/P)^3$ | $B$: block size, $P$: block pointer size (bytes); $D$: direct pointers |

---

## Section 9: Databases (DBMS)
> *Cross-reference*: [`../SHARED_CONCEPTS/Databases/`](../SHARED_CONCEPTS/Databases/), [`../GATE_CS/Databases/01_Transactions_and_Concurrency_Control.md`](../GATE_CS/Databases/01_Transactions_and_Concurrency_Control.md).

| Concept / Formula | Expression / Rule | Validity Conditions / Notes |
|---|---|---|
| Lossless Join Decomposition | $R = R_1 \cup R_2$ is lossless iff $(R_1 \cap R_2) \to R_1$ OR $(R_1 \cap R_2) \to R_2$ in $F^+$ | Binary decomposition under FD set $F$ |
| 3NF vs BCNF | BCNF: $\forall X \to Y \in F^+$ non-trivial, $X$ is superkey. <br> 3NF: additionally allows $Y$ to be prime attribute | 3NF always lossless + dep-preserving; BCNF lossless, not always dep-preserving |
| Blocking Factor ($bfr$) | $bfr = \lfloor B / R \rfloor$; $\text{Blocks} = \lceil n / bfr \rceil$ | Unspanned record organization; $B$: block size, $R$: record size |
| B-Tree Node Order $p$ | Internal/Leaf: $\le p$ block pointers, $\le p-1$ keys & record pointers; min children $\lceil p/2 \rceil$ | $p \cdot P_{block} + (p-1)(K + P_{rec}) \le B$ |
| B+-Tree Node Order | Internal: $p \cdot P_{block} + (p-1)K \le B$ <br> Leaf: $p_{leaf}(K + P_{rec}) + P_{block} \le B$ | Min keys in non-root leaf $= \lceil (p_{leaf}-1)/2 \rceil$ or $\lfloor p_{leaf}/2 \rfloor$ (check convention!) |
| Conflict Serializability | Schedule $S$ is conflict-serializable iff its precedence graph is **acyclic** | Only checks $R$-$W$, $W$-$R$, $W$-$W$ conflicts on same data item |

---

## Section 10: Computer Networks (CN)
> *Cross-reference*: [`../GATE_CS/Computer_Networks/01_Layering_Switching_and_DLL.md`](../GATE_CS/Computer_Networks/01_Layering_Switching_and_DLL.md), [`02_Network_Layer_IPv4_and_Routing.md`](../GATE_CS/Computer_Networks/02_Network_Layer_IPv4_and_Routing.md), [`03_Transport_TCP_and_Application_DNS_HTTP.md`](../GATE_CS/Computer_Networks/03_Transport_TCP_and_Application_DNS_HTTP.md).

| Concept / Formula | Expression | Validity Conditions / Units |
|---|---|---|
| Transmission & Propagation Delay | $T_t = L / B$; $T_p = d / v$ | $L$ in bits, $B$ in bps; $d$ in m, $v$ in m/s |
| Bandwidth-Delay Product | $BDP = B \times RTT = B \times 2T_p$ | Bits in flight on full-duplex link |
| Sliding Window Efficiency | $\eta = \frac{W \cdot T_t}{T_t + 2T_p} = \frac{W}{1 + 2a}$, where $a = T_p / T_t$ | $\eta \le 1$; Stop-and-Wait has $W=1$; assumes negligible ack/proc time |
| Window Size Bounds ($k$-bit seq #) | GBN: $W_s \le 2^k - 1$, $W_r = 1$; SR: $W_s = W_r \le 2^{k-1}$ | Prevents sequence number wrap-around ambiguity |
| CSMA/CD Minimum Frame Size | $T_t \ge 2T_p \implies L_{min} \ge 2 \cdot \frac{d}{v} \cdot B$ | Baseband Ethernet; guarantees collision detection before frame ends |
| ALOHA Throughput | Pure: $S = G e^{-2G}$ ($\max = \frac{1}{2e} \approx 18.4\%$ at $G=0.5$) <br> Slotted: $S = G e^{-G}$ ($\max = \frac{1}{e} \approx 36.8\%$ at $G=1$) | Infinite population, Poisson arrivals ($G$ frames per frame time) |
| Hamming Error Control | Detect $t$ errors: $d_{min} \ge t+1$; Correct $t$ errors: $d_{min} \ge 2t+1$ | Single-error correcting parity bits $r$: $2^r \ge m + r + 1$ |
| IPv4 Subnetting (/n) | Hosts per subnet $= 2^{32-n} - 2$ | Excludes network & broadcast addresses ($n \le 30$) |
| IPv4 Fragmentation | $\text{Fragment Offset} = \text{byte offset} / 8$; $\text{Payload} = 8k$ bytes (except last) | $13$-bit offset field in $8$-byte units |
| TCP RTT Estimation | $SRTT = (1-\alpha)SRTT + \alpha \cdot RTT_{sample}$ ($\alpha = 1/8$); $RTO = SRTT + 4 \cdot RTTVAR$ | Karn's algorithm: ignore retransmitted segments |
| TCP Congestion Control | Slow Start: $cwnd \leftarrow cwnd + MSS$ per ACK (exponential); AIMD: $+MSS$ per RTT; Timeout $\implies ssthresh = cwnd/2, cwnd = 1\;MSS$ | Fast Retransmit (3 dup ACKs): $ssthresh = cwnd/2, cwnd = ssthresh + 3\;MSS$ |
