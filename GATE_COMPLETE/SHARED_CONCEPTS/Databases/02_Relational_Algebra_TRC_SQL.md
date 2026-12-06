# Relational Algebra, Tuple Relational Calculus & SQL

- **Syllabus IDs**: `CS-DB-002`, `DA-DBW-001`
- **Paper(s)**: Shared (CS + DA)
- **Sources**: `SRC-001` (GATE 2027 CS Syllabus), `SRC-002` (GATE 2027 DA Syllabus), `SRC-008` (Silberschatz, Korth & Sudarshan — *Database System Concepts*, 7th Ed.)

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`CS-DB-002`)**: *"Relational model: relational algebra, tuple calculus, SQL."* (under Section 9: Databases)
- **GATE DA (`DA-DBW-001`)**: *"ER-model, relational model: relational algebra, tuple calculus, SQL,"* (under Section 5: Database Management and Warehousing)

### Unique Syllabus IDs
- `CS-DB-002`: Relational Algebra, Tuple Relational Calculus & SQL
- `DA-DBW-001`: ER Model, Relational Algebra, Tuple Calculus & SQL (Querying portion covered here; ER & Relational Model schema covered in Module 01)

### Prerequisites
- Module 01: `01_ER_Model_and_Relational_Model.md` (Relations, schemas, tuples, keys, foreign keys)
- Propositional & First-Order Predicate Logic ($\forall, \exists, \neg, \land, \lor, \implies$)

### Related CS / DA Topics
- **Shared Core**: Both GATE CS and GATE DA heavily test equivalence between Relational Algebra (RA), Tuple Relational Calculus (TRC), and SQL—especially universal quantification ("for all" / Division), `NOT IN` vs `NOT EXISTS` with `NULL`s, `GROUP BY`/`HAVING`, and join cardinality bounds.
- **CS Emphasis**: Formal RA operator completeness, RA query tree equivalence/optimization, TRC safety, and tricky nested correlated SQL queries.
- **DA Emphasis**: Practical SQL analytics (`GROUP BY`, `HAVING`, aggregates, outer joins, self-joins) used in data pipelines and warehousing.

---

## B. Fundamentals

### 1. Why Three Query Languages?
A database query language answers questions over relations. There are two fundamentally different paradigms:
1. **Procedural Language (Relational Algebra — RA)**: You specify **HOW** to compute the answer step-by-step using a sequence of operations on tables (like an execution plan).
2. **Declarative (Non-Procedural) Language (Tuple Relational Calculus — TRC & SQL)**: You specify **WHAT** you want (a logical predicate the result tuples must satisfy), and the DBMS query optimizer figures out *how* to execute it.

> **Codd's Theorem**: Basic Relational Algebra (6 fundamental operators), **Safe** Tuple Relational Calculus, and **Safe** Domain Relational Calculus all have the **exact same expressive power** (called *relationally complete*). SQL extends this with aggregation, grouping, sorting, and multiset (bag) semantics.

### 2. Set Semantics vs. Multiset (Bag) Semantics
- **Relational Algebra & TRC** operate on **sets**: duplicate tuples are *automatically eliminated*.
- **SQL** operates on **multisets (bags)**: duplicate tuples are *kept* unless you explicitly use `DISTINCT`, `UNION`, `INTERSECT`, or `EXCEPT`.

---

## C. Complete Conceptual Coverage

### 1. Relational Algebra (RA)

#### A. The 6 Fundamental (Primitive) Operators
No fundamental operator can be expressed in terms of the other 5.

1. **Selection ($\sigma_p(R)$)** — *Unary, Horizontal filter*:
   - Returns all tuples $t \in R$ that satisfy predicate $p$.
   - $\sigma_p(R) = \{ t \mid t \in R \land P(t) \}$.
   - Schema of output = Schema of $R$. Cardinality: $0 \le |\sigma_p(R)| \le |R|$.

2. **Projection ($\pi_{A_1, \dots, A_k}(R)$)** — *Unary, Vertical filter*:
   - Returns only the specified attributes $A_1, \dots, A_k$, **eliminating duplicate tuples**.
   - Cardinality: $1 \le |\pi_A(R)| \le |R|$ (if $R \ne \emptyset$; $0$ if $R = \emptyset$).

