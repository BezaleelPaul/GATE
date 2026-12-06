# Functional Dependencies, Integrity Constraints & Normalization

- **Syllabus IDs**: `CS-DB-003`, `DA-DBW-002`
- **Paper(s)**: Shared (CS + DA)
- **Sources**: `SRC-001` (GATE 2027 CS Syllabus), `SRC-002` (GATE 2027 DA Syllabus), `SRC-008` (Silberschatz, Korth & Sudarshan — *Database System Concepts*, 7th Ed.)

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`CS-DB-003`)**: *"Integrity constraints, normal forms."* (under Section 9: Databases)
- **GATE DA (`DA-DBW-002`)**: *"integrity constraints, normal form,"* (under Section 5: Database Management and Warehousing)

### Unique Syllabus IDs
- `CS-DB-003`: Functional Dependencies, Integrity Constraints & Normalization (1NF–BCNF, 3NF)
- `DA-DBW-002`: Integrity Constraints & Normal Forms

### Prerequisites
- Module 01: `01_ER_Model_and_Relational_Model.md` (Superkeys, Candidate Keys, Prime/Non-Prime Attributes, Foreign Keys)

### Related CS / DA Topics
- **Shared Core**: Both GATE CS and GATE DA test finding all candidate keys, computing attribute closures and minimal covers, identifying the highest normal form of a relation (1NF, 2NF, 3NF, BCNF), and checking lossless-join and dependency-preserving decompositions.
- **CS Emphasis**: Deep proofs/applications of Armstrong's axioms, Chase algorithm for $k$-way lossless decomposition, 3NF synthesis vs. BCNF decomposition trade-offs, and 4NF (multivalued dependencies).
- **DA Emphasis**: Integrity constraints in schema design and eliminating update anomalies in operational OLTP tables before ETL into analytical warehouses.

---

## B. Fundamentals

### 1. Why Does Normalization Exist? (The Redundancy & Anomaly Problem)
Suppose we store student and department info in a single flat table:
`Student_Dept(RollNo, SName, DeptID, DeptName, HOD)`

If 500 students belong to the `CS` department, then `(CS, Computer Science, Dr. Rao)` is repeated **500 times**! This redundancy causes three **Modification Anomalies**:
1. **Insertion Anomaly**: You *cannot* insert a newly created department (`AI`, `Artificial Intelligence`, `Dr. Sen`) until at least one student enrolls in it (because `RollNo` is the Primary Key and cannot be `NULL`).
2. **Deletion Anomaly**: If the last student in the `AI` department graduates and is deleted, you *accidentally lose* all information about the `AI` department (`DeptName`, `HOD`).
3. **Update Anomaly**: If `Dr. Rao` steps down and `Dr. Patel` becomes HOD of `CS`, you must update 500 rows. If you miss even one row, the database enters an **inconsistent state**.

**Normalization** is the systematic process of decomposing a bad relation into smaller, well-structured relations to eliminate redundancy and anomalies *without losing data* (**lossless join**) and ideally *without losing constraints* (**dependency preservation**).

### 2. Integrity Constraints (Review & Formalization)
1. **Domain Constraint**: Every attribute value $t[A]$ must belong to $\text{dom}(A)$ (or be `NULL`).
2. **Key Constraint**: No two distinct tuples can have identical values for all attributes in a superkey.
3. **Entity Integrity Constraint**: No attribute of the Primary Key can be `NULL`.
4. **Referential Integrity Constraint**: A Foreign Key in $R_1$ must match an existing candidate key value in $R_2$ or be `NULL`.
   - *Enforcement Actions on `DELETE` / `UPDATE` of referenced tuple*: `RESTRICT` (reject), `CASCADE` (propagate delete/update), `SET NULL`, `SET DEFAULT`.

### 3. Functional Dependencies (FDs)
Let $R$ be a relation schema and $X, Y \subseteq R$.
A **Functional Dependency** $X \to Y$ ("$X$ functionally determines $Y$") holds on $R$ if, for **every valid instance** $r(R)$ and any two tuples $t_1, t_2 \in r$:
$$t_1[X] = t_2[X] \implies t_1[Y] = t_2[Y]$$
- **Important**: An FD is a *semantic constraint* over *all possible* instances, not just one snapshot table! You can *disprove* an FD using a single counterexample instance (two tuples with same $X$ and different $Y$), but you can *never prove* an FD from one sample instance alone.
- **Trivial FD**: $X \to Y$ is trivial if $Y \subseteq X$ (always holds, e.g., $AB \to A$).
- **Non-trivial FD**: $Y \not\subseteq X$.
- **Completely Non-trivial FD**: $X \cap Y = \emptyset$.

