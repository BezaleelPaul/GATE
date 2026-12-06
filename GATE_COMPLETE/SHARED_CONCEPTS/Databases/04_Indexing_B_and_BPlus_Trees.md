# File Organization, Indexing, B-Trees & $B^+$-Trees

- **Syllabus IDs**: `CS-DB-004`, `DA-DBW-003`
- **Paper(s)**: Shared (CS + DA)
- **Sources**: `SRC-001` (GATE 2027 CS Syllabus), `SRC-002` (GATE 2027 DA Syllabus), `SRC-008` (Silberschatz, Korth & Sudarshan — *Database System Concepts*, 7th Ed.)

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`CS-DB-004`)**: *"File organization, indexing (e.g., B and B+ trees)."* (under Section 9: Databases)
- **GATE DA (`DA-DBW-003`)**: *"file organization, indexing,"* (under Section 5: Database Management and Warehousing)

### Unique Syllabus IDs
- `CS-DB-004`: File Organization, Indexing, B-Trees & $B^+$-Trees
- `DA-DBW-003`: File Organization & Indexing

### Prerequisites
- `CS-PDS-006` (Trees, Binary Search Trees, Balanced Search Trees)
- Basic OS/Disk I/O concepts: Disk blocks/pages, block transfers vs. memory access

### Related CS / DA Topics
- **Shared Core**: Both CS and DA test blocking factor ($BFR$), primary/clustering/secondary index sizes and I/O costs, and B/$B^+$-tree order calculations from block sizes.
- **CS Emphasis**: Exact B-tree and $B^+$-tree order ($p, p_{\text{leaf}}$) derivations, min/max keys and height bounds, node splitting/merging traces, and multilevel index block counts.
- **DA Emphasis**: Choosing the right index type (clustered vs. unclustered, B+ tree vs. hash) for point queries, range queries, and analytical workloads.

---

## B. Fundamentals

### 1. Why Does Indexing Exist? (The Disk I/O Bottleneck)
In RAM, accessing a memory address takes ~100 nanoseconds. On a hard disk or SSD, reading a **disk block (page)** takes ~100 microseconds to 10 milliseconds—**1,000$\times$ to 100,000$\times$ slower**!
Therefore, database performance is measured by the **number of disk block accesses (I/Os)**, NOT CPU comparisons.

Suppose a table has $N = 1,000,000$ records stored in $b = 100,000$ disk blocks:
- **Linear scan (Heap file)**: Worst case = $100,000$ block reads.
- **Binary search on sorted file**: $\lceil \log_2(100,000) \rceil = 17$ block reads (still slow, and keeping a 100,000-block file sorted on every `INSERT` is prohibitively expensive!).
- **Solution — Indexing**: Build a small auxiliary data structure (**Index**) containing `<Search Key, Pointer>` pairs. Because index entries are tiny compared to full data records, the entire index fits in far fewer blocks, allowing lookup in **2–4 disk I/Os**!

### 2. File Organization Basics
How records are physically placed into disk blocks of size $B$ bytes (with record size $R$ bytes):
1. **Unspanned Organization**: A record is NOT allowed to cross a block boundary.
   $$\text{Blocking Factor } (BFR) = \left\lfloor \frac{B}{R} \right\rfloor \text{ records/block}$$
   $$\text{Total Data Blocks } (b) = \left\lceil \frac{N}{BFR} \right\rceil$$
   *(Wasted space per block = $B - (BFR \times R)$ bytes.)*
2. **Spanned Organization**: A record can span across two blocks (using a pointer at the end of a block).
   $$\text{Total Data Blocks } (b) = \left\lceil \frac{N \cdot R}{B} \right\rceil \quad (\text{ignoring pointer overhead})$$
3. **File Types**:
   - **Heap (Unordered) File**: Records inserted wherever space is free. Fast insert ($O(1)$), slow search ($O(b)$).
   - **Sequential (Ordered) File**: Records sorted by an **ordering field**. Fast binary search ($O(\log_2 b)$), slow insert/delete (needs overflow blocks or shifting).
   - **Hash File**: Record placed in bucket $h(K)$. Fast equality search ($O(1)$), terrible for range queries (`WHERE age BETWEEN 20 AND 30`).

