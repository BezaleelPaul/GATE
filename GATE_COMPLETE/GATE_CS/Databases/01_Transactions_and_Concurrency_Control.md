# Transactions and Concurrency Control

- **Syllabus IDs**: `CS-DB-005`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-008` (Database System Concepts, 7th Ed. — Silberschatz, Korth, Sudarshan), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

- **Official Syllabus Wording** (verbatim from `SRC-001`, Section 9: Databases):
  > "Transactions and concurrency control."
- **Unique Syllabus ID**: `CS-DB-005`
- **Prerequisites**:
  - `CS-DB-002`: Relational Model, Relational Algebra, and SQL (understanding tuples, keys, and `UPDATE`/`SELECT` operations)
  - Basic Graph Theory (`CS-DM-003` / Discrete Mathematics): Directed graphs, cycles, DAGs, and topological sorting
  - Operating Systems (`CS-OS-003` / Process Synchronization & Deadlocks): Locks, mutexes, starvation, and deadlock conditions
- **Related CS/DA Topics**:
  - **GATE CS**: Directly tested in `CS-DB-005` (usually 1–3 questions per paper, 2–5 marks). Connects to Database Recovery (`ARIES`, write-ahead logging) and OS Deadlocks.
  - **GATE DA**: Not part of the core GATE DA Database Management & Warehousing syllabus (which focuses on ER modeling, relational algebra, SQL, normalization, and warehousing), though SQL isolation levels and ACID appear conceptually in data engineering.

---

## B. Fundamentals

### 1. Why Do Transactions Exist?
Imagine a bank transfer of ₹1,000 from Account $A$ (balance ₹5,000) to Account $B$ (balance ₹2,000):
```text
1. Read(A)       // A = 5000
2. A = A - 1000  // A = 4000
3. Write(A)      // Disk/Buffer updated: A = 4000
   <--- WHAT IF POWER FAILS HERE, OR ANOTHER USER READS A & B HERE? --->
4. Read(B)       // B = 2000
5. B = B + 1000  // B = 3000
6. Write(B)      // Disk/Buffer updated: B = 3000
```
Two catastrophic failures can occur if the DBMS treats steps 1–6 as unrelated individual operations:
1. **System Crash / Partial Execution**: If power fails after step 3, ₹1,000 has vanished from $A$ without ever reaching $B$. The database is left in an inconsistent state ($A + B = 6000 \ne 7000$).
2. **Concurrent Interference**: If another user runs a "total balance" query `Read(A); Read(B); print(A+B)` right between steps 3 and 4, they see ₹4,000 + ₹2,000 = ₹6,000—a phantom loss of ₹1,000.

A **Transaction** ($T$) is a single logical unit of work consisting of one or more database operations (`Read`, `Write`, `Commit`, `Abort`) that must execute as an indivisible, isolated whole.

### 2. The ACID Properties
Every DBMS guarantees four foundational properties for transactions, known as **ACID**:

| Property | Formal Meaning | Why It Exists | DBMS Component Responsible |
| :--- | :--- | :--- | :--- |
| **A — Atomicity** | "All or nothing": either all operations of $T$ are reflected in the database, or none are. | Prevents partial updates on power failure, OS crash, or user abort. | **Recovery Manager** (via Undo logs) |
| **C — Consistency** | Execution of $T$ in isolation preserves all database integrity constraints (e.g., $A + B = \text{const}$, foreign keys). | Ensures valid state transitions. | **Application Programmer** + DBMS Integrity Constraints (aided by A & I) |
| **I — Isolation** | Even when multiple transactions execute concurrently, each $T$ perceives the database as if it were executing alone (serially). | Prevents dirty reads, lost updates, and inconsistent reads. | **Concurrency Control Manager** (Locks, Timestamps) |
| **D — Durability** | Once $T$ successfully commits, its updates persist permanently, even across subsequent system crashes. | Prevents loss of committed work. | **Recovery Manager** (via Redo logs / WAL) |

### 3. Transaction States and Lifecycle
A transaction moves through a well-defined state machine during its lifetime:

```mermaid
stateDiagram-v2
    [*] --> Active: Begin Transaction
    Active --> PartiallyCommitted: Final statement executed
    Active --> Failed: Hardware/logic error or abort
    PartiallyCommitted --> Committed: Changes written safely to stable log/disk
    PartiallyCommitted --> Failed: Flush/validation fails
    Failed --> Aborted: Rollback (Undo) complete
    Committed --> [*]
    Aborted --> [*]