3. **Union ($R \cup S$)** — *Binary*:
   - Requires **Union Compatibility**:
     1. $R$ and $S$ must have the **same arity** (number of attributes).
     2. Corresponding attributes must have **compatible domains**.
   - Returns tuples in $R$ or $S$ (or both), duplicates removed.

4. **Set Difference ($R - S$)** — *Binary*:
   - Requires Union Compatibility.
   - Returns tuples in $R$ that are **not** in $S$. (Note: $R - S \ne S - R$).

5. **Cartesian Product ($R \times S$)** — *Binary*:
   - Combines every tuple $r \in R$ with every tuple $s \in S$.
   - Schema: $\text{attr}(R) \cup \text{attr}(S)$ (rename if attribute names collide).
   - Cardinality: $|R \times S| = |R| \cdot |S|$.

6. **Rename ($\rho_{X(A_1, \dots, A_n)}(R)$)** — *Unary*:
   - Renames relation $R$ to $X$ and/or attributes to $A_1, \dots, A_n$. Essential for **self-joins** (joining $R$ with itself).

#### B. Derived Operators (Expressible via the 6 Fundamental Ones)

1. **Set Intersection ($R \cap S$)**:
   $$R \cap S = R - (R - S) = S - (S - R)$$
   *(Requires union compatibility.)*

2. **Theta Join ($R \bowtie_\theta S$)** and **Equijoin**:
   $$R \bowtie_\theta S = \sigma_\theta(R \times S)$$
   - When $\theta$ uses only equality (`=`), it is an **Equijoin**.

3. **Natural Join ($R \bowtie S$)**:
   - Joins $R$ and $S$ by equating all **common attributes** $C = \text{attr}(R) \cap \text{attr}(S)$, and **projects out the duplicate copy** of $C$:
     $$R \bowtie S = \pi_{\text{attr}(R) \cup \text{attr}(S)}\left(\sigma_{R.C_1 = S.C_1 \land \dots \land R.C_k = S.C_k}(R \times S)\right)$$
   - *Edge Case*: If $R$ and $S$ have **no common attributes** ($C = \emptyset$), then $R \bowtie S = R \times S$!

4. **Division ($R \div S$, or $R / S$)**:
   - **Purpose**: Answers *"for all"* queries (e.g., "Find students who enrolled in **all** courses in $S$").
   - **Precondition**: Let $\text{attr}(R) = A \cup B$ and $\text{attr}(S) = B$ (with $B \subseteq \text{attr}(R)$ and $A = \text{attr}(R) - \text{attr}(S) \ne \emptyset$).
   - **Definition**:
     $$R \div S = \{ t[A] \mid t \in R \land \forall s \in S, \ (t[A], s) \in R \}$$
   - **Derivation from Fundamental Operators** (3 steps):
     1. All candidate $A$-values: $\pi_A(R)$.
     2. All *ideal* pairs if every candidate $A$ matched every $B$ in $S$: $\pi_A(R) \times S$.
     3. Pairs that are **missing** from $R$ (disqualifying pairs): $(\pi_A(R) \times S) - R$.
     4. Disqualified $A$-values: $\pi_A\big((\pi_A(R) \times S) - R\big)$.
     5. Qualified $A$-values = All candidates minus disqualified:
        $$R \div S = \pi_A(R) - \pi_A\big((\pi_A(R) \times S) - R\big)$$
   - *Edge Case*: If $S = \emptyset$, then $(\pi_A(R) \times \emptyset) - R = \emptyset$, so $R \div \emptyset = \pi_A(R)$ (vacuously true!).

5. **Outer Joins** (Preserve unmatched tuples by padding with `NULL`):
   - **Left Outer Join ($R \mathbin{⟕} S$)**: All tuples of $R \bowtie S$, plus unmatched tuples of $R$ padded with `NULL`s for $S$-only attributes.
   - **Right Outer Join ($R \mathbin{⟖} S$)**: All tuples of $R \bowtie S$, plus unmatched tuples of $S$ padded with `NULL`s for $R$-only attributes.
   - **Full Outer Join ($R \mathbin{⟗} S$)**: Preserves unmatched tuples from *both* $R$ and $S$.