### 3. Single-Level Ordered Indexes (Dense vs. Sparse)
An index entry has the form `<K, P>` (Search Key $K$, Pointer $P$).
- **Dense Index**: Has an index entry for **every search key value** (or every record) in the data file.
- **Sparse (Non-Dense) Index**: Has an index entry for **only some** search key values—specifically, **one entry per data block** (an *anchor record*, usually the first record in each block).
  - *Crucial Rule*: A sparse index can **ONLY** be built if the data file is **physically sorted** on the index search key!

| Index Type | Data File Ordered on Search Key? | Search Key is Candidate Key? | Dense or Sparse? | Number of Index Entries |
| :--- | :---: | :---: | :---: | :--- |
| **Primary Index** | **Yes** | **Yes** (unique) | **Sparse** (1 per data block) | $b$ (number of data blocks) |
| **Clustering Index** | **Yes** | **No** (duplicates allowed) | **Sparse** (1 per distinct key value or 1 per block) | $\le$ distinct key values |
| **Secondary Index** (on key) | **No** | **Yes** | **Must be Dense** | $N$ (number of records) |
| **Secondary Index** (on non-key) | **No** | **No** | **Must be Dense** (often with bucket/indirection block) | $N$ (at leaf level) |

> **Why must a Secondary Index ALWAYS be Dense?**
> Because the data file is **not** sorted by the secondary key! If you only indexed one record per block, a record with key `K` could be hiding inside *any* block, and you would have no way to know which block to jump to.

---

## C. Complete Conceptual Coverage

### 1. Multilevel Indexing
If a single-level index has $b_1 = 3,000$ blocks, binary searching the index itself takes $\lceil \log_2(3000) \rceil = 12$ block reads.
**Idea**: Since any index file is **sorted** on the search key, we can build a **sparse primary index on top of the index file**!
- Level 1 (base index): $b_1 = \lceil \text{Entries}_1 / BFR_{\text{idx}} \rceil$ blocks.
- Level 2: $b_2 = \lceil b_1 / BFR_{\text{idx}} \rceil$ blocks.
- ... repeat until Level $t$ fits in **1 block** ($b_t = 1$, the root!).
- Lookup cost = $t$ index block reads + $1$ data block read = **$t + 1$ disk I/Os**.

*Problem with static multilevel indexes*: Inserts and deletes still cause block overflows! This motivates **dynamic, self-balancing** multilevel trees: **B-Trees** and **$B^+$-Trees**.

### 2. B-Tree (Balanced Multiway Search Tree)
In a **B-Tree** of order $p$ (where $p$ = maximum number of child/block pointers per node):
- **Every node** (both internal and leaf) stores **data/record pointers** $R_i$ alongside keys $K_i$:
  $$\langle P_0, (K_1, R_1), P_1, (K_2, R_2), P_2, \dots, (K_{q-1}, R_{q-1}), P_{q-1} \rangle$$
  where $K_1 < K_2 < \dots < K_{q-1}$, and all keys in subtree $P_{i-1}$ are $< K_i$, and in $P_i$ are $> K_i$.
- **Properties of a B-Tree of order $p$**:
  1. Each internal node has at most $p$ children (block pointers) and at most $p - 1$ keys (with their record pointers).
  2. Each internal node (except root) has at least $\lceil p / 2 \rceil$ children (and at least $\lceil p / 2 \rceil - 1$ keys).
  3. The **root** has at least $2$ children (unless it is a leaf, in which case it has $\ge 1$ key).
  4. **All leaves are at the exact same level** (perfectly height-balanced).
  5. Leaf nodes have the same structure as internal nodes, except all child pointers $P_i$ are `NULL`.

### 3. $B^+$-Tree (The Industry-Standard Database Index)
Why did databases replace B-Trees with **$B^+$-Trees**?
1. **Higher Fan-out (Shorter Tree)**: In a $B^+$-Tree, **internal nodes do NOT store record pointers ($R_i$)**—they store *only* keys ($K_i$) and child pointers ($P_i$). This packs **more keys per block**, increasing the order $p$ and reducing tree height!
2. **Fast Range Queries**: All keys (and their record pointers $R_i$) reside in the **leaf nodes**, and all leaf nodes are linked in a **sorted doubly/singly linked list** via a sibling pointer $P_{\text{next}}$. A range query `BETWEEN 100 AND 500` simply finds `100` in the leaf and scans sequentially across leaves!

