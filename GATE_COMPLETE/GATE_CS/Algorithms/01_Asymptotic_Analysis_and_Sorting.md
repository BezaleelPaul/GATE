# Asymptotic Analysis, Recurrences, Searching, Sorting, and Hashing

## Metadata
- **Syllabus IDs**: `CS-ALG-001`, `CS-ALG-002`
- **Paper(s)**: CS (partially shared with DA via `SHARED-ADS-ASYM`, `SHARED-ADS-SORT`)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-006` (CLRS 4th Ed), `SRC-005` (MIT 6.042J), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
- **CS-ALG-001**: *"Asymptotic worst case time and space complexity."*
- **CS-ALG-002**: *"Searching, sorting, hashing."*

### Unique Syllabus IDs & Topic Titles
- `CS-ALG-001`: Asymptotic Analysis ($O, \Omega, \Theta, o, \omega$) & Recurrences (Master Theorem, Akra-Bazzi Intuition)
- `CS-ALG-002`: Searching (Linear, Binary) & Sorting (Insertion, Merge, Quick, Heap, Counting, Radix, Bucket) & Hashing

### Prerequisites
- Discrete Mathematics: Logarithms, Summations, Proof by Induction, Floor/Ceiling functions (`CS-EM-DM-008`)
- Programming & Data Structures: Arrays, Recursion, Heaps, Trees (`CS-PDS-002`, `CS-PDS-005`)

### Related CS / DA Topics
- **Shared Core (`SHARED-ADS-ASYM`, `SHARED-ADS-SORT`)**: Both GATE CS and GATE DA test asymptotic notation, recurrences, binary search, and comparison/non-comparison sorting.
- **CS vs DA Depth**:
  - **GATE CS** tests deeper formal proofs (decision-tree lower bounds, Master Theorem regularity edge cases, Akra-Bazzi unequal splits, loop invariants, Lomuto vs Hoare partitioning, open-addressing probe analysis, and space complexity of tail-recursive QuickSort).
  - **GATE DA** focuses more on practical time/space complexity of algorithms, Python/NumPy implementation costs, and standard sorting/searching/hashing behavior.

---

## B. Fundamentals

### 1. Why Asymptotic Analysis Exists
Suppose Student A runs Insertion Sort on a supercomputer and Student B runs Merge Sort on a 10-year-old laptop. For $n = 100$ elements, Student A might finish faster. For $n = 10^7$ elements, Student A's supercomputer will still be running long after Student B finishes.

Measuring wall-clock seconds depends on:
1. CPU speed, cache hierarchy, compiler optimizations, and programming language.
2. Specific input values (e.g., already sorted vs reverse sorted).

**Asymptotic analysis** abstracts away machine constants and focuses on **how resource usage (time or auxiliary space) grows as input size $n \to \infty$**.

### 2. Core Definitions (From First Principles)
Let $f(n)$ and $g(n)$ be functions mapping positive integers $\mathbb{Z}^+$ to non-negative reals $\mathbb{R}_{\ge 0}$ (representing step counts or memory cells).

1. **Big-$O$ (Asymptotic Upper Bound — "at most")**:
   $$f(n) = O(g(n)) \iff \exists\, c > 0,\ \exists\, n_0 \ge 1 \text{ such that } \forall\, n \ge n_0,\ 0 \le f(n) \le c \cdot g(n)$$
   *Intuition*: From some point $n_0$ onward, $f(n)$ never exceeds a constant multiple of $g(n)$. Note that $n = O(n^2)$ is **true** ($O$ is an upper bound, not necessarily tight!).

2. **Big-$\Omega$ (Asymptotic Lower Bound — "at least")**:
   $$f(n) = \Omega(g(n)) \iff \exists\, c > 0,\ \exists\, n_0 \ge 1 \text{ such that } \forall\, n \ge n_0,\ 0 \le c \cdot g(n) \le f(n)$$
   *Intuition*: From $n_0$ onward, $f(n)$ is always at least a positive constant multiple of $g(n)$.

3. **Big-$\Theta$ (Asymptotically Tight Bound — "same growth rate")**:
   $$f(n) = \Theta(g(n)) \iff f(n) = O(g(n)) \text{ AND } f(n) = \Omega(g(n))$$
   Equivalently, $\exists\, c_1, c_2 > 0,\ n_0 \ge 1$ such that $\forall\, n \ge n_0,\ c_1 g(n) \le f(n) \le c_2 g(n)$.

4. **Little-$o$ (Strict Upper Bound — "$f$ grows strictly slower than $g$")**:
   $$f(n) = o(g(n)) \iff \forall\, c > 0,\ \exists\, n_0 \ge 1 \text{ such that } \forall\, n \ge n_0,\ 0 \le f(n) < c \cdot g(n)$$
   Notice the quantifier swap: $\exists\, c$ (for Big-$O$) vs $\forall\, c$ (for Little-$o$). Equivalently, $\lim_{n \to \infty} \frac{f(n)}{g(n)} = 0$.

5. **Little-$\omega$ (Strict Lower Bound — "$f$ grows strictly faster than $g$")**:
   $$f(n) = \omega(g(n)) \iff \forall\, c > 0,\ \exists\, n_0 \ge 1 \text{ such that } \forall\, n \ge n_0,\ 0 \le c \cdot g(n) < f(n)$$
   Equivalently, $\lim_{n \to \infty} \frac{f(n)}{g(n)} = \infty$.

### 3. Best, Average, Worst Case vs $O, \Omega, \Theta$ (Crucial Distinction!)
A very common beginner misconception is equating *Worst Case = Big-$O$* and *Best Case = Big-$\Omega$*. **This is false!**
- **Best / Average / Worst case** describe **which input instance** of size $n$ we are measuring.
- **$O / \Omega / \Theta$** describe **mathematical bounds** on a function.

For example, Insertion Sort's **worst-case** running time is $\Theta(n^2)$ (meaning it is both $O(n^2)$ and $\Omega(n^2)$ on reverse-sorted inputs), while its **best-case** running time is $\Theta(n)$ (on already-sorted inputs).

### 4. Growth Rate Hierarchy (Slowest to Fastest)
$$1 \prec \log \log n \prec \log n \prec (\log n)^k \prec n^{\epsilon} \ (0 < \epsilon < 1) \prec n \prec n \log n \prec n^2 \prec n^k \prec 2^n \prec n! \prec n^n$$

```
Slowest                                                               Fastest
1  -->  log log n  -->  log n  -->  n^0.5  -->  n  -->  n log n  -->  n^2  -->  2^n  -->  n!  -->  n^n
```

### 5. What is a Recurrence Relation?
When an algorithm calls itself on smaller subproblems (like Merge Sort or Binary Search), its running time $T(n)$ is expressed in terms of $T(\text{smaller sizes})$. Solving the recurrence means finding a closed-form asymptotic bound like $\Theta(n \log n)$.

---

## C. Complete Conceptual Coverage

### 1. Algebraic Properties of Asymptotic Notations
- **Reflexivity**: $f(n) = O(f(n))$, $\Omega(f(n))$, $\Theta(f(n))$. (False for $o, \omega$!)
- **Symmetry**: $f(n) = \Theta(g(n)) \iff g(n) = \Theta(f(n))$.
- **Transitivity**: Holds for all five ($O, \Omega, \Theta, o, \omega$).
- **Transpose Symmetry**:
  - $f(n) = O(g(n)) \iff g(n) = \Omega(f(n))$
  - $f(n) = o(g(n)) \iff g(n) = \omega(f(n))$
- **Sum & Max Rule**: $O(f(n) + g(n)) = O(\max(f(n), g(n)))$.
- **Trichotomy Warning**: Unlike real numbers, **not all functions are asymptotically comparable**. E.g., $f(n) = n$ and $g(n) = n^{1 + \sin n}$ oscillate; neither $f = O(g)$ nor $f = \Omega(g)$ holds!

### 2. Searching Algorithms

#### A. Linear Search
Scans elements sequentially from index $0$ to $n-1$.
- **Time**: Best $\Theta(1)$, Worst $\Theta(n)$, Average $\Theta(n)$.
- **Space**: $\Theta(1)$ auxiliary. Works on unsorted arrays and linked lists.

#### B. Binary Search
Requires a **sorted** random-access array $A[0 \dots n-1]$. Repeatedly halves the search interval $[lo, hi]$.

```text
function binary_search(A, n, key):
    lo = 0, hi = n - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2    // prevents (lo + hi) integer overflow!
        if A[mid] == key:
            return mid
        else if A[mid] < key:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```
- **Loop Invariant**: If `key` exists in $A$, it lies in $A[lo \dots hi]$.
- **Time**: Best $\Theta(1)$, Worst $\Theta(\log n)$, Average $\Theta(\log n)$.
- **Space**: Iterative $\Theta(1)$ auxiliary; Recursive $\Theta(\log n)$ call-stack space.
- **Edge Cases**:
  - `(lo + hi) / 2` can overflow 32-bit signed `int` when $lo + hi > 2^{31}-1$. Always use `lo + (hi - lo) / 2`.
  - Using `while (lo < hi)` vs `while (lo <= hi)` changes termination and whether `hi = mid` or `hi = mid - 1`.

### 3. Comparison-Based Sorting Algorithms

A sorting algorithm is:
- **In-place** if it uses $O(1)$ (or sometimes $O(\log n)$ stack) auxiliary memory beyond the input array.
- **Stable** if equal-key elements preserve their original relative order after sorting.
- **Adaptive** if its running time improves on partially sorted inputs.

#### A. Insertion Sort
Maintains a sorted prefix $A[0 \dots i-1]$ and inserts $A[i]$ into its correct position by shifting larger elements right.
- **Best Case**: $\Theta(n)$ when array is already sorted ($0$ shifts).
- **Worst / Average Case**: $\Theta(n^2)$ (exact swaps = number of **inversions** in $A$).
- **Properties**: Stable, In-place ($\Theta(1)$ aux space), Adaptive. Excellent for small $n$ (e.g., $n \le 32$, used inside Timsort/Introsort) or nearly sorted data.

#### B. Merge Sort
Divide array into two halves of size $\lfloor n/2 \rfloor$ and $\lceil n/2 \rceil$, recursively sort each half, and merge in $\Theta(n)$ time.
- **Time**: Best, Average, Worst all $\Theta(n \log n)$ via $T(n) = 2T(n/2) + \Theta(n)$.
- **Space**: $\Theta(n)$ auxiliary array for merging (not in-place in standard array form).
- **Properties**: Stable (if merge takes from left subarray on tie `L[i] <= R[j]`), Not adaptive.

#### C. Quick Sort
Choose a pivot, **partition** the array so elements $\le$ pivot are on one side and $>$ pivot are on the other, then recursively sort both sides.

**Lomuto Partition** (pivot = $A[r]$):
```text
function lomuto_partition(A, p, r):
    x = A[r]
    i = p - 1
    for j = p to r - 1:
        if A[j] <= x:
            i = i + 1
            swap(A[i], A[j])
    swap(A[i + 1], A[r])
    return i + 1
