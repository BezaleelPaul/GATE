# Searching, Basic Sorting & Divide-and-Conquer Sorting (Mergesort & Quicksort)

- **Syllabus IDs**: `DA-PDA-003`, `DA-PDA-004`
- **Paper(s)**: Shared (CS + DA) — mapped to `SHARED-ADS-SORT`
- **Sources**: `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-006` (CLRS 4th Ed), `SRC-018` (GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> **Section 4: Programming, Data Structures and Algorithms** — "Search algorithms: linear search and binary search, basic sorting algorithms: selection sort, bubble sort and insertion sort; divide and conquer: mergesort, quicksort;"

### Unique Syllabus ID(s)
- `DA-PDA-003`: Search algorithms (linear search, binary search) and basic sorting (selection sort, bubble sort, insertion sort)
- `DA-PDA-004`: Divide and conquer: mergesort, quicksort

### Prerequisites
- `DA-PDA-001`: Python programming (loops, recursion, list indexing, slicing).
- `DA-PDA-002`: Stacks, queues, arrays, and asymptotic notation ($O, \Omega, \Theta$).

### Related CS/DA Topics
- **Shared Core (`SHARED-ADS-SORT`)**: Both GATE CS and GATE DA test time/space complexity, stability, recurrence relations, and pass-by-pass traces.
- **GATE DA Emphasis**: Questions frequently present **Python implementations** (e.g., list slicing in Mergesort or Lomuto/Hoare partition in Quicksort) and ask for comparison counts, swap counts, or intermediate array states.

---

## B. Fundamentals

### 1. Why Searching & Sorting Matter
- **Searching**: Given $n$ records, finding a target key $k$. Without structure, we must inspect elements one by one (**Linear Search**, $O(n)$). If the data is **sorted**, we can discard half the search space at every step (**Binary Search**, $O(\log n)$). For $n = 10^9$, $10^9$ steps vs. $30$ steps!
- **Sorting**: Ordering elements unlocks binary search, duplicate detection, median/quantile computation, and efficient joins in databases.

### 2. Key Properties of Sorting Algorithms
1. **In-Place**: Uses only $O(1)$ (or $O(\log n)$ recursion stack) auxiliary space beyond the input array.
2. **Stable**: Preserves the relative order of elements with **equal keys**. (Crucial when sorting multi-column tables: e.g., sort by `name`, then stably sort by `department`.)
3. **Adaptive**: Runs faster (e.g., $O(n)$) when the input is already sorted or nearly sorted.
4. **Comparison-Based Lower Bound**: Any comparison-based sorting algorithm must make $\Omega(n \log n)$ comparisons in the worst case (because a decision tree with $n!$ leaves has height $\ge \log_2(n!) = \Theta(n \log n)$).

---

## C. Complete Conceptual Coverage

### 1. Searching Algorithms (`DA-PDA-003`)
- **Linear Search**: Scans index $0$ to $n-1$. Works on **unsorted** arrays and linked lists. Best: $O(1)$, Worst/Avg: $O(n)$, Space: $O(1)$.
- **Binary Search**: Requires **sorted** random-access array (does *not* give $O(\log n)$ on a singly linked list!). Compares `target` with `arr[mid]`, halving the interval `[low, high]`.
  - **Overflow-safe mid**: In Python ints have arbitrary precision, so `(low + high) // 2` never overflows, though `low + (high - low) // 2` is standard across languages.
  - **Invariant**: If `target` is in `arr`, it is always inside `arr[low..high]`.

### 2. Basic $O(n^2)$ Sorting Algorithms (`DA-PDA-003`)
1. **Selection Sort**:
   - **Idea**: In pass $i$ ($0 \le i \le n-2$), find the minimum in `arr[i..n-1]` and swap it with `arr[i]`.
   - **Comparisons**: Always $\frac{n(n-1)}{2} = \Theta(n^2)$ (not adaptive!).
   - **Swaps**: At most $n - 1 = O(n)$ swaps (useful when writes are expensive).
   - **Stability**: **Unstable** in standard array form (a long swap can jump over equal elements).
2. **Bubble Sort**:
   - **Idea**: Repeatedly swap adjacent out-of-order pairs; the largest unsorted element "bubbles" to the end in each pass.
   - **Adaptive Optimization**: Add a `swapped` flag; if a pass makes 0 swaps, terminate early $\implies O(n)$ best case!
   - **Swaps**: Equals the number of **inversions** in the array (worst case $\frac{n(n-1)}{2}$).
   - **Stability**: **Stable** (if swapping strictly on `arr[j] > arr[j+1]`).
3. **Insertion Sort**:
   - **Idea**: Maintain a sorted prefix `arr[0..i-1]`; take `key = arr[i]` and shift larger elements right to insert `key` in its sorted spot.
   - **Adaptive**: Best case (already sorted) makes $n-1$ comparisons and $0$ shifts $\implies O(n)$. If each element is at most $k$ positions away from its sorted position, runs in $O(nk)$.
   - **Stability**: **Stable** (shift only when `arr[j] > key`).
   - **Practical Role**: Fastest algorithm for very small arrays ($n \le 16$–$32$) or nearly sorted data; used as the base case inside Timsort (Python's built-in `sort()`) and Introsort.

### 3. Divide-and-Conquer Sorting (`DA-PDA-004`)
1. **Mergesort**:
   - **Divide**: Split `arr[low..high]` at `mid`.
   - **Conquer**: Recursively sort left and right halves.
   - **Combine**: `merge` two sorted halves in $\Theta(n)$ time using an auxiliary array.
   - **Properties**: Guaranteed $\Theta(n \log n)$ in best, average, and worst cases; **Stable**; **NOT in-place** ($O(n)$ auxiliary space for arrays, though $O(1)$ extra pointers for linked lists).
2. **Quicksort**:
   - **Divide**: Choose a **pivot** and `partition` the array so elements $\le$ pivot are on the left and $>$ pivot are on the right. Pivot lands in its final sorted index $p$.
   - **Conquer**: Recursively sort `arr[low..p-1]` and `arr[p+1..high]`.
   - **Combine**: Trivial (nothing to do!).
   - **Partition Schemes**:
     - *Lomuto*: Pivot = last element `arr[high]`, single forward scan `j` with boundary `i`. Simpler, but $O(n^2)$ on already-sorted or all-equal arrays.
     - *Hoare*: Two pointers `i` (from left) and `j` (from right) moving inward. Fewer swaps on average, handles duplicates better.
   - **Properties**: **In-place** ($O(\log n)$ avg stack space, $O(n)$ worst-case stack space unless tail-call optimized); **Unstable**; Worst case $O(n^2)$ (already sorted with naive pivot); Average/Randomized $O(n \log n)$.

### 4. Comparison Table
| Algorithm | Best | Average | Worst | Aux Space | Stable? | Adaptive? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Selection Sort** | $\Theta(n^2)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | No | No |
| **Bubble Sort** (with flag) | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Yes | Yes |
| **Insertion Sort** | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Yes | Yes |
| **Mergesort** | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $O(n)$ | Yes | No |
| **Quicksort** (Lomuto) | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n^2)$ | $O(\log n)$ avg / $O(n)$ worst | No | No |

---

## D. Mathematical Treatment

### 1. Binary Search Worst-Case Complexity
After 1 comparison, search space shrinks from $n$ to at most $\lfloor n/2 \rfloor$. After $k$ comparisons, size is at most $\lfloor n / 2^k \rfloor$. Search stops when size reaches $0$ (or $1$), i.e., $n / 2^k < 1 \implies k > \log_2 n$.
Exact recurrence: $T(n) = T(\lfloor n/2 \rfloor) + \Theta(1) \implies T(n) = \Theta(\log n)$ (by Master Theorem Case 2: $a=1, b=2, n^{\log_2 1} = n^0 = 1 = f(n)$).

### 2. Mergesort Recurrence Derivation
Splitting takes $O(1)$, two recursive calls take $2T(n/2)$, and `merge` takes $cn$:
$$T(n) = 2T(n/2) + cn, \quad T(1) = d$$
Unfolding the recurrence (recursion tree):
- Level $0$: $1$ subproblem of size $n \to$ cost $cn$
- Level $1$: $2$ subproblems of size $n/2 \to$ cost $2 \cdot c(n/2) = cn$
- Level $i$: $2^i$ subproblems of size $n/2^i \to$ cost $cn$
Tree stops at $n / 2^h = 1 \implies h = \log_2 n$ levels, plus $n$ leaves costing $dn$:
$$T(n) = cn \log_2 n + dn = \Theta(n \log n)$$

### 3. Quicksort Recurrences
- **Best Case** (balanced $n/2 : n/2$ split): $T(n) = 2T(n/2) + \Theta(n) \implies \Theta(n \log n)$.
- **Worst Case** (completely unbalanced $0 : n-1$ split, e.g., sorted input with last-element pivot):
  $$T(n) = T(n-1) + \Theta(n) = \sum_{k=1}^n ck = \frac{cn(n+1)}{2} = \Theta(n^2)$$
- **Constant-Fraction Split** (e.g., $90\% : 10\%$ split):
  $$T(n) = T(0.9n) + T(0.1n) + cn \implies \Theta(n \log n)$$
  *(Why? Every level of the recursion tree costs $\le cn$, and the longest path has length $\log_{10/9} n = \Theta(\log n)$!)*
- **Randomized Quicksort Expected Time**:
  If pivot is chosen uniformly at random, the expected number of comparisons between any two elements $z_i < z_j$ is $\frac{2}{j - i + 1}$ (they are compared iff one of them is the first pivot chosen from $\{z_i, \dots, z_j\}$). Summing over all pairs:
  $$\mathbb{E}[\text{Comparisons}] = \sum_{i=1}^{n-1} \sum_{j=i+1}^n \frac{2}{j - i + 1} = \sum_{i=1}^{n-1} \sum_{k=2}^{n-i+1} \frac{2}{k} \le 2n \sum_{k=1}^n \frac{1}{k} = 2n H_n = \Theta(n \log n)$$

---

## E. Worked Examples (Python Traces)

### Example 1 (Beginner — Selection Sort vs. Insertion Sort Trace)
Trace both algorithms on `arr = [29, 10, 14, 37, 13]` and count element comparisons and swaps/shifts.

**Selection Sort**:
- Pass `i=0`: min in `[29, 10, 14, 37, 13]` is `10` (4 comps). Swap `29` and `10` $\to$ `[10, 29, 14, 37, 13]`.
- Pass `i=1`: min in `[29, 14, 37, 13]` is `13` (3 comps). Swap `29` and `13` $\to$ `[10, 13, 14, 37, 29]`.
- Pass `i=2`: min in `[14, 37, 29]` is `14` (2 comps). No swap (`min_idx == 2`).
- Pass `i=3`: min in `[37, 29]` is `29` (1 comp). Swap `37` and `29` $\to$ `[10, 13, 14, 29, 37]`.
**Total**: **10 comparisons**, **3 swaps**.

**Insertion Sort**:
- `i=1` (`key=10`): `29 > 10` (1 comp, 1 shift) $\to$ `[10, 29, 14, 37, 13]`.
- `i=2` (`key=14`): `29 > 14` (shift), `10 > 14` (False, stop) $\to$ 2 comps, 1 shift $\to$ `[10, 14, 29, 37, 13]`.
- `i=3` (`key=37`): `29 > 37` (False, stop) $\to$ 1 comp, 0 shifts $\to$ `[10, 14, 29, 37, 13]`.
- `i=4` (`key=13`): `37>13`, `29>13`, `14>13` (3 shifts), `10>13` (False, stop) $\to$ 4 comps, 3 shifts $\to$ `[10, 13, 14, 29, 37]`.
**Total**: **8 comparisons**, **5 shifts**.

---

### Example 2 (Intermediate — Lomuto Partition Trace)
```python
def lomuto_partition(a, low, high):  # Line 1
    pivot = a[high]                  # Line 2
    i = low - 1                      # Line 3
    for j in range(low, high):       # Line 4
        if a[j] <= pivot:            # Line 5
            i += 1                   # Line 6
            a[i], a[j] = a[j], a[i]  # Line 7
    a[i + 1], a[high] = a[high], a[i + 1]  # Line 8
    return i + 1                     # Line 9
```
**Trace on `a = [10, 80, 30, 90, 40, 50, 70]`, `low=0`, `high=6`**:
- `pivot = 70`, `i = -1`.
- `j=0` (`10 <= 70`): `i=0`, swap `a[0],a[0]` $\to$ `[10, 80, 30, 90, 40, 50, 70]`.
- `j=1` (`80 <= 70` False): `i=0`.
- `j=2` (`30 <= 70`): `i=1`, swap `a[1],a[2]` $\to$ `[10, 30, 80, 90, 40, 50, 70]`.
- `j=3` (`90 <= 70` False): `i=1`.
- `j=4` (`40 <= 70`): `i=2`, swap `a[2],a[4]` $\to$ `[10, 30, 40, 90, 80, 50, 70]`.
- `j=5` (`50 <= 70`): `i=3`, swap `a[3],a[5]` $\to$ `[10, 30, 40, 50, 80, 90, 70]`.
- **Line 8**: Swap `a[4]` (`80`) and `a[6]` (`70`) $\to$ `[10, 30, 40, 50, 70, 90, 80]`.
- **Returns**: Pivot index `4`.

---

### Example 3 (GATE-Level — Binary Search Edge Cases)
```python
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```
**Key Edge Case**: What if `while low < high:` is used instead of `while low <= high:`?
If `arr = [5]` and `target = 5`, `low = 0, high = 0`, the loop never executes and erroneously returns `-1`! Thus `low <= high` is essential when `high` is inclusive (`len(arr) - 1`).

---

## F. GATE Problem-Solving

### Common Question Patterns
1. **Array state after $k$ passes**: Selection sort places the $k$ smallest elements in `arr[0..k-1]`; Bubble sort places the $k$ largest elements in `arr[n-k..n-1]`; Insertion sort sorts `arr[0..k]` among themselves (not necessarily global min!).
2. **Inversions & Swaps**: Number of swaps in Bubble sort = number of shifts in Insertion sort = number of inversions $\{(i, j) \mid i < j \text{ and } A[i] > A[j]\}$.
3. **Identifying Worst-Case Inputs**:
   - Insertion sort / Bubble sort: Reverse-sorted array $\to \frac{n(n-1)}{2}$ comparisons.
   - Quicksort (first/last pivot): Already sorted OR reverse-sorted array $\to \Theta(n^2)$.
   - Mergesort: $\Theta(n \log n)$ on *all* inputs.

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — MCQ]
Which of the following sorting algorithms has the **minimum** number of data movements (swaps) in the worst case for an array of $n$ distinct elements?
- (A) Bubble Sort
- (B) Insertion Sort
- (C) Selection Sort
- (D) Mergesort