**Structure of a $B^+$-Tree**:
- **Internal Node** (order $p$):
  $$\langle P_0, K_1, P_1, K_2, P_2, \dots, K_{q-1}, P_{q-1} \rangle$$
  - At most $p$ block pointers, $p - 1$ keys.
  - At least $\lceil p / 2 \rceil$ block pointers, $\lceil p / 2 \rceil - 1$ keys (except root: $\ge 2$ pointers, $\ge 1$ key).
  - Keys in internal nodes are **routing/guide keys** (copies of leaf keys): typically, subtree $P_{i-1}$ has keys $\le K_i$ and subtree $P_i$ has keys $> K_i$ (or $< K_i$ and $\ge K_i$; both conventions exist—just be consistent!).
- **Leaf Node** (order $p_{\text{leaf}}$, maximum number of `<Key, RecordPtr>` pairs):
  $$\langle (K_1, R_1), (K_2, R_2), \dots, (K_m, R_m), P_{\text{next}} \rangle$$
  - At most $p_{\text{leaf}}$ key-record pairs + $1$ sibling block pointer $P_{\text{next}}$.
  - At least $\lceil p_{\text{leaf}} / 2 \rceil$ (or $\lfloor (p_{\text{leaf}} + 1)/2 \rfloor$ in some textbooks—check $\lceil p_{\text{leaf}}/2 \rceil$ vs $\lfloor p_{\text{leaf}}/2 \rfloor$ carefully; Silberschatz uses $\lceil (n-1)/2 \rceil$ keys where $n$ is max pointers) key-record pairs.
  - **All leaves are at the same depth**.

### 4. Insertion & Deletion Mechanics (High-Level)
- **Insertion**:
  - **B-Tree**: Insert into leaf; if full ($p$ keys), split into two nodes of $\lfloor (p-1)/2 \rfloor$ and $\lceil (p-1)/2 \rceil$ keys, and **push** the median key *up* to the parent (it does NOT stay in the leaf).
  - **$B^+$-Tree**: Insert into leaf; if full ($p_{\text{leaf}} + 1$ keys), split the leaf into two, and **copy** the smallest key of the right leaf (or largest of left) *up* to the parent (the key **stays in the leaf**!). If an internal node overflows, split and **push** the median key up (just like a B-Tree!).
- **Deletion**:
  - If a node falls below minimum occupancy: first try **borrowing (redistribution)** a key from an adjacent sibling; if the sibling is also at minimum, **merge** the two nodes and pull down/remove the separating key from the parent.

---

## D. Mathematical Treatment

### 1. Deriving the Exact Order of a B-Tree and $B^+$-Tree from Disk Block Size
**Given Parameters**:
- Disk block size = $B$ bytes
- Search key size = $V$ bytes
- Block pointer size = $P_{\text{block}}$ bytes
- Record (data) pointer size = $P_{\text{rec}}$ bytes

#### Derivation A: B-Tree Order ($p$)
A B-Tree node of order $p$ has at most $p$ block pointers and $p - 1$ `<Key, RecordPtr>` pairs.
Total space used by the node must not exceed $B$:
$$p \cdot P_{\text{block}} + (p - 1)(V + P_{\text{rec}}) \le B$$
Expand and solve for $p$:
$$p \cdot P_{\text{block}} + p(V + P_{\text{rec}}) - (V + P_{\text{rec}}) \le B$$
$$p \cdot (P_{\text{block}} + V + P_{\text{rec}}) \le B + V + P_{\text{rec}}$$
$$p_{\text{B-Tree}} = \left\lfloor \frac{B + V + P_{\text{rec}}}{P_{\text{block}} + V + P_{\text{rec}}} \right\rfloor$$

#### Derivation B: $B^+$-Tree Internal Node Order ($p$)
An internal node of a $B^+$-Tree has at most $p$ block pointers and $p - 1$ keys (**NO record pointers**):
$$p \cdot P_{\text{block}} + (p - 1) V \le B$$
Expand and solve for $p$:
$$p \cdot (P_{\text{block}} + V) \le B + V$$
$$p_{\text{internal}} = \left\lfloor \frac{B + V}{P_{\text{block}} + V} \right\rfloor$$