```

- **Active**: Initial state; transaction is executing `Read`/`Write` operations.
- **Partially Committed**: Final statement has executed, but modified buffers may still reside in volatile RAM (not yet flushed to non-volatile disk/log).
- **Committed**: Recovery manager has guaranteed durability (log records flushed); the transaction cannot be undone by abort.
- **Failed**: Normal execution cannot proceed (e.g., division by zero, constraint violation, deadlock victim, power loss).
- **Aborted**: All changes made by the transaction have been rolled back (undone), restoring the database to its state prior to the transaction's start. Once aborted, the DBMS may either **restart** the transaction (if due to a hardware/concurrency issue) or **kill** it (if due to internal logic error).

### 4. Schedules: Serial vs. Concurrent
A **Schedule** ($S$) is a chronological sequence of operations (`R`, `W`, `Commit`, `Abort`) from a set of transactions $\{T_1, T_2, \dots, T_n\}$ that preserves the relative order of operations within each individual transaction.

- **Serial Schedule**: Transactions execute one after another with zero interleaving ($T_1$ finishes completely before $T_2$ starts). Every serial schedule is **always consistent** (assuming each individual transaction is consistent).
  - For $n$ transactions, there are **$n!$** possible serial schedules.
- **Concurrent (Interleaved) Schedule**: Operations from multiple transactions interleave in time to maximize CPU/disk utilization and throughput.
  - **Goal of Concurrency Control**: Allow concurrent schedules that are *provably equivalent* to some serial schedule—these are called **Serializable Schedules**.

---

## C. Complete Conceptual Coverage

### 1. Conflicting Operations & Conflict Serializability
Two operations $o_1$ and $o_2$ in a schedule **conflict** if and only if all three conditions hold:
1. They belong to **different transactions** ($T_i \ne T_j$).
2. They access the **same data item** ($X$).
3. **At least one** of them is a `Write` operation.

Thus, for two different transactions $T_i$ and $T_j$ accessing $X$:
- $R_i(X), R_j(X)$: **No conflict** (reads commute safely).
- $R_i(X), W_j(X)$: **RW conflict** (order matters: $T_i$ reads old vs. new value).
- $W_i(X), R_j(X)$: **WR conflict** (order matters: $T_j$ reads $T_i$'s value vs. old value).
- $W_i(X), W_j(X)$: **WW conflict** (order matters: determines final value of $X$).

**Conflict Equivalence**: Two schedules $S_1$ and $S_2$ (over the same set of transactions) are **conflict equivalent** ($S_1 \equiv_C S_2$) if $S_1$ can be transformed into $S_2$ by a sequence of swaps of **adjacent non-conflicting operations**. Equivalently, every pair of conflicting operations appears in the exact same relative order in both $S_1$ and $S_2$.

**Conflict Serializability**: A schedule $S$ is **conflict serializable** if it is conflict equivalent to *some* serial schedule.

#### The Precedence Graph (Serialization Graph) Algorithm
Given a schedule $S$ over $\{T_1, \dots, T_n\}$, construct a directed graph $G(S) = (V, E)$:
1. **Vertices ($V$)**: One node for each transaction $T_i$ in $S$.
2. **Edges ($E$)**: Draw a directed edge $T_i \to T_j$ ($i \ne j$) if an operation in $T_i$ precedes and **conflicts with** an operation in $T_j$:
   - $R_i(X)$ precedes $W_j(X)$, OR
   - $W_i(X)$ precedes $R_j(X)$, OR
   - $W_i(X)$ precedes $W_j(X)$.

**Fundamental Theorem**:
> A schedule $S$ is **conflict serializable** $\iff$ its precedence graph $G(S)$ is **acyclic** (a DAG).
> Moreover, any **topological ordering** of $G(S)$ is a valid conflict-equivalent serial schedule.

**Time Complexity**: Building $G(S)$ takes $O(m^2)$ where $m$ is the number of operations (or $O(m \cdot n)$ tracking last writer/readers per item); cycle detection via DFS/Kahn's algorithm takes $O(V + E)$.

---

### 2. View Serializability & Blind Writes
Conflict serializability is *sufficient* for correctness, but sometimes overly strict. Consider schedule $S_1$:
$$S_1: R_1(A),\; W_2(A),\; W_1(A),\; W_3(A)$$
- Precedence graph of $S_1$:
  - $R_1(A) \prec W_2(A) \implies T_1 \to T_2$
  - $W_2(A) \prec W_1(A) \implies T_2 \to T_1$
  - Cycle $T_1 \leftrightarrow T_2$! So $S_1$ is **NOT conflict serializable**.
- Yet compare $S_1$ with the serial schedule $S_{\text{ser}} = \langle T_1, T_2, T_3 \rangle$:
  - In both $S_1$ and $S_{\text{ser}}$, $T_1$ reads the initial value of $A$, and $T_3$ performs the final write of $A$ (overwriting both $T_1$ and $T_2$). The final database state is **identical**!

This motivates **View Equivalence** ($S_1 \equiv_V S_2$). Two schedules $S_1$ and $S_2$ over the same transactions are **view equivalent** if for every data item $X$:
1. **Initial Read**: If $T_i$ reads the initial value of $X$ in $S_1$, then $T_i$ must also read the initial value of $X$ in $S_2$.
2. **Reads-From Relation**: If $T_j$ reads the value of $X$ written by $T_i$ in $S_1$, then $T_j$ must also read the value of $X$ written by $T_i$ in $S_2$.
3. **Final Write**: If $T_k$ performs the final `Write(X)` in $S_1$, then $T_k$ must also perform the final `Write(X)` in $S_2$.

**View Serializability**: A schedule $S$ is **view serializable** if it is view equivalent to *some* serial schedule.

#### Key Relationships & Blind Writes
- Every **Conflict Serializable** schedule is **View Serializable** ($CS \subset VS$).
- **Blind Write**: A transaction $T_i$ performs a *blind write* on $X$ if it executes `Write(X)` **without** having previously executed `Read(X)`.
- **Crucial Theorem**:
  > If a schedule $S$ is **View Serializable** but **NOT Conflict Serializable**, then $S$ **must contain at least one blind write**.
  > *(Contrapositive: If $S$ has NO blind writes, then $S$ is View Serializable $\iff$ $S$ is Conflict Serializable!)*
- **Complexity**: Testing whether an arbitrary schedule is view serializable is **NP-complete** (proved via reduction from 3-SAT / polygraph acyclicity).

---

### 3. Recoverability, Cascadeless (ACA), and Strict Schedules
Serializability ensures isolation, but what happens when a transaction **aborts** after other transactions have interacted with its uncommitted writes?

Let $S$ be a schedule (including `Commit` $c_i$ and `Abort` $a_i$ operations):

1. **Recoverable Schedule**:
   - **Rule**: Whenever $T_j$ reads a data item $X$ previously written by $T_i$ ($T_j$ reads from $T_i$), $T_i$ must **commit before** $T_j$ commits ($c_i < c_j$).
   - **Why**: If $T_j$ commits first and then $T_i$ aborts, $T_j$ has already committed using invalid ("dirty") data and cannot be rolled back (violates Durability).

2. **Cascadeless Schedule (Avoids Cascading Aborts — ACA)**:
   - **Rule**: Whenever $T_j$ reads a data item $X$ written by $T_i$, $T_i$ must **commit before** $T_j$ even **reads** $X$ ($c_i < R_j(X)$).
   - **Why**: Eliminates **dirty reads** (reading uncommitted data). If $T_i$ aborts, no other transaction has read its uncommitted writes, so no **cascading rollback** ($T_i$ aborting forces $T_j$ to abort, which forces $T_k$ to abort...) can occur.

3. **Strict Schedule**:
   - **Rule**: Whenever $T_i$ writes $X$, no other transaction $T_j$ ($j \ne i$) may **read OR write** $X$ until $T_i$ has either **committed or aborted** ($c_i < o_j(X)$ or $a_i < o_j(X)$).
   - **Why**: Eliminates both **dirty reads** AND **dirty writes** (overwriting uncommitted data). Makes physical undo trivial: restoring the before-image of $X$ on abort of $T_i$ will never overwrite a valid write made by $T_j$.

#### Containment Hierarchy
$$\text{Serial} \subset \text{Strict} \subset \text{Cascadeless (ACA)} \subset \text{Recoverable}$$

- **Strict $\ne$ Cascadeless**: $S_4 = W_1(A),\; W_2(A),\; c_1,\; c_2$. No dirty read occurs (so $S_4$ is Cascadeless), but $W_2(A)$ overwrites uncommitted $W_1(A)$ (dirty write), so $S_4$ is **not Strict**.
- **Cascadeless $\ne$ Recoverable**: $S_3 = W_1(A),\; R_2(A),\; c_1,\; c_2$. $T_1$ commits before $T_2$ commits (so $S_3$ is Recoverable), but $T_2$ reads uncommitted $A$ before $c_1$, so $S_3$ is **not Cascadeless**.
- **Recoverable $\ne$ All Schedules**: $S_2 = W_1(A),\; R_2(A),\; c_2,\; c_1$. $T_2$ commits before $T_1$, so $S_2$ is **Non-Recoverable**.

> [!IMPORTANT]
> **Orthogonality Warning**: Serializability (CS/VS) and Recoverability (Rec/ACA/Strict) are **independent** properties!
> - A schedule can be **Conflict Serializable** yet **Non-Recoverable** ($S_2 = W_1(A), R_2(A), c_2, c_1$).
> - A schedule can be **Strict** yet **NOT Conflict Serializable** ($S_5 = R_1(A), R_2(B), W_1(B), c_1, W_2(A), c_2$).

---

### 4. Lock-Based Concurrency Control (2PL & Variants)
Transactions request locks on data items from the Lock Manager before accessing them:
- **Shared Lock ($S$-lock / Read lock)**: Allows reading $X$. Multiple transactions can hold $S(X)$ simultaneously.
- **Exclusive Lock ($X$-lock / Write lock)**: Allows reading and writing $X$. Only one transaction can hold $X(X)$, and no other transaction can hold $S(X)$ or $X(X)$.

**Lock Compatibility Matrix**:
| Requested \ Held | $S$ | $X$ |
| :--- | :---: | :---: |
| **$S$ (Shared)** | Yes | No |
| **$X$ (Exclusive)** | No | No |

#### Two-Phase Locking (2PL) Protocol
Every transaction executes in two distinct phases:
1. **Growing Phase**: Transaction may acquire locks (and upgrade $S \to X$), but **may NOT release** any lock.
2. **Shrinking Phase**: Transaction may release locks (and downgrade $X \to S$), but **may NOT acquire** any new lock.

The point where the transaction acquires its final lock (just before its first unlock) is its **Lock Point**.

**Properties of Basic 2PL**:
- **Guarantees Conflict Serializability**: Every 2PL schedule is conflict serializable, and its equivalent serial order is determined by the **order of lock points** of the transactions.
- **Does NOT prevent Deadlocks** (e.g., $T_1$ holds $S(A)$, $T_2$ holds $S(B)$, both request $X$-locks on the other's item).
- **Does NOT prevent Cascading Rollbacks** (if $T_1$ releases $X(A)$ early in its shrinking phase, $T_2$ can read uncommitted $A$).
- **Not Complete**: Some conflict-serializable schedules cannot be produced under 2PL.

#### Variants of 2PL
| Protocol | Rule | Conflict Serializable? | Cascadeless / Strict? | Deadlock-Free? |
| :--- | :--- | :---: | :---: | :---: |
| **Basic 2PL** | Growing phase then shrinking phase | Yes | No | No |
| **Conservative (Static) 2PL** | Must acquire **all** needed locks before starting; if any unavailable, acquire none and wait | Yes | No (unless combined with Strict) | **Yes** (starvation possible) |
| **Strict 2PL** | Basic 2PL + hold all **$X$-locks** until commit/abort | Yes | **Yes (Strict)** | No |
| **Rigorous 2PL** | Basic 2PL + hold **all locks ($S$ and $X$)** until commit/abort | Yes (serial order = commit order) | **Yes (Strict)** | No |

---

### 5. Timestamp-Based Concurrency Control
Instead of waiting for locks (which risks deadlocks), each transaction $T_i$ is assigned a unique, monotonically increasing **Timestamp** $TS(T_i)$ upon entry (using system clock or logical counter). Older transactions have **smaller** timestamps.

For every data item $X$, the DBMS maintains two timestamps:
- $R\text{-}TS(X)$: Largest timestamp of any transaction that successfully executed `Read(X)`.
- $W\text{-}TS(X)$: Largest timestamp of any transaction that successfully executed `Write(X)`.

#### Basic Timestamp Ordering (BTO) Protocol
1. **When $T_i$ issues `Read(X)`**:
   - If $TS(T_i) < W\text{-}TS(X)$: $X$ was already overwritten by a younger transaction. $T_i$ is too late $\implies$ **Rollback $T_i$** (abort and restart with a **new** timestamp).
   - Else ($TS(T_i) \ge W\text{-}TS(X)$): Execute `Read(X)`, and set $R\text{-}TS(X) = \max(R\text{-}TS(X), TS(T_i))$.
2. **When $T_i$ issues `Write(X)`**:
   - If $TS(T_i) < R\text{-}TS(X)$: A younger transaction already read the value of $X$ that $T_i$ was supposed to produce $\implies$ **Rollback $T_i$**.
   - Else if $TS(T_i) < W\text{-}TS(X)$: A younger transaction already wrote a newer value of $X$ $\implies$ **Rollback $T_i$**.
   - Else: Execute `Write(X)`, and set $W\text{-}TS(X) = TS(T_i)$.

**Properties of BTO**:
- **Conflict Serializable**: Equivalent serial order is strictly the **timestamp order** ($T_i \to T_j \iff TS(T_i) < TS(T_j)$).
- **Deadlock-Free**: Transactions never wait; conflicts cause immediate rollback.
- **Starvation Possible**: A long transaction can be repeatedly rolled back.
- **Not Recoverable / Not Cascadeless** by itself (unless commits are delayed or writes are buffered until commit).

#### Thomas Write Rule (TWR)
A modification to BTO for `Write(X)` that avoids unnecessary rollbacks on **obsolete writes**:
- If $TS(T_i) < R\text{-}TS(X)$: Still **Rollback $T_i$**.
- If $TS(T_i) < W\text{-}TS(X)$ (and $TS(T_i) \ge R\text{-}TS(X)$): Instead of rolling back $T_i$, **ignore the `Write(X)`** and let $T_i$ continue!
  - **Intuition**: In the equivalent serial order $T_i \to T_j$ (where $TS(T_j) = W\text{-}TS(X)$), $T_j$ would overwrite $T_i$'s write anyway, and no transaction between $T_i$ and $T_j$ read $X$ (since $TS(T_i) \ge R\text{-}TS(X)$).
- **GATE Subtlety**: Because TWR ignores an obsolete write rather than enforcing conflict order, schedules produced by TWR are **View Serializable** (in timestamp order), but **NOT necessarily Conflict Serializable**!

---

### 6. Deadlock Handling & Prevention
#### Deadlock Detection (Wait-For Graph)
- Construct a directed graph where nodes are active transactions, and edge $T_i \to T_j$ means "$T_i$ is waiting for a lock currently held by $T_j$."
- **Theorem**: For single-instance locks, a **deadlock exists $\iff$ the Wait-For Graph contains a cycle**.

#### Deadlock Prevention using Timestamps
Assign each transaction $T_i$ a timestamp $TS(T_i)$ at startup. Suppose $T_i$ requests a lock held by $T_j$:

1. **Wait-Die Scheme (Non-Preemptive)**:
   - If $TS(T_i) < TS(T_j)$ ($T_i$ is **older**): $T_i$ **waits** for $T_j$.
   - If $TS(T_i) > TS(T_j)$ ($T_i$ is **younger**): $T_i$ **dies** (aborts and restarts).
   - *Mnemonic*: "Older waits, younger dies." Edges in Wait-For Graph always point Old $\to$ Young, so cycles are impossible!

2. **Wound-Wait Scheme (Preemptive)**:
   - If $TS(T_i) < TS(T_j)$ ($T_i$ is **older**): $T_i$ **wounds** $T_j$ ($T_j$ is forced to abort, releasing its locks so $T_i$ proceeds).
   - If $TS(T_i) > TS(T_j)$ ($T_i$ is **younger**): $T_i$ **waits** for $T_j$.
   - *Mnemonic*: "Older wounds younger, younger waits." Edges in Wait-For Graph always point Young $\to$ Old, so cycles are impossible!

> [!CAUTION]
> **Critical Restart Rule (Starvation Prevention)**: When a transaction is aborted by Wait-Die or Wound-Wait, it MUST be restarted with its **original timestamp** (NOT a new timestamp!). Otherwise, a transaction could stay "youngest" forever and starve indefinitely. (Compare with BTO, where a restarted transaction gets a **new** timestamp!)

---

## D. Mathematical Treatment

### 1. Counting Equivalent Serial Schedules from a Precedence Graph
Given a conflict-serializable schedule $S$ with $n$ transactions and acyclic precedence graph $G(S)$:
- Every topological sort of $G(S)$ is a valid conflict-equivalent serial schedule.
- **No edges ($E = \emptyset$)**: $n!$ equivalent serial schedules.
- **Chain ($T_1 \to T_2 \to \dots \to T_n$)**: $1$ equivalent serial schedule.
- **General DAG**: Partition into independent components or use Kahn's algorithm / inclusion-exclusion. For two independent chains of lengths $a$ and $b$ ($a + b = n$), the number of topological sorts is:
  $$\binom{a+b}{a} = \frac{(a+b)!}{a!\, b!}$$

### 2. Maximum Number of Conflicts and Edges
For $n$ transactions:
- Maximum edges in a precedence graph without cycles (a tournament DAG): $\binom{n}{2} = \frac{n(n-1)}{2}$.
- Maximum edges in any precedence graph (allowing cycles): $n(n-1)$ (directed graph without self-loops).

### 3. Wait-Die / Wound-Wait Acyclicity Proof
Why are Wait-Die and Wound-Wait guaranteed to be deadlock-free?
- In **Wait-Die**, $T_i \to_{\text{wait}} T_j \implies TS(T_i) < TS(T_j)$.
- Suppose a cycle $T_{k_1} \to T_{k_2} \to \dots \to T_{k_m} \to T_{k_1}$ existed. Then:
  $$TS(T_{k_1}) < TS(T_{k_2}) < \dots < TS(T_{k_m}) < TS(T_{k_1})$$
  which is a contradiction ($TS(T_{k_1}) < TS(T_{k_1})$).
- In **Wound-Wait**, $T_i \to_{\text{wait}} T_j \implies TS(T_i) > TS(T_j)$, yielding the symmetric contradiction $TS(T_{k_1}) > TS(T_{k_1})$.

---

## E. Worked Examples

### Example 1 (Beginner): Precedence Graph & Conflict Serializability
**Problem**: Test whether $S$ is conflict serializable:
$$S: R_1(X),\; R_2(X),\; W_1(X),\; W_2(X)$$
**Solution**:
1. List all conflicting pairs $(o_i, o_j)$ with $i < j$ from different transactions on $X$:
   - $R_1(X)$ and $R_2(X)$: Both reads $\implies$ no conflict.
   - $R_1(X)$ before $W_2(X) \implies T_1 \to T_2$.
   - $R_2(X)$ before $W_1(X) \implies T_2 \to T_1$.
   - $W_1(X)$ before $W_2(X) \implies T_1 \to T_2$.
2. Precedence graph has edges $T_1 \to T_2$ and $T_2 \to T_1$ — a **2-cycle**.
3. **Conclusion**: $S$ is **NOT conflict serializable**. (Also, since there are no blind writes, $S$ is **NOT view serializable** either.)

---

### Example 2 (Intermediate): Counting Conflict-Equivalent Serial Schedules
**Problem**: How many conflict-equivalent serial schedules exist for:
$$S: R_1(A),\; R_2(B),\; W_3(A),\; W_2(B),\; R_4(B),\; W_1(C),\; R_4(C)$$
**Solution** (verified via Python):
1. Find all conflicts:
   - On $A$: $R_1(A) \prec W_3(A) \implies T_1 \to T_3$.
   - On $B$: $W_2(B) \prec R_4(B) \implies T_2 \to T_4$. ($R_2(B)$ and $W_2(B)$ are in the same transaction $T_2$, so no edge!)
   - On $C$: $W_1(C) \prec R_4(C) \implies T_1 \to T_4$.
2. Edges: $\{T_1 \to T_3,\; T_1 \to T_4,\; T_2 \to T_4\}$.
3. Is it acyclic? Yes!
4. Count topological sorts of $\{T_1, T_2, T_3, T_4\}$:
   - $T_1$ and $T_2$ have in-degree 0.
   - Notice $T_3$ only depends on $T_1$; $T_4$ depends on both $T_1$ and $T_2$.
   - Enumerate valid orderings:
     1. $(T_1, T_2, T_3, T_4)$
     2. $(T_1, T_2, T_4, T_3)$
     3. $(T_1, T_3, T_2, T_4)$
     4. $(T_2, T_1, T_3, T_4)$
     5. $(T_2, T_1, T_4, T_3)$
   - Total = **5** conflict-equivalent serial schedules.

---

### Example 3 (GATE-Level): Blind Write That Is NOT View Serializable
**Problem**: Determine if $S$ is Conflict Serializable or View Serializable:
$$S: R_1(A),\; W_2(A),\; R_3(A),\; W_1(A),\; c_1,\; c_2,\; c_3$$
**Solution**:
1. **Conflict Serializability**:
   - $R_1(A) \prec W_2(A) \implies T_1 \to T_2$
   - $W_2(A) \prec R_3(A) \implies T_2 \to T_3$
   - $W_2(A) \prec W_1(A) \implies T_2 \to T_1$
   - Cycle $T_1 \leftrightarrow T_2 \implies$ **NOT Conflict Serializable**.
2. **View Serializability**: $T_2$ performs a blind write $W_2(A)$, so we MUST check view equivalence!
   - Initial Read: $T_1$ reads initial $A$ $\implies T_1$ must precede any writer of $A$, i.e., $T_1 \to T_2$.
   - Reads-From: $T_3$ reads $A$ from $T_2$ $\implies T_2 \to T_3$.
   - Final Write: $T_1$ performs the final write $W_1(A)$ $\implies T_1$ must come *after* every other writer of $A$, i.e., $T_2 \to T_1$.
   - Combining $T_1 \to T_2$ (from initial read) and $T_2 \to T_1$ (from final write) gives a contradiction!
3. **Conclusion**: $S$ is **neither Conflict Serializable nor View Serializable**. (Having a blind write is *necessary* to be $VS \setminus CS$, NOT *sufficient*!)

---

### Example 4 (Tricky): Basic Timestamp Ordering (BTO) vs. Thomas Write Rule (TWR)
**Problem**: Consider transactions $T_1, T_2, T_3$ with $TS(T_1)=10, TS(T_2)=20, TS(T_3)=30$. Initially $R\text{-}TS = W\text{-}TS = 0$ for all items. Trace:
$$\text{Sequence A: } R_1(A),\; W_2(A),\; R_3(B),\; W_1(A)$$
$$\text{Sequence B: } W_2(A),\; R_3(A),\; W_1(A)$$

**Solution** (verified via Python):
- **Sequence A under BTO**:
  1. $R_1(A)$: $10 \ge W\text{-}TS(A)=0 \implies$ OK, $R\text{-}TS(A) \leftarrow 10$.
  2. $W_2(A)$: $20 \ge R\text{-}TS(A)=10$ and $20 \ge W\text{-}TS(A)=0 \implies$ OK, $W\text{-}TS(A) \leftarrow 20$.
  3. $R_3(B)$: $30 \ge 0 \implies$ OK, $R\text{-}TS(B) \leftarrow 30$.
  4. $W_1(A)$: $TS(T_1)=10 < W\text{-}TS(A)=20 \implies$ **$T_1$ is ROLLED BACK**.
- **Sequence A under TWR**:
  - Steps 1–3 identical.
  - Step 4 ($W_1(A)$): $TS(T_1)=10 \ge R\text{-}TS(A)=10$, and $TS(T_1)=10 < W\text{-}TS(A)=20 \implies$ **$W_1(A)$ is IGNORED** (no rollback!).
- **Sequence B under TWR**:
  1. $W_2(A)$: OK, $W\text{-}TS(A) \leftarrow 20$.
  2. $R_3(A)$: $30 \ge 20 \implies$ OK, $R\text{-}TS(A) \leftarrow 30$.
  3. $W_1(A)$: $TS(T_1)=10 < R\text{-}TS(A)=30 \implies$ **$T_1$ is ROLLED BACK**! (Even under TWR, $TS < R\text{-}TS$ ALWAYS forces a rollback; TWR only saves $TS < W\text{-}TS$ when $TS \ge R\text{-}TS$.)

---

## F. GATE Problem-Solving Strategies

### 1. Common Question Patterns
1. **"Is schedule $S$ Conflict Serializable / View Serializable?"**
   - Always draw the precedence graph first.
   - If acyclic $\implies$ BOTH CS and VS.
   - If cyclic $\implies$ NOT CS. Check if *any* transaction has a blind write.
     - No blind writes? Immediately answer **NOT VS** (saves minutes of checking!).
     - Blind write exists? Use the 3 View Equivalence constraints (Initial Read $\implies$ edges, Reads-From $\implies$ edges, Final Write $\implies$ edges) to check if a valid serial order exists.
2. **"How many conflict-equivalent serial schedules exist?"**
   - Build the DAG, then count topological sorts carefully (use Kahn's algorithm or tree-branching). Double-check you didn't miss transitive edges or add same-transaction edges!
3. **"Classify $S$ as Recoverable / Cascadeless / Strict."**
   - Scan every `Write(X)` by $T_i$:
     - Look forward until $c_i$ (or $a_i$).
     - Does any $T_j$ ($j \ne i$) **Write** $X$ before $c_i$? $\implies$ **Not Strict**.
     - Does any $T_j$ ($j \ne i$) **Read** $X$ before $c_i$? $\implies$ **Not Cascadeless** (and Not Strict).
     - If $T_j$ reads $X$ from $T_i$, does $c_j$ appear before $c_i$? $\implies$ **Not Recoverable**.
4. **"Under 2PL / Strict 2PL / BTO / Wait-Die, which transaction aborts or waits?"**
   - Simulate step-by-step with a state table of Locks / $R\text{-}TS, W\text{-}TS$.

### 2. Common Traps to Avoid
- **Trap 1**: Drawing a precedence edge between two operations of the **same** transaction (e.g., $R_1(A)$ and $W_1(A)$). Edges are ONLY between *different* transactions!
- **Trap 2**: Thinking `Read-Read` on the same item creates an edge. It NEVER does.
- **Trap 3**: Assuming "has a blind write $\implies$ View Serializable." False! Blind write is necessary, not sufficient (see Example 3).
- **Trap 4**: Confusing `Strict 2PL` (holds only $X$-locks till commit) with `Rigorous 2PL` (holds both $S$ and $X$ locks till commit). Both produce Strict schedules!
- **Trap 5**: Forgetting that Wait-Die / Wound-Wait reuse the **original timestamp** on restart, whereas BTO assigns a **new timestamp** on restart.

---

## G. Practice (ORIGINAL PRACTICE)

### Question 1 (ORIGINAL PRACTICE — MCQ, 1 Mark)
Consider the following schedule $S$ involving three transactions $T_1, T_2, T_3$:
$$S: R_1(X),\; R_2(Y),\; W_1(Y),\; W_2(X),\; R_3(X),\; W_3(Y),\; c_1,\; c_2,\; c_3$$
Which of the following is TRUE about $S$?
- (A) Conflict serializable and view serializable
- (B) Not conflict serializable, but view serializable
- (C) Neither conflict serializable nor view serializable
- (D) Conflict serializable, but not recoverable

<details>
<summary><b>Solution & Explanation</b></summary>

- **Answer**: **(C)**
- **Trace**:
  - On $X$: $R_1(X) \prec W_2(X) \implies T_1 \to T_2$; $W_2(X) \prec R_3(X) \implies T_2 \to T_3$.
  - On $Y$: $R_2(Y) \prec W_1(Y) \implies T_2 \to T_1$.
  - Cycle $T_1 \leftrightarrow T_2$ exists $\implies$ **Not conflict serializable**.
  - Check for blind writes: $T_1$ reads $X$ and writes $Y$ (blind write on $Y$!); $T_2$ reads $Y$ and writes $X$ (blind write on $X$!). Since blind writes exist, we check View Equivalence:
    - Initial Read of $X$ by $T_1 \implies T_1 \to T_2$.
    - Initial Read of $Y$ by $T_2 \implies T_2 \to T_1$.
    - Contradiction! No serial schedule can satisfy both initial reads. Hence **Not view serializable**.
- **Why distractors are wrong**:
  - (A) misses the $T_1 \leftrightarrow T_2$ cycle.
  - (B) falls for the trap "blind write exists $\implies$ view serializable."
  - (D) is wrong both on CS and recoverability ($T_1, T_2$ commit before $T_3$, and $T_1, T_2$ don't read from each other).
</details>

---

### Question 2 (ORIGINAL PRACTICE — NAT, 2 Marks)
Consider the schedule $S$ over four transactions $T_1, T_2, T_3, T_4$:
$$S: R_1(X),\; R_2(Y),\; W_3(X),\; R_4(Y),\; W_1(Z),\; W_2(Z),\; W_4(Y)$$
How many conflict-equivalent serial schedules exist for $S$?

<details>
<summary><b>Solution & Explanation</b></summary>

- **Answer**: **3** (verified via Python)
- **Trace**:
  - On $X$: $R_1(X) \prec W_3(X) \implies T_1 \to T_3$.
  - On $Y$: $R_2(Y) \prec W_4(Y) \implies T_2 \to T_4$; $R_4(Y)$ and $W_4(Y)$ are in the same transaction $T_4$ (no edge).
  - On $Z$: $W_1(Z) \prec W_2(Z) \implies T_1 \to T_2$.
  - Edges: $T_1 \to T_3$, $T_1 \to T_2 \to T_4$.
  - $T_1$ must be first. Remaining $\{T_2, T_3, T_4\}$ with $T_2 \to T_4$:
    1. $(T_1, T_2, T_3, T_4)$
    2. $(T_1, T_2, T_4, T_3)$
    3. $(T_1, T_3, T_2, T_4)$
  - Total = **3**.
</details>

---

### Question 3 (ORIGINAL PRACTICE — MSQ, 2 Marks)
Which of the following statements about concurrency control protocols is/are **TRUE**?
- (A) Every schedule generated by Strict 2PL is both conflict serializable and cascadeless.
- (B) Every schedule generated by Basic Timestamp Ordering (BTO) is recoverable.
- (C) In the Wound-Wait deadlock prevention scheme, an aborted transaction is restarted with its original timestamp.
- (D) Thomas Write Rule can produce schedules that are view serializable but not conflict serializable.

<details>
<summary><b>Solution & Explanation</b></summary>

- **Answer**: **(A), (C), (D)**
- **Explanation**:
  - **(A) True**: Strict 2PL $\subset$ 2PL $\implies$ conflict serializable; holding $X$-locks until commit/abort $\implies$ strict $\implies$ cascadeless.
  - **(B) False**: BTO allows a transaction $T_2$ to read a value written by an uncommitted transaction $T_1$ (as long as $TS(T_2) \ge W\text{-}TS(X)$) and commit before $T_1$ commits, making it potentially non-recoverable unless commit-deferral/strictness is added.
  - **(C) True**: Keeping the original timestamp ensures the transaction eventually becomes the oldest and cannot starve.
  - **(D) True**: Ignoring an obsolete write avoids a $W\text{-}W$ conflict rollback, preserving view equivalence to timestamp order while potentially violating conflict equivalence.
</details>

---

### Question 4 (ORIGINAL PRACTICE — MCQ, 2 Marks)
Consider the schedule:
$$S: W_1(A),\; W_2(A),\; R_3(A),\; c_1,\; c_3,\; c_2$$
Which of the following accurately classifies $S$?
- (A) Strict and Recoverable
- (B) Cascadeless, but NOT Recoverable
- (C) Recoverable, but NOT Cascadeless
- (D) Neither Recoverable nor Cascadeless

<details>
<summary><b>Solution & Explanation</b></summary>

- **Answer**: **(D)**
- **Trace**:
  - $T_3$ reads $A$ from $T_2$ (since $W_2(A)$ is the latest write before $R_3(A)$).
  - $T_3$ commits ($c_3$) **before** $T_2$ commits ($c_2$) $\implies$ **NOT Recoverable**!
  - Since $\text{Strict} \subset \text{Cascadeless} \subset \text{Recoverable}$, a non-recoverable schedule can be neither Cascadeless nor Strict.
- **Why distractors are wrong**:
  - (A), (B), (C) fail to notice that $c_3$ precedes $c_2$ while $T_3$ reads from $T_2$. (Note: $W_2(A)$ overwriting $W_1(A)$ before $c_1$ also violates Strictness.)
</details>

---

### Question 5 (ORIGINAL PRACTICE — MCQ, 1 Mark)
Under Basic Timestamp Ordering (BTO), transactions $T_1, T_2, T_3$ have timestamps $5, 10, 15$ respectively. Initially $R\text{-}TS(X) = W\text{-}TS(X) = 0$. Operations arrive in the order:
$$R_2(X),\; W_3(X),\; R_1(X),\; W_2(X)$$
Which transaction(s) will be rolled back?
- (A) Only $T_1$
- (B) Only $T_2$
- (C) Both $T_1$ and $T_2$
- (D) None

<details>
<summary><b>Solution & Explanation</b></summary>

- **Answer**: **(C)**
- **Trace**:
  1. $R_2(X)$: $TS(T_2)=10 \ge W\text{-}TS(X)=0 \implies$ OK, $R\text{-}TS(X) \leftarrow 10$.
  2. $W_3(X)$: $TS(T_3)=15 \ge R\text{-}TS(X)=10$ and $\ge W\text{-}TS(X)=0 \implies$ OK, $W\text{-}TS(X) \leftarrow 15$.
  3. $R_1(X)$: $TS(T_1)=5 < W\text{-}TS(X)=15 \implies$ **$T_1$ rolls back**.
  4. $W_2(X)$: $TS(T_2)=10 < W\text{-}TS(X)=15 \implies$ under BTO (no Thomas Write Rule), **$T_2$ rolls back**.
- **Why distractors are wrong**:
  - (A) is what happens under *Thomas Write Rule* ($W_2(X)$ would be ignored since $10 \ge R\text{-}TS(X)=10$ and $10 < W\text{-}TS(X)=15$), NOT under BTO!
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q46` | CS 2024 | MSQ (2M) | Conflict Serializability & Equivalence | `B;C;D` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q15` | CS 2025 | MCQ (1M) | Cascading Rollback in Transaction Schedules | `C` | `PYQ_DATABASE/CS/CS_2025.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
1. **ACID**: **A**tomicity (Recovery/Undo), **C**onsistency (App + A/I), **I**solation (Concurrency Control), **D**urability (Recovery/Redo).
2. **Conflicts**: Different transactions, same item, $\ge 1$ Write ($R$-$W$, $W$-$R$, $W$-$W$).
3. **Serializability**:
   - $S$ is **Conflict Serializable** $\iff$ Precedence graph $G(S)$ is **acyclic**.
   - **Topological sorts** of $G(S)$ = all conflict-equivalent serial schedules.
   - **View Equivalence**: Same Initial Reads, same Reads-From, same Final Writes.
   - $CS \subset VS$. If $S \in VS \setminus CS$, $S$ **must have a blind write**.