**Solution**: **Correct Answer: (C)**.
Selection Sort performs at most $n - 1 = O(n)$ swaps even in the worst case, whereas Bubble Sort and Insertion Sort perform $\Theta(n^2)$ swaps/shifts in the worst case, and Mergesort performs $\Theta(n \log n)$ copies into auxiliary arrays.

---

### Q2. [ORIGINAL PRACTICE — NAT]
How many element comparisons and shifts (sum of comparisons $+$ shifts) are performed by **Insertion Sort** on the reverse-sorted array `[5, 4, 3, 2, 1]`?

**Solution**:
For $n = 5$ in reverse order:
- Pass $i = 1$: $1$ comparison, $1$ shift
- Pass $i = 2$: $2$ comparisons, $2$ shifts
- Pass $i = 3$: $3$ comparisons, $3$ shifts
- Pass $i = 4$: $4$ comparisons, $4$ shifts
Total comparisons $= 1 + 2 + 3 + 4 = 10$; total shifts $= 10$.
Sum $= 10 + 10 = \mathbf{20}$.

---

### Q3. [ORIGINAL PRACTICE — MSQ]
Which of the following statements about **Mergesort** and **Quicksort** are **TRUE**?
- (A) Mergesort is stable, whereas standard in-place Quicksort is unstable.
- (B) If Quicksort always partitions an array of size $n$ into sizes $\lfloor n/4 \rfloor$ and $\lceil 3n/4 \rceil$, its worst-case time complexity is $\Theta(n \log n)$.
- (C) Randomized Quicksort has a worst-case time complexity of $\Theta(n \log n)$.
- (D) Mergesort requires $\Theta(n)$ auxiliary space when sorting an array.