#### Derivation C: $B^+$-Tree Leaf Node Order ($p_{\text{leaf}}$)
A leaf node of a $B^+$-Tree holds $p_{\text{leaf}}$ `<Key, RecordPtr>` pairs plus $1$ sibling block pointer $P_{\text{next}}$:
$$p_{\text{leaf}} \cdot (V + P_{\text{rec}}) + P_{\text{block}} \le B$$
Solve for $p_{\text{leaf}}$:
$$p_{\text{leaf}} = \left\lfloor \frac{B - P_{\text{block}}}{V + P_{\text{rec}}} \right\rfloor$$

> **Check**: Notice that $p_{\text{internal}} > p_{\text{B-Tree}}$ always (because $P_{\text{rec}} > 0$ is absent from internal nodes of $B^+$-Trees)!

### 2. Minimum & Maximum Keys and Height Bounds ($B^+$-Tree)
Let a $B^+$-Tree have internal order $p$ (min children $c_{\min} = \lceil p/2 \rceil$, max children $p$) and leaf capacity $p_{\text{leaf}}$ (min keys $k_{\min} = \lceil p_{\text{leaf}}/2 \rceil$, max keys $p_{\text{leaf}}$).
Let **height $h$** be the number of levels from root (level 1) to leaves (level $h$). *(Wait: some authors count edges $h-1$; in GATE, always clarify or compute level-by-level!)*

For $h \ge 2$ levels (1-indexed levels: Root = Level 1, Leaves = Level $h$):
- **Minimum number of keys (records) in a $B^+$-Tree of $h$ levels**:
  - Level 1 (Root): $\ge 2$ children
  - Level 2: $2$ nodes $\implies \ge 2 \cdot c_{\min}$ children
  - ...
  - Level $h$ (Leaves): $\ge 2 \cdot (c_{\min})^{h - 2}$ leaf nodes
  - Each leaf has $\ge k_{\min}$ keys $\implies$
    $$N_{\min}(h) = 2 \cdot \left\lceil \frac{p}{2} \right\rceil^{h - 2} \cdot \left\lceil \frac{p_{\text{leaf}}}{2} \right\rceil$$
- **Maximum number of keys in a $B^+$-Tree of $h$ levels**:
  - Level $h$ (Leaves): at most $p^{h - 1}$ leaf nodes
  - Each leaf has at most $p_{\text{leaf}}$ keys $\implies$
    $$N_{\max}(h) = p^{h - 1} \cdot p_{\text{leaf}}$$

---

## E. Worked Examples

### Example 1 (Beginner): File Organization & Multilevel Primary Index
**Problem**: A file has $N = 30,000$ fixed-length records of size $R = 100$ bytes, stored unspanned in blocks of size $B = 1024$ bytes.
1. Find the blocking factor ($BFR$) and total data blocks ($b$).
2. How many block accesses does binary search on the sorted data file take?
3. If we build a **multilevel primary index** with key size $V = 9$ bytes and block pointer $P_{\text{block}} = 6$ bytes, how many block accesses are needed to find a record?

**Solution**:
1. $BFR = \lfloor 1024 / 100 \rfloor = \mathbf{10}$ records/block.
   Data blocks $b = \lceil 30,000 / 10 \rceil = \mathbf{3,000}$ blocks.
2. Binary search on data file: $\lceil \log_2(3,000) \rceil = \mathbf{12}$ block accesses (since $2^{11} = 2048 < 3000 \le 4096 = 2^{12}$).
3. Index entry size $= 9 + 6 = 15$ bytes.
   Index blocking factor $BFR_{\text{idx}} = \lfloor 1024 / 15 \rfloor = 68$ entries/block.
   - Level 1 (Primary Index, 1 entry per data block = 3,000 entries):
     $b_1 = \lceil 3,000 / 68 \rceil = \mathbf{45}$ blocks.
   - Level 2 (Index over Level 1 = 45 entries):
     $b_2 = \lceil 45 / 68 \rceil = \mathbf{1}$ block (Root!).
   - Total block accesses = $2$ (index levels) $+ 1$ (data block) = **3 block accesses** (down from 12!).

---

### Example 2 (Intermediate): Computing $B^+$-Tree vs. B-Tree Order
**Problem**: Given block size $B = 4096$ bytes, key size $V = 12$ bytes, block pointer $P_{\text{block}} = 8$ bytes, and record pointer $P_{\text{rec}} = 10$ bytes. Find:
1. Order $p$ of an internal node of a $B^+$-Tree.
2. Order $p_{\text{leaf}}$ of a leaf node of a $B^+$-Tree.
3. Order $p_{\text{B-Tree}}$ of a B-Tree.