6. **Semijoin ($R \ltimes S$)** and **Antijoin ($R \triangleright S$)**:
   - $R \ltimes S = \pi_{\text{attr}(R)}(R \bowtie S)$ (tuples in $R$ that have at least one match in $S$).
   - $R \triangleright S = R - (R \ltimes S)$ (tuples in $R$ that have *no* match in $S$).

#### C. Extended Relational Algebra
- **Generalized Projection**: $\pi_{F_1, F_2, \dots, F_k}(R)$ where $F_i$ can be arithmetic expressions (`Salary * 1.1`).
- **Grouping & Aggregation**: $_{G_1, \dots, G_m}\mathcal{G}_{F_1(A_1), \dots, F_k(A_k)}(R)$ (groups by $G_i$ and computes `SUM`, `AVG`, `COUNT`, `MIN`, `MAX`).

---

### 2. Tuple Relational Calculus (TRC)

#### Syntax & Semantics
A TRC query has the form:
$$\{ t \mid P(t) \}$$
where $t$ is a **tuple variable** (the *free* variable representing the output tuple) and $P(t)$ is a first-order logic formula.

**Atomic Formulas**:
- $s \in R$ (tuple $s$ belongs to relation $R$)
- $s.A \ \text{op} \ u.B$ or $s.A \ \text{op} \ c$ (where $\text{op} \in \{=, \ne, <, \le, >, \ge\}$ and $c$ is a constant)

**Quantifiers**:
- **Existential ($\exists s \in R \ (Q(s))$)**: True if *at least one* tuple $s \in R$ makes $Q(s)$ true.
- **Universal ($\forall s \in R \ (Q(s))$)**: True if *every* tuple $s \in R$ makes $Q(s)$ true.
- **Implication inside $\forall$ (CRITICAL RULE!)**:
  - Correct: $\forall s \ (s \in S \implies Q(s))$ — read as: "for all tuples $s$, *if* $s$ is in $S$, *then* $Q(s)$ holds."
  - **WRONG**: $\forall s \ (s \in S \land Q(s))$ — this asserts that *every tuple in the universe* is in $S$, which is almost always false!
  - **Correct Existential**: $\exists s \ (s \in S \land Q(s))$ — NEVER use $\implies$ with $\exists$ (because $\exists s (s \in S \implies Q(s))$ is trivially true for any tuple *outside* $S$!).

**De Morgan's Equivalence for Quantifiers** (Bridge from TRC to SQL `NOT EXISTS`):
$$\forall s \in S \ (Q(s)) \quad \equiv \quad \neg \exists s \in S \ (\neg Q(s))$$

#### Safety of TRC Expressions
A TRC expression $\{ t \mid P(t) \}$ is **safe** if all values in the result come from the **domain of the formula** $\text{dom}(P)$ (constants in $P$ and values appearing in relations mentioned in $P$), guaranteeing a **finite** output.
- *Unsafe example*: $\{ t \mid \neg(t \in R) \}$ — returns infinitely many tuples not in $R$!

---

### 3. SQL (Structured Query Language)

#### Logical Execution Order of a `SELECT` Query
Knowing the logical execution order prevents 90% of SQL errors:
1. `FROM` / `JOIN` (build Cartesian product and apply join conditions)
2. `WHERE` (filter individual rows—*cannot use aggregate functions or SELECT aliases here!*)
3. `GROUP BY` (partition surviving rows into groups)
4. `HAVING` (filter *groups*—can use aggregates and grouping columns)
5. `SELECT` (compute expressions, aggregates, and `DISTINCT`)
6. `ORDER BY` (sort final output—can use `SELECT` aliases)
7. `LIMIT` / `OFFSET`