**Solution**: **Correct Answers: (A), (B), (D)**.
- **(A) True**: Merging preserves equal-key order (`<=`); partitioning swaps across distant indices.
- **(B) True**: Any constant-fraction split ($1/4 : 3/4$) yields recursion tree depth $\log_{4/3} n = \Theta(\log n)$ with $O(n)$ work per level, giving $\Theta(n \log n)$.
- **(C) False**: Randomized Quicksort has *expected* time $\Theta(n \log n)$, but its *worst-case* time is still $\Theta(n^2)$ (if the random coin flips unluckily pick the min/max every time).
- **(D) True**: Standard array-based `merge` requires an $O(n)$ temporary buffer.

---

### Q4. [ORIGINAL PRACTICE — MCQ]
Suppose an array of $n$ elements is **already sorted** in ascending order, except that one element was moved to the wrong position. Which sorting algorithm will sort this array fastest asymptotically?
- (A) Selection Sort
- (B) Insertion Sort
- (C) Quicksort (with last-element pivot)
- (D) Mergesort

**Solution**: **Correct Answer: (B)**.
With only 1 element out of place, there are at most $n - 1$ inversions. Insertion Sort runs in $O(n + \text{inversions}) = \mathbf{O(n)}$ time!
- **Why (C) is wrong**: Already-sorted (or nearly sorted) with last-element pivot triggers Quicksort's $\Theta(n^2)$ worst case!
- **Why (D) is wrong**: Mergesort always takes $\Theta(n \log n)$.
- **Why (A) is wrong**: Selection sort always takes $\Theta(n^2)$.