**Solution**:
1. **$B^+$-Tree Internal Node**:
   $$p \cdot 8 + (p - 1) \cdot 12 \le 4096 \implies 20p \le 4108 \implies p = \lfloor 4108 / 20 \rfloor = \mathbf{205}$$
2. **$B^+$-Tree Leaf Node**:
   $$p_{\text{leaf}}(12 + 10) + 8 \le 4096 \implies 22 p_{\text{leaf}} \le 4088 \implies p_{\text{leaf}} = \lfloor 4088 / 22 \rfloor = \mathbf{185}$$
3. **B-Tree Node**:
   $$p(8) + (p - 1)(12 + 10) \le 4096 \implies 30p \le 4118 \implies p_{\text{B-Tree}} = \lfloor 4118 / 30 \rfloor = \mathbf{137}$$

---

### Example 3 (GATE-Level): Min & Max Keys in a $B^+$-Tree
**Problem**: A $B^+$-Tree has internal nodes of order $p = 5$ (max 5 block pointers) and leaf nodes with max $p_{\text{leaf}} = 4$ keys. If the tree has 3 levels (Root at Level 1, Internal at Level 2, Leaves at Level 3), what are the **minimum** and **maximum** number of keys (records) stored in the leaves?

**Solution**:
- **Minimum keys**:
  - Root (Level 1): minimum $2$ child pointers.
  - Internal nodes (Level 2): $2$ nodes, each with minimum $\lceil 5/2 \rceil = 3$ child pointers $\implies 2 \times 3 = 6$ leaf nodes.
  - Leaf nodes (Level 3): $6$ leaves, each with minimum $\lceil 4/2 \rceil = 2$ keys $\implies 6 \times 2 = \mathbf{12}$ keys.
- **Maximum keys**:
  - Root (Level 1): max $5$ child pointers.
  - Internal nodes (Level 2): $5$ nodes, each with max $5$ child pointers $\implies 5 \times 5 = 25$ leaf nodes.
  - Leaf nodes (Level 3): $25$ leaves, each with max $4$ keys $\implies 25 \times 4 = \mathbf{100}$ keys.

---

### Example 4 (Tricky): $B^+$-Tree Insertion with Splitting
**Problem**: Insert keys `10, 20, 30, 40, 50` into an initially empty $B^+$-Tree where max keys per node (both internal and leaf) is $3$ (i.e., $p = 4, p_{\text{leaf}} = 3$). Trace the tree after inserting `40` and `50`.

**Solution (Using convention: left $\le$ guide key, right $>$ guide key)**:
1. Insert `10, 20, 30`: Single leaf `[10, 20, 30]`.
2. Insert `40`: Leaf overflows (`[10, 20, 30, 40]`, 4 keys > 3).
   - Split leaf into `[10, 20]` and `[30, 40]`.
   - **Copy** `30` (or `20` depending on left-biased vs right-biased split—let's use right-biased: smallest key of right leaf = `30`, with `< 30` on left and `>= 30` on right) up to new root `[30]`:
     - Root: `[30]` $\to$ Left: `[10, 20]`, Right: `[30, 40]`.
3. Insert `50`: Goes into right leaf `[30, 40, 50]` (3 keys $\le 3$, fits without splitting!).
   - Final tree: Root `[30]`, Left Leaf `[10, 20]`, Right Leaf `[30, 40, 50]` (with `[10, 20] -> [30, 40, 50]`).

---

## F. GATE Problem-Solving

### Common Question Patterns
1. **Order Calculation (`NAT` / `MCQ`)**: Given $B, V, P_{\text{block}}, P_{\text{rec}}$, find $p$ and $p_{\text{leaf}}$.
   - *Checklist*: Does the leaf have $P_{\text{next}}$? (Usually YES in GATE unless explicitly stated otherwise—use $p_{\text{leaf}}(V + P_{\text{rec}}) + P_{\text{block}} \le B$).
2. **Minimum/Maximum Keys or Height**: Trace level-by-level from root ($2$ children min, $p$ children max) down to leaves.
3. **Index Type Identification**:
   - Ordered + Key $\to$ Primary (Sparse).
   - Ordered + Non-key $\to$ Clustering (Sparse).
   - Unordered $\to$ Secondary (Dense).

### Common Traps
- **Trap 1 (Confusing B-Tree and $B^+$-Tree internal nodes)**: In a $B^+$-Tree, internal nodes do **NOT** contain $P_{\text{rec}}$! Only B-Tree nodes and $B^+$-Tree leaves contain $P_{\text{rec}}$.
- **Trap 2 (Forgetting the $-1$ in $(p-1)$ keys)**: A node with $p$ block pointers has **$p - 1$** keys, NOT $p$ keys!
- **Trap 3 (Primary vs. Secondary Index Entry Count)**: Primary index has **$b$ entries** (1 per data *block*), whereas a Secondary index on a key has **$N$ entries** (1 per *record*).

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ]
Which of the following statements is **FALSE**?
- (A) A secondary index on a non-ordering candidate key must be dense.
- (B) A primary index is always a sparse index.
- (C) In a $B^+$-Tree, internal nodes store both search keys and record pointers.
- (D) $B^+$-Trees are generally preferred over B-Trees for range queries because all leaves are linked sequentially.