#### `NULL` and 3-Valued Logic (3VL)
SQL uses three truth values: `TRUE`, `FALSE`, `UNKNOWN`.
- Any arithmetic or comparison with `NULL` (e.g., `NULL = NULL`, `NULL != 5`, `NULL + 10`) evaluates to `UNKNOWN` (or `NULL`).
- Use `IS NULL` / `IS NOT NULL` to test for `NULL`.
- **Truth Tables**:
  - `TRUE AND UNKNOWN` = `UNKNOWN`; `FALSE AND UNKNOWN` = `FALSE`.
  - `TRUE OR UNKNOWN` = `TRUE`; `FALSE OR UNKNOWN` = `UNKNOWN`.
  - `NOT UNKNOWN` = `UNKNOWN`.
- **Crucial Rule**: `WHERE` keeps rows **only if** the condition evaluates to `TRUE` (`UNKNOWN` rows are *discarded*!).
  - **The `NOT IN` Trap**: `x NOT IN (2, NULL)` $\equiv$ `x != 2 AND x != NULL` $\equiv$ `x != 2 AND UNKNOWN` $\equiv$ `UNKNOWN` (or `FALSE` if `x=2`). Thus, `x NOT IN (subquery)` **always returns 0 rows** if the subquery returns even a single `NULL`! Always prefer `NOT EXISTS`!

#### Aggregate Functions & `NULL`
- `COUNT(*)`: Counts **all rows**, including rows with `NULL`s.
- `COUNT(col)`, `SUM(col)`, `AVG(col)`, `MIN(col)`, `MAX(col)`: **Ignore `NULL` values**!
  - Note: `AVG(col)` = `SUM(col) / COUNT(col)` (divides by *non-NULL* count, NOT `COUNT(*)`!).
  - On an empty set (or all-`NULL` column): `COUNT` returns `0`, while `SUM`, `AVG`, `MIN`, `MAX` return `NULL`.
- **Grouping rule**: Every non-aggregated column in `SELECT` (or `HAVING`) MUST appear in `GROUP BY` (in standard SQL).

---

## D. Mathematical Treatment

### 1. Cardinality Bounds for Binary Operations
Let $|R| = m$ and $|S| = n$ (assume $m, n \ge 0$).

| Operation | Minimum Cardinality | Maximum Cardinality | Notes / Conditions |
| :--- | :---: | :---: | :--- |
| $R \cup S$ | $\max(m, n)$ | $m + n$ | Min when one is subset of other; Max when disjoint |
| $R \cap S$ | $0$ | $\min(m, n)$ | Min when disjoint; Max when one is subset of other |
| $R - S$ | $\max(0, m - n)$ | $m$ | Min when $S$ covers as much of $R$ as possible |
| $R \times S$ | $m \cdot n$ | $m \cdot n$ | Always exact product |
| $R \bowtie S$ | $0$ | $m \cdot n$ | Max when join attribute has a single constant value in all tuples of $R$ and $S$ |
| $R \bowtie S$ ($C$ is PK of $S$, FK in $R$) | $0$ (if FK allows `NULL`) or $m$ (if `NOT NULL`) | $m$ | Each tuple in $R$ matches **at most 1** tuple in $S$ |
| $R \mathbin{⟕} S$ (Left Outer) | $m$ | $m \cdot n$ (if $n \ge 1$), else $m$ | Every tuple of $R$ appears at least once |
| $R \mathbin{⟗} S$ (Full Outer) | $\max(m, n)$ | $m \cdot n$ (if $m,n \ge 1$), else $m+n$ | Every tuple of $R$ and $S$ appears at least once |

### 2. Algebraic Equivalence Laws (for Query Optimization)
1. **Selection Cascade**: $\sigma_{p_1 \land p_2}(R) \equiv \sigma_{p_1}(\sigma_{p_2}(R))$
2. **Selection Commutativity**: $\sigma_{p_1}(\sigma_{p_2}(R)) \equiv \sigma_{p_2}(\sigma_{p_1}(R))$
3. **Projection Cascade**: $\pi_{L_1}(\pi_{L_2}(R)) \equiv \pi_{L_1}(R)$ if $L_1 \subseteq L_2$.
4. **Selection Pushdown over Join**: If predicate $p$ only references attributes of $R$, then:
   $$\sigma_p(R \bowtie S) \equiv (\sigma_p(R)) \bowtie S$$
   *(Key optimization: shrinks $R$ before the expensive join!)*