---

## C. Complete Conceptual Coverage

### 1. Armstrong's Axioms (Sound & Complete Inference Rules)
Given a set of FDs $F$, the **Closure of $F$** ($F^+$) is the set of *all* FDs logically implied by $F$.
Armstrong's three axioms are **sound** (never derive false FDs) and **complete** (derive *all* implied FDs):

1. **Reflexivity**: If $Y \subseteq X$, then $X \to Y$.
2. **Augmentation**: If $X \to Y$, then $XZ \to YZ$ (for any attribute set $Z$).
3. **Transitivity**: If $X \to Y$ and $Y \to Z$, then $X \to Z$.

**Three Useful Derived Rules** (proved from the 3 axioms):
4. **Union**: If $X \to Y$ and $X \to Z$, then $X \to YZ$.
   - *Proof*: $X \to Y \xrightarrow{\text{Aug}(X)} X \to XY$; $X \to Z \xrightarrow{\text{Aug}(Y)} XY \to YZ$; by Transitivity, $X \to YZ$.
5. **Decomposition**: If $X \to YZ$, then $X \to Y$ and $X \to Z$.
   - *Proof*: $YZ \to Y$ (Reflexivity) + $X \to YZ \xrightarrow{\text{Trans}}$ $X \to Y$.
6. **Pseudotransitivity**: If $X \to Y$ and $WY \to Z$, then $WX \to Z$.
   - *Proof*: $X \to Y \xrightarrow{\text{Aug}(W)} WX \to WY$; with $WY \to Z \xrightarrow{\text{Trans}}$ $WX \to Z$.

> **Warning (Common Fallacy)**: Decomposition applies ONLY to the **RHS**, NEVER to the **LHS**! If $AB \to C$, it does **NOT** imply $A \to C$ or $B \to C$.

### 2. Attribute Closure ($X^+$) & Candidate Key Finding
Instead of computing $F^+$ (which can be exponential), we compute the **Attribute Closure $X^+$** (all attributes functionally determined by $X$ under $F$) in $O(|F| \cdot |R|)$ time:
```text
Algorithm AttributeClosure(X, F):
    result = X
    repeat:
        changed = false
        for each FD (A -> B) in F:
            if A subset_of result and B not_subset_of result:
                result = result U B
                changed = true
    until not changed
    return result
```
- **Testing $X \to Y \in F^+$**: Simply check if $Y \subseteq X^+$.
- **Testing Superkey**: $X$ is a superkey iff $X^+ = R$.

**Systematic Algorithm to Find ALL Candidate Keys (L-R-LR-N Method)**:
Partition the attributes of $R$ into four disjoint sets based on where they appear in $F$:
- **N (Neither)**: Appear on neither LHS nor RHS of any non-trivial FD $\implies$ **MUST be in every CK**.
- **L (LHS only)**: Appear *only* on LHS $\implies$ **MUST be in every CK** (no FD can ever derive them!).
- **R (RHS only)**: Appear *only* on RHS $\implies$ **NEVER in any CK** (redundant, unless $R$ has no other way—actually if in R only, it is determined by something else, so adding it to a key is never minimal!).
- **LR (Both)**: Appear on both LHS and RHS $\implies$ **May or may not** be in a CK.

*Steps*:
1. Form the **Essential Core** $C = L \cup N$.
2. Compute $C^+$. If $C^+ = R$, then $C$ is the **unique** Candidate Key! Stop.
3. Otherwise, try adding 1 attribute at a time from $LR$, then 2 attributes at a time, etc., skipping supersets of already-found CKs, until all minimal superkeys are found.

### 3. Equivalence of FD Sets & Canonical (Minimal) Cover ($F_c$)
Two FD sets $F$ and $G$ are **equivalent** ($F \equiv G$) iff $F^+ = G^+$ (checked by verifying every FD in $F$ is implied by $G$, and every FD in $G$ is implied by $F$).

A **Canonical (Minimal) Cover $F_c$** is a minimal equivalent set of FDs with:
1. **Singleton RHS**: Every FD has the form $X \to A$ (single attribute on RHS).
2. **No Extraneous LHS Attributes**: For every $X \to A \in F_c$ and every $B \in X$, $(X - \{B\}) \to A$ is NOT implied by $F_c$.
3. **No Redundant FDs**: Removing any FD from $F_c$ changes $F_c^+$.