**Solution**:
- **(C) is FALSE**: In a $B^+$-Tree, internal nodes store *only* search keys and child block pointers (record pointers are stored *only* in leaf nodes).
- **Correct Answer: (C)**.

### Q2. [ORIGINAL PRACTICE — NAT]
A $B^+$-Tree is to be built with disk block size $B = 2048$ bytes, search key size $V = 10$ bytes, block pointer size $P_{\text{block}} = 6$ bytes, and record pointer size $P_{\text{rec}} = 8$ bytes. What is the maximum number of block pointers ($p$) in an **internal node**?

**Solution**:
$$p \cdot P_{\text{block}} + (p - 1) V \le B$$
$$6p + 10(p - 1) \le 2048 \implies 16p \le 2058 \implies p = \lfloor 2058 / 16 \rfloor = \lfloor 128.625 \rfloor = \mathbf{128}$$
**Answer: 128**.

### Q3. [ORIGINAL PRACTICE — NAT]
Using the same parameters as Q2 ($B = 2048, V = 10, P_{\text{block}} = 6, P_{\text{rec}} = 8$), what is the maximum number of `<Key, RecordPtr>` entries ($p_{\text{leaf}}$) in a **leaf node** (assuming 1 sibling block pointer $P_{\text{next}}$ per leaf)?

**Solution**:
$$p_{\text{leaf}}(V + P_{\text{rec}}) + P_{\text{block}} \le B$$
$$p_{\text{leaf}}(10 + 8) + 6 \le 2048 \implies 18 p_{\text{leaf}} \le 2042 \implies p_{\text{leaf}} = \lfloor 2042 / 18 \rfloor = \lfloor 113.44 \rfloor = \mathbf{113}$$
**Answer: 113**.

### Q4. [ORIGINAL PRACTICE — MSQ]
Consider a $B$-Tree of order $p = 10$ (maximum 10 children per node). Which of the following are TRUE about any non-root internal node in this $B$-Tree?
- (A) It has at least 5 children.
- (B) It has at least 4 keys.
- (C) It has at most 9 keys.
- (D) It has at least 5 keys.