4. **Recoverability Hierarchy**:
   $$\text{Serial} \subset \text{Strict} \subset \text{Cascadeless (ACA)} \subset \text{Recoverable}$$
   - **Recoverable**: $T_j$ reads from $T_i \implies c_i < c_j$.
   - **Cascadeless**: $T_j$ reads from $T_i \implies c_i < R_j(X)$ (no dirty reads).
   - **Strict**: $T_j$ reads/writes $X$ after $W_i(X) \implies c_i < o_j(X)$ or $a_i < o_j(X)$ (no dirty reads or dirty writes).
5. **Protocols**:
   - **2PL**: Growing $\to$ Shrinking $\implies$ Conflict Serializable (serial order = lock points).
   - **Strict 2PL**: Hold $X$-locks till commit/abort $\implies$ CS + Strict.
   - **Conservative 2PL**: Acquire all locks upfront $\implies$ Deadlock-free.
   - **BTO**: Rollback if $TS < W\text{-}TS$ (on R) or $TS < R\text{-}TS$ or $TS < W\text{-}TS$ (on W). Deadlock-free, CS in TS order.
   - **Thomas Write Rule**: If $TS \ge R\text{-}TS$ and $TS < W\text{-}TS$ on Write $\implies$ Ignore write. View Serializable, not necessarily CS.
   - **Wait-Die** (non-preemptive): Old waits, Young dies (restarts with **same TS**).
   - **Wound-Wait** (preemptive): Old wounds Young, Young waits (restarts with **same TS**).