5. **Join Commutativity & Associativity**:
   - $R \bowtie S \equiv S \bowtie R$
   - $(R \bowtie S) \bowtie T \equiv R \bowtie (S \bowtie T)$
   - *Warning*: Outer joins are **NOT** commutative or associative in general! ($R \mathbin{⟕} S \ne S \mathbin{⟕} R$).

---

## E. Worked Examples

### Example 1 (Beginner): Division Operator Trace
**Problem**: Given $R(A, B) = \{(1, 10), (1, 20), (2, 10), (3, 10), (3, 20), (3, 30)\}$ and $S(B) = \{(10), (20)\}$, compute $R \div S$ using the fundamental RA formula.

**Solution**:
1. $\pi_A(R) = \{(1), (2), (3)\}$.
2. $\pi_A(R) \times S = \{(1,10), (1,20), (2,10), (2,20), (3,10), (3,20)\}$.
3. $(\pi_A(R) \times S) - R = \{(2, 20)\}$ (the only missing pair).
4. $\pi_A((\pi_A(R) \times S) - R) = \{(2)\}$ (disqualified $A$-values).
5. $R \div S = \{(1), (2), (3)\} - \{(2)\} = \mathbf{\{(1), (3)\}}$.

---

### Example 2 (Intermediate): Translating "For All" across RA, TRC, and SQL
**Schema**: `Student(sid, sname)`, `Course(cid, cname)`, `Enrolled(sid, cid)`.
**Query**: *"Find the `sid` of students enrolled in **all** courses."*

1. **Relational Algebra**:
   $$\pi_{\text{sid}, \text{cid}}(\text{Enrolled}) \div \pi_{\text{cid}}(\text{Course})$$
2. **Tuple Relational Calculus**:
   $$\{ s.\text{sid} \mid s \in \text{Student} \land \forall c \in \text{Course} \ (\exists e \in \text{Enrolled} \ (e.\text{sid} = s.\text{sid} \land e.\text{cid} = c.\text{cid})) \}$$
   Converting $\forall$ to $\neg \exists$:
   $$\{ s.\text{sid} \mid s \in \text{Student} \land \neg \exists c \in \text{Course} \ (\neg \exists e \in \text{Enrolled} \ (e.\text{sid} = s.\text{sid} \land e.\text{cid} = c.\text{cid})) \}$$
3. **SQL (Double `NOT EXISTS`)**:
   ```sql
   SELECT s.sid
   FROM Student s
   WHERE NOT EXISTS (
       SELECT c.cid FROM Course c
       WHERE NOT EXISTS (
           SELECT 1 FROM Enrolled e
           WHERE e.sid = s.sid AND e.cid = c.cid
       )
   );
   ```

---

### Example 3 (GATE-Level): SQL `NULL` Trap & Aggregates
**Problem**: Given table `Emp(id, sal)` with 4 rows: `(1, 100), (2, NULL), (3, 200), (4, NULL)`.
What does the following query return?
```sql
SELECT COUNT(*), COUNT(sal), AVG(sal), SUM(sal) * 1.0 / COUNT(*)
FROM Emp;
```
**Solution**:
- `COUNT(*)` counts all 4 rows $\implies \mathbf{4}$.
- `COUNT(sal)` ignores `NULL`s $\implies \mathbf{2}$ (rows 1 and 3).
- `AVG(sal)` = $(100 + 200) / 2 = \mathbf{150.0}$.
- `SUM(sal) * 1.0 / COUNT(*)` = $300.0 / 4 = \mathbf{75.0}$.
*(Notice how `AVG(sal)` and `SUM(sal)/COUNT(*)` differ when `NULL`s are present!)*

---

### Example 4 (Tricky): Self-Join in RA for "Maximum" without Aggregation
**Problem**: Given `Account(acc_no, balance)`, find the `acc_no` with the **maximum** balance using *only* basic Relational Algebra (no $\mathcal{G}_{\max}$).