---

### Q5. [ORIGINAL PRACTICE — NAT]
In a binary search on a sorted array of $1023$ elements, what is the **maximum** number of array comparisons (`arr[mid] == target` counted as 1 probe/iteration) needed to determine that a target is **not** in the array?

**Solution**:
At each iteration, the middle element is checked and discarded, splitting $1023 \to 511 \to 255 \to 127 \to 63 \to 31 \to 15 \to 7 \to 3 \to 1 \to 0$.
Count the iterations: $\lfloor \log_2(1023) \rfloor + 1 = 9 + 1 = \mathbf{10}$ probes.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q27` | DA 2025 | MSQ (1M) | Binary Search Worst-Case Time Complexity | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q29` | DA 2025 | MSQ (1M) | Insertion Sort Swap Count Analysis | `A;C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q15` | DA 2026 | MCQ (1M) | Randomized Quicksort Expected Time Complexity | `D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q31` | DA 2026 | NAT (1M) | Recursive Binary Search Comparison Count | `10 to 10` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q49` | DA 2026 | MSQ (2M) | Bubble Sort vs Insertion Sort Comparisons | `B;C;D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q58` | DA 2026 | NAT (2M) | Python Recursive Bubble-Pass Swap Counter | `8 to 8` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary
- **Linear Search**: $O(n)$, works on unsorted data. **Binary Search**: $O(\log n)$, requires sorted random-access array.
- **Basic Sorts**: Selection ($O(n^2)$ always, $O(n)$ swaps, unstable); Bubble ($O(n)$ best with flag, stable); Insertion ($O(n)$ best, $O(n + \text{inversions})$, stable).
- **Mergesort**: $\Theta(n \log n)$ always, stable, $O(n)$ space.
- **Quicksort**: $\Theta(n \log n)$ avg, $\Theta(n^2)$ worst, unstable, $O(\log n)$ avg stack space.

### Quick Recall Questions
1. **Why is Insertion Sort preferred over Mergesort for $n = 10$?** Lower constant overhead (no recursion or auxiliary array allocation).
2. **Which sorting algorithm's swap count equals the number of inversions?** Bubble Sort (and shift count in Insertion Sort).

---

## J. Mastery Test
**Instructions**: 5 questions | 15 minutes | Total Marks: 8 (Q1–Q2: 1 mark, $-1/3$ for MCQ; Q3–Q5: 2 marks, $-2/3$ for MCQ, $0$ for MSQ/NAT). **Target**: $\ge 6.5 / 8$ without notes.

1. **[1 Mark — MCQ]** Which algorithm is **NOT** in-place in its standard array implementation?
   - (A) Selection Sort (B) Insertion Sort (C) Mergesort (D) Bubble Sort
2. **[1 Mark — NAT]** How many swaps does Selection Sort perform on `[1, 2, 3, 4, 5]`?
3. **[2 Marks — MCQ]** After **2 passes** of Selection Sort (ascending) on `[64, 25, 12, 22, 11]`, what is the array state?
   - (A) `[11, 12, 64, 25, 22]`
   - (B) `[11, 12, 25, 22, 64]`
   - (C) `[11, 12, 22, 25, 64]`
   - (D) `[12, 25, 64, 22, 11]`
4. **[2 Marks — NAT]** Using Lomuto partition (pivot = last element) on `[3, 7, 2, 8, 5]`, what is the 0-based index of the pivot `5` after partitioning?
5. **[2 Marks — MSQ]** Which of the following recurrences solve to $\Theta(n \log n)$?
   - (A) $T(n) = 2T(n/2) + n$
   - (B) $T(n) = T(n-1) + n$
   - (C) $T(n) = T(n/3) + T(2n/3) + n$
   - (D) $T(n) = T(n/2) + 1$

### Answer Key & Solutions
1. **(C)**: Mergesort requires $O(n)$ auxiliary array space.
2. **$0$**: In each pass `min_idx == i`, so 0 swaps occur.
3. **(B)**: Pass 1 swaps `64` and `11` $\to$ `[11, 25, 12, 22, 64]`. Pass 2 swaps `25` and `12` $\to$ `[11, 12, 25, 22, 64]`.
4. **$2$**: Elements $\le 5$ are `3` and `2` (2 elements), so `5` lands at index `2` (`[3, 2, 5, 8, 7]`).
5. **(A), (C)**: (A) is Mergesort; (C) is a constant-fraction split ($1/3 : 2/3$) with $O(n)$ per level and $\Theta(\log n)$ depth. (B) is $\Theta(n^2)$; (D) is $\Theta(\log n)$.