### Quick Recall Questions
1. *Can a schedule be Strict without being Conflict Serializable?* **Yes** (e.g., $R_1(A), R_2(B), W_1(B), c_1, W_2(A), c_2$).
2. *If a schedule has no blind writes and its precedence graph has a cycle, can it be View Serializable?* **No.**
3. *Why does Wait-Die restart an aborted transaction with its original timestamp?* **To prevent starvation.**
4. *Which 2PL variant guarantees that commit order equals serialization order?* **Rigorous 2PL.**

---

## J. Mastery Test

**Instructions**: 5 Questions | Total Marks: 8 | Time: 15 Minutes | Negative Marking: $-1/3$ for 1-mark MCQ, $-2/3$ for 2-mark MCQ, $0$ for MSQ/NAT.

1. **[1 Mark, MCQ]** Which DBMS subsystem is primarily responsible for enforcing the **Isolation** property?
   - (A) Buffer Manager
   - (B) Recovery Manager
   - (C) Concurrency Control Manager
   - (D) Query Optimizer

2. **[2 Marks, NAT]** Consider the schedule $S$:
   $$S: R_1(A),\; R_2(B),\; R_3(A),\; W_1(A),\; R_4(B),\; W_2(C),\; W_4(C)$$
   How many conflict-equivalent serial schedules exist for $S$?

