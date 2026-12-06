# Hashing: Hash Functions, Collision Resolution, and Analysis

- **Syllabus IDs**: `CS-ALG-003`, `DA-PDA-002`
- **Paper(s)**: Shared (`CS` + `DA`)
- **Sources**: `SRC-001`, `SRC-002`, `SRC-006`, `SRC-014`

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`SRC-001`, Section 5 — Algorithms)**: *"Searching, sorting, hashing."*
- **GATE DA (`SRC-002`, Section 4 — Programming, Data Structures and Algorithms)**: *"basic data structures: stacks, queues, linked lists, trees, hash tables;"*

### Unique Syllabus IDs
| Syllabus ID | Paper | Subtopic Focus |
|---|---|---|
| `CS-ALG-003` | CS | Hashing (Collision Resolution, Open Addressing, Chaining) |
| `DA-PDA-002` | DA | Hash Tables (Python `dict` / `set`, Expected $O(1)$ Lookup) |

### Prerequisites
- Modular Arithmetic & Prime Numbers (`CS-EM-DM-001`)
- Probability & Expectation (`CS-EM-PS-001`, `DA-PS-001`)
- Arrays & Linked Lists (`01_Linear_Data_Structures.md`)

### Related CS vs. DA Scope
- **GATE CS**: Focuses on hash function design (Division, Multiplication, Universal Hashing), Separate Chaining vs. Open Addressing (Linear Probing, Quadratic Probing, Double Hashing), Primary/Secondary Clustering, Tombstones (`DELETED`) on deletion, and rigorous expected-probe derivations under Simple Uniform Hashing Assumption (SUHA).
- **GATE DA**: Focuses on $O(1)$ average-case dictionary/set operations, Python's `dict` and `set` object model (hashability, immutability, `__hash__` & `__eq__`), load factor $\alpha$, and collision resolution concepts.

---

## B. Fundamentals

### 1. Why Hashing Exists
Suppose we want to store a dynamic set of $n$ keys (e.g., student roll numbers or strings) and support **Insert**, **Search**, and **Delete**.
- **Unsorted Array / Linked List**: $O(n)$ search.
- **Sorted Array / Balanced BST (AVL)**: $O(\log n)$ search.
- **Direct-Address Table**: If keys come from a small universe $U = \{0, 1, \dots, |U|-1\}$, we can allocate an array `T[0..|U|-1]` and store key $k$ at `T[k]`—giving **$O(1)$ worst-case** lookup!
  - **The Catch:** If $|U| = 2^{64}$ (all 64-bit integers) and we only store $n = 1000$ keys, a Direct-Address Table would require exabytes of RAM!

**Hashing** solves this by compressing the huge universe $U$ into a small table `T[0..m-1]` of size $m = \Theta(n)$ using a **hash function** $h: U \to \{0, 1, \dots, m-1\}$.

### 2. Collisions and the Pigeonhole Principle
Because $|U| \gg m$, by the **Pigeonhole Principle**, multiple distinct keys $k_1 \neq k_2$ will inevitably map to the same slot: $h(k_1) = h(k_2)$. This is called a **Collision**.
A hash table's design has two parts:
1. Choosing a good **hash function** $h(k)$ that spreads keys uniformly.
2. Defining a **collision resolution** strategy: **Separate Chaining** (store colliding keys in a secondary structure at slot $h(k)$) or **Open Addressing** (probe other slots inside the table itself).

---

## C. Complete Conceptual Coverage

### 1. Hash Functions
1. **Division Method**: $h(k) = k \bmod m$.
   - **Rule of Thumb**: Choose $m$ to be a **prime number** not too close to an exact power of 2 ($2^p$) or 10 ($10^p$).
   - *Why avoid $m = 2^p$?* Because $k \bmod 2^p$ only depends on the lowest $p$ bits of $k$, ignoring all higher-order bits (causing massive collisions if keys share suffixes).
2. **Multiplication Method**: $h(k) = \lfloor m (k A \bmod 1) \rfloor$, where $0 < A < 1$ (Knuth suggests $A \approx \frac{\sqrt{5}-1}{2} \approx 0.6180339887$) and $kA \bmod 1$ is the fractional part of $kA$. Here $m$ does not need to be prime (often $m = 2^p$ for fast bit-shifts).
3. **Universal Hashing**: To prevent an adversary from feeding keys that all collide under a fixed $h$, pick $h$ **randomly at runtime** from a universal family $\mathcal{H}$ where for any $k_1 \neq k_2$, $\Pr_{h \in \mathcal{H}}[h(k_1) = h(k_2)] \le \frac{1}{m}$. Guarantees $O(1)$ expected time for *any* input!

