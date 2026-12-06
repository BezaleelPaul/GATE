# Memory Hierarchy, Interfacing, and Cache Memory

- **Syllabus IDs**: `CS-COA-004`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-012` (Patterson & Hennessy, *Computer Organization and Design*), `SRC-013` (M. Morris Mano, *Computer System Architecture*), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

### A. Syllabus Mapping

- **Official Syllabus Wording**: *"Memory interfacing and hierarchy: performance, cache memory mapping."*
- **Unique Syllabus ID**: `CS-COA-004`
- **Prerequisites**:
  - `CS-DL-003`: Combinational Circuits (decoders, multiplexers, comparators)
  - `CS-COA-001`: Instruction Set and Addressing Modes (byte- vs. word-addressable memory)
- **Related CS Topics**:
  - `CS-OS-005` (Virtual Memory & Page Replacement — TLB, page tables, Belady's anomaly, how Virtual Memory interacts with L1 Cache via VIPT/PIPT)
  - `CS-COA-006` (Pipelining — structural hazards on unified memory, memory stall cycles)

---

### B. Fundamentals

#### 1. The Processor–Memory Speed Gap & Principle of Locality
Modern CPUs execute instructions in fractions of a nanosecond ($\sim 0.3\text{ ns}$ at $3\text{ GHz}$), while off-chip DRAM main memory takes $50\text{–}100\text{ ns}$ (hundreds of CPU cycles) to respond. If the CPU waited on DRAM for every instruction and operand, 99% of its time would be spent stalled!
Why can't we build a 16 GB main memory out of ultra-fast SRAM? Because SRAM (6 transistors/bit) is ~10–20$\times$ more expensive, less dense, and consumes more static power than DRAM (1 transistor + 1 capacitor/bit).

The **Memory Hierarchy** resolves this using the **Principle of Locality**:
- **Temporal Locality**: If a memory location is referenced now, it is likely to be referenced again soon (e.g., loop counters, frequently called functions, stack variables). $\implies$ *Keep recently accessed data in fast cache.*
- **Spatial Locality**: If a memory location is referenced now, nearby memory locations are likely to be referenced soon (e.g., sequential instruction execution, array traversal `A[0], A[1], A[2]...`). $\implies$ *Fetch data in contiguous **blocks (cache lines)** rather than single bytes.*

```
  Faster, Smaller, Costlier/bit
  +---------------------------+
  |     CPU Registers         |  ~0.2-0.5 ns   (< 1 KB)
  +---------------------------+
  |     L1 Cache (SRAM)       |  ~1 ns         (32-64 KB)
  +---------------------------+
  |     L2 / L3 Cache (SRAM)  |  ~3-15 ns      (256 KB - 32 MB)
  +---------------------------+
  |     Main Memory (DRAM)    |  ~50-100 ns    (4-64 GB)
  +---------------------------+
  |     SSD / Disk (Storage)  |  ~us - ms      (TB)
  +---------------------------+
  Slower, Larger, Cheaper/bit
