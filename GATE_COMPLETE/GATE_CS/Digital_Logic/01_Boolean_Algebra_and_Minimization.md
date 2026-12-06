# 01. Boolean Algebra and Minimization

- **Syllabus IDs**: `CS-DL-001`, `CS-DL-002`
- **Paper(s)**: CS
- **Sources**: `SRC-001`, `SRC-013`

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> "Boolean algebra and minimization – algebraic technique, Karnaugh map, tabular method." (`SRC-001`)

### Unique Syllabus IDs
- `CS-DL-001`: Boolean Algebra & Algebraic Minimization
- `CS-DL-002`: Karnaugh Maps (K-Maps) & Tabular (Quine-McCluskey) Method

### Prerequisites
- `CS-EM-DM-001`: Propositional Logic & Set Theory (sets, binary relations, truth tables, logical equivalences)

### Related CS/DA Topics
- **CS — Combinational & Sequential Circuits** (`CS-DL-003`, `CS-DL-004`): Every combinational logic gate network and next-state/output equation in finite state machines is synthesized by minimizing Boolean expressions.
- **CS — Computer Organization & Architecture**: ALU design, control unit hardwired logic, and address decoding rely on minimized SOP/POS forms.
- **DA — Discrete/Logical Foundations**: While GATE DA does not have a dedicated Digital Logic section, Boolean algebra directly parallels propositional logic and bitwise feature engineering.

---

## B. Fundamentals

### 1. Why Boolean Algebra Exists
In physical digital hardware, transistors act as voltage-controlled switches. Instead of working with continuous voltages (which are vulnerable to noise and manufacturing variation), digital systems quantize voltage into two discrete states:
- **Logic `0` (LOW / FALSE)**: e.g., $0\text{ V}$ to $0.8\text{ V}$
- **Logic `1` (HIGH / TRUE)**: e.g., $2.0\text{ V}$ to $5.0\text{ V}$

In 1854, George Boole formalized an algebra over two truth values. In 1938, Claude Shannon proved that Boolean algebra maps one-to-one onto switching circuits: series switches correspond to **AND**, parallel switches correspond to **OR**, and normally-closed switches correspond to **NOT**.

**Why minimization matters**: Every literal in a Boolean expression corresponds to a transistor input or wire, and every operator corresponds to a logic gate. Minimizing a Boolean expression directly reduces:
1. **Silicon area** (fewer gates and transistors),
2. **Propagation delay** (fewer gate levels from input to output),
3. **Power consumption** (fewer switching capacitances).