**Solution**:
1. Find all balances that are **strictly smaller** than at least one other balance:
   $$\text{NotMax} = \pi_{A_1.\text{acc\_no}}\big(\sigma_{A_1.\text{balance} < A_2.\text{balance}}(\rho_{A_1}(\text{Account}) \times \rho_{A_2}(\text{Account}))\big)$$
2. Subtract `NotMax` from all accounts:
   $$\pi_{\text{acc\_no}}(\text{Account}) - \text{NotMax}$$
*(This handles ties naturally: if two accounts tie for max, neither is strictly smaller than any other, so both survive!)*

---

## F. GATE Problem-Solving

### Common Question Patterns
1. **Equivalent Query Identification**: Given an English query (often involving "every", "none", "at least two", "maximum"), pick the matching RA / TRC / SQL expression.
   - *"At least two"* in RA without aggregation: Use a self-join with `A1.key != A2.key` (or `A1.key < A2.key`).
   - *"None"* / *"Never"*: Use set difference (`-`) in RA, `NOT EXISTS` in SQL, or $\neg \exists$ in TRC.
2. **Tuple Count / Output Prediction**: Given small tables (often with `NULL`s or duplicates), trace a nested correlated SQL query or outer join.
   - Always check if the subquery is **correlated** (references outer table alias—re-evaluated per outer row) or **uncorrelated** (evaluated once).
3. **RA Cardinality Bounds**: Use PK/FK constraints to tighten bounds (e.g., if `R.b` is a `NOT NULL` FK referencing `S.b` PK, then $|R \bowtie S| = |R|$).

### Common Traps
- **Trap 1 (`NOT IN` with `NULL`)**: If the inner query of `NOT IN` can return `NULL`, the entire `NOT IN` condition never evaluates to `TRUE`.
- **Trap 2 (`COUNT(DISTINCT col)` vs `COUNT(col)`)**: In SQL, `SELECT` without `DISTINCT` keeps duplicates, and `UNION ALL` keeps duplicates, whereas `UNION` removes duplicates.
- **Trap 3 (`WHERE` vs `HAVING`)**: Putting an aggregate in `WHERE` is a syntax error; putting a non-grouped attribute in `SELECT` with `GROUP BY` is invalid in standard SQL.
- **Trap 4 (TRC $\forall x (x \in R \land P(x))$)**: Always look for $\implies$ after $\forall$ and $\land$ after $\exists$.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ]
Consider relations `R(A, B)` with 10 tuples and `S(B, C)` with 15 tuples, where `B` is the Primary Key of `S` and a `NOT NULL` Foreign Key in `R` referencing `S`. What is the exact number of tuples in $R \bowtie S$ and $R \mathbin{⟖} S$ (Right Outer Join), respectively, if 5 tuples of `S` are never referenced by `R`?
- (A) $10$ and $15$
- (B) $10$ and $10$
- (C) $15$ and $15$
- (D) $5$ and $15$

**Solution**:
- Every tuple in `R` has a `NOT NULL` FK matching a unique PK in `S`, so every tuple in `R` matches *exactly 1* tuple in `S` $\implies |R \bowtie S| = 10$.
- In $R \mathbin{⟖} S$, we keep those 10 matched tuples PLUS the 5 unmatched tuples of `S` padded with `NULL`s $\implies 10 + 5 = 15$.
- **Correct Answer: (A)**.
- *Why distractors are wrong*: (B) forgets the 5 unmatched `S` tuples in Right Outer Join; (C) assumes `R` has 15 tuples; (D) confuses referenced count with unmatched count.

### Q2. [ORIGINAL PRACTICE — MCQ]
Given tables `T1(x)` = `{(1), (2), (3)}` and `T2(x)` = `{(2), (NULL)}`, how many rows are returned by:
```sql
SELECT x FROM T1 WHERE x NOT IN (SELECT x FROM T2);
```
- (A) 0
- (B) 1
- (C) 2
- (D) 3