---

### 2. Collision Resolution 1: Separate Chaining
Each slot `T[j]` holds a pointer to a linked list (or dynamic array) of all keys that hash to `j`.
- **Load Factor**: $\alpha = \frac{n}{m}$ (average number of keys per slot). Note that in chaining, **$\alpha$ can be $> 1$**!
- **Insert**: $O(1)$ (prepend to head of list `T[h(k)]`, assuming duplicates aren't checked, or $O(1+\alpha)$ if checked).
- **Search / Delete**: $\Theta(1 + \alpha)$ expected time (under SUHA); $\Theta(n)$ worst case (if all $n$ keys hash to the same slot).

---

### 3. Collision Resolution 2: Open Addressing
All keys are stored **directly inside the table array** `T[0..m-1]` (no pointers/linked lists). Therefore, **$n \le m$**, so **$\alpha = \frac{n}{m} \le 1$**.
Instead of a single hash index, each key $k$ defines a **probe sequence** $\langle h(k, 0), h(k, 1), \dots, h(k, m-1) \rangle$, which should ideally be a permutation of $\{0, \dots, m-1\}$.

#### Three Standard Probing Techniques
1. **Linear Probing**:
   $$h(k, i) = (h'(k) + i) \bmod m \quad (i = 0, 1, \dots, m-1)$$
   - *Pros:* Best **CPU cache locality** (sequential memory access); always probes all $m$ slots.
   - *Cons:* **Primary Clustering** — long contiguous runs of occupied slots build up and grow faster and faster because any key hashing into the run extends it.
2. **Quadratic Probing**:
   $$h(k, i) = (h'(k) + c_1 i + c_2 i^2) \bmod m \quad (c_2 \neq 0)$$
   - *Pros:* Eliminates primary clustering.
   - *Cons:* **Secondary Clustering** (keys with the same initial hash $h'(k)$ follow the exact same probe sequence). Also, **may fail to find an empty slot** even when the table is not full!
     > **Quadratic Probing Guarantee:** If $m$ is **prime**, $h(k, i) = (h'(k) + i^2) \bmod m$, and the table is **at least half empty** ($\alpha < 0.5$, i.e., $n \le \lfloor m/2 \rfloor$), insertion is **guaranteed** to succeed within the first $\lceil m/2 \rceil$ probes.
3. **Double Hashing**:
   $$h(k, i) = (h_1(k) + i \cdot h_2(k)) \bmod m$$
   - *Pros:* Eliminates both primary and secondary clustering! Generates $\Theta(m^2)$ distinct probe sequences (closest to ideal uniform hashing).
   - *Conditions on $h_2(k)$*:
     1. $h_2(k) \neq 0$ (otherwise $i \cdot 0 = 0$ loops at the same slot!).
     2. $\gcd(h_2(k), m) = 1$ so the probe sequence visits all $m$ slots. (Easy ways: make $m$ prime and $h_2(k) \in \{1, \dots, m-1\}$, e.g., $h_2(k) = 1 + (k \bmod (m-1))$; or make $m = 2^p$ and $h_2(k)$ always **odd**.)

#### Deletion in Open Addressing (Tombstones!)
You **cannot** simply set `T[idx] = NIL` when deleting a key in open addressing! Why? Because a later key `k2` might have probed *past* `idx` during insertion; setting `idx` to `NIL` would prematurely terminate `Search(k2)` and falsely report `k2` as not found!
- **Fix**: Mark deleted slots with a special sentinel **`DELETED`** (tombstone).
  - `Search`: Continues probing past `DELETED`, stops only at `NIL` or key match.
  - `Insert`: Can overwrite a `DELETED` slot (after confirming the key isn't already present later in the probe chain).
- *Note:* If many deletions occur, `DELETED` slots slow down searches; rehashing cleans them out.

---

### 4. Python `dict` & `set` Internals (GATE DA)
- Python's `dict` and `set` use **Open Addressing** (with pseudo-random probing) and automatically **resize (rehash)** when load factor exceeds $\approx 2/3$, keeping operations **$O(1)$ amortized**.
- **Hashability Rule**: Only **immutable** built-in types (`int`, `float`, `str`, `tuple` of hashables, `frozenset`) are hashable and can be `dict` keys or `set` elements. Mutable types (`list`, `dict`, `set`) raise `TypeError: unhashable type` because if a key mutated after insertion, its hash would change and it would become unreachable!
- **Contract**: If `a == b`, then `hash(a) == hash(b)` **must** hold.

---

## D. Mathematical Treatment

### 1. Expected Time in Separate Chaining (under SUHA)
Assume **Simple Uniform Hashing Assumption (SUHA)**: any key is equally likely to hash to any of the $m$ slots ($1/m$ probability), independently.
With $n$ keys and $m$ slots, the expected length of any chain is $\alpha = \frac{n}{m}$.
- **Unsuccessful Search**: We compute $h(k)$ ($O(1)$) and traverse the entire chain at `T[h(k)]` of expected length $\alpha$:
  $$E[\text{probes}_{\text{unsucc}}] = 1 + \alpha = \Theta(1 + \alpha).$$
- **Successful Search**: When key $x$ was the $(i+1)$-th key inserted ($0 \le i < n$), the expected number of elements *already* in its chain (which were inserted before $x$ and sit ahead/behind depending on prepend) is $i/m$. Averaging over all $n$ keys equally likely to be searched:
  $$E[\text{probes}_{\text{succ}}] = 1 + \frac{1}{n} \sum_{i=0}^{n-1} \frac{i}{m} = 1 + \frac{1}{nm} \cdot \frac{n(n-1)}{2} = 1 + \frac{n-1}{2m} \approx 1 + \frac{\alpha}{2}.$$

### 2. Expected Probes in Open Addressing (Uniform Hashing, $\alpha < 1$)
Assume every probe independently hits an occupied slot with probability $\le \alpha$ (more precisely, at step $i$, at most $\frac{n-i}{m-i} \le \alpha$):
- **Unsuccessful Search**: Let $X$ be the number of probes. $\Pr[X \ge i] \le \alpha^{i-1}$ (for $i \ge 1$).
  $$E[X] = \sum_{i=1}^{\infty} \Pr[X \ge i] \le \sum_{i=1}^{\infty} \alpha^{i-1} = \frac{1}{1 - \alpha}.$$
  *(Example: At $\alpha = 0.75$, expected unsuccessful probes $\le \frac{1}{1 - 0.75} = 4$.)*
- **Successful Search**: Inserting the $(i+1)$-th key takes at most $\frac{1}{1 - i/m} = \frac{m}{m-i}$ probes. Averaging over all $n$ keys:
  $$E[\text{probes}_{\text{succ}}] \le \frac{1}{n} \sum_{i=0}^{n-1} \frac{m}{m-i} = \frac{m}{n} \sum_{k=m-n+1}^{m} \frac{1}{k} \approx \frac{1}{\alpha} \int_{m-n}^{m} \frac{dx}{x} = \frac{1}{\alpha} \ln \frac{1}{1 - \alpha}.$$
  *(Example: At $\alpha = 0.75$, $\frac{1}{0.75} \ln(4) \approx 1.848$ probes!)*

### 3. Birthday Paradox & Collision Probability
If $n$ keys are hashed uniformly into $m$ slots, the probability of **no collisions** is:
$$P(\text{no collision}) = \prod_{i=0}^{n-1} \left(1 - \frac{i}{m}\right) \le \prod_{i=0}^{n-1} e^{-i/m} = e^{-\frac{n(n-1)}{2m}}.$$
Thus, a collision becomes likely ($\ge 50\%$) once $n \approx \sqrt{2 m \ln 2} \approx 1.18\sqrt{m}$ (not $m$!).

---

## E. Worked Examples

### Example 1 (Beginner): Linear Probing Trace
Insert keys `[22, 1, 13, 11, 24, 33, 18]` into a hash table of size `m = 11` using $h(k) = k \bmod 11$ and **Linear Probing**.
1. `22 % 11 = 0`: Slot `0` free $\to$ `T[0] = 22` (1 probe).
2. `1 % 11 = 1`: Slot `1` free $\to$ `T[1] = 1` (1 probe).
3. `13 % 11 = 2`: Slot `2` free $\to$ `T[2] = 13` (1 probe).
4. `11 % 11 = 0`: `0` (occ), `1` (occ), `2` (occ), `3` (free) $\to$ `T[3] = 11` (4 probes).
5. `24 % 11 = 2`: `2` (occ), `3` (occ), `4` (free) $\to$ `T[4] = 24` (3 probes).
6. `33 % 11 = 0`: `0..4` (occ), `5` (free) $\to$ `T[5] = 33` (6 probes!). *(Notice primary clustering forming `[22, 1, 13, 11, 24, 33]`!)*
7. `18 % 11 = 7`: Slot `7` free $\to$ `T[7] = 18` (1 probe).

### Example 2 (Intermediate): Double Hashing on the Same Keys
Same keys `[22, 1, 13, 11, 24, 33, 18]`, `m = 11`, $h_1(k) = k \bmod 11$, $h_2(k) = 1 + (k \bmod 10)$:
1. `22`: $h_1 = 0 \to$ `T[0] = 22` (1 probe).
2. `1`: $h_1 = 1 \to$ `T[1] = 1` (1 probe).
3. `13`: $h_1 = 2 \to$ `T[2] = 13` (1 probe).
4. `11`: $h_1 = 0$ (occ), $h_2 = 1 + 1 = 2$. Probe `(0+2)%11 = 2` (occ), `(0+4)%11 = 4` (free) $\to$ `T[4] = 11` (3 probes).
5. `24`: $h_1 = 2$ (occ), $h_2 = 1 + 4 = 5$. Probe `(2+5)%11 = 7` (free) $\to$ `T[7] = 24` (2 probes).
6. `33`: $h_1 = 0$ (occ), $h_2 = 1 + 3 = 4$. Probe `4` (occ), `8` (free) $\to$ `T[8] = 33` (3 probes).
7. `18`: $h_1 = 7$ (occ), $h_2 = 1 + 8 = 9$. Probe `(7+9)%11 = 5` (free) $\to$ `T[5] = 18` (2 probes).
Total probes dropped from `17` (linear) to `13` (double hashing)!

### Example 3 (GATE-Level): Quadratic Probing Trace
Insert `[10, 17, 24, 31]` into `m = 7` using $h(k, i) = ((k \bmod 7) + i^2) \bmod 7$:
- `10 % 7 = 3` $\to$ `T[3] = 10` ($i=0$).
- `17 % 7 = 3` (occ) $\to i=1: (3+1)\bmod 7 = 4 \to$ `T[4] = 17`.
- `24 % 7 = 3` (occ) $\to i=1: 4$ (occ) $\to i=2: (3+4)\bmod 7 = 0 \to$ `T[0] = 24`.
- `31 % 7 = 3` (occ) $\to i=1: 4$ (occ) $\to i=2: 0$ (occ) $\to i=3: (3+9)\bmod 7 = 5 \to$ `T[5] = 31`.
Final table: `[24, -, -, 10, 17, 31, -]`.

### Example 4 (C & Python Hash Table Edge Case)
In **Python**:
```python
d = {}
d[1] = "int"
d[1.0] = "float"
d[True] = "bool"
print(len(d), d)  # Output: 1 {1: 'bool'}
```
**Why?** In Python, `1 == 1.0 == True` and `hash(1) == hash(1.0) == hash(True) == 1`. So `d[1.0]` and `d[True]` **collide and overwrite** the value of key `1`, while keeping the original key object `1`!
In **C**, there are no built-in hash tables; you implement `struct Node* table[M]` (chaining) or `int table[M]` + `enum State {EMPTY, OCCUPIED, DELETED}` (open addressing) manually.

---

## F. GATE Problem-Solving Strategies

1. **Always Check Probe Indexing**: Does $i$ start at `0` or `1`? Standard CLRS starts at $i = 0$ (so $h(k, 0) = h'(k)$).
2. **Deletion + Search Trap**: If a GATE question deletes a key in Linear/Quadratic Probing and asks "What happens if you set the slot to `EMPTY` instead of `DELETED`?", the answer is **false negatives on subsequent searches** for keys that probed past that slot.
3. **Worst-Case vs. Expected Time**:
   - Expected search/insert/delete in a good hash table: **$O(1)$** (when $\alpha = O(1)$).
   - **Worst-case** search/insert/delete in *any* deterministic hash table: **$\Theta(n)$** (all $n$ keys can collide).
4. **Double Hashing Validity Check**: Check that $h_2(k)$ can **never** evaluate to `0` and is **coprime** to $m$. If $h_2(k) = k \bmod m$, then $k = m$ gives $h_2(m) = 0$—an infinite loop!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1 (MCQ — ORIGINAL PRACTICE)
Which of the following statements about **Open Addressing** vs. **Separate Chaining** is **FALSE**?
- (A) In Separate Chaining, the load factor $\alpha$ can exceed `1`.
- (B) Linear Probing suffers from primary clustering, whereas Double Hashing avoids both primary and secondary clustering.
- (C) Deleting a key in Open Addressing by setting its slot to `NIL` (empty) can cause subsequent `Search` operations to fail falsely.
- (D) Quadratic Probing guarantees that every `Insert` will find an empty slot as long as $\alpha < 1$ and $m$ is prime.

**Solution:**
**(D) is FALSE**: Quadratic probing with $h(k, i) = (h'(k) + i^2) \bmod m$ and prime $m$ only guarantees finding an empty slot when **$\alpha < 0.5$** (at least half empty), NOT for all $\alpha < 1$! (Because $i^2 \bmod m$ only takes $(m+1)/2$ distinct values.)
**Answer: (D)**
*Why distractors are true:* (A) Chaining lists can grow arbitrarily long; (B) Double hashing uses key-dependent step $h_2(k)$; (C) Setting to `NIL` breaks probe chains.

### Q2 (MCQ — ORIGINAL PRACTICE)
A hash table of size $m = 10$ uses Separate Chaining and stores $n = 50$ keys under Simple Uniform Hashing. What is the expected number of elements inspected in an **unsuccessful** search (counting only the list nodes visited, not the initial array lookup)?
- (A) `2.5`
- (B) `5.0`
- (C) `6.0`
- (D) `10.0`

**Solution:**
Load factor $\alpha = \frac{n}{m} = \frac{50}{10} = 5.0$. An unsuccessful search traverses the entire chain at `T[h(k)]`, whose expected length is $\alpha = 5.0$.
**Answer: (B)**
*Why distractors are wrong:* (A) `2.5` is $\alpha/2$ (successful search); (C) `6.0` is $1 + \alpha$ (includes array slot access, which the question explicitly excluded); (D) `10.0` is $m$.

### Q3 (MSQ — ORIGINAL PRACTICE)
Which of the following are valid Python `dict` keys?
- (A) `(1, 2, "gate")`
- (B) `(1, [2, 3])`
- (C) `frozenset({1, 2, 3})`
- (D) `{1, 2, 3}`

**Solution:**
- **(A) Valid**: Tuple containing only immutable, hashable elements (`int`, `str`).
- **(B) Invalid**: Tuple contains a mutable `list` (`[2, 3]`), so `hash((1, [2, 3]))` raises `TypeError: unhashable type: 'list'`.
- **(C) Valid**: `frozenset` is immutable and hashable.
- **(D) Invalid**: `set` is mutable and unhashable.
**Answer: (A), (C)**

### Q4 (NAT — ORIGINAL PRACTICE)
Keys `43, 13, 23, 33, 53` are inserted in that order into an initially empty hash table of size `m = 10` using $h(k) = k \bmod 10$ and **Linear Probing**. What is the **total number of probes** made across all 5 insertions?

**Solution:**
All 5 keys have $k \bmod 10 = 3$:
- `43` $\to$ slot `3` (1 probe)
- `13` $\to$ `3` (occ), `4` (free) (2 probes)
- `23` $\to$ `3, 4` (occ), `5` (free) (3 probes)
- `33` $\to$ `3, 4, 5` (occ), `6` (free) (4 probes)
- `53` $\to$ `3, 4, 5, 6` (occ), `7` (free) (5 probes)
Total probes = $1 + 2 + 3 + 4 + 5 = 15$.
**Answer: `15`**

### Q5 (NAT — ORIGINAL PRACTICE)
An open-addressing hash table (assuming uniform hashing) has load factor $\alpha = 0.75$. What is the upper bound on the expected number of probes for an **unsuccessful** search?

**Solution:**
$$E[\text{probes}_{\text{unsucc}}] \le \frac{1}{1 - \alpha} = \frac{1}{1 - 0.75} = \frac{1}{0.25} = 4.$$
**Answer: `4`**

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2025-Q65` | CS 2025 | NAT (2M) | Double Hashing Collision Resolution | `10 to 11` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q24` | CS 2026 | MSQ (1M) | Open Addressing with Linear Probing | `C` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Property Sheet
- **Load Factor**: $\alpha = n/m$. ($\alpha$ can be $>1$ in chaining; $\alpha \le 1$ in open addressing.)
- **Chaining (SUHA)**: Unsuccessful $\Theta(1 + \alpha)$, Successful $\Theta(1 + \alpha/2)$, Worst-case $\Theta(n)$.
- **Open Addressing (Uniform Hashing, $\alpha < 1$)**:
  - Unsuccessful $\le \frac{1}{1 - \alpha}$
  - Successful $\le \frac{1}{\alpha} \ln \frac{1}{1 - \alpha}$
- **Probing**:
  - Linear: Primary clustering, best cache locality.
  - Quadratic: Secondary clustering, guaranteed if $m$ prime and $\alpha < 0.5$.
  - Double Hashing: Needs $h_2(k) \neq 0$ and $\gcd(h_2(k), m) = 1$; avoids both clusterings.
- **Deletion**: Use `DELETED` tombstone in open addressing, never `NIL`.

### Common Mistakes to Avoid
1. Forgetting `DELETED` tombstones in open addressing.
2. Allowing $h_2(k) = 0$ in double hashing.
3. Assuming hash tables have $O(1)$ **worst-case** lookup (worst-case is $\Theta(n)$; expected/average is $O(1)$).

### Quick Recall Questions
1. *Why should $m$ in division hashing $k \bmod m$ not be a power of 2?* — **It would only depend on the lowest bits of $k$.**
2. *Which open-addressing method eliminates both primary and secondary clustering?* — **Double Hashing**.
3. *Why can't a Python `list` be a `dict` key?* — **Lists are mutable and unhashable.**

---

## J. Mastery Test (15 Minutes | 10 Marks)

*Marking: Q1–Q2 carry 1 mark each (-0.33 for wrong MCQ). Q3–Q6 carry 2 marks each (-0.66 for wrong MCQ; 0 negative for NAT/MSQ).*

1. **[1M, MCQ]** Which phenomenon is specifically caused by **Linear Probing** when keys form long contiguous occupied blocks?
   (A) Secondary clustering (B) Primary clustering (C) Rehashing overflow (D) Universal collision
2. **[1M, MCQ]** What is the **worst-case** time complexity of searching for a key in a hash table of $n$ elements using Separate Chaining (with a deterministic hash function)?
   (A) $O(1)$ (B) $O(\log n)$ (C) $O(\alpha)$ (D) $\Theta(n)$
3. **[2M, NAT]** Keys `12, 22, 32` are inserted into a hash table of size `m = 10` using Double Hashing with $h_1(k) = k \bmod 10$ and $h_2(k) = 7 - (k \bmod 7)$. At which index (`0..9`) is `32` placed?
4. **[2M, NAT]** A hash table of size $m = 100$ uses Separate Chaining and holds $n = 200$ keys. Under SUHA, what is the expected number of comparisons in an **unsuccessful** search (counting `1 + alpha`)?
5. **[2M, MCQ]** In Open Addressing, why is `h_2(k) = k mod m` a bad choice for the secondary hash function in Double Hashing?
   (A) It causes primary clustering
   (B) It can evaluate to `0` when $m \mid k$, causing an infinite loop on collision
   (C) It requires $O(n)$ time to compute
   (D) It makes $\alpha > 1$
6. **[2M, MSQ]** Which of the following are **TRUE**?
   (A) In Python, `dict` lookup has $O(1)$ average-case time complexity.
   (B) Double hashing generates $\Theta(m^2)$ probe sequences for prime $m$.
   (C) By the Birthday Paradox, collisions in a table of size $m$ become likely around $n \approx \Theta(\sqrt{m})$.
   (D) Quadratic probing guarantees finding an empty slot for any $\alpha < 0.9$ when $m$ is prime.

### Answer Key & Solutions
1. **(B)** Linear probing causes primary clustering.
2. **(D)** All $n$ keys can hash to the same bucket, forming a chain of length $n$.
3. **`5`** — `12`: $h_1=2 \to$ `T[2]`. `22`: $h_1=2$ (occ), $h_2=7-(22\bmod 7)=7-1=6 \to (2+6)\bmod 10 = 8 \to$ `T[8]`. `32`: $h_1=2$ (occ), $h_2=7-(32\bmod 7)=7-4=3 \to (2+3)\bmod 10 = 5$, which is free! So `32` is placed at index **`5`**.
4. **`3`** — $\alpha = 200/100 = 2 \implies 1 + \alpha = 3$.
5. **(B)** If $k$ is a multiple of $m$, $h_2(k) = 0$, so $(h_1(k) + i \cdot 0) \bmod m = h_1(k)$ forever.
6. **(A), (B), (C)** — (D) is false because quadratic probing only guarantees insertion for $\alpha < 0.5$.

**Mastery Criteria:** Score $\ge 8/10$ without notes.