*Note*: A relation can have **more than one** minimal cover depending on the order in which redundant FDs/attributes are removed.

### 4. The Normal Forms Hierarchy (1NF $\supset$ 2NF $\supset$ 3NF $\supset$ BCNF $\supset$ 4NF)

1. **First Normal Form (1NF)**:
   - Every attribute domain contains only **atomic (indivisible)** values (no multivalued or composite attributes, no nested tables).

2. **Second Normal Form (2NF)**:
   - $R$ is in 1NF, AND there is **no partial dependency** of any *non-prime* attribute on any candidate key.
   - *Formal*: For every non-trivial FD $X \to A$, if $A$ is **non-prime**, then $X$ must **not** be a *proper subset* of any candidate key.
   - *Shortcut*: If every candidate key has size 1 (single attribute), $R$ is **automatically in 2NF**.

3. **Third Normal Form (3NF)**:
   - $R$ is in 2NF, AND there is **no transitive dependency** of any *non-prime* attribute on any candidate key.
   - *Formal (Exact Test)*: For **every** non-trivial FD $X \to A$ in $F^+$ (or in $F$ after splitting RHS):
     $$\text{Either } X \text{ is a Superkey} \quad \mathbf{OR} \quad A \text{ is a Prime Attribute}$$
   - *Shortcut*: If **all** attributes of $R$ are prime, $R$ is **automatically in 3NF**.

4. **Boyce-Codd Normal Form (BCNF)**:
   - *Formal (Exact Test)*: For **every** non-trivial FD $X \to A$ in $F^+$ (or in $F$):
     $$X \text{ MUST be a Superkey}$$
   - BCNF removes the "or $A$ is prime" loophole of 3NF.
   - *Shortcut*: Any **2-attribute relation** $R(A, B)$ is **always in BCNF**! (Check: only possible non-trivial FDs are $A \to B$ or $B \to A$; in either case the LHS is a superkey.)

5. **Fourth Normal Form (4NF)** *(briefly)*:
   - Addresses **Multivalued Dependencies (MVDs)** $X \twoheadrightarrow Y$ (when two independent multivalued attributes are stored in the same table).
   - $R$ is in 4NF iff for every non-trivial MVD $X \twoheadrightarrow Y$, $X$ is a superkey.

### 5. Properties of Decompositions

Let $R$ be decomposed into $D = \{R_1, R_2, \dots, R_k\}$ where $\bigcup_{i=1}^k R_i = R$.

#### A. Lossless-Join Property
A decomposition is **lossless** if $R_1 \bowtie R_2 \bowtie \dots \bowtie R_k = R$ for *every* valid instance $r(R)$ (no spurious tuples are generated!).
- **Binary Test ($k = 2$)**: Decomposition $\{R_1, R_2\}$ is lossless iff:
  $$(R_1 \cap R_2) \to R_1 \in F^+ \quad \mathbf{OR} \quad (R_1 \cap R_2) \to R_2 \in F^+$$
  *(i.e., the common attributes $R_1 \cap R_2$ must be a superkey of at least one of $R_1$ or $R_2$.)*
  - *Corollary*: If $R_1 \cap R_2 = \emptyset$, the join is a Cartesian product $\implies$ **lossy**!