### 2. Technical Definitions
- **Boolean Variable**: A symbol (e.g., $A, B, x$) that can take only values from $\{0, 1\}$.
- **Complement ($\overline{A}$ or $A'$)**: The logical inverse of $A$: $\overline{0} = 1$ and $\overline{1} = 0$.
- **Literal**: A Boolean variable in either its uncomplemented ($A$) or complemented ($\overline{A}$) form. For example, $A\overline{B} + \overline{A}C$ has 4 literals ($A, \overline{B}, \overline{A}, C$) across 3 variables ($A, B, C$).
- **Product Term (Implicant)**: A logical AND of literals (e.g., $A\overline{B}C$).
- **Sum Term**: A logical OR of literals (e.g., $A + \overline{B} + C$).
- **Minterm ($m_i$)**: A product term containing *every* variable of the function exactly once (either complemented or uncomplemented). For $n$ variables, there are $2^n$ minterms, and each minterm evaluates to `1` for *exactly one* input combination.
- **Maxterm ($M_i$)**: A sum term containing *every* variable of the function exactly once. Each maxterm evaluates to `0` for *exactly one* input combination.

### 3. Basic Logic Gates and Intuition
| Gate | Symbol / Expression | Intuition | Truth Table ($A, B \to Y$) |
| :--- | :--- | :--- | :--- |
| **NOT** | $Y = \overline{A}$ | Inverter | $0 \to 1$, $1 \to 0$ |
| **AND** | $Y = A \cdot B$ | All inputs must be `1` (series switches) | $00\to 0, 01\to 0, 10\to 0, 11\to 1$ |
| **OR** | $Y = A + B$ | At least one input is `1` (parallel switches) | $00\to 0, 01\to 1, 10\to 1, 11\to 1$ |
| **NAND** | $Y = \overline{A \cdot B}$ | NOT-AND (universal gate) | $00\to 1, 01\to 1, 10\to 1, 11\to 0$ |
| **NOR** | $Y = \overline{A + B}$ | NOT-OR (universal gate) | $00\to 1, 01\to 0, 10\to 0, 11\to 0$ |
| **XOR** | $Y = A \oplus B = A\overline{B} + \overline{A}B$ | Inequality / odd-parity detector | $00\to 0, 01\to 1, 10\to 1, 11\to 0$ |
| **XNOR** | $Y = A \odot B = AB + \overline{A}\overline{B}$ | Equality / even-parity detector | $00\to 1, 01\to 0, 10\to 0, 11\to 1$ |

```mermaid
flowchart LR
    subgraph "SOP (Two-Level AND-OR)"
        A1["Literals"] --> G1["AND Gates (Product Terms)"]
        G1 --> G2["OR Gate"] --> Y1["Output F"]
    end
```

---

## C. Complete Conceptual Coverage

### 1. Huntington's Postulates (Axiomatic Boolean Algebra)
A **Boolean Algebra** is a 6-tuple $(B, +, \cdot, \overline{\phantom{x}}, 0, 1)$ where $B = \{0, 1\}$ (switching algebra) satisfying:
1. **Closure**: $a + b \in B$ and $a \cdot b \in B$.
2. **Identity Elements**: $a + 0 = a$ and $a \cdot 1 = a$.
3. **Commutativity**: $a + b = b + a$ and $a \cdot b = b \cdot a$.
4. **Distributivity**:
   - $a \cdot (b + c) = (a \cdot b) + (a \cdot c)$
   - $a + (b \cdot c) = (a + b) \cdot (a + c)$ *(Crucial difference from ordinary algebra! Addition distributes over multiplication.)*
5. **Complement**: For every $a \in B$, there exists $\overline{a} \in B$ such that $a + \overline{a} = 1$ and $a \cdot \overline{a} = 0$.
6. **Distinctness**: $0 \neq 1$ (at least two elements in $B$).

### 2. Fundamental Theorems & Properties
From Huntington's postulates, we derive:
- **Idempotence**: $x + x = x$, $x \cdot x = x$
- **Null / Dominance**: $x + 1 = 1$, $x \cdot 0 = 0$
- **Involution**: $\overline{(\overline{x})} = x$
- **Absorption**: $x + xy = x$, $x(x + y) = x$
- **Redundancy / Simplification**: $x + \overline{x}y = x + y$, $x(\overline{x} + y) = xy$
- **Associativity**: $(x + y) + z = x + (y + z)$, $(xy)z = x(yz)$
- **De Morgan's Laws**: $\overline{x + y} = \overline{x} \cdot \overline{y}$, $\overline{x \cdot y} = \overline{x} + \overline{y}$
- **Consensus Theorem**:
  $$xy + \overline{x}z + yz = xy + \overline{x}z$$
  Dual: $(x + y)(\overline{x} + z)(y + z) = (x + y)(\overline{x} + z)$
- **Transposition Theorem**: $(x + y)(\overline{x} + z) = xz + \overline{x}y$

### 3. Principle of Duality & Self-Dual Functions
- **Dual ($f^D$)**: Obtained by swapping $+$ with $\cdot$, and $0$ with $1$, leaving variables and complements untouched.
  - Note: $f^D(x_1, \dots, x_n) = \overline{f(\overline{x}_1, \dots, \overline{x}_n)}$.
- **Self-Dual Function**: A function $f$ such that $f = f^D$.
  - **Condition**: For every pair of complementary input vectors $(m_i, m_{2^n - 1 - i})$, $f(m_i) \neq f(m_{2^n - 1 - i})$.
  - **Count**: Since there are $2^{n-1}$ complementary pairs, each pair has 2 choices $(0,1)$ or $(1,0)$, so there are **$2^{2^{n-1}}$** self-dual functions of $n$ variables.
  - **Neutral Function**: A function with an equal number of minterms and maxterms ($2^{n-1}$ each). Every self-dual function is neutral, but not every neutral function is self-dual.

### 4. Canonical and Standard Forms
- **Canonical SOP (Sum of Minterms)**: $f = \sum m(\text{indices where } f = 1)$.
- **Canonical POS (Product of Maxterms)**: $f = \prod M(\text{indices where } f = 0)$.
- **Complement Relationship**:
  $$\overline{m_i} = M_i \quad \text{and} \quad \overline{M_i} = m_i$$
  If $f(A, B, C) = \sum m(0, 2, 5)$, then:
  - $f = \prod M(1, 3, 4, 6, 7)$
  - $\overline{f} = \sum m(1, 3, 4, 6, 7) = \prod M(0, 2, 5)$

### 5. Functional Completeness (Universal Gates)
A set of logic operators is **functionally complete** if any Boolean function can be implemented using only operators from that set.
- **Post's Theorem (Completeness Criterion)**: A set of functions is functionally complete if and only if it is NOT entirely contained in any of the 5 maximal clones:
  1. $T_0$ (0-preserving: $f(0,\dots,0)=0$)
  2. $T_1$ (1-preserving: $f(1,\dots,1)=1$)
  3. $S$ (self-dual: $f = f^D$)
  4. $M$ (monotone: increasing an input never decreases output)
  5. $L$ (linear/affine: expressible using $\oplus$ and $1$)
- **Standard Complete Sets**: $\{\text{AND, OR, NOT}\}$, $\{\text{AND, NOT}\}$, $\{\text{OR, NOT}\}$, $\{\text{NAND}\}$, $\{\text{NOR}\}$.
- **Incomplete Sets**: $\{\text{AND, OR}\}$ (monotone, cannot invert), $\{\text{XOR, AND}\}$ (0-preserving, cannot produce 1 from all 0s).

### 6. Karnaugh Maps (K-Maps)
A **K-Map** is a visual truth table arranged using **Gray code** ordering (`00, 01, 11, 10`) so that any two adjacent cells (horizontally, vertically, or wrapping around edges) differ in **exactly one variable** (Hamming distance = 1).

#### Key Definitions for Minimization
- **Implicant**: Any product term (or valid K-map group of $2^k$ `1`-cells, including don't cares `X`) that implies $f = 1$.
- **Prime Implicant (PI)**: An implicant that cannot be combined with any other implicant to form a larger group of $2^{k+1}$ cells (i.e., no literal can be removed).
- **Essential Prime Implicant (EPI)**: A prime implicant that covers at least one `1`-minterm (excluding don't cares!) that NO other prime implicant covers. **Every EPI must be in the minimal SOP.**
- **Redundant Prime Implicant**: A PI whose `1`-minterms are already completely covered by EPIs.
- **Selective Prime Implicant**: A PI that is neither essential nor redundant; it participates in a cyclic choice.

#### Edge Cases & Special K-Maps
- **Don't Care Conditions ($d$ or $X$)**: Input combinations that never occur or whose output is irrelevant. Treat `X` as `1` if it helps form a *larger* group, and as `0` otherwise. **Never** form a group consisting purely of `X`s, and **never** treat `X` as a required minterm when identifying EPIs!
- **Cyclic K-Maps**: K-maps with **zero EPIs** (e.g., checkerboard or ring patterns like $\sum m(0, 1, 3, 7, 8, 12, 14, 15)$). Every minterm is covered by at least two PIs, yielding multiple minimal solutions of equal cost.
- **5-Variable K-Map**: Two 4-variable maps stacked ($A=0$ and $A=1$). Cells in the same $(B, C, D, E)$ position across the two layers are adjacent!

### 7. Quine-McCluskey (Tabular) Method
K-maps become error-prone beyond 4–5 variables. The **Quine-McCluskey (QM) algorithm** is a systematic, computer-implementable tabular method for $n$ variables:

**Algorithm**:
1. **List & Group**: Convert all minterms (`1`s and `X`s) to $n$-bit binary and group them by the **number of `1`s** (Hamming weight).
2. **Iterative Merging**: Compare each term in Group $k$ with each term in Group $k+1$. If they differ in **exactly 1 bit position**, merge them into a new term with `-` (dash) at that position, and check off both parent terms. Repeat until no further merges are possible.
3. **Collect Prime Implicants**: All unchecked terms across all passes are the **Prime Implicants (PIs)**.
4. **Prime Implicant Chart**: Create a table with PIs as rows and **only required `1`-minterms** (NOT don't cares) as columns.
5. **Select EPIs**: Any column with a single `X` identifies an **Essential PI**. Select all EPIs and cross out all columns they cover.
6. **Resolve Remaining Columns (if any)**:
   - Apply **row dominance** (if PI $P_1$ covers a superset of remaining minterms covered by $P_2$ and has $\le$ literals, $P_2$ can be eliminated) and **column dominance** (if minterm $m_1$ is covered by a superset of PIs covering $m_2$, $m_1$ can be eliminated).
   - Or use **Petrick's Method**: Write a POS expression of covering choices, expand to SOP, and pick the term with the fewest PIs (and fewest literals).

---

## D. Mathematical Treatment

### 1. Proof of Consensus Theorem
We prove $xy + \overline{x}z + yz = xy + \overline{x}z$ using Huntington's postulates:
$$\begin{aligned}
xy + \overline{x}z + yz &= xy + \overline{x}z + (x + \overline{x})yz && \text{(Complement: } x + \overline{x} = 1\text{)} \\
&= xy + \overline{x}z + xyz + \overline{x}yz && \text{(Distributivity)} \\
&= (xy + xyz) + (\overline{x}z + \overline{x}yz) && \text{(Commutativity & Associativity)} \\
&= xy(1 + z) + \overline{x}z(1 + y) && \text{(Distributivity)} \\
&= xy(1) + \overline{x}z(1) && \text{(Dominance: } 1 + a = 1\text{)} \\
&= xy + \overline{x}z && \text{(Identity)}
\end{aligned}$$
**Condition**: Applies whenever two product terms contain a variable in complemented and uncomplemented form ($x$ and $\overline{x}$), and the third term is the product of the remaining literals ($yz$).

### 2. Shannon's Expansion Theorem
For any $n$-variable Boolean function $f(x_1, x_2, \dots, x_n)$:
$$f(x_1, x_2, \dots, x_n) = x_1 \cdot f(1, x_2, \dots, x_n) + \overline{x}_1 \cdot f(0, x_2, \dots, x_n)$$
**Proof**:
- If $x_1 = 1$: RHS $= 1 \cdot f(1, x_2, \dots, x_n) + 0 \cdot f(0, x_2, \dots, x_n) = f(1, x_2, \dots, x_n)$.
- If $x_1 = 0$: RHS $= 0 \cdot f(1, x_2, \dots, x_n) + 1 \cdot f(0, x_2, \dots, x_n) = f(0, x_2, \dots, x_n)$.
Since both cases match LHS, the identity holds universally. (Dual form: $f = [x_1 + f(0, \dots)][\overline{x}_1 + f(1, \dots)]$.)

### 3. Counting Boolean Functions
- **Total $n$-variable Boolean functions**: Truth table has $2^n$ rows, each can be `0` or `1` $\implies 2^{2^n}$ functions.
  - $n=2$: $2^4 = 16$; $n=3$: $2^8 = 256$; $n=4$: $2^{16} = 65536$.
- **Self-dual $n$-variable functions**: $2^{2^{n-1}}$.
  - $n=2$: $2^2 = 4$; $n=3$: $2^4 = 16$; $n=4$: $2^8 = 256$.
- **Neutral $n$-variable functions**: $\binom{2^n}{2^{n-1}}$.

### 4. Common Mistakes
1. **Treating Don't Cares as Minterms in EPI Selection**: Including `X` columns in the QM PI chart or K-map EPI check can force unnecessary PIs into the solution.
2. **Forgetting Diagonal Wrap-Around is NOT Valid**: In a 4-var K-map, corners `(00,00)`, `(00,10)`, `(10,00)`, `(10,10)` form a valid 4-cell group (`B'D'`), but `(00,00)` and `(01,01)` are diagonal (Hamming distance 2) and CANNOT be grouped.
3. **Dropping Parentheses in Complementing**: $\overline{AB + C} = (\overline{A} + \overline{B})\overline{C}$, NOT $\overline{A} + \overline{B}\overline{C}$.

---

## E. Worked Examples

### Example 1 (Beginner): Algebraic Minimization
Simplify $F(A, B, C) = \overline{A}BC + A\overline{B}\overline{C} + A\overline{B}C + AB\overline{C} + ABC$.

**Solution**:
$$\begin{aligned}
F &= \overline{A}BC + A\overline{B}(\overline{C} + C) + AB(\overline{C} + C) \\
  &= \overline{A}BC + A\overline{B}(1) + AB(1) \\
  &= \overline{A}BC + A(\overline{B} + B) \\
  &= \overline{A}BC + A \\
  &= A + BC \quad \text{(using } x + \overline{x}y = x + y \text{ with } x=A, y=BC\text{)}
\end{aligned}$$

### Example 2 (Intermediate): K-Map with Don't Cares (SOP & POS)
Minimize $F(A, B, C, D) = \sum m(1, 3, 7, 11, 15) + d(0, 2, 5)$.

**K-Map** (Rows: $AB$, Cols: $CD$):
```
        CD
AB     00  01  11  10
   00 | X | 1 | 1 | X |   (m0=X, m1=1, m3=1, m2=X)
   01 | 0 | X | 1 | 0 |   (m4=0, m5=X, m7=1, m6=0)
   11 | 0 | 0 | 1 | 0 |   (m12=0, m13=0, m15=1, m14=0)
   10 | 0 | 0 | 1 | 0 |   (m8=0, m9=0, m11=1, m10=0)
```
**Prime Implicants**:
1. Column $CD = 11$: covers $m_3, m_7, m_{11}, m_{15}$ $\implies CD$. (Essential! Only PI covering $m_{11}$ and $m_{15}$.)
2. Row $AB = 00$: covers $m_0(X), m_1, m_3, m_2(X)$ $\implies \overline{A}\overline{B}$.
3. Block $\{m_1, m_3, m_5(X), m_7\}$: $\implies \overline{A}D$.

Notice $m_1$ is not covered by $CD$. It can be covered by either $\overline{A}\overline{B}$ or $\overline{A}D$ (both have 2 literals).
- **Minimal SOP**: $F = CD + \overline{A}\overline{B}$ OR $F = CD + \overline{A}D$. (Both have 2 terms, 4 literals.)

### Example 3 (GATE-Level): Quine-McCluskey Tabular Method
Minimize $F(A, B, C, D) = \sum m(0, 1, 2, 5, 6, 7, 8, 9, 10, 14)$.

**Step 1 & 2: Grouping & Merging**
- **Pass 0 (Group by number of 1s)**:
  - $G_0$: `0` (`0000`) $\checkmark$
  - $G_1$: `1` (`0001`) $\checkmark$, `2` (`0010`) $\checkmark$, `8` (`1000`) $\checkmark$
  - $G_2$: `5` (`0101`) $\checkmark$, `6` (`0110`) $\checkmark$, `9` (`1001`) $\checkmark$, `10` (`1010`) $\checkmark$
  - $G_3$: `7` (`0111`) $\checkmark$, `14` (`1110`) $\checkmark$

- **Pass 1 (1-dash pairs)**:
  - `(0,1)`: `000-` $\checkmark$ | `(0,2)`: `00-0` $\checkmark$ | `(0,8)`: `-000` $\checkmark$
  - `(1,5)`: `0-01` (**PI 1**: $\overline{A}\overline{C}D$) | `(1,9)`: `-001` $\checkmark$
  - `(2,6)`: `0-10` $\checkmark$ | `(2,10)`: `-010` $\checkmark$
  - `(8,9)`: `100-` $\checkmark$ | `(8,10)`: `10-0` $\checkmark$
  - `(5,7)`: `01-1` (**PI 2**: $\overline{A}BD$)
  - `(6,7)`: `011-` (**PI 3**: $\overline{A}BC$) | `(6,14)`: `-110` $\checkmark$
  - `(10,14)`: `1-10` $\checkmark$

- **Pass 2 (2-dash quads)**:
  - `(0,1,8,9)`: `-00-` (**PI 4**: $\overline{B}\overline{C}$)
  - `(0,2,8,10)`: `-0-0` (**PI 5**: $\overline{B}\overline{D}$)
  - `(2,6,10,14)`: `--10` (**PI 6**: $C\overline{D}$)
  *(Note: `(0,8,1,9)` and `(0,2,8,10)` and `(2,10,6,14)` are duplicates and omitted.)*

**Step 3: Prime Implicant Chart**
| Prime Implicant | Term | 0 | 1 | 2 | 5 | 6 | 7 | 8 | 9 | 10 | 14 |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **PI 1** $(1,5)$ | $\overline{A}\overline{C}D$ | | X | | X | | | | | | |
| **PI 2** $(5,7)$ | $\overline{A}BD$ | | | | X | | X | | | | |
| **PI 3** $(6,7)$ | $\overline{A}BC$ | | | | | X | X | | | | |
| **PI 4** $(0,1,8,9)$ | $\overline{B}\overline{C}$ | X | X | | | | | X | X | | |
| **PI 5** $(0,2,8,10)$ | $\overline{B}\overline{D}$ | X | | X | | | | X | | X | |
| **PI 6** $(2,6,10,14)$ | $C\overline{D}$ | | | X | | X | | | | X | X |

**Step 4: Select Essential PIs**:
- Col `9`: only covered by **PI 4** ($\overline{B}\overline{C}$) $\implies$ **EPI**! Covers `{0, 1, 8, 9}`.
- Col `14`: only covered by **PI 6** ($C\overline{D}$) $\implies$ **EPI**! Covers `{2, 6, 10, 14}`.
- Remaining uncovered minterms: **`5` and `7`**.
- Looking at `{5, 7}`: **PI 2** ($\overline{A}BD$) covers *both* `5` and `7` in a single term!

**Minimal SOP**:
$$F(A, B, C, D) = \overline{B}\overline{C} + C\overline{D} + \overline{A}BD$$

### Example 4 (Tricky): Cyclic K-Map (Zero EPIs)
Minimize $F(A, B, C, D) = \sum m(0, 1, 3, 7, 8, 12, 14, 15)$.
Each minterm has degree 2 in the adjacency graph: `0-1-3-7-15-14-12-8-0` (an 8-cycle!).
All 8 Prime Implicants are pairs:
`P1(0,1)`, `P2(1,3)`, `P3(3,7)`, `P4(7,15)`, `P5(15,14)`, `P6(14,12)`, `P7(12,8)`, `P8(8,0)`.
Every column has two `X`s $\implies$ **0 Essential Prime Implicants**.
To cover all 8 vertices of an 8-cycle using disjoint edges, we pick alternating edges:
- **Solution 1**: $P_1 + P_3 + P_5 + P_7 = \overline{A}\overline{B}\overline{C} + \overline{A}CD + ABC + A\overline{C}\overline{D}$
- **Solution 2**: $P_2 + P_4 + P_6 + P_8 = \overline{A}\overline{B}D + BCD + AB\overline{D} + \overline{B}\overline{C}\overline{D}$
Both are minimal with 4 terms and 12 literals.

---

## F. GATE Problem-Solving

1. **NAND/NOR Gate Count Questions**:
   - Convert minimal SOP to NAND-NAND directly (each AND $\to$ NAND, final OR $\to$ NAND; single-literal terms need an inverter unless complemented inputs are available).
   - Convert minimal POS to NOR-NOR directly.
   - **Trap**: Sometimes a *non-minimal* factored form uses fewer 2-input NAND gates than a 2-level SOP! Always check factoring (e.g., $AB + AC = A(B+C)$).
2. **Self-Dual / Neutral Function Counting**:
   - If a question asks "how many functions satisfy $f(x, y, z) = \overline{f(\overline{x}, \overline{y}, \overline{z})}$", recognize immediately that this is the definition of **self-dual**, so the answer is $2^{2^{n-1}}$.
3. **Elimination via Truth Table Evaluation**:
   - For algebraic equivalence MCQs, test 2–3 strategic minterms (e.g., all 0s, all 1s, alternating) to eliminate 3 options in 20 seconds.
4. **K-Map vs QM**:
   - For $\le 4$ variables, K-map is faster. For 5+ variables or when asked specifically for "number of Prime Implicants", list pairs/quads systematically or use QM grouping.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1 (ORIGINAL PRACTICE — MCQ)
Consider the Boolean function $f(A, B, C, D) = \sum m(0, 2, 5, 7, 8, 10, 13, 15)$. What is the number of Essential Prime Implicants (EPIs) in $f$?
- (A) 0
- (B) 2
- (C) 4
- (D) 8

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(B) 2**
- **Derivation**:
  - Group 1: $\{0, 2, 8, 10\} = \overline{B}\overline{D}$ (4-cell wrap-around corners).
  - Group 2: $\{5, 7, 13, 15\} = BD$ (4-cell center block).
  - Notice $\overline{B}\overline{D}$ and $BD$ are completely disjoint! No other PIs exist because Hamming distance between $\{0,2,8,10\}$ and $\{5,7,13,15\}$ is at least 2 (e.g., `0000` vs `0101`).
  - Thus there are 2 PIs, and both are EPIs: $f = \overline{B}\overline{D} + BD = B \odot D$.
- **Why distractors are wrong**:
  - (A) 0: Confusing with a cyclic K-map.
  - (C) 4: Mistaking 4-cell quads for four separate pairs (failing to wrap around corners `0,2,8,10`).
  - (D) 8: Counting minterms instead of PIs.
</details>

### Q2 (ORIGINAL PRACTICE — MSQ)
Which of the following sets of logic gates/constants are **functionally complete**?
- (A) $\{\text{NAND}\}$
- (B) $\{\text{XOR}, \text{AND}, 1\}$
- (C) $\{\text{OR}, \text{AND}\}$
- (D) $\{f(x, y) = x\overline{y}\}$ (only this 2-input gate, with constant `1` available)

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(A), (B), (D)**
- **Derivation**:
  - (A) $\{\text{NAND}\}$ is a well-known universal gate.
  - (B) With `1` and `XOR`, we get NOT: $x \oplus 1 = \overline{x}$. With NOT and AND, $\{\text{AND, NOT}\}$ is functionally complete.
  - (C) $\{\text{OR, AND}\}$ is monotone ($M$); it can never implement $\overline{x}$.
  - (D) With $f(x, y) = x\overline{y}$ and constant `1`: $f(1, y) = \overline{y}$ (NOT). Then $f(x, \overline{y}) = x \cdot \overline{\overline{y}} = xy$ (AND). Thus $\{\text{AND, NOT}\}$ is realized $\implies$ complete!
</details>

### Q3 (ORIGINAL PRACTICE — NAT)
How many 4-variable Boolean functions $f(A, B, C, D)$ are **both** self-dual and independent of variable $D$ (i.e., $D$ is a dummy variable)?

<details>
<summary>Solution</summary>

- **Answer**: **16**
- **Derivation**:
  - If $f$ is independent of $D$, then $f(A, B, C, D) = g(A, B, C)$, a 3-variable function.
  - For $f$ to be self-dual: $g(A, B, C) = f(A, B, C, D) = \overline{f(\overline{A}, \overline{B}, \overline{C}, \overline{D})} = \overline{g(\overline{A}, \overline{B}, \overline{C})}$.
  - Thus $g$ must be a 3-variable self-dual function!
  - Number of 3-variable self-dual functions $= 2^{2^{3-1}} = 2^{4} = 16$.
</details>

### Q4 (ORIGINAL PRACTICE — MCQ)
Using the Quine-McCluskey method on $f(A, B, C, D) = \sum m(4, 5, 6, 8, 9, 10, 13) + d(0, 7, 15)$, which of the following is an **Essential Prime Implicant**?
- (A) $\overline{A}B$
- (B) $A\overline{B}\overline{C}$
- (C) $BD$
- (D) $A\overline{C}D$

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(A) $\overline{A}B$**
- **Derivation**:
  - $\overline{A}B$ covers $\{4, 5, 6, 7(d)\}$. Minterm `6` (`0110`) has neighbors `2` (0), `4` (1), `7` (d), `14` (0). So `6` can ONLY be covered by $\{4, 5, 6, 7\}$ ($\overline{A}B$). Thus $\overline{A}B$ is an EPI!
  - Check (B): $A\overline{B}\overline{C}$ covers $\{8, 9\}$. `8` is also in $\{0(d), 8\}$ and $\{8, 10\}$. `9` is also in $\{9, 13\}$. Wait—is `8` covered by $\{8, 10\}$ ($A\overline{B}\overline{D}$)? Yes! Is `9` covered by $\{9, 13\}$ ($A\overline{C}D$)? Yes! So $\{8, 9\}$ is NOT essential.
  - Check (C): $BD$ covers $\{5, 7(d), 13, 15(d)\}$, while `5` is in $\overline{A}B$ and `13` is in $A\overline{C}D$. Not essential.
  - Check (D): $A\overline{C}D$ covers $\{9, 13\}$, and `13` is also covered by $BD$. Not essential.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q47` | CS 2024 | MSQ (2M) | Boolean Function Minterms & Maxterms | `A;B` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q24` | CS 2025 | MSQ (1M) | 3-Variable Majority Boolean Function Identities | `B;D` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q42` | CS 2025 | MCQ (2M) | 4-Variable K-Map Boolean Minimization | `A` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q21` | CS 2026 | MSQ (1M) | Boolean Expression Equivalence with XOR | `A;C` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q48` | CS 2026 | MSQ (2M) | Multiple Minimal SOP Expressions via K-Map | `B;D` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Distributivity**: $a + bc = (a+b)(a+c)$
- **De Morgan**: $\overline{a+b} = \overline{a}\overline{b}$, $\overline{ab} = \overline{a} + \overline{b}$
- **Consensus**: $xy + \overline{x}z + yz = xy + \overline{x}z$
- **Shannon Expansion**: $f(x, \dots) = x f(1, \dots) + \overline{x} f(0, \dots)$
- **Counts ($n$ vars)**: Total functions $= 2^{2^n}$; Self-dual $= 2^{2^{n-1}}$; Minterms $= 2^n$.
- **K-Map**: Group sizes must be $2^k$. EPI = PI covering at least one `1`-minterm uniquely.
- **QM Method**: Group by popcount $\to$ merge Hamming distance 1 $\to$ unchecked = PIs $\to$ PI chart on required `1`-minterms only $\to$ pick EPIs $\to$ Petrick/dominance.

### Mistakes to Avoid
1. Counting don't cares (`X`) as required minterms when finding EPIs.
2. Assuming minimal SOP always gives minimum 2-input NAND gates (factoring can beat 2-level SOP).
3. Forgetting wrap-around adjacency in K-maps.

### Quick Recall Questions
1. *What is the dual of $A + \overline{B}C$?* $\to A(\overline{B} + C)$.
2. *If $f(A,B,C)$ has 3 minterms, how many maxterms does $\overline{f}$ have?* $\to 3$ (since $\overline{f} = \prod M(\text{minterm indices of } f)$).
3. *Can a cyclic K-map have any EPI?* $\to$ No, by definition a cyclic K-map has zero EPIs.

---

## J. Mastery Test

**Time**: 15 Minutes | **Total Marks**: 10 | **Negative Marking**: $-1/3$ for MCQs, $0$ for MSQ/NAT.

1. **(2 Marks — MCQ)** The minimal SOP form of $f(A, B, C, D) = \sum m(1, 3, 4, 6, 8, 9, 11, 13, 15) + d(0, 2, 14)$ has how many literals?
   - (A) 6
   - (B) 7
   - (C) 8
   - (D) 9

2. **(2 Marks — MSQ)** Which of the following Boolean identities are ALWAYS true?
   - (A) $A \oplus B = \overline{A} \oplus \overline{B}$
   - (B) $A \oplus (B + C) = (A \oplus B) + (A \oplus C)$
   - (C) $(A + B)(\overline{A} + C) = AC + \overline{A}B$
   - (D) $AB + \overline{A}C + BC = AB + \overline{A}C$

3. **(2 Marks — NAT)** How many 3-variable Boolean functions $f(x, y, z)$ satisfy $f(x, y, z) = f(\overline{x}, \overline{y}, \overline{z})$?

4. **(2 Marks — MCQ)** What is the minimum number of 2-input NAND gates required to implement $F = A + BC$ (assuming complemented inputs are NOT available)?
   - (A) 3
   - (B) 4
   - (C) 5
   - (D) 6

5. **(2 Marks — NAT)** In the Quine-McCluskey method for $f(A, B, C, D) = \sum m(0, 1, 2, 3, 5, 7, 8, 9, 11, 15)$, how many Prime Implicants are generated in total?

---

### Mastery Test Answer Key & Solutions
1. **Answer: (C) 8**
   - Required minterms `{1, 3, 4, 6, 8, 9, 11, 13, 15}` are minimally covered by four 4-cell quads (using don't cares `0, 2`):
     - $\overline{B}D$ (`1, 3, 9, 11`) — 2 literals
     - $AD$ (`9, 11, 13, 15`) — 2 literals
     - $\overline{A}\overline{D}$ (`0(d), 2(d), 4, 6`) — 2 literals
     - $\overline{B}\overline{C}$ (`0(d), 1, 8, 9`) — 2 literals
   - Total literals $= 2 + 2 + 2 + 2 = 8$.
2. **Answer: (A), (C), (D)**
   - (A) $\overline{A} \oplus \overline{B} = \overline{A}B + A\overline{B} = A \oplus B$. True.
   - (B) Test $A=1, B=1, C=0$: LHS $= 1 \oplus 1 = 0$, RHS $= (1\oplus 1) + (1\oplus 0) = 0 + 1 = 1$. False!
   - (C) Transposition theorem: True.
   - (D) Consensus theorem: True.
3. **Answer: 16**
   - $f(x,y,z) = f(\overline{x},\overline{y},\overline{z})$ pairs the $2^3 = 8$ rows into 4 complementary pairs; each pair has 2 choices ($00$ or $11$) $\implies 2^4 = 16$.
4. **Answer: (A) 3**
   - $F = A + BC = \overline{\overline{A} \cdot \overline{BC}}$.
   - Gate 1: $\overline{A} = \text{NAND}(A, A)$; Gate 2: $\overline{BC} = \text{NAND}(B, C)$; Gate 3: $\text{NAND}(\overline{A}, \overline{BC}) = A + BC$. Total = 3 gates.
5. **Answer: 5**
   - The 5 Prime Implicants are: `(0,1,2,3)` = $\overline{A}\overline{B}$, `(0,1,8,9)` = $\overline{B}\overline{C}$, `(1,3,5,7)` = $\overline{A}D$, `(1,3,9,11)` = $\overline{B}D$, and `(3,7,11,15)` = $CD$.

**Mastery Criteria**: Score $\ge 8/10$ without notes before moving to `02_Combinational_Circuits.md`.
