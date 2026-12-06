# GATE CS High-Yield Revision Notes

> **Purpose**: Rapid last-mile revision of the highest-frequency GATE CS exam traps, complexity tables, closure/decidability matrices, protocol headers, and C undefined-behavior pitfalls.
> **Paired Formula Book**: [`../FORMULA_BOOK/GATE_CS_FORMULA_BOOK.md`](../FORMULA_BOOK/GATE_CS_FORMULA_BOOK.md)

---

## 1. C Programming Undefined Behavior (UB) & Memory Traps Checklist
> *Cross-reference*: [`../GATE_CS/Programming_and_Data_Structures/01_C_Programming_and_Pointers.md`](../GATE_CS/Programming_and_Data_Structures/01_C_Programming_and_Pointers.md)

| Trap / Pattern | Behavior in C (C99/C11) | Why GATE Tests It |
|---|---|---|
| `i = i++ + ++i;` | **Undefined Behavior (UB)** | Modifying the same scalar object more than once without an intervening sequence point |
| `printf("%d %d", i++, ++i);` | **Unspecified order** of argument evaluation + **UB** | Function argument evaluation order is unspecified; modifying `i` twice without sequence point is UB |
| `int *p = func();` returning `&local_var` | **UB** (Dangling pointer) | Automatic storage duration ends when `func()` returns |
| Out-of-bounds array access `a[n]` | **UB** if dereferenced | Computing `&a[n]` (one past last element) is valid; dereferencing `a[n]` or `&a[n+1]` is UB |
| Signed integer overflow (`INT_MAX + 1`) | **UB** | Unsigned overflow wraps modulo $2^w$ (well-defined); signed overflow is UB |
| `sizeof(arr)` vs `sizeof(ptr)` | `arr` does **not** decay inside `sizeof` or `&arr` | In function parameters (`void f(int a[])`), `a` decays to `int *`, so `sizeof(a)` is pointer size |
| `char *s = "abc"; s[0] = 'x';` | **UB** | String literals reside in read-only memory (unlike `char s[] = "abc";`) |
| `void *` pointer arithmetic | **Not standard C** (GCC extension treats as `char *`) | Standard C forbids arithmetic on `void *` because `sizeof(void)` is undefined |
| `static` local variable | Initialized **once** before program start; persists across calls | Retains value between recursive/repeated calls; default-initialized to `0` |

---

## 2. Data Structures & Algorithms Complexity Table
> *Cross-reference*: [`../GATE_CS/Algorithms/`](../GATE_CS/Algorithms/), [`../SHARED_CONCEPTS/Algorithms_and_DS/`](../SHARED_CONCEPTS/Algorithms_and_DS/)

| Algorithm / Operation | Best | Average | Worst | Extra Space | Stable? | Key Caveat |
|---|---|---|---|---|---|---|
| Insertion Sort | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Yes | Optimal for nearly sorted arrays |
| Selection Sort | $\Theta(n^2)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | No | $\Theta(n)$ swaps (minimal writes) |
| Merge Sort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $O(n)$ | Yes | Not in-place for arrays |
| Quick Sort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n^2)$ | $O(\log n)$ avg | No | Worst case on sorted input (first/last pivot) |
| Heap Sort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $O(1)$ | No | `build_heap` is $\Theta(n)$, not $\Theta(n \log n)$ |
| Counting / Radix Sort | $\Theta(n+k)$ / $\Theta(d(n+k))$ | $\Theta(n+k)$ / $\Theta(d(n+k))$ | $\Theta(n+k)$ / $\Theta(d(n+k))$ | $O(n+k)$ | Yes | Non-comparison; requires bounded integer keys |
| Binary Search | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ iter | — | Requires sorted random-access array |
| BST Search / Insert | $O(\log n)$ | $O(\log n)$ | $O(n)$ | $O(1)$ iter | — | Skewed tree degrades to $O(n)$ |
| AVL / Red-Black Tree | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ | — | AVL: $O(1)$ rotations on insert, $O(\log n)$ on delete |
| Dijkstra (Min-Heap) | $O((V+E)\log V)$ | $O((V+E)\log V)$ | $O((V+E)\log V)$ | $O(V)$ | — | **Fails** with negative edge weights |
| Bellman–Ford | $O(VE)$ | $O(VE)$ | $O(VE)$ | $O(V)$ | — | Detects negative cycles reachable from source |
| Floyd–Warshall | $\Theta(V^3)$ | $\Theta(V^3)$ | $\Theta(V^3)$ | $O(V^2)$ | — | All-pairs shortest path; negative cycles on diagonal $< 0$ |
| Prim / Kruskal (Heap / DSU) | $O((V+E)\log V)$ / $O(E\log E)$ | $O((V+E)\log V)$ / $O(E\log E)$ | $O((V+E)\log V)$ / $O(E\log E)$ | $O(V)$ | — | Negative edge weights are **fine** for MST |

---

## 3. TOC Closure & Decidability Tables
> *Cross-reference*: [`../GATE_CS/Theory_of_Computation/`](../GATE_CS/Theory_of_Computation/)