```

#### 2. What Is a Cache?
A **cache** is a small, high-speed SRAM buffer managed **entirely by hardware** (transparent to the programmer) that holds copies of frequently used **blocks** from main memory.
- **Cache Hit**: Requested word is found in the cache.
- **Cache Miss**: Requested word is absent; hardware fetches the entire **block** containing that word from the lower level (L2 or DRAM) into the cache.

---

### C. Complete Conceptual Coverage

#### 1. Memory Interfacing (Building Larger Memory from Smaller Chips)
Suppose we need an $M_{\text{target}} \times W_{\text{target}}$ memory using smaller $M_{\text{chip}} \times W_{\text{chip}}$ RAM chips:
- **Horizontal (Word-Size) Expansion**: Increase data width from $W_{\text{chip}}$ to $W_{\text{target}}$ by placing $N_H = \frac{W_{\text{target}}}{W_{\text{chip}}}$ chips **in parallel** sharing the same address lines and Chip Select ($\overline{\text{CS}}$), each supplying a slice of the data bus.
- **Vertical (Capacity) Expansion**: Increase number of addressable locations from $M_{\text{chip}}$ to $M_{\text{target}}$ by placing $N_V = \frac{M_{\text{target}}}{M_{\text{chip}}}$ banks **in series/banks**. The lower $\log_2 M_{\text{chip}}$ address lines connect to all chips; the upper $\log_2 N_V$ address lines feed a $\log_2 N_V$-to-$N_V$ **decoder** whose outputs drive the $\overline{\text{CS}}$ pin of each bank.
- **Total Chips Required**:
  $$N_{\text{total}} = N_V \times N_H = \left\lceil \frac{M_{\text{target}}}{M_{\text{chip}}} \right\rceil \times \left\lceil \frac{W_{\text{target}}}{W_{\text{chip}}} \right\rceil$$

#### 2. Cache Mapping Techniques
Suppose main memory has physical address width $A$ bits, cache data capacity is $C$ bytes, and block (cache line) size is $B$ bytes.
Total cache lines (blocks): $L = C / B$.

##### A. Direct Mapping ($1$-Way)
- Each main memory block $j$ maps to **exactly one** fixed cache line:
  $$\text{Line Index} = j \bmod L$$
- **Address Split**: `[ Tag | Line Index | Block Offset ]`
  - $\text{Offset} = \log_2 B$ bits
  - $\text{Index} = \log_2 L$ bits
  - $\text{Tag} = A - \text{Index} - \text{Offset}$ bits
- **Hardware**: **1 comparator** (compares stored tag at `cache[Index]` with address `Tag`) + `Valid` bit check.
- **Pros**: Fastest hit time, simplest hardware, lowest tag overhead.
- **Cons**: High **conflict misses** (thrashing) if two active blocks happen to have the same `Index`.

##### B. Fully Associative Mapping ($L$-Way)
- Any main memory block can be placed in **any** cache line.
- **Address Split**: `[ Tag | Block Offset ]` (no Index field! $\text{Tag} = A - \text{Offset}$).
- **Hardware**: **$L$ parallel comparators** (Content-Addressable Memory / CAM) checking all $L$ tags simultaneously.
- **Pros**: Zero conflict misses.
- **Cons**: Prohibitive hardware cost, power, and comparator delay for large caches; requires replacement hardware across all $L$ lines.

##### C. $k$-Way Set-Associative Mapping
- The $L$ cache lines are grouped into $S = L / k$ **sets**, each containing $k$ lines (ways).
- Main memory block $j$ maps to set $j \bmod S$, and can occupy **any** of the $k$ lines inside that set.
- **Address Split**: `[ Tag | Set Index | Block Offset ]`
  - $\text{Offset} = \log_2 B$ bits
  - $\text{Set Index} = \log_2 S = \log_2(L / k)$ bits
  - $\text{Tag} = A - \text{Set Index} - \text{Offset}$ bits
- **Hardware**: Index selects 1 set; **$k$ comparators** check all $k$ tags in that set in parallel, followed by a $k$-to-1 MUX.
- *(Notice: Direct Mapped is $k=1$; Fully Associative is $k=L$ with $S=1$.)*

#### 3. Cache Metadata & Tag Overhead
Every cache line stores not just $B$ bytes of data, but also metadata:
- **Valid bit ($1$ bit)**: Indicates whether the line holds valid data (`0` on cold boot / flush).
- **Tag bits**: Distinguishes which memory block currently occupies the line.
- **Dirty / Modified bit ($1$ bit)**: Present **only in Write-Back** caches; `1` if the line has been modified and differs from main memory.
- **Replacement bits**: E.g., $\lceil \log_2 k \rceil$ bits per line for FIFO/LRU tracking (or $\log_2(k!)$ bits per set for exact LRU).

#### 4. Replacement Policies (for Associative Caches on Miss in Full Set)
- **LRU (Least Recently Used)**: Evicts the block not accessed for the longest time. Exploits temporal locality well.
- **FIFO (First-In, First-Out)**: Evicts the oldest loaded block regardless of recent hits.
- **Random**: Evicts a pseudo-random way; simple hardware, avoids pathological worst-case thrashing.
- **Optimal (Belady's MIN)**: Evicts the block not needed for the longest time in the future (theoretical benchmark).
- *Note*: Direct-mapped caches have **no replacement policy** (there is only 1 slot per index!).

#### 5. Write Policies
- **On a Write Hit**:
  1. **Write-Through**: Writes to **both** the cache and main memory immediately. Simple, memory is always consistent (no dirty bit needed), but generates heavy memory write traffic (often mitigated by a **Write Buffer**).
  2. **Write-Back**: Writes **only** to the cache and sets `Dirty = 1`. Main memory is updated only when the dirty line is **evicted**. Faster for repeated writes to the same block, but requires a dirty bit and eviction write-back penalty.
- **On a Write Miss**:
  1. **Write-Allocate (Fetch-on-Write)**: Loads the missed block into the cache first, then performs the write (standard pairing with **Write-Back**).
  2. **No-Write-Allocate (Write-Around)**: Writes directly to main memory without loading the block into cache (standard pairing with **Write-Through**).

#### 6. The 3 C's of Cache Misses
1. **Compulsory (Cold) Misses**: First-ever access to a block; unavoidable regardless of cache size/associativity. (Reduced by *larger block size*, up to a point.)
2. **Capacity Misses**: Cache cannot hold all blocks needed by the working set, so blocks are evicted and later re-fetched. (Reduced by *larger cache size*.)
3. **Conflict (Collision) Misses**: Occur in direct-mapped or set-associative caches when multiple blocks compete for the same set even though space is available elsewhere. (Reduced by *higher associativity*; $0$ in fully associative.)

---

### D. Mathematical Treatment

#### 1. Bit-Field & Tag Memory Formulas
Given Physical Address $= A$ bits, Cache Data Size $= C$ bytes, Block Size $= B$ bytes, Associativity $= k$:
- Number of lines: $L = \frac{C}{B}$
- Number of sets: $S = \frac{L}{k} = \frac{C}{k \cdot B}$
- $\text{Offset bits} = \log_2 B$
- $\text{Set Index bits} = \log_2 S = \log_2 C - \log_2 B - \log_2 k$
- $\text{Tag bits per line} = A - \log_2 S - \log_2 B = A - \log_2\left(\frac{C}{k}\right)$
  *(Key insight: Doubling associativity $k \to 2k$ for fixed $C$ reduces Index by 1 bit and **increases Tag by 1 bit**!)*
- **Total Tag/Metadata Directory Size (bits)**:
  $$\text{Meta Bits} = L \times (\text{Tag} + \text{Valid} + \text{Dirty} + \text{Repl})$$
- **Total Cache SRAM Size (bits)** $= \text{Meta Bits} + (C \times 8)$.

#### 2. Average Memory Access Time (AMAT)
Let $h$ be the hit rate, $m = 1 - h$ be the miss rate, $t_c$ be the cache access time, and $t_m$ be the main memory access time.

**Case 1: Hierarchical (Serial) Lookup** — CPU checks cache first; *only* on a miss does it start accessing main memory (so miss penalty $= t_m$, total time on miss $= t_c + t_m$):
$$\text{AMAT}_{\text{hier}} = h \cdot t_c + (1 - h)(t_c + t_m) = t_c + (1 - h) t_m$$

**Case 2: Simultaneous (Parallel) Lookup** — CPU initiates cache and main memory lookups at the *same* time; if cache hits, memory request is aborted (total time on miss $= t_m$, assuming $t_m > t_c$):
$$\text{AMAT}_{\text{simul}} = h \cdot t_c + (1 - h) t_m$$
*(Note: $\text{AMAT}_{\text{hier}} - \text{AMAT}_{\text{simul}} = (1 - h) t_c$. Always read the problem carefully to see if "miss penalty" already excludes $t_c$ or if lookup is simultaneous vs. hierarchical!)*

**Case 3: Two-Level Hierarchical Cache ($L_1$ and $L_2$)**
Let $t_1, t_2, t_m$ be access times of $L_1, L_2$, and Main Memory.
Let $m_1 = 1 - h_1$ be $L_1$ miss rate, and $m_2 = 1 - h_2$ be $L_2$'s **local** miss rate (fraction of $L_1$ misses that also miss in $L_2$):
$$\text{AMAT} = t_1 + m_1 \cdot (t_2 + m_2 \cdot t_m)$$
- **Global Miss Rate of $L_2$**: $m_{\text{global}, 2} = m_1 \times m_2$ (fraction of *all* CPU memory accesses that reach main memory).

#### 3. CPU Performance with Cache Stalls
$$\text{CPI}_{\text{effective}} = \text{CPI}_{\text{base}} + (\text{Memory Accesses per Instruction}) \times \text{Miss Rate} \times \text{Miss Penalty (cycles)}$$
*(If instruction fetch misses are separate from data misses, sum both: $\text{CPI}_{\text{eff}} = \text{CPI}_{\text{base}} + m_I \cdot P_I + f_{\text{mem}} \cdot m_D \cdot P_D$.)*

---

### E. Worked Examples

#### Example 1 (Beginner): Chip Expansion for Memory Interfacing
**Problem**: How many $8\text{K} \times 4$ RAM chips are needed to build a $64\text{K} \times 16$ memory system, and what size decoder is required?

**Solution**:
1. Vertical (word count) expansion: $N_V = \frac{64\text{K}}{8\text{K}} = 8$ banks.
2. Horizontal (word width) expansion: $N_H = \frac{16}{4} = 4$ chips per bank.
3. Total chips $= 8 \times 4 = \mathbf{32}$ chips.
4. Decoder size: To select 1 of 8 banks, a **$3\text{-to-}8$ decoder** is required (using the top 3 address lines $A_{15}A_{14}A_{13}$, while $A_{12}\dots A_0$ connect to all 32 chips).

---

#### Example 2 (Intermediate): Direct-Mapped vs. 4-Way Set-Associative Tag Overhead
**Problem**: A CPU has a 32-bit physical address and a 64 KB byte-addressable cache with 64-byte blocks. Each cache line has 1 Valid bit and 1 Dirty bit. Compute the Tag bits and total Metadata Memory (in bytes) for:
(a) Direct-Mapped
(b) 4-Way Set-Associative (with 2 LRU bits per line)

**Solution**:
- $C = 64\text{ KB} = 2^{16}\text{ B}$, $B = 64\text{ B} = 2^6\text{ B} \implies L = 2^{16}/2^6 = 1024$ lines.
- Offset bits $= \log_2 64 = 6$ bits.
- **(a) Direct-Mapped ($k=1$)**:
  - $S = 1024 = 2^{10} \implies \text{Index} = 10$ bits.
  - $\text{Tag} = 32 - 10 - 6 = \mathbf{16\text{ bits}}$.
  - Metadata per line $= 16 + 1 + 1 = 18$ bits.
  - Total Metadata $= 1024 \times 18\text{ bits} = \frac{18432}{8} = \mathbf{2304\text{ bytes}}$.
- **(b) 4-Way Set-Associative ($k=4$)**:
  - $S = 1024 / 4 = 256 = 2^8 \implies \text{Set Index} = 8$ bits.
  - $\text{Tag} = 32 - 8 - 6 = \mathbf{18\text{ bits}}$.
  - Metadata per line $= 18 + 1 + 1 + 2 = 22$ bits.
  - Total Metadata $= 1024 \times 22\text{ bits} = \frac{22528}{8} = \mathbf{2816\text{ bytes}}$.

---

#### Example 3 (GATE-Level): Multi-Level Cache AMAT
**Problem**: A system has a 2-level hierarchical cache. $L_1$ has hit time $1\text{ ns}$ and miss rate $10\%$. $L_2$ has hit time $10\text{ ns}$ and **local** miss rate $20\%$. Main memory access time is $100\text{ ns}$. Find the AMAT and the global miss rate of $L_2$.

**Solution**:
1. Global miss rate of $L_2 = m_1 \times m_2 = 0.10 \times 0.20 = 0.02 = \mathbf{2\%}$.
2. $\text{AMAT} = t_1 + m_1 \cdot (t_2 + m_2 \cdot t_m) = 1 + 0.10 \cdot (10 + 0.20 \times 100) = 1 + 0.10 \cdot (10 + 20) = 1 + 3.0 = \mathbf{4.0\text{ ns}}$.

---

#### Example 4 (Tricky): Conflict Thrashing in Array Accesses
**Problem**: Consider a 64-byte cache with 16-byte blocks (4 lines total, holding 4 `int`s per block since `sizeof(int) = 4`). Two 16-element `int` arrays `A` (at `0x0000`) and `B` (at `0x0040`, which is 64 bytes after `A`) are accessed in a loop:
```c
for (int i = 0; i < 16; i++)
    sum += A[i] + B[i];