**Solution**:
For `x = 1`: `1 NOT IN (2, NULL)` $\equiv$ `1 != 2 AND 1 != NULL` $\equiv$ `TRUE AND UNKNOWN` = `UNKNOWN` (rejected).
For `x = 2`: `2 != 2` is `FALSE` (rejected).
For `x = 3`: `3 != 2 AND 3 != NULL` = `UNKNOWN` (rejected).
Result: **0 rows**.
- **Correct Answer: (A)**.
- *Why distractors are wrong*: (C) 2 rows is what `NOT EXISTS` would return (and what students who ignore `NULL`s mistakenly pick).

### Q3. [ORIGINAL PRACTICE — MSQ]
Which of the following TRC expressions correctly find the names (`sname`) of sailors (`Sailors(sid, sname)`) who have reserved **all** boats (`Boats(bid, bname)`) via `Reserves(sid, bid)`?
- (A) $\{ t \mid \exists s \in \text{Sailors} \ (t.\text{sname} = s.\text{sname} \land \forall b \in \text{Boats} \ (\exists r \in \text{Reserves} \ (r.\text{sid} = s.\text{sid} \land r.\text{bid} = b.\text{bid}))) \}$
- (B) $\{ t \mid \exists s \in \text{Sailors} \ (t.\text{sname} = s.\text{sname} \land \forall b \in \text{Boats} \ \land \exists r \in \text{Reserves} \ (r.\text{sid} = s.\text{sid} \land r.\text{bid} = b.\text{bid})) \}$
- (C) $\{ t \mid \exists s \in \text{Sailors} \ (t.\text{sname} = s.\text{sname} \land \neg \exists b \in \text{Boats} \ (\neg \exists r \in \text{Reserves} \ (r.\text{sid} = s.\text{sid} \land r.\text{bid} = b.\text{bid}))) \}$
- (D) $\{ t \mid \forall s \in \text{Sailors} \ (t.\text{sname} = s.\text{sname} \implies \exists b \in \text{Boats} \ (\exists r \in \text{Reserves} \ (r.\text{sid} = s.\text{sid} \land r.\text{bid} = b.\text{bid}))) \}$

**Solution**:
- **(A) TRUE**: Standard universal quantification over `Boats`.
- **(B) FALSE**: Invalid syntax (`\forall b \in Boats \land ...`).
- **(C) TRUE**: Exact De Morgan equivalent of (A) ("there does not exist a boat that this sailor hasn't reserved").
- **(D) FALSE**: Checks only that the sailor reserved *at least one* boat, not all boats, and `t` is unsafe/unbounded properly.
- **Correct Answers: (A), (C)**.

### Q4. [ORIGINAL PRACTICE — NAT]
Consider table `Scores(dept, val)` with rows: `('CS', 10), ('CS', 20), ('CS', 20), ('EE', 30), ('EE', NULL)`.
What value is returned by:
```sql
SELECT COUNT(DISTINCT val) + SUM(val) FROM Scores WHERE dept = 'CS' OR val IS NULL;
```