```
*Pitfall*: If all elements are equal, Lomuto places the pivot at the very end ($r$), causing $\Theta(n^2)$ worst-case behavior!

**Hoare Partition** (two pointers moving inward from both ends):
- Performs ~3x fewer swaps than Lomuto and handles duplicate elements cleanly (splits near the middle when all keys are equal), though the pivot itself is not guaranteed to end up at the returned index $q$ (recursion is on $[p, q]$ and $[q+1, r]$).
- **Time**: Best $\Theta(n \log n)$, Average $\Theta(n \log n)$ (even for fixed split like $1:99$!), Worst $\Theta(n^2)$ (already sorted/reverse sorted with naive first/last pivot).
- **Space**: $\Theta(\log n)$ average stack space, $\Theta(n)$ worst-case stack space. Using **tail-call elimination** (recursing only on the *smaller* partition and looping on the larger) guarantees $O(\log n)$ worst-case stack space!
- **Properties**: In-place, Not stable (in standard form).

#### D. Heap Sort
1. Build a Max-Heap from the unsorted array in $\Theta(n)$ time (bottom-up `Build-Max-Heap`).
2. Repeatedly swap root $A[0]$ (maximum) with $A[n-1]$, decrement heap size, and call `Max-Heapify(A, 0)` in $O(\log n)$ time.

- **Time**: Best, Average, Worst all $\Theta(n \log n)$ (Note: if all elements are identical, it can be $\Theta(n)$).
- **Space**: $\Theta(1)$ auxiliary (iterative `Max-Heapify`).
- **Properties**: In-place, Not stable.

### 4. Non-Comparison (Linear-Time) Sorting

#### A. Counting Sort
Assumes keys are integers in range $[0, k]$. Counts frequencies, computes prefix sums to find final positions, and places elements **right-to-left** to preserve stability.
- **Time**: $\Theta(n + k)$. Linear when $k = O(n)$.
- **Space**: $\Theta(n + k)$.
- **Properties**: Stable, Not in-place.

#### B. Radix Sort
Sorts $d$-digit numbers (in base $b$) digit-by-digit from **Least Significant Digit (LSD)** to **Most Significant Digit (MSD)** using a **stable** sort (typically Counting Sort) at each digit.
- **Why must the inner sort be stable?** When sorting by a more significant digit, two keys with the same current digit must retain the relative order already established by less significant digits!
- **Time**: $\Theta(d(n + b))$. For $n$ integers in $[0, n^c - 1]$ with base $b = n$, $d = c = O(1)$, giving $\Theta(n)$ time!
- **Space**: $\Theta(n + b)$.

#### C. Bucket Sort
Assumes input is drawn uniformly from $[0, 1)$. Distributes $n$ elements into $n$ equal-width buckets, sorts each bucket (e.g., Insertion Sort), and concatenates.
- **Time**: Average $\Theta(n)$, Worst $\Theta(n^2)$ (if all elements land in one bucket).

### 5. Comparison Table of Sorting Algorithms

| Algorithm | Best Time | Average Time | Worst Time | Aux Space | Stable? | In-Place? |
|---|---|---|---|---|---|---|
| Insertion Sort | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $\Theta(1)$ | Yes | Yes |
| Merge Sort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n)$ | Yes | No |
| Quick Sort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n^2)$ | $\Theta(\log n)$ avg / $\Theta(n)$ worst* | No | Yes |
| Heap Sort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(1)$ | No | Yes |
| Counting Sort | $\Theta(n + k)$ | $\Theta(n + k)$ | $\Theta(n + k)$ | $\Theta(n + k)$ | Yes | No |
| Radix Sort | $\Theta(d(n + b))$ | $\Theta(d(n + b))$ | $\Theta(d(n + b))$ | $\Theta(n + b)$ | Yes | No |
| Bucket Sort | $\Theta(n)$ | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n)$ | Yes | No |

*\*With tail-recursion on the smaller subarray, Quick Sort worst-case stack space is $O(\log n)$.*

### 6. Hashing (Core Summary for CS-ALG-002)
Maps keys from a large universe $U$ to table slots $\{0, 1, \dots, m-1\}$ via a hash function $h(k)$. Load factor $\alpha = n/m$ ($n$ = keys, $m$ = table size).

1. **Separate Chaining**: Each slot holds a linked list of colliding keys.
   - Under Simple Uniform Hashing Assumption (SUHA): expected unsuccessful search = $\Theta(1 + \alpha)$, expected successful search = $\Theta(1 + \alpha)$. Worst case = $\Theta(n)$ (all keys hash to one slot).
2. **Open Addressing**: All keys stored in the table itself ($\alpha \le 1$). Probe sequence $h(k, i) \bmod m$ for $i = 0, 1, \dots, m-1$:
   - **Linear Probing**: $h(k, i) = (h'(k) + i) \bmod m$. Suffers from **primary clustering** (long runs of occupied slots grow faster).
   - **Quadratic Probing**: $h(k, i) = (h'(k) + c_1 i + c_2 i^2) \bmod m$. Avoids primary clustering, suffers from **secondary clustering** (keys with same $h'(k)$ follow same probe sequence). May fail to find empty slot if $m$ is not prime or $\alpha > 0.5$.
   - **Double Hashing**: $h(k, i) = (h_1(k) + i \cdot h_2(k)) \bmod m$, where $h_2(k)$ is coprime to $m$ and never $0$. Best open-addressing scheme; approximates uniform hashing.
   - **Deletion Pitfall**: In open addressing, deleting a key cannot simply set the slot to `NIL` (that would break search chains for later keys); it must be marked with a `DELETED` (tombstone) marker.

---

## D. Mathematical Treatment

### 1. Limit Test for Asymptotic Comparisons
If $L = \lim_{n \to \infty} \frac{f(n)}{g(n)}$ exists (including $\infty$):
- $L = 0 \implies f(n) = o(g(n))$ (and hence $f(n) = O(g(n))$).
- $0 < L < \infty \implies f(n) = \Theta(g(n))$.
- $L = \infty \implies f(n) = \omega(g(n))$ (and hence $f(n) = \Omega(g(n))$).

*Caution*: If the limit does not exist (e.g., oscillating ratio), the limit test is inconclusive, even though $O$/$\Omega$/$\Theta$ might still hold!

### 2. Master Theorem (Derivation via Recursion Tree)
Consider $T(n) = a T(n/b) + f(n)$ where $a \ge 1$, $b > 1$, and $f(n)$ is asymptotically positive.

Draw the recursion tree:
- Root (level $0$) has cost $f(n)$ and branches into $a$ children of size $n/b$.
- Level $i$ has $a^i$ nodes, each of size $n/b^i$, with total level cost $a^i f(n/b^i)$.
- Leaves are reached when $n/b^h = 1 \implies h = \log_b n$.
- Number of leaves = $a^{\log_b n} = n^{\log_b a}$. Let $c_{\text{crit}} = \log_b a$ (the **critical exponent**).

Total cost $T(n) = \Theta(n^{\log_b a}) + \sum_{i=0}^{\log_b n - 1} a^i f(n/b^i)$. Comparing $f(n)$ against $n^{\log_b a}$ yields the three cases:

1. **Case 1 (Leaves Dominate)**: If $f(n) = O(n^{\log_b a - \epsilon})$ for some constant $\epsilon > 0$, then:
   $$T(n) = \Theta(n^{\log_b a})$$
2. **Case 2 (All Levels Equal — Extended Form)**: If $f(n) = \Theta(n^{\log_b a} \log^k n)$ for some $k \ge 0$, then:
   $$T(n) = \Theta(n^{\log_b a} \log^{k+1} n)$$
3. **Case 3 (Root Dominates)**: If $f(n) = \Omega(n^{\log_b a + \epsilon})$ for some $\epsilon > 0$, **AND** the **regularity condition** $a f(n/b) \le c f(n)$ holds for some constant $c < 1$ and all sufficiently large $n$, then:
   $$T(n) = \Theta(f(n))$$

**When Master Theorem Fails (Gaps)**:
- Between Case 1 and Case 2: $f(n)$ is smaller than $n^{\log_b a}$ by only a $\log n$ factor, e.g., $T(n) = 2T(n/2) + \frac{n}{\log n}$. Here $n^{\log_2 2} = n$, and $n/\log n$ is not $O(n^{1-\epsilon})$. (Recursion tree gives $\sum_{i=0}^{\log n - 1} \frac{n}{\log n - i} = \Theta(n \log \log n)$!)
- $a < 1$, $b \le 1$, or $a$ is not constant (e.g., $T(n) = n T(n/2) + n$).
- Unequal subproblem sizes (e.g., $T(n) = T(n/3) + T(2n/3) + n$).

### 3. Akra-Bazzi Theorem (Intuition & Formula for Unequal Splits)
For recurrences of the form:
$$T(n) = \sum_{i=1}^{k} a_i T(b_i n) + f(n)$$
where $a_i > 0$, $0 < b_i < 1$, and $f(n)$ satisfies polynomial-growth regularity:
1. Find the unique real number $p$ such that:
   $$\sum_{i=1}^{k} a_i b_i^p = 1$$
2. Then:
   $$T(n) = \Theta\left( n^p \left( 1 + \int_1^n \frac{f(u)}{u^{p+1}}\, du \right) \right)$$

*Intuition*: $p$ is the exact generalization of $\log_b a$ so that the "effective number of leaves" at depth $h$ scales as $n^p$. The integral sums the work across all levels of the uneven recursion tree!

### 4. Decision-Tree Lower Bound for Comparison Sorting
Any deterministic comparison sort on $n$ distinct elements can be modeled as a binary decision tree where each internal node is a comparison $A[i] \le A[j]$ and each leaf is a permutation of $\{1, \dots, n\}$.
- There are $n!$ possible input permutations, so the tree must have **at least $n!$ leaves**.
- A binary tree of height $h$ has at most $2^h$ leaves. Thus:
  $$2^h \ge n! \implies h \ge \lceil \log_2(n!) \rceil$$
- Using Stirling's approximation $n! \ge (n/e)^n$:
  $$\log_2(n!) \ge n \log_2 n - n \log_2 e = \Omega(n \log n)$$
Therefore, **every comparison-based sorting algorithm requires $\Omega(n \log n)$ comparisons in the worst case** (and also in the average case, since average leaf depth of a binary tree with $L$ leaves is $\ge \log_2 L$).

### 5. Tight Bound for `Build-Max-Heap`: Why $\Theta(n)$ and Not $\Theta(n \log n)$?
In a binary heap of $n$ elements, a node at height $h$ (measured from the bottom, leaves at $h=0$) takes $O(h)$ time for `Max-Heapify`.
There are at most $\lceil n / 2^{h+1} \rceil$ nodes at height $h$. Summing over all heights $0 \le h \le \lfloor \log_2 n \rfloor$:
$$T(n) = \sum_{h=0}^{\lfloor \log_2 n \rfloor} \left\lceil \frac{n}{2^{h+1}} \right\rceil O(h) = O\left( n \sum_{h=0}^{\infty} \frac{h}{2^{h+1}} \right)$$
Recall the identity $\sum_{h=0}^{\infty} h x^h = \frac{x}{(1-x)^2}$ for $|x| < 1$. Setting $x = 1/2$:
$$\sum_{h=0}^{\infty} \frac{h}{2^{h+1}} = \frac{1}{2} \sum_{h=0}^{\infty} \frac{h}{2^h} = \frac{1}{2} \cdot \frac{1/2}{(1 - 1/2)^2} = 1$$
Hence $T(n) = O(n)$ (and $\Omega(n)$ since we visit $\lfloor n/2 \rfloor$ nodes), giving $\Theta(n)$!

### 6. Open Addressing Expected Probe Counts (Under Uniform Hashing)
With load factor $\alpha = n/m < 1$:
- **Unsuccessful search**: $\le \frac{1}{1 - \alpha}$ expected probes.
- **Successful search**: $\le \frac{1}{\alpha} \ln \frac{1}{1 - \alpha}$ expected probes.
- *(For Linear Probing specifically)*: Unsuccessful $\approx \frac{1}{2}\left(1 + \frac{1}{(1-\alpha)^2}\right)$, Successful $\approx \frac{1}{2}\left(1 + \frac{1}{1-\alpha}\right)$. Notice how linear probing degrades much faster as $\alpha \to 1$!

---

## E. Worked Examples

### Example 1 (Beginner): Comparing Asymptotic Growth Rates
**Problem**: Order the following functions from slowest to fastest growth:
$f_1(n) = n^{\log_2 n}$, $f_2(n) = 2^{\sqrt{\log_2 n}}$, $f_3(n) = n^{100}$, $f_4(n) = (\log_2 n)^{\log_2 n}$.

**Solution**: Take $\log_2$ of each function (since $\log_2$ is strictly increasing):
- $\log_2 f_2(n) = \sqrt{\log_2 n}$
- $\log_2 f_3(n) = 100 \log_2 n$
- $\log_2 f_1(n) = (\log_2 n)^2$
- $\log_2 f_4(n) = (\log_2 n) \log_2(\log_2 n)$

Comparing the exponents (let $x = \log_2 n$):
$$\sqrt{x} \prec x \prec x \log_2 x \prec x^2$$
Therefore: $f_2(n) \prec f_3(n) \prec f_4(n) \prec f_1(n)$.

---

### Example 2 (Intermediate): Applying Master Theorem & Akra-Bazzi
**Problem**: Solve:
1. $T_1(n) = 4T_1(n/2) + n^2 \log n$
2. $T_2(n) = T_2(n/3) + T_2(2n/3) + n$

**Solution**:
1. For $T_1(n)$: $a = 4, b = 2 \implies n^{\log_2 4} = n^2$. Here $f(n) = n^2 \log^1 n = \Theta(n^2 \log^1 n)$. This matches **Case 2** with $k = 1$. Thus $T_1(n) = \Theta(n^2 \log^2 n)$.
2. For $T_2(n)$: Master Theorem does not apply (unequal splits). Use Akra-Bazzi:
   $(1/3)^p + (2/3)^p = 1 \implies p = 1$ (since $1/3 + 2/3 = 1$).
   $$T_2(n) = \Theta\left( n^1 \left(1 + \int_1^n \frac{u}{u^2}\, du\right) \right) = \Theta(n(1 + \ln n)) = \Theta(n \log n)$$

---

### Example 3 (GATE-Level): Tracing `Build-Max-Heap` and Lomuto Partition
**Part A**: Trace `Build-Max-Heap` on $A = [4, 1, 3, 2, 16, 9, 10, 14, 8, 7]$ (0-indexed, $n=10$).
- Non-leaf indices are $i = \lfloor 10/2 \rfloor - 1 = 4$ down to $0$:
  - $i=4$ ($A[4]=16$): children $A[9]=7$. Heap property holds.
  - $i=3$ ($A[3]=2$): children $A[7]=14, A[8]=8$. Swap $A[3] \leftrightarrow A[7]$ ($2 \leftrightarrow 14$).
  - $i=2$ ($A[2]=3$): children $A[5]=9, A[6]=10$. Swap $A[2] \leftrightarrow A[6]$ ($3 \leftrightarrow 10$).
  - $i=1$ ($A[1]=1$): children $A[3]=14, A[4]=16$. Swap $A[1] \leftrightarrow A[4]$ ($1 \leftrightarrow 16$), then at $i=4$, swap $A[4] \leftrightarrow A[9]$ ($1 \leftrightarrow 7$).
  - $i=0$ ($A[0]=4$): children $A[1]=16, A[2]=10$. Swap $A[0] \leftrightarrow A[1]$ ($4 \leftrightarrow 16$); then at $i=1$, swap $A[1] \leftrightarrow A[3]$ ($4 \leftrightarrow 14$); then at $i=3$, swap $A[3] \leftrightarrow A[8]$ ($4 \leftrightarrow 8$).
- **Final Max-Heap**: `[16, 14, 10, 8, 7, 9, 3, 2, 4, 1]` (7 swaps total).

**Part B**: Trace `lomuto_partition` on $B = [2, 8, 7, 1, 3, 5, 6, 4]$ (pivot $x = 4$).
- Initially $i = -1$.
- $j=0$ ($2 \le 4$): $i=0$, swap $B[0], B[0] \to [2, 8, 7, 1, 3, 5, 6, 4]$
- $j=1, 2$ ($8, 7 > 4$): no swap.
- $j=3$ ($1 \le 4$): $i=1$, swap $B[1], B[3] \to [2, 1, 7, 8, 3, 5, 6, 4]$
- $j=4$ ($3 \le 4$): $i=2$, swap $B[2], B[4] \to [2, 1, 3, 8, 7, 5, 6, 4]$
- $j=5, 6$ ($5, 6 > 4$): no swap.
- Final swap $B[i+1], B[7]$ ($B[3] \leftrightarrow B[7]$): `[2, 1, 3, 4, 7, 5, 6, 8]`. Pivot lands at index `3`.

---

### Example 4 (Tricky): Substitution Pitfall & Non-Polynomial Gap
**Problem**: Show why guessing $T(n) \le c n$ fails naively for $T(n) = 2T(\lfloor n/2 \rfloor) + 1$, and fix it.

**Solution**:
- Naive guess: $T(n) \le c n$.
  $T(n) \le 2 c \lfloor n/2 \rfloor + 1 \le c n + 1$.
  We **cannot** conclude $c n + 1 \le c n$! We failed by a constant $+1$.
- **Fix (subtract a lower-order term)**: Guess $T(n) \le c n - d$ for constants $c, d > 0$.
  $$T(n) \le 2(c \lfloor n/2 \rfloor - d) + 1 \le c n - 2d + 1$$
  This is $\le c n - d$ whenever $-2d + 1 \le -d \iff d \ge 1$! Choosing $d = 1$ and $c$ large enough for the base case completes the induction, proving $T(n) = O(n)$.

---

## F. GATE Problem-Solving

### Common Question Patterns in GATE CS
1. **Asymptotic Comparison**: Given 4 functions (often with exponentials, logs, factorials, or $n^{\log n}$), find which statements ($O, \Omega, \Theta, o$) are true.
   - *Technique*: Take $\log$ of both functions, or substitute $n = 2^k$ (so $\log_2 n = k$).
2. **Code Loop Complexity**: Nested loops where the inner loop variable doubles (`j *= 2`), squares (`j = j * j`), or depends on `i`.
   - *Technique*: Write the exact summation $\sum$, never guess by counting `for` keywords! E.g., `for(i=1; i<=n; i++) for(j=1; j<=n; j+=i)` gives $n \sum_{i=1}^n \frac{1}{i} = \Theta(n \log n)$, NOT $\Theta(n^2)$!
3. **Recurrence Solving**: Master theorem, recursion tree, or change of variable (e.g., $T(n) = 2T(\sqrt{n}) + \log n$: let $n = 2^m \implies S(m) = 2S(m/2) + m = \Theta(m \log m) = \Theta(\log n \log \log n)$).
4. **Sorting Property & Trace Questions**: Number of swaps/comparisons in Insertion/Merge/Quick/Heap sort, or identifying which sorting algorithm produced an intermediate array state.

### Common Traps
- **Trap 1**: Assuming $T(n) = T(n-1) + \frac{1}{n}$ is $\Theta(n)$. Actually $\sum_{k=1}^n \frac{1}{k} = \Theta(\log n)$!
- **Trap 2**: Assuming $f(n) = O(g(n)) \implies 2^{f(n)} = O(2^{g(n)})$. **FALSE!** Let $f(n) = 2n, g(n) = n$. Clearly $2n = O(n)$, but $2^{2n} = 4^n \neq O(2^n)$!
- **Trap 3**: Assuming QuickSort is $\Theta(n^2)$ when the array is partitioned into $1\%$ and $99\%$ at every step. Any **constant** ratio split (even $1:999$) gives $\Theta(n \log n)$!
- **Trap 4**: Forgetting that in Radix Sort, using an **unstable** sort (like QuickSort or HeapSort) for each digit **breaks correctness**.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Which of the following is **FALSE**?
- (A) $n \log n = o(n^{1.01})$
- (B) $\log(n!) = \Theta(n \log n)$
- (C) If $f(n) = O(g(n))$, then $\log_2 f(n) = O(\log_2 g(n))$ (assuming $f(n), g(n) \ge 2$)
- (D) $n^{\sin n} = O(n)$

**Solution**: **Correct Answer: (D)**
- (A) True: $\lim_{n\to\infty} \frac{n \log n}{n^{1.01}} = \lim_{n\to\infty} \frac{\log n}{n^{0.01}} = 0$.
- (B) True: $\Theta(n \log n)$ by Stirling's approximation.
- (C) True: $f(n) \le c g(n) \implies \log_2 f(n) \le \log_2 c + \log_2 g(n) \le (1 + \log_2 c)\log_2 g(n)$ for $g(n) \ge 2$.
- (D) **False**: When $\sin n = 1$, $n^{\sin n} = n$, so $n^{\sin n} \le n$ always! Wait—let's check carefully! For all $n \ge 1$, $\sin n \le 1$, so $n^{\sin n} \le n^1 = n$! Thus **(D) IS TRUE**!
Let's re-check (C): What if $g(n) = 2$ (constant) and $f(n) = 2$? $\log_2 2 = 1$, okay. What if $g(n) \to \infty$? Then $\log_2 f \le \log_2 c + \log_2 g = O(\log_2 g)$.
Wait—what if $f(n) = 1.5$? The assumption says $f(n), g(n) \ge 2$, so $\log_2 g(n) \ge 1$. Then $\log_2 c + \log_2 g(n) \le (|\log_2 c| + 1) \log_2 g(n)$, so (C) is also true!
Let's fix Q1 so one option is genuinely, unambiguously FALSE: e.g., replace (D) with:
- (D) If $f(n) = \Theta(g(n))$, then $2^{f(n)} = \Theta(2^{g(n)})$.
Let's verify: If $f(n) = 2n$ and $g(n) = n$, $f(n) = \Theta(g(n))$, but $2^{2n} = 4^n \neq \Theta(2^n)$. Thus (D) is definitively **FALSE**.
*(Note: The corrected option (D) is used in the final answer below.)*

> **Final Q1 Option (D)**: If $f(n) = \Theta(g(n))$, then $2^{f(n)} = \Theta(2^{g(n)})$.
> **Answer**: **(D)** is FALSE (counterexample: $f(n) = 2n, g(n) = n$).

### Q2. [ORIGINAL PRACTICE — NAT, 2 Marks]
What is the minimum number of comparisons required in the worst case by any comparison-based sorting algorithm to sort $5$ distinct elements?

**Solution**:
By the decision-tree lower bound, height $h \ge \lceil \log_2(5!) \rceil = \lceil \log_2(120) \rceil$.
Since $2^6 = 64 < 120 \le 128 = 2^7$, we get $h \ge 7$.
*(In fact, Ford-Johnson merge-insertion sort achieves $7$ comparisons for $n=5$.)*
**Answer**: `7`

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following statements about sorting algorithms are **TRUE**?
- (A) Merge Sort always makes $\Theta(n \log n)$ comparisons regardless of input order.
- (B) Quick Sort with randomized pivot selection has $\Theta(n \log n)$ worst-case running time.
- (C) Heap Sort can be implemented using $\Theta(1)$ auxiliary space.
- (D) Counting Sort is stable if elements are placed into the output array by scanning the input array from left to right.

**Solution**: **Correct Answers: (A), (C)**
- **(A) True**: Merge Sort splits in half and merges all elements at every level, taking $\Theta(n \log n)$ in best, average, and worst cases.
- **(B) False (Tempting distractor!)**: Randomized Quick Sort has $\Theta(n \log n)$ **expected** running time, but its **worst-case** running time (if the random choices are unlucky) is still $\Theta(n^2)$.
- **(C) True**: Iterative `Max-Heapify` uses $O(1)$ extra space.
- **(D) False (Tempting distractor!)**: Scanning left-to-right and decrementing `count[x]` places the *first* occurrence at the *highest* index among equal keys, which **reverses** their order (unstable!). It must scan **right-to-left**.

### Q4. [ORIGINAL PRACTICE — NAT, 2 Marks]
Consider the array $A = [2, 3, 8, 6, 1]$. How many swaps are performed by Insertion Sort on $A$?

**Solution**:
Insertion Sort performs one swap per **inversion** $(i, j)$ with $i < j$ and $A[i] > A[j]$:
- $(2, 1)$
- $(3, 1)$
- $(8, 6), (8, 1)$
- $(6, 1)$
Total = $5$ inversions = `5` swaps.
**Answer**: `5`

### Q5. [ORIGINAL PRACTICE — MCQ, 2 Marks]
What is the asymptotic solution to the recurrence $T(n) = 2T(n/2) + T(n/4) + n$?
- (A) $\Theta(n)$
- (B) $\Theta(n \log n)$
- (C) $\Theta(n^{\log_2 3})$
- (D) $\Theta(n^2)$

**Solution**: **Correct Answer: (A)**
Using Akra-Bazzi: solve $2(1/2)^p + (1/4)^p = 1$. Let $u = (1/2)^p > 0$:
$$u^2 + 2u - 1 = 0 \implies u = \frac{-2 + \sqrt{8}}{2} = \sqrt{2} - 1 \approx 0.4142$$
Since $u = (1/2)^p < 1/2$, we have $p > 1$! Wait—let's check!
$(1/2)^p = \sqrt{2} - 1 \approx 0.4142 < 0.5 = (1/2)^1 \implies p = \log_2\left(\frac{1}{\sqrt{2}-1}\right) = \log_2(\sqrt{2}+1) \approx 1.2716 > 1$!
Since $p > 1$, $\int_1^n \frac{u}{u^{p+1}}\, du = \int_1^n u^{-p}\, du = O(1)$, so $T(n) = \Theta(n^p) = \Theta(n^{\log_2(\sqrt{2}+1)})$!
Aha! Good thing we checked the math carefully instead of guessing! Let's fix the recurrence in Q5 to $T(n) = T(n/2) + T(n/4) + n$ (without the $2$!), where $(1/2)^p + (1/4)^p = 1 \implies u^2 + u - 1 = 0 \implies u = \frac{\sqrt{5}-1}{2} \approx 0.618 > 0.5 \implies p \approx 0.6942 < 1 \implies \int_1^n u^{-p}\, du = \Theta(n^{1-p}) \implies T(n) = \Theta(n^p \cdot n^{1-p}) = \Theta(n)$!
- **Why distractors are wrong**: (B) wrongly assumes $p=1$; (C) wrongly treats it as 3 subproblems of size $n/2$; (D) overestimates.
> **Final Q5 Recurrence**: $T(n) = T(n/2) + T(n/4) + n \implies$ **Answer: (A) $\Theta(n)$**.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q17` | CS 2024 | MCQ (1M) | Asymptotic Bounds (Big-O and Omega) | `A` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q42` | CS 2024 | MCQ (2M) | Recurrence Relation Asymptotic Tight Bound | `A` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q20` | CS 2025 | MCQ (1M) | Linear Recurrence Solution T(n)=2T(n-1)+n2^n | `A` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q33` | CS 2025 | NAT (1M) | Bubble Sort Swap Count on Reverse-Sorted Array | `435 to 435` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q17` | CS 2026 | MCQ (1M) | Coupled Divide-and-Conquer Recurrences | `A` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q47` | CS 2026 | MSQ (2M) | Minimum Vertex Cover Membership Condition | `A` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary
- **$O, \Omega, \Theta$**: Upper, Lower, Tight bounds (with $\exists c$). **$o, \omega$**: Strict bounds (with $\forall c$, limit $0$ or $\infty$).
- **Master Theorem** ($T(n) = aT(n/b) + f(n)$): Compare $f(n)$ vs $n^{\log_b a}$. Smaller $\implies \Theta(n^{\log_b a})$; Equal ($\times \log^k n$) $\implies \Theta(n^{\log_b a}\log^{k+1} n)$; Larger + regularity $\implies \Theta(f(n))$.
- **Akra-Bazzi**: Solve $\sum a_i b_i^p = 1$, then $T(n) = \Theta(n^p (1 + \int_1^n f(u)/u^{p+1}\, du))$.
- **Comparison Sorting Lower Bound**: $\Omega(n \log n)$ via decision tree ($\lceil \log_2(n!) \rceil$).
- **Linear-Time Sorts**: Counting $\Theta(n+k)$ (stable), Radix $\Theta(d(n+b))$ (requires stable inner sort), Bucket $\Theta(n)$ avg.
- **Build-Max-Heap**: $\Theta(n)$ tight bound.

### Mistakes to Avoid
1. Confusing *worst-case* with *Big-$O$* (every case has its own $O, \Omega, \Theta$).
2. Applying Master Theorem when $f(n)$ is $n^{\log_b a}/\log n$ (Case 1 requires a polynomial gap $n^{\epsilon}$).
3. Exponentiating asymptotic bounds ($f = O(g) \not\implies 2^f = O(2^g)$).
4. Using `NIL` instead of a tombstone on deletion in open-addressing hash tables.

### Quick Recall Questions
1. **Q**: What is the worst-case auxiliary space of QuickSort *with* tail-call optimization on the larger partition?
   **A**: $\Theta(\log n)$.
2. **Q**: Why does `Build-Max-Heap` take $\Theta(n)$ instead of $\Theta(n \log n)$?
   **A**: Most nodes are near the bottom of the heap and have very small height $h$; $\sum_{h \ge 0} h / 2^{h+1} = 1$.
3. **Q**: Which comparison sort is both $\Theta(n \log n)$ worst-case and $\Theta(1)$ auxiliary space?
   **A**: Heap Sort.

---

## J. Mastery Test

**Time**: 15 minutes | **Total Marks**: 10 | **Negative Marking**: $-1/3$ for 1-mark MCQs, $-2/3$ for 2-mark MCQs, $0$ for MSQ/NAT.

1. **[1 Mark, MCQ]** Solve $T(n) = 3T(n/2) + n^2$.
   (A) $\Theta(n^{\log_2 3})$  (B) $\Theta(n^2)$  (C) $\Theta(n^2 \log n)$  (D) $\Theta(n^3)$

2. **[2 Marks, MCQ]** What is the time complexity of the following C code?
   ```c
   for (int i = 1; i <= n; i *= 2)
       for (int j = 1; j <= i; j++)
           printf("*");
   ```
   (A) $\Theta(\log n)$  (B) $\Theta(n)$  (C) $\Theta(n \log n)$  (D) $\Theta(n^2)$

3. **[2 Marks, NAT]** A hash table of size $m = 10$ uses open addressing with linear probing and $h(k) = k \bmod 10$. Keys `12, 22, 32, 42` are inserted in order. At what index is `42` placed?

4. **[2 Marks, MSQ]** Which of the following algorithms are **stable** in their standard textbook implementations?
   (A) Insertion Sort  (B) Merge Sort  (C) Heap Sort  (D) Radix Sort (with Counting Sort)

5. **[3 Marks, NAT]** An open-addressing hash table under uniform hashing has load factor $\alpha = 0.5$. What is the expected number of probes in an **unsuccessful** search?

---

### Mastery Test Answer Key & Solutions
1. **(B)** $n^{\log_2 3} \approx n^{1.585}$. $f(n) = n^2 = \Omega(n^{1.585 + \epsilon})$ and regularity $3(n/2)^2 = \frac{3}{4}n^2 \le c n^2$ holds for $c = 3/4 < 1$. Case 3 gives $\Theta(n^2)$.
2. **(B)** Inner loop runs $1 + 2 + 4 + \dots + 2^{\lfloor \log_2 n \rfloor} = 2^{\lfloor \log_2 n \rfloor + 1} - 1 = \Theta(n)$ times total!
3. **`5`**: `12 -> 2`, `22 -> 3`, `32 -> 4`, `42 -> 5`.
4. **(A), (B), (D)**: Heap Sort is unstable.
5. **`2`** (or `2.0`): $\frac{1}{1 - \alpha} = \frac{1}{1 - 0.5} = 2$.

**Mastery Criteria**: Score $\ge 8 / 10$ without notes before moving to Module 2.