**Solution**:
- Min children $= \lceil 10 / 2 \rceil = 5$ $\implies$ **(A) TRUE**.
- Min keys $= (\text{min children}) - 1 = 5 - 1 = 4$ $\implies$ **(B) TRUE**, **(D) FALSE**.
- Max keys $= p - 1 = 9$ $\implies$ **(C) TRUE**.
- **Correct Answers: (A), (B), (C)**.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q21` | CS 2024 | MCQ (1M) | B+ Tree Node Occupancy Property | `A` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2020-Q54` | CS 2020 | NAT (2M) | B+ Tree Height and Disk Accesses | `4 to 4` | `PYQ_DATABASE/CS/CS_LANDMARK_2020_2022.md` |
| `DA-2026-Q32` | DA 2026 | NAT (1M) | B+ Tree Index Order & Pointer Sizing | `195 to 195` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q41` | DA 2026 | MCQ (2M) | B+ Tree Structure & Insertion/Search | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Formula Sheet
1. **Unspanned Storage**: $BFR = \lfloor B / R \rfloor$, Data Blocks $b = \lceil N / BFR \rceil$.
2. **B-Tree Order**: $p = \left\lfloor \frac{B + V + P_{\text{rec}}}{P_{\text{block}} + V + P_{\text{rec}}} \right\rfloor$.
3. **$B^+$-Tree Internal Order**: $p = \left\lfloor \frac{B + V}{P_{\text{block}} + V} \right\rfloor$.
4. **$B^+$-Tree Leaf Order**: $p_{\text{leaf}} = \left\lfloor \frac{B - P_{\text{block}}}{V + P_{\text{rec}}} \right\rfloor$.
5. **Occupancy Rules** (non-root internal node of order $p$):
   - Children: $\lceil p/2 \rceil \le q \le p$.
   - Keys: $\lceil p/2 \rceil - 1 \le k \le p - 1$.

### Quick Recall Questions
1. *Which index type has 1 entry per data block?* **Primary Index** (sparse).
2. *Why is a $B^+$-Tree shorter than a B-Tree for the same block size?* **Internal nodes omit record pointers**, allowing a larger order $p$.
3. *In a $B^+$-Tree, when a leaf splits, is the separating key copied or moved?* **Copied** (it stays in the leaf AND is copied to the parent).

---

## J. Mastery Test
**Instructions**: 5 questions | 15 minutes | Total Marks: 8 (Q1–Q2: 1 mark, Q3–Q5: 2 marks). Target: $\ge 80\%$.

1. **[1 Mark — MCQ]** A table of $N = 50,000$ records is stored **unsorted** in a heap file. We want to build an index on a non-key attribute `DeptID`. Which index type MUST be used?
   - (A) Primary Index (Sparse)
   - (B) Clustering Index (Sparse)
   - (C) Secondary Index (Dense)
   - (D) Multilevel Sparse Index

2. **[1 Mark — NAT]** A disk block is $B = 1024$ bytes, and each record is $R = 120$ bytes (unspanned). How many blocks are required to store $N = 800$ records?

3. **[2 Marks — NAT]** A B-Tree has block size $B = 512$ bytes, key size $V = 8$ bytes, block pointer $P_{\text{block}} = 4$ bytes, and record pointer $P_{\text{rec}} = 8$ bytes. What is the order $p$ (max children) of this B-Tree?

4. **[2 Marks — NAT]** In a $B^+$-Tree of height 3 levels (Root at Level 1, Internal at Level 2, Leaves at Level 3), each internal node has order $p = 6$ (max 6 block pointers) and each leaf holds at most $p_{\text{leaf}} = 6$ keys (min $\lceil 6/2 \rceil = 3$ keys). What is the **minimum** number of keys in the leaves of this tree?

5. **[2 Marks — MSQ]** Which of the following are TRUE?
   - (A) In a $B^+$-Tree, deleting a key from a leaf always requires deleting it from all internal nodes where it appears as a guide key.
   - (B) A B-Tree search can terminate at an internal node if the key is found there, whereas a $B^+$-Tree search must always reach a leaf node.
   - (C) A sparse primary index on a sorted file of $b$ blocks has $b$ index entries.
   - (D) Hash indexing is ideal for range queries (`WHERE x BETWEEN 10 AND 50`).

### Answer Key & Solutions
1. **(C)** — Unordered file $\implies$ Secondary Index, which MUST be dense.
2. **100** — $BFR = \lfloor 1024 / 120 \rfloor = 8$ records/block. Blocks $= \lceil 800 / 8 \rceil = 100$.
3. **26** — $p \cdot 4 + (p - 1)(8 + 8) \le 512 \implies 20p \le 528 \implies p = \lfloor 528 / 20 \rfloor = 26$.
4. **18** — Root: min 2 children $\to$ Level 2: 2 internal nodes, each with min $\lceil 6/2 \rceil = 3$ children $\to$ Level 3: $2 \times 3 = 6$ leaves, each with min 3 keys $\implies 6 \times 3 = 18$.
5. **(B), (C)** — (A) is false (guide keys in internal nodes can remain as routing keys even after the leaf key is deleted, as long as routing invariants hold). (D) is false (hash indexing cannot do range queries efficiently; $B^+$-Trees are ideal for range queries).