**Solution**:
- `WHERE dept = 'CS' OR val IS NULL` selects: `('CS', 10), ('CS', 20), ('CS', 20), ('EE', NULL)`.
- `COUNT(DISTINCT val)` ignores `NULL` and counts distinct non-NULL values $\{10, 20\}$ $\implies 2$.
- `SUM(val)` ignores `NULL` and sums $10 + 20 + 20 = 50$.
- Result: $2 + 50 = \mathbf{52}$.
**Answer: 52**.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q35` | CS 2024 | NAT (1M) | Relational Algebra Equi-Join & Selection | `2 to 2` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q39` | CS 2025 | MCQ (2M) | Tuple Relational Calculus (TRC) Query Formulation | `A` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q43` | CS 2026 | MCQ (2M) | Tuple Relational Calculus to Relational Algebra | `B` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### Formula & Equivalence Sheet
1. **6 Fundamental RA Operators**: $\sigma, \pi, \cup, -, \times, \rho$.
2. **Intersection**: $R \cap S = R - (R - S)$.
3. **Division**: $R(A,B) \div S(B) = \pi_A(R) - \pi_A((\pi_A(R) \times S) - R)$.
4. **TRC Quantifiers**: $\forall x \in R (P(x)) \equiv \neg \exists x \in R (\neg P(x))$. Use $\implies$ with $\forall$, and $\land$ with $\exists$.
5. **SQL Execution Order**: `FROM` $\to$ `WHERE` $\to$ `GROUP BY` $\to$ `HAVING` $\to$ `SELECT` $\to$ `ORDER BY`.
6. **3-Valued Logic**: `WHERE` keeps only `TRUE`. `NOT IN` fails if subquery has `NULL`; `NOT EXISTS` is `NULL`-safe.

### Quick Recall Questions
1. *What is $R \bowtie S$ if $R$ and $S$ share no attributes?* **$R \times S$ (Cartesian product)**.
2. *Does `AVG(col)` include `NULL` rows in the denominator?* **No** — it divides `SUM(col)` by `COUNT(col)`.
3. *Are Outer Joins commutative?* **No** ($R \mathbin{⟕} S \ne S \mathbin{⟕} R$).

---

## J. Mastery Test
**Instructions**: 5 questions | 15 minutes | Total Marks: 8 (Q1–Q2: 1 mark, Q3–Q5: 2 marks). Target: $\ge 80\%$.

1. **[1 Mark — MCQ]** Which of the following is NOT a fundamental operator in Relational Algebra?
   - (A) $\sigma$ (Selection)
   - (B) $\times$ (Cartesian Product)
   - (C) $\cap$ (Intersection)
   - (D) $-$ (Set Difference)

2. **[1 Mark — NAT]** Let $R(A, B)$ have 4 tuples and $S(B, C)$ have 5 tuples. What is the **maximum** possible number of tuples in $R \bowtie S$?

3. **[2 Marks — MCQ]** Consider `Orders(oid, cid, amt)`. Which SQL query finds `cid` of customers whose **average** order amount is strictly greater than 500, considering only customers with at least 2 orders?
   - (A) `SELECT cid FROM Orders WHERE AVG(amt) > 500 AND COUNT(*) >= 2 GROUP BY cid;`
   - (B) `SELECT cid FROM Orders GROUP BY cid HAVING AVG(amt) > 500 AND COUNT(*) >= 2;`
   - (C) `SELECT cid FROM Orders GROUP BY cid WHERE AVG(amt) > 500 AND COUNT(*) >= 2;`
   - (D) `SELECT DISTINCT cid FROM Orders GROUP BY cid HAVING amt > 500 AND COUNT(*) >= 2;`

4. **[2 Marks — NAT]** Given `R(A, B) = {(1,1), (1,2), (2,1), (2,3), (3,1), (3,2), (3,3)}` and `S(B) = {(1), (2), (3)}`. How many tuples are in $R \div S$?

5. **[2 Marks — MSQ]** Which of the following statements about SQL and RA are TRUE?
   - (A) $\sigma_{p_1 \land p_2}(R) \equiv \sigma_{p_1}(R) \cap \sigma_{p_2}(R)$
   - (B) `SELECT * FROM R WHERE A = NULL` returns all tuples where `A` is `NULL`.
   - (C) In SQL, `UNION ALL` preserves duplicate tuples, whereas `UNION` eliminates them.
   - (D) Selection ($\sigma$) always commutes with Projection ($\pi_L$) even if the selection predicate uses attributes not in $L$.

### Answer Key & Solutions
1. **(C)** — $R \cap S = R - (R - S)$.
2. **20** — Maximum occurs when all tuples in $R$ and $S$ share the exact same value of $B$, yielding $|R| \times |S| = 4 \times 5 = 20$.
3. **(B)** — Aggregates cannot be in `WHERE`; `HAVING` filters groups after `GROUP BY`.
4. **1** — Only `A = 3` is paired with all three values `{1, 2, 3}` of `S`.
5. **(A), (C)** — (B) is false (`A = NULL` is `UNKNOWN`; must use `IS NULL`). (D) is false (cannot push $\sigma_p$ *outside* $\pi_L$ if $p$ uses attributes dropped by $\pi_L$).