- **General Test for $k \ge 2$ (The Chase Algorithm)**:
  1. Create a tableau (table) with $k$ rows (one per $R_i$) and $n$ columns (one per attribute $A_j \in R$).
  2. In row $i$, column $j$: put **`a_j`** (distinguished symbol) if $A_j \in R_i$, else put **`b_{i,j}`**.
  3. Repeatedly apply each FD $X \to Y \in F$: if two rows agree on all columns in $X$, make their $Y$-columns equal (if one has `a_j`, change the other to `a_j`; otherwise equate `b`'s).
  4. **Result**: The decomposition is **lossless** iff **some row becomes all `a`'s** (`a_1, a_2, ..., a_n`).

#### B. Dependency-Preserving Property
Let $F_i = \{ X \to Y \in F^+ \mid XY \subseteq R_i \}$ be the projection of $F^+$ onto $R_i$.
The decomposition is **dependency-preserving** iff:
$$(F_1 \cup F_2 \cup \dots \cup F_k)^+ = F^+$$
**Polynomial-Time Algorithm** (no need to compute $F^+$!):
For each FD $X \to Y \in F$, test whether $Y \subseteq \text{PreservedClosure}(X)$:
```text
result = X
repeat:
    for each R_i in D:
        t = ((result intersect R_i)+ under F) intersect R_i
        result = result U t
until result stops changing
```
If $Y \subseteq \text{result}$ for every $X \to Y \in F$, the decomposition is **dependency-preserving**.

### 6. Decomposition Algorithms

#### A. BCNF Decomposition Algorithm
*Goal*: Lossless-join decomposition into BCNF (may **not** preserve all dependencies!).
```text
Algorithm BCNF_Decompose(R, F):
    result = {R}
    while there is some R_i in result that is NOT in BCNF:
        find a non-trivial FD (X -> Y) in F_i that violates BCNF (X is not a superkey of R_i)
        replace R_i in result with:
            R_i1 = X U Y
            R_i2 = R_i - (Y - X)   // keep X as the common join key!
    return result
```
- **Guaranteed**: Every table is in BCNF, and the decomposition is **always lossless** (because $R_{i1} \cap R_{i2} = X$, and $X \to X \cup Y = R_{i1}$!).
- **Limitation**: Sometimes *cannot* preserve all FDs (e.g., $R(A,B,C)$ with $AB \to C, C \to A$).

#### B. 3NF Synthesis Algorithm (Bernstein's Algorithm)
*Goal*: **Both** lossless-join AND dependency-preserving decomposition into 3NF!
```text
Algorithm 3NF_Synthesize(R, F):
    1. Compute a minimal cover F_c of F.
    2. Group FDs in F_c with the SAME LHS: for each distinct LHS X,
       create a relation R_i = X U {all RHS attributes of X in F_c}.
    3. Remove any R_i that is a subset of another R_j.
    4. Check if ANY R_i contains a candidate key of R.
       If NOT, add one extra relation R_key = (any candidate key of R).
    return {all remaining R_i}
```
- Step 4 guarantees the **lossless-join** property; Step 2 guarantees **dependency preservation**.

---

## D. Mathematical Treatment

### 1. Comparing 3NF vs. BCNF Guarantees

| Property | 3NF (via Synthesis) | BCNF (via Decomposition) |
| :--- | :---: | :---: |
| Eliminates all FD-based redundancy? | No (allows $X \to A$ when $A$ is prime and $X$ is not SK) | **Yes** |
| **Lossless-Join** always achievable? | **Yes** | **Yes** |
| **Dependency-Preserving** always achievable? | **Yes** | **No** |

### 2. Counting Violations & Maximum Normal Form Logic
To find the **highest normal form** of $R$:
1. Find **all** candidate keys (so you know all **Prime** and **Non-Prime** attributes).
2. Check **BCNF** first: Does every non-trivial FD $X \to A \in F$ have $X$ as a superkey? If yes $\implies$ **BCNF**.
3. Check **3NF**: Does every non-trivial FD $X \to A \in F$ have ($X$ is superkey OR $A$ is prime)? If yes $\implies$ **3NF** (and NOT BCNF).
   - *Subtlety*: You only need to check FDs in $F$ (with singletons on RHS) for 3NF/BCNF! Why? Because if $F$ satisfies 3NF/BCNF, every implied FD in $F^+$ also satisfies it (proof by induction on Armstrong's axioms).
4. Check **2NF**: Does any non-trivial FD $X \to A \in F^+$ have $X \subsetneq CK$ and $A$ non-prime?
   - **CRITICAL**: For 2NF, checking only $F$ is **NOT** enough if there is a transitive chain! Always check $(X)^+$ for every **proper subset $X$ of every candidate key**: if $X^+$ contains *any* non-prime attribute, then $R$ is **NOT in 2NF** (it is only in **1NF**)!

---

## E. Worked Examples

### Example 1 (Beginner/Intermediate): Finding All Candidate Keys
**Problem**: Find all candidate keys of $R(A, B, C, D, E, F)$ with $F = \{AB \to C, \ C \to D, \ D \to BE, \ E \to F, \ F \to A\}$.

**Solution**:
- **L-R-LR-N classification**:
  - `A`: appears in `AB` (LHS) and `A` (RHS) $\to LR$
  - `B`: LHS (`AB`) and RHS (`BE`) $\to LR$
  - `C`: LHS (`C`) and RHS (`C`) $\to LR$
  - `D`: LHS (`D`) and RHS (`D`) $\to LR$
  - `E`: LHS (`E`) and RHS (`BE`) $\to LR$
  - `F`: LHS (`F`) and RHS (`F`) $\to LR$
  - Core $L \cup N = \emptyset$.
- Check singletons:
  - $A^+ = \{A\}$
  - $B^+ = \{B\}$
  - $C^+ = \{C, D, B, E, F, A\} = R \implies \mathbf{C}$ is a CK!
  - $D^+ = \{D, B, E, F, A, C\} = R \implies \mathbf{D}$ is a CK!
  - $E^+ = \{E, F, A\}$
  - $F^+ = \{F, A\}$
- Check pairs (excluding $C$ and $D$): from $\{A, B, E, F\}$:
  - $AB^+ = \{A, B, C, D, E, F\} = R \implies \mathbf{AB}$ is a CK!
  - $AE^+ = \{A, E, F\}$
  - $AF^+ = \{A, F\}$
  - $BE^+ = \{B, E, F, A, C, D\} = R \implies \mathbf{BE}$ is a CK!
  - $BF^+ = \{B, F, A, C, D, E\} = R \implies \mathbf{BF}$ is a CK!
  - $EF^+ = \{E, F, A\}$
- Check triples (excluding supersets of $AB, BE, BF$): only $\{A, E, F\}$ remains, and $AEF^+ = \{A, E, F\} \ne R$.
- **All Candidate Keys**: $\{C, D, AB, BE, BF\}$ (5 candidate keys).

---

### Example 2 (Intermediate): Computing Minimal Cover
**Problem**: Find a minimal cover of $F = \{A \to BC, \ B \to C, \ A \to B, \ AB \to C, \ AC \to D\}$.

**Solution**:
1. **Split RHS into singletons**:
   $F_1 = \{A \to B, \ A \to C, \ B \to C, \ AB \to C, \ AC \to D\}$ (removed duplicate $A \to B$).
2. **Eliminate extraneous LHS attributes**:
   - In $AB \to C$: check if $A$ is extraneous by computing $B^+$ under $F_1$: $B^+ = \{B, C\}$, which contains $C$! So $A$ is extraneous $\implies$ replace $AB \to C$ with $B \to C$ (already in $F_1$).
   - In $AC \to D$: check if $C$ is extraneous by computing $A^+$ under $F_1$: $A^+ = \{A, B, C, D\}$, which contains $D$! So $C$ is extraneous $\implies$ replace $AC \to D$ with $A \to D$.
   - Now $F_2 = \{A \to B, \ A \to C, \ B \to C, \ A \to D\}$.
3. **Eliminate redundant FDs**:
   - Test $A \to C$: remove it temporarily; compute $A^+$ under $\{A \to B, B \to C, A \to D\} \implies A^+ = \{A, B, C, D\} \ni C$. So $A \to C$ is redundant!
   - Test $A \to B$, $B \to C$, $A \to D$: none can be derived without themselves.
- **Minimal Cover $F_c$**: $\{A \to B, \ B \to C, \ A \to D\}$.

---

### Example 3 (GATE-Level): Highest Normal Form + 3NF Synthesis vs. BCNF
**Problem**: Consider $R(A, B, C)$ with $F = \{AB \to C, \ C \to A\}$.
1. Find the highest normal form of $R$.
2. Decompose $R$ into BCNF. Is it dependency-preserving?
3. Decompose $R$ into 3NF using Bernstein's synthesis.

**Solution**:
1. **Candidate Keys**: $B \in L$, so $B$ is in every CK. $B^+ = \{B\}$. $AB^+ = \{A, B, C\}$, $BC^+ = \{B, C, A\}$.
   CKs = $\{AB, BC\}$. Prime attributes = $\{A, B, C\}$ (all prime!).
   - Check BCNF: $C \to A$ is non-trivial, and $C$ is NOT a superkey ($C^+ = \{C, A\}$). $\implies$ **Not BCNF**.
   - Check 3NF: In $AB \to C$, $AB$ is SK. In $C \to A$, $A$ is prime. $\implies$ **In 3NF**.
   - **Highest Normal Form = 3NF**.
2. **BCNF Decomposition**:
   - Violating FD: $C \to A$.
   - $R_1 = \{C, A\}$ (CK: $C$, in BCNF).
   - $R_2 = \{A, B, C\} - \{A\} = \{B, C\}$ (2 attributes, in BCNF).
   - Lossless? $R_1 \cap R_2 = \{C\}$, and $C \to A$ makes $C$ a superkey of $R_1 \implies$ **Lossless**.
   - Dependency-preserving? $F_1 = \{C \to A\}$, $F_2 = \emptyset$. $(F_1 \cup F_2)^+$ cannot derive $AB \to C$! $\implies$ **NOT Dependency-Preserving**.
3. **3NF Synthesis**:
   - Minimal cover $F_c = \{AB \to C, \ C \to A\}$.
   - Relations from $F_c$: $R_1(A, B, C)$ and $R_2(C, A)$.
   - $R_2 \subseteq R_1$, so remove $R_2$. Result is $\{R(A, B, C)\}$ itself (already in 3NF!).

---

### Example 4 (Tricky): 3-Way Lossless Check with Chase Algorithm
**Problem**: $R(A, B, C, D)$ with $F = \{A \to B, \ B \to C, \ C \to D\}$ is decomposed into $R_1(A, B)$, $R_2(B, C)$, $R_3(C, D)$. Is this decomposition lossless?

**Solution (Chase Tableau)**:
Initial tableau:
- Row 1 ($R_1$): `a1, a2, b13, b14`
- Row 2 ($R_2$): `b21, a2, a3, b24`
- Row 3 ($R_3$): `b31, b32, a3, a4`

Apply FDs:
1. $B \to C$: Rows 1 and 2 agree on $B$ (`a2`), so equate $C$: `b13` becomes `a3`.
   - Row 1 is now: `a1, a2, a3, b14`.
2. $C \to D$: Rows 1 and 3 agree on $C$ (`a3`), so equate $D$: `b14` becomes `a4`.
   - Row 1 is now: `a1, a2, a3, a4` (**all `a`'s!**).
- **Conclusion**: **Lossless!**

---

## F. GATE Problem-Solving

### Common Question Patterns
1. **"What is the highest normal form of $R$?"**:
   - Follow the strict top-down ladder: **BCNF $\to$ 3NF $\to$ 2NF $\to$ 1NF**.
   - Shortcut: If all attributes are prime, it's at least **3NF**. If all CKs are single-attribute, it's at least **2NF**.
2. **"Which of the following decompositions is lossless and dependency-preserving?"**:
   - Check **lossless first** (fastest elimination): for 2 tables, check if $(R_1 \cap R_2)^+$ contains all of $R_1$ or all of $R_2$.
   - Then check **dependency preservation**: for each FD $X \to Y \in F$, see if you can reach $Y$ from $X$ using FDs restricted to individual $R_i$'s.
3. **"Can every relation be decomposed into BCNF losslessly?"**: **Yes** (always). **"Into BCNF dependency-preservingly?"**: **No** (not always).

### Common Traps
- **Trap 1 (Checking 2NF only on $F$, not $F^+$)**: Suppose $R(A, B, C, D)$ has $F = \{AB \to C, \ B \to D, \ D \to E\}$ (say $R(A,B,C,D,E)$). CK is $AB$. $B \to D$ is a partial dependency, and $B \to E$ (via transitivity) is also a partial dependency. Always compute $(X)^+$ for proper subsets of CKs!
- **Trap 2 (Testing BCNF on $R_i$ using only $F$ instead of $F^+$)**: When $R$ is decomposed into $R_i$, an FD in $F^+$ (projected onto $R_i$) might violate BCNF in $R_i$ even if it wasn't explicitly written in $F$!
- **Trap 3 (Assuming $R_1 \cap R_2$ must be a *Candidate* Key for lossless join)**: It only needs to be a **Superkey** of $R_1$ or $R_2$.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ]
Consider $R(A, B, C, D)$ with $F = \{A \to B, \ B \to C, \ C \to A\}$. What is the highest normal form of $R$?
- (A) 1NF
- (B) 2NF
- (C) 3NF
- (D) BCNF

**Solution**:
- $D \in N$ (appears nowhere), so $D$ must be in every CK.
- $AD^+ = \{A,B,C,D\}$, $BD^+ = \{A,B,C,D\}$, $CD^+ = \{A,B,C,D\}$.
- CKs = $\{AD, BD, CD\}$. Prime attributes = $\{A, B, C, D\}$ (all attributes are prime!).
- Check BCNF: $A \to B$ has LHS $A$, which is NOT a superkey ($A^+ = \{A,B,C\}$ lacks $D$). $\implies$ Not BCNF.
- Check 3NF: Every attribute is prime $\implies$ automatically in 3NF!
- **Correct Answer: (C)**.
- *Why distractors are wrong*: (D) forgets that $D$ is missing from $A^+, B^+, C^+$, so $A, B, C$ are not superkeys; (A)/(B) miss that all attributes are prime.

### Q2. [ORIGINAL PRACTICE — NAT]
How many candidate keys does $R(A, B, C, D, E)$ have under $F = \{A \to BC, \ CD \to E, \ B \to D, \ E \to A\}$?

**Solution**:
- No attribute is in $N$ or $L$ ($A,B,C,D,E$ all appear on both sides).
- Singletons: $A^+ = \{A,B,C,D,E\} = R$ (CK: $A$). $E^+ = \{E,A,B,C,D\} = R$ (CK: $E$).
- $B^+ = \{B,D\}$, $C^+ = \{C\}$, $D^+ = \{D\}$.
- Pairs from $\{B, C, D\}$:
  - $BC^+ = \{B, C, D\}$
  - $BD^+ = \{B, D\}$
  - $CD^+ = \{C, D, E, A, B\} = R$ (CK: $CD$).
- Triple $\{B, C, D\}$ is a superset of $CD$, so not minimal.
- CKs = $\{A, E, CD\}$ $\implies$ **3** candidate keys.
**Answer: 3**.

### Q3. [ORIGINAL PRACTICE — MSQ]
Let $R(A, B, C, D)$ with $F = \{AB \to C, \ C \to D, \ D \to A\}$ be decomposed into $R_1(A, B, C)$ and $R_2(C, D)$. Which of the following statements are TRUE?
- (A) The decomposition is lossless.
- (B) The decomposition is dependency-preserving.
- (C) Both $R_1$ and $R_2$ are in BCNF.
- (D) $R_1$ is in 3NF, and $R_2$ is in BCNF.

**Solution**:
- **(A) TRUE**: $R_1 \cap R_2 = \{C\}$, and $C \to D$ makes $C$ a superkey of $R_2(C, D)$.
- **(B) FALSE**: $D \to A$ spans $R_2$ and $R_1$ and is NOT implied by $F_1 \cup F_2$ ($F_1 = \{AB \to C, C \to A\}$? Wait: $C \to D \to A \implies C \to A \in F_1$, $F_2 = \{C \to D\}$. From $\{AB \to C, C \to A, C \to D\}$, $D^+ = \{D\}$, so $D \to A$ is LOST!).
- **(C) FALSE**: In $R_1(A, B, C)$, $C \to A$ holds (via $C \to D \to A$), and CKs of $R_1$ are $AB$ and $BC$, so $C$ is NOT a superkey of $R_1$. Thus $R_1$ is NOT in BCNF.
- **(D) TRUE**: $R_1$ has CKs $\{AB, BC\}$, so all of $A, B, C$ are prime $\implies R_1$ is in 3NF. $R_2(C, D)$ has 2 attributes $\implies R_2$ is in BCNF.
- **Correct Answers: (A), (D)**.

### Q4. [ORIGINAL PRACTICE — MCQ]
Which of the following statements is **FALSE**?
- (A) Every relation with 2 attributes is in BCNF.
- (B) Every binary decomposition produced by the BCNF decomposition algorithm is lossless.
- (C) If $R$ is in BCNF, then $R$ has no non-trivial functional dependencies.
- (D) Every relation in BCNF is also in 3NF.

**Solution**:
- **(C) is FALSE**: A BCNF relation *can* have non-trivial FDs (e.g., `RollNo -> Name`), as long as the LHS of every non-trivial FD is a superkey!
- **Correct Answer: (C)**.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q22` | CS 2024 | MSQ (1M) | First Normal Form (1NF) Properties | `A;C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q44` | CS 2024 | MSQ (2M) | Armstrong's Axioms for Functional Dependencies | `B;C;D` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q47` | CS 2025 | MSQ (2M) | BCNF, 3NF, and Lossless Join Decomposition | `B;C` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q30` | CS 2026 | MSQ (1M) | Inference Rules for Functional Dependencies | `C;D` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q31` | CS 2026 | MSQ (1M) | Dependency Preservation in 1NF, 2NF, 3NF, BCNF | `A;B;C` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q65` | CS 2026 | NAT (2M) | Counting Superkeys from Candidate Keys | `6 to 6` | `PYQ_DATABASE/CS/CS_2026.md` |
| `DA-2025-Q16` | DA 2025 | MCQ (1M) | Dependency-Preserving Decomposition & Joins | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q57` | DA 2025 | MSQ (2M) | Functional Dependencies, Candidate Keys & Normal Forms | `B;D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q17` | DA 2026 | MCQ (1M) | Candidate Keys from Functional Dependencies | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q26` | DA 2026 | MSQ (1M) | Referential Integrity & Foreign Key Operations | `A;B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q61` | DA 2026 | NAT (2M) | ER Model with Multi-Valued Attribute Mapping | `4 to 4` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary & Rules
1. **Armstrong's Axioms**: Reflexivity ($Y \subseteq X \implies X \to Y$), Augmentation, Transitivity. (Never decompose LHS!)
2. **Normal Forms**:
   - **1NF**: Atomic values.
   - **2NF**: No partial dep of non-prime on CK (auto if all CKs have size 1).
   - **3NF**: $\forall$ non-trivial $X \to A$, $X$ is SK **OR** $A$ is prime (auto if all attrs prime).
   - **BCNF**: $\forall$ non-trivial $X \to A$, $X$ is SK (auto if $|R| \le 2$).
3. **Lossless Binary Test**: $(R_1 \cap R_2) \to R_1$ OR $(R_1 \cap R_2) \to R_2$ in $F^+$.
4. **3NF Synthesis**: Minimal cover $\to$ group by LHS $\to$ drop subsets $\to$ add a CK if none present. Always lossless & dependency-preserving.
5. **BCNF Decomposition**: Split violating $X \to Y$ into $X \cup Y$ and $R - (Y - X)$. Always lossless, may lose dependencies.

### Quick Recall Questions
1. *If a relation has only 1 candidate key of size 1, what is the minimum normal form it is guaranteed to satisfy?* **2NF** (cannot have a proper non-empty subset of a size-1 key).
2. *Does 3NF always guarantee dependency preservation?* **Yes** (via Bernstein's synthesis).
3. *If $R_1 \cap R_2 = \emptyset$, can $\{R_1, R_2\}$ ever be lossless?* **No** (unless one of the relations has at most 1 tuple in every possible instance, which doesn't hold for general schemas).

---

## J. Mastery Test
**Instructions**: 5 questions | 15 minutes | Total Marks: 8 (Q1–Q2: 1 mark, Q3–Q5: 2 marks). Target: $\ge 80\%$.

1. **[1 Mark — MCQ]** Which of the following is NOT a sound rule of inference for functional dependencies?
   - (A) If $X \to Y$ and $Y \to Z$, then $X \to Z$.
   - (B) If $X \to Y$ and $Z \to W$, then $XZ \to YW$.
   - (C) If $XY \to Z$, then $X \to Z$ and $Y \to Z$.
   - (D) If $X \to Y$ and $WY \to Z$, then $WX \to Z$.

2. **[1 Mark — NAT]** Consider $R(A, B, C, D)$ with $F = \{A \to B, \ B \to C, \ C \to D\}$. How many candidate keys does $R$ have?

3. **[2 Marks — MCQ]** Consider $R(A, B, C, D, E)$ with $F = \{AB \to C, \ B \to D, \ D \to E\}$. What is the highest normal form of $R$?
   - (A) 1NF
   - (B) 2NF
   - (C) 3NF
   - (D) BCNF

4. **[2 Marks — MSQ]** $R(A, B, C, D)$ with $F = \{A \to B, \ B \to C, \ C \to D\}$ is decomposed into $R_1(A, B, C)$ and $R_2(B, D)$. Which of the following are TRUE?
   - (A) The decomposition is lossless.
   - (B) The decomposition is dependency-preserving.
   - (C) $R_2$ is in BCNF.
   - (D) $R_1$ is in BCNF.

5. **[2 Marks — NAT]** What is the minimum number of FDs in any minimal cover of $F = \{A \to B, \ B \to C, \ C \to A, \ A \to C, \ B \to A, \ C \to B\}$?

### Answer Key & Solutions
1. **(C)** — Cannot decompose the LHS of an FD!
2. **1** — $A \in L$, and $A^+ = \{A,B,C,D\} = R$, so $A$ is the unique CK.
3. **(A) 1NF** — $AB$ is the unique CK. $B \subsetneq AB$ and $B^+ = \{B, D, E\}$ determines non-prime attributes $D$ and $E$ (partial dependency) $\implies$ violates 2NF!
4. **(A), (C)** — $R_1 \cap R_2 = \{B\}$, and $B^+ = \{B, C, D\} \supseteq R_2$, so lossless. $C \to D$ is lost (neither in $R_1$ nor $R_2$), so NOT dependency-preserving. $R_2(B,D)$ has 2 attributes $\implies$ BCNF. $R_1(A,B,C)$ has $B \to C$ where $B$ is not SK of $R_1$ $\implies$ not BCNF.
5. **3** — All three attributes are mutually equivalent ($A \leftrightarrow B \leftrightarrow C$), which forms a single 3-cycle of 3 FDs (e.g., $\{A \to B, B \to C, C \to A\}$).