```
Assume the cache starts empty, and `sum` and `i` are in CPU registers. Compare the hit rate under:
(a) Direct-Mapped cache
(b) 2-Way Set-Associative cache (with LRU)

**Solution**:
- Notice that `A` occupies `0x0000..0x003F` (4 blocks: `A[0..3]`, `A[4..7]`, `A[8..11]`, `A[12..15]`) and `B` occupies `0x0040..0x007F` (4 blocks: `B[0..3]`, ..., `B[12..15]`).
- Because `B` starts exactly 64 bytes (1 full cache size!) after `A`, `A[i]` and `B[i]` always map to the **exact same cache line/set**!
- **(a) Direct-Mapped ($L=4$, $S=4$)**:
  - `i=0`: `A[0]` misses (loads `A[0..3]` into Line 0). Then `B[0]` misses and **evicts `A[0..3]`** from Line 0!
  - `i=1`: `A[1]` misses (evicts `B[0..3]`), then `B[1]` misses (evicts `A[1..3]`).
  - Every single access is a conflict miss! **0 hits out of 32 accesses $\implies 0\%$ hit rate.**
- **(b) 2-Way Set-Associative ($L=4$, $S=2$ sets, 2 ways/set)**:
  - Each set has 2 slots!
  - `i=0`: `A[0]` misses (Set 0, Way 0), `B[0]` misses (Set 0, Way 1). Both stay!
  - `i=1, 2, 3`: `A[1], B[1], A[2], B[2], A[3], B[3]` all **HIT** (6 hits).
  - The same pattern repeats for each group of 4 elements (`i=4..7`, `8..11`, `12..15`): 2 misses + 6 hits per 8 accesses.
  - Total: 8 misses, 24 hits out of 32 accesses $\implies \frac{24}{32} = \mathbf{75\%}$ hit rate!

---

### F. GATE Problem-Solving Strategies

1. **Always Check Simultaneous vs. Hierarchical**:
   - *"Cache and main memory are accessed simultaneously"* $\implies \text{AMAT} = h t_c + (1-h) t_m$.
   - *"On a miss, main memory is accessed"* / *"Miss penalty is $P$"* $\implies \text{AMAT} = t_c + (1-h) P$.
2. **Watch Out for "Tag Memory" vs. "Total Cache Size"**:
   - "Cache size is 32 KB" **always** refers to the **data capacity** $C$, *excluding* tag, valid, and dirty bits!
   - If asked for "Total SRAM bits" or "Tag directory size", explicitly add Tag + Valid + Dirty (+ LRU if specified).
3. **Byte-Addressable vs. Word-Addressable Offset**:
   - If memory is word-addressable (e.g., 32-bit words) and block size is 16 words, then $\text{Offset} = \log_2 16 = 4$ bits (NOT $\log_2 64 = 6$!).
4. **Write-Back Dirty Eviction Trap**:
   - In a Write-Back cache, a miss that evicts a **dirty** line requires *two* memory block transfers (write back dirty block + fetch new block).

---

### G. Practice (ORIGINAL PRACTICE)

#### Q1 (ORIGINAL PRACTICE — MCQ, 1 Mark)
Which of the following pairs of cache write policies is most commonly used together to minimize main memory traffic on repeated writes to the same block?
(A) Write-Through with Write-Allocate
(B) Write-Through with No-Write-Allocate
(C) Write-Back with Write-Allocate
(D) Write-Back with No-Write-Allocate

#### Q2 (ORIGINAL PRACTICE — NAT, 2 Marks)
A computer uses a 40-bit physical address and a 128 KB, 8-way set-associative cache with 128-byte blocks. Ignoring Valid, Dirty, and replacement bits, what is the total size (in **bytes**) of the Tag memory across all cache lines?

#### Q3 (ORIGINAL PRACTICE — MSQ, 2 Marks)
Consider keeping the total data capacity $C$ and block size $B$ of a cache fixed, while increasing the associativity from Direct-Mapped ($k=1$) to 4-Way Set-Associative ($k=4$). Which of the following changes occur?
(A) The number of sets $S$ decreases by a factor of 4.
(B) The Set Index field shrinks by 2 bits.
(C) The Tag field grows by 2 bits.
(D) The Block Offset field grows by 2 bits.

#### Q4 (ORIGINAL PRACTICE — MCQ, 2 Marks)
A 1-level cache has an access time of $2\text{ ns}$ and a hit rate of $90\%$. Main memory access time is $50\text{ ns}$. What is the difference (in ns) between the **Hierarchical** AMAT and the **Simultaneous** AMAT?
(A) $0.0\text{ ns}$
(B) $0.2\text{ ns}$
(C) $1.8\text{ ns}$
(D) $2.0\text{ ns}$

#### Q5 (ORIGINAL PRACTICE — NAT, 2 Marks)
A processor has a base CPI of $1.5$ (assuming all memory accesses hit in cache). $30\%$ of all instructions are loads or stores (so data memory is accessed $0.30$ times per instruction, while instruction cache has $100\%$ hit rate). If the data cache has a miss rate of $5\%$ and a miss penalty of $40$ cycles, what is the **effective CPI** of the processor?

#### Q6 (ORIGINAL PRACTICE — MCQ, 2 Marks)
A direct-mapped cache has 8 lines (Line 0 to Line 7), initially empty. The CPU requests the following sequence of main memory **block** addresses:
`0, 8, 1, 9, 0, 8, 2, 10, 10, 1`
How many **hits** occur?
(A) 1
(B) 2
(C) 3
(D) 4

---

#### Solutions & Distractor Analysis (Section G)

1. **Answer: (C)**
   - **Explanation**: Write-Back keeps writes in the cache (setting `Dirty=1`), and Write-Allocate brings a missed block into cache so subsequent writes to that block also hit in cache without touching DRAM.
   - **Distractors**: (B) Write-Through + No-Write-Allocate sends *every* write to main memory.

2. **Answer: `3328`**
   - **Derivation**:
     - $C = 128\text{ KB} = 2^{17}\text{ B}$, $B = 128\text{ B} = 2^7\text{ B} \implies L = 2^{10} = 1024$ lines.
     - $S = 1024 / 8 = 128 = 2^7 \implies \text{Index} = 7$ bits, $\text{Offset} = 7$ bits.
     - $\text{Tag} = 40 - 7 - 7 = 26$ bits per line.
     - Total Tag bits $= 1024 \times 26 = 26624$ bits $= \frac{26624}{8} = \mathbf{3328\text{ bytes}}$.

3. **Answer: (A), (B), (C)**
   - **(A) TRUE**: $S = L / k$, so $k \to 4k \implies S \to S/4$.
   - **(B) TRUE**: $\log_2(S/4) = \log_2 S - 2$.
   - **(C) TRUE**: Since $A$ and Offset are unchanged, shrinking Index by 2 bits forces Tag to grow by 2 bits.
   - **(D) FALSE**: Block Offset depends only on $B$, which is fixed.

4. **Answer: (B) 0.2 ns**
   - **Derivation**:
     - $\text{AMAT}_{\text{hier}} = 2 + 0.10 \times 50 = 7.0\text{ ns}$.
     - $\text{AMAT}_{\text{simul}} = 0.90 \times 2 + 0.10 \times 50 = 1.8 + 5.0 = 6.8\text{ ns}$.
     - Difference $= 7.0 - 6.8 = \mathbf{0.2\text{ ns}}$ ($= (1-h) t_c = 0.10 \times 2$).

5. **Answer: `2.1`**
   - **Derivation**:
     - $\text{CPI}_{\text{eff}} = 1.5 + 0.30 \times 0.05 \times 40 = 1.5 + 0.6 = \mathbf{2.1}$.

6. **Answer: (A) 1**
   - **Trace** (`Line = Block mod 8`):
     - `0` $\to$ Line 0 (Miss, `[0]`)
     - `8` $\to$ Line 0 (Miss, evicts `0`, `[8]`)
     - `1` $\to$ Line 1 (Miss, `[1]`)
     - `9` $\to$ Line 1 (Miss, evicts `1`, `[9]`)
     - `0` $\to$ Line 0 (Miss, evicts `8`, `[0]`)
     - `8` $\to$ Line 0 (Miss, evicts `0`, `[8]`)
     - `2` $\to$ Line 2 (Miss, `[2]`)
     - `10` $\to$ Line 2 (Miss, evicts `2`, `[10]`)
     - `10` $\to$ Line 2 (**Hit**, `[10]`)
     - `1` $\to$ Line 1 (Miss, evicts `9`, `[1]`)
   - Total hits $= \mathbf{1}$.

---

### H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q53` | CS 2024 | MSQ (2M) | Write-Back vs Write-Through Cache Policies | `B;C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q54` | CS 2024 | NAT (2M) | Hard Disk Geometry & Cylinder Count | `4096 to 4096` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q56` | CS 2024 | NAT (2M) | Cache Miss Penalty & CPI Speedup | `3.00 to 3.00` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q36` | CS 2025 | MCQ (2M) | Direct-Mapped Cache Tag Memory Size | `A` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q38` | CS 2026 | MCQ (2M) | Direct-Mapped vs K-Way Set-Associative Cache Tag Length | `A` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q54` | CS 2026 | MSQ (2M) | TLB, Page Table, and Physical-Address Cache Events | `B;C` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2022-COA` | CS 2022 | MSQ (2M) | Write-Back vs Write-Through Cache Policies | `A;B;D` | `PYQ_DATABASE/CS/CS_LANDMARK_2020_2022.md` |

### I. Final Revision

#### One-Page Summary
- **Memory Expansion**: $N = \lceil M_{\text{target}}/M_{\text{chip}} \rceil \times \lceil W_{\text{target}}/W_{\text{chip}} \rceil$.
- **Address Split**: `[ Tag | Set Index | Block Offset ]`
  - $\text{Offset} = \log_2 B$, $\text{Index} = \log_2(C / (kB))$, $\text{Tag} = A - \text{Index} - \text{Offset}$.
- **AMAT**:
  - Hierarchical: $t_c + (1-h) t_m$
  - Simultaneous: $h t_c + (1-h) t_m$
  - 2-Level: $t_1 + m_1 (t_2 + m_2 t_m)$
- **Write Policies**: Write-Back + Write-Allocate (uses Dirty bit, minimizes DRAM writes); Write-Through + No-Write-Allocate (simple consistency).
- **3 C's**: Compulsory (first access), Capacity (cache too small), Conflict (same set collision).

#### Quick Recall Questions
1. *How many comparators does a 16 KB, 4-way set-associative cache need?* $\to$ **4** comparators.
2. *Which miss type is completely eliminated in a fully associative cache?* $\to$ **Conflict** misses.
3. *Why does a Write-Through cache not need a Dirty bit?* $\to$ Main memory is always up to date with the cache.
4. *If $k$ doubles while $C$ and $B$ stay constant, what happens to the Tag width?* $\to$ Increases by **1 bit**.

---

### J. Mastery Test

- **Time Limit**: 15 Minutes | **Total Marks**: 10 Marks
- **Marking Scheme**: Q1–Q2 (1 mark, `-1/3` wrong MCQ); Q3–Q6 (2 marks, `-2/3` wrong MCQ, `0` MSQ/NAT).
- **Mastery Criteria**: Score **$\ge 8 / 10$ (80%)** without notes.

#### Questions
1. **[1 Mark, MCQ]** Which principle justifies fetching an entire 64-byte block into the cache on a single 4-byte miss?
   (A) Temporal Locality
   (B) Spatial Locality
   (C) Belady's Principle
   (D) Write-Through Consistency

2. **[1 Mark, MCQ]** A 2-level cache has $L_1$ miss rate $8\%$ and $L_2$ local miss rate $25\%$. What is the **global** miss rate of $L_2$?
   (A) $2\%$
   (B) $4\%$
   (C) $17\%$
   (D) $33\%$

3. **[2 Marks, NAT]** How many $16\text{K} \times 8$ RAM chips are required to construct a $128\text{K} \times 32$ main memory?

4. **[2 Marks, NAT]** A 32-bit byte-addressable CPU has a 32 KB direct-mapped cache with 32-byte blocks. Each line has 1 Valid bit and 1 Dirty bit. What is the total size (in **bytes**) of the metadata (Tag + Valid + Dirty) storage?

5. **[2 Marks, MSQ]** Which of the following statements about cache memory is/are **TRUE**?
   (A) Increasing block size $B$ (for fixed cache size $C$) always decreases the miss rate.
   (B) A direct-mapped cache has no replacement policy.
   (C) In a hierarchical 1-level cache, $\text{AMAT} = t_c + (1 - h) t_m$.
   (D) Compulsory misses can be reduced by increasing cache associativity $k$.

6. **[2 Marks, NAT]** A 2-way set-associative cache has 2 sets (Set 0 and Set 1) and uses **LRU** replacement. Starting from an empty cache, the CPU accesses block addresses: `0, 2, 4, 0, 2, 1, 3, 1`. How many **hits** occur?

---

#### Mastery Test Answer Key & Solutions
1. **Answer: (B)** — Spatial locality states that nearby addresses are likely to be accessed soon.
2. **Answer: (A)** — $m_{\text{global}, 2} = 0.08 \times 0.25 = 0.02 = \mathbf{2\%}$.
3. **Answer: `32`** — $(128\text{K}/16\text{K}) \times (32/8) = 8 \times 4 = \mathbf{32}$.
4. **Answer: `2432`** —
   - $L = 32\text{ KB}/32\text{ B} = 1024$ lines.
   - $\text{Offset} = 5$, $\text{Index} = 10$, $\text{Tag} = 32 - 10 - 5 = 17$ bits.
   - Metadata per line $= 17 + 1 + 1 = 19$ bits. Total $= 1024 \times 19 / 8 = 128 \times 19 = \mathbf{2432}$ bytes.
5. **Answer: (B), (C)** — (A) is false (too-large $B$ increases conflict misses and miss penalty); (D) is false (compulsory misses are independent of $k$).
6. **Answer: `1`** —
   - Even blocks (`0, 2, 4`) map to **Set 0** (`mod 2 = 0`); odd blocks (`1, 3`) map to **Set 1** (`mod 2 = 1`).
   - `0` (S0 Miss: `[0]`)
   - `2` (S0 Miss: `[0, 2]`)
   - `4` (S0 Miss, evicts LRU `0`: `[2, 4]`)
   - `0` (S0 Miss, evicts LRU `2`: `[4, 0]`)
   - `2` (S0 Miss, evicts LRU `4`: `[0, 2]`)
   - `1` (S1 Miss: `[1]`)
   - `3` (S1 Miss: `[1, 3]`)
   - `1` (S1 **Hit**!)
   - Total hits $= \mathbf{1}$.