### 3.1 Closure Properties (`Y` = Closed, `N` = Not Closed)
| Operation | Regular | DCFL | CFL | CSL | Recursive (Decidable) | RE (Semi-Decidable) |
|---|---|---|---|---|---|---|
| Union ($\cup$) | Y | N | Y | Y | Y | Y |
| Intersection ($\cap$) | Y | N | N | Y | Y | Y |
| Complement ($\overline{L}$) | Y | **Y** | **N** | Y | Y | **N** |
| Concatenation ($\cdot$) | Y | N | Y | Y | Y | Y |
| Kleene Star ($*$) | Y | N | Y | Y | Y | Y |
| Intersection with Regular ($\cap R$) | Y | **Y** | **Y** | Y | Y | Y |
| Homomorphism / Inverse Hom. | Y / Y | N / Y | Y / Y | N ($\epsilon$-free Y) / Y | N / Y | Y / Y |

### 3.2 Decidability Properties (`D` = Decidable, `U` = Undecidable)
| Problem | Regular (DFA) | CFL (CFG) | TM (RE) |
|---|---|---|---|
| Membership ($w \in L$) | D | D ($O(n^3)$ CYK) | **U** ($A_{TM}$) |
| Emptiness ($L = \emptyset$) | D | D | **U** ($E_{TM}$) |
| Finiteness ($L$ is finite) | D | D | **U** |
| Universality ($L = \Sigma^*$) | D | **U** | **U** |
| Equivalence ($L_1 = L_2$) | D | **U** | **U** |
| Disjointness ($L_1 \cap L_2 = \emptyset$) | D | **U** | **U** |
| Regularity ($L$ is regular) | D (trivial) | **U** | **U** |

**Key Exam Rules**:
- If $L$ and $\overline{L}$ are both RE, then $L$ is **Recursive (Decidable)**.
- **Countable vs Uncountable**: Set of all TMs / languages over $\Sigma^*$? Languages $= 2^{\aleph_0}$ (**uncountable**); TMs / C programs $= \aleph_0$ (**countable**).
- **Post Correspondence Problem (PCP)** and **Ambiguity of CFG** are **Undecidable**.

---

## 4. Computer Networks: Protocol Headers & High-Yield Traps
> *Cross-reference*: [`../GATE_CS/Computer_Networks/`](../GATE_CS/Computer_Networks/)

| Protocol | Header Size | Key Fields & Exam Traps |
|---|---|---|
| **Ethernet (802.3)** | 14B (+4B FCS) | Min frame = **64B** (payload $\ge 46$B); Max payload = **1500B** (MTU) |
| **IPv4** | **20–60B** | `HLEN` (4 bits, in **4-byte** words, $\min=5, \max=15$); `Total Length` (16 bits, in **bytes**); `Frag Offset` (13 bits, in **8-byte** units); `TTL` decremented at each router; Header checksum recomputed at **every hop** |
| **TCP** | **20–60B** | `Data Offset` (4 bits, **4-byte** words); `Seq`/`Ack` (32 bits each); `Window` (16 bits, max 64KB without scaling); Flags: `SYN`, `ACK`, `FIN`, `RST`, `PSH`, `URG`; **SYN and FIN each consume 1 sequence number** |
| **UDP** | **8B** (fixed) | Source Port (2B), Dest Port (2B), Length (2B, header+data), Checksum (2B, optional in IPv4, mandatory in IPv6) |

**Default Well-Known Ports**: FTP Data (`20`), FTP Control (`21`), SSH (`22`), Telnet (`23`), SMTP (`25`), DNS (`53`, UDP/TCP), HTTP (`80`), HTTPS (`443`).

---

## 5. OS, COA, Digital Logic & DBMS High-Yield Traps
1. **COA Cache**: Write-back requires a **dirty bit** per cache line; write-through does not. On a cache miss in write-allocate, the block is loaded into cache first.
2. **OS Page Replacement**: **Belady's Anomaly** (more frames $\implies$ more page faults) can occur in **FIFO** and Random, **never** in stack algorithms (**LRU, Optimal**).
3. **OS Fork**: $n$ consecutive `fork()` calls create $2^n - 1$ child processes ($2^n$ total processes).
4. **DBMS**:
   - `COUNT(*)` counts `NULL` rows; `COUNT(col)` ignores `NULL`s.
   - In SQL `WHERE`, `col = NULL` evaluates to `UNKNOWN` (not `TRUE`); always use `IS NULL`.
   - **Strict 2PL** guarantees both **conflict serializability** and **strictness** (cascadeless + recoverable).
   - **B+ Tree**: Every search key appears in a leaf; internal nodes only route; leaves are linked sequentially.
5. **Digital Logic**:
   - **Race-around condition** occurs in level-triggered **JK flip-flop** when $J=K=1$ and clock pulse width $t_{pw} > t_{pd,FF}$. Fixed by Master–Slave or edge-triggered FFs.
   - **Look-ahead carry** reduces carry delay to $O(1)$ gate levels at the cost of $O(n^2)$ fan-in/gates.
