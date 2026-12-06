# Standalone Topic Test 03 — Shared: SQL, Indexing & Transactions (ORIGINAL PRACTICE)

> **Label:** `ORIGINAL PRACTICE` | **Duration:** 20 Minutes | **Total Marks:** 10 (6 Questions)  
> **Marking Scheme:** Q1–Q2 (1 Mark each; MCQ: $-1/3$, NAT: $0$); Q3–Q6 (2 Marks each; MCQ: $-2/3$, MSQ/NAT: $0$).

---

## Questions

**Q1. [ORIGINAL PRACTICE | NAT | 1 Mark]**  
A $B^+$-tree leaf node fits in a $1024$-byte disk block. Each search key is $10$ bytes, each record pointer is $6$ bytes, and the leaf sibling block pointer is $4$ bytes. What is the maximum number of `(key, record pointer)` entries that can fit in a single leaf node?

**Q2. [ORIGINAL PRACTICE | MCQ | 1 Mark]**  
Which SQL clause filters groups *after* aggregation (`GROUP BY`) has been performed?
- (A) `WHERE`
- (B) `HAVING`
- (C) `ORDER BY`
- (D) `DISTINCT`

**Q3. [ORIGINAL PRACTICE | MSQ | 2 Marks]**  
Consider the relation $R(A, B, C, D)$ with functional dependencies $F = \{AB \to C, \; C \to D, \; D \to A\}$. Which of the following statements is/are **TRUE**?
- (A) The candidate keys of $R$ are $AB$, $BC$, and $BD$.
- (B) All attributes $A, B, C, D$ are prime attributes.
- (C) $R$ is in 3NF.
- (D) $R$ is in BCNF.

**Q4. [ORIGINAL PRACTICE | MCQ | 2 Marks]**  
Consider the schedule $S$:
$$S: R_1(X), \; W_2(X), \; W_1(X), \; R_2(Y), \; W_1(Y)$$
Which of the following is **TRUE** about $S$?
- (A) $S$ is conflict serializable, equivalent to $T_1 \to T_2$.
- (B) $S$ is conflict serializable, equivalent to $T_2 \to T_1$.
- (C) $S$ is **not** conflict serializable because the precedence graph contains a cycle $T_1 \leftrightarrow T_2$.
- (D) $S$ is recoverable even if $T_1$ commits before $T_2$.

**Q5. [ORIGINAL PRACTICE | NAT | 2 Marks]**  
Relation $R(A, B)$ has tuples $\{(1, 10), (2, 20), (3, \text{NULL})\}$ and relation $S(B, C)$ has tuples $\{(10, 100), (20, 200), (20, 300)\}$. How many rows are returned by `SELECT * FROM R LEFT OUTER JOIN S ON R.B = S.B;`?

**Q6. [ORIGINAL PRACTICE | MCQ | 2 Marks]**  
A dense primary index is built on a sorted file of $100{,}000$ fixed-length records, where each index entry is $16$ bytes and each disk block is $4096$ bytes. Approximately how many disk block accesses are needed to search for a record using binary search on the **dense index** (plus 1 access for the data block)?
- (A) $9$
- (B) $10$
- (C) $18$
- (D) $20$

---

## Answer Key & Solutions

| Q | Type | Marks | Answer |
|---|---|---|---|
| Q1 | NAT | 1 | `63` |
| Q2 | MCQ | 1 | `(B)` |
| Q3 | MSQ | 2 | `(A), (B), (C)` |
| Q4 | MCQ | 2 | `(C)` |
| Q5 | NAT | 2 | `4` |
| Q6 | MCQ | 2 | `(B)` |

- **Q1:** $k(10 + 6) + 4 \le 1024 \implies 16k \le 1020 \implies k = \lfloor 1020 / 16 \rfloor = 63$.
- **Q2:** `WHERE` filters rows before grouping; `HAVING` filters groups after `GROUP BY`.
- **Q3:** $(AB)^+ = ABCD$, $(BC)^+ = BCDA$, $(BD)^+ = BDAC \implies$ candidate keys are $AB, BC, BD$ **(A)**. Every attribute appears in at least one candidate key, so all are prime **(B)**, which guarantees 3NF **(C)**. However, $C \to D$ has LHS $C$ which is not a superkey, so $R$ is NOT in BCNF **(D is false)**.
- **Q4:** $R_1(X) \prec W_2(X)$ gives edge $T_1 \to T_2$; $W_2(X) \prec W_1(X)$ gives edge $T_2 \to T_1$. Cycle $T_1 \leftrightarrow T_2$ means NOT conflict serializable.
- **Q5:** `(1, 10)` matches `(10, 100)` (1 row); `(2, 20)` matches `(20, 200)` and `(20, 300)` (2 rows); `(3, NULL)` matches nothing and is preserved with NULLs (1 row). Total $= 1 + 2 + 1 = 4$ rows.
- **Q6:** Index entries per block $= 4096 / 16 = 256$. Index blocks $= \lceil 100{,}000 / 256 \rceil = 391$. Binary search on 391 blocks takes $\lceil \log_2(391) \rceil = 9$ accesses, plus $1$ data block access $= 10$ block accesses.