3. **[2 Marks, MSQ]** Which of the following statements is/are **TRUE**?
   - (A) Every strict schedule is cascadeless.
   - (B) Every conflict-serializable schedule is recoverable.
   - (C) Basic 2PL is free from deadlocks.
   - (D) Conservative 2PL is free from deadlocks.

4. **[2 Marks, MCQ]** Transactions $T_1$ ($TS=10$) and $T_2$ ($TS=20$) run concurrently. $T_2$ holds an $X$-lock on $A$, and $T_1$ requests an $S$-lock on $A$. Under **Wait-Die** and **Wound-Wait** respectively, what happens to $T_1$ and $T_2$?
   - (A) Wait-Die: $T_1$ waits; Wound-Wait: $T_1$ wounds (aborts) $T_2$
   - (B) Wait-Die: $T_1$ dies; Wound-Wait: $T_1$ waits
   - (C) Wait-Die: $T_1$ waits; Wound-Wait: $T_2$ waits
   - (D) Wait-Die: $T_2$ dies; Wound-Wait: $T_1$ wounds $T_2$

5. **[1 Mark, MCQ]** A schedule $S$ has a cyclic precedence graph and contains **no** blind writes. Then $S$ is:
   - (A) View serializable, but not conflict serializable
   - (B) Neither conflict serializable nor view serializable
   - (C) Conflict serializable, but not view serializable
   - (D) Strict, but not recoverable

<details>
<summary><b>Mastery Test Answer Key & Step-by-Step Solutions</b></summary>

1. **(C)** — Concurrency Control Manager enforces Isolation; Recovery Manager enforces Atomicity and Durability.
2. **6** (verified via Python):
   - Conflicts: $R_3(A) \prec W_1(A) \implies T_3 \to T_1$; $W_2(C) \prec W_4(C) \implies T_2 \to T_4$.
   - Two independent chains of length 2: $(T_3 \to T_1)$ and $(T_2 \to T_4)$.
   - Number of interleavings = $\binom{4}{2} = \frac{4!}{2!\,2!} = 6$.
3. **(A), (D)** — (B) is false (serializability and recoverability are orthogonal); (C) is false (Basic 2PL can deadlock).
4. **(A)** — $T_1$ is older ($10 < 20$). Under Wait-Die, older waits. Under Wound-Wait, older wounds younger ($T_2$ aborts).
5. **(B)** — No blind writes $\implies (CS \iff VS)$. Since $S$ is not CS (cyclic graph), it cannot be VS.

**Mastery Criteria**: Score $\ge 6.5 / 8$ ($\ge 80\%$) without notes to proceed to Database Recovery / Indexing.
</details>
