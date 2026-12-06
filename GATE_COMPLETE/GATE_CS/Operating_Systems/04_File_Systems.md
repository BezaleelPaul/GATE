# 04. File Systems and Disk Scheduling

- **Syllabus IDs**: `CS-OS-007`
- **Paper(s)**: CS (GATE Computer Science & Information Technology)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-007` (Silberschatz, Galvin, Gagne — *Operating System Concepts*, 10th Ed.), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
From `SRC-001` (Section 8: Operating System):
- **File systems.** *(Also connects with I/O scheduling in `CS-OS-002`.)*

### Unique Syllabus IDs Covered
| Syllabus ID | Topic Title | Focus in This Module |
|---|---|---|
| `CS-OS-007` | File Systems (Allocation Methods, Free Space, Inodes, Disk Scheduling) | File attributes & directories, Contiguous/Linked/FAT/Indexed/Unix Inode allocation, max file size & disk access calculations, free-space management (bitmaps, linked lists), disk geometry & scheduling (FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK) |

### Prerequisites
- **`CS-OS-001`**: System calls (`open`, `read`, `write`, `lseek`, `close`).
- **`CS-COA-004` / Storage Basics**: Disk tracks, sectors, platters, seek time, rotational latency, transfer time.

### Related CS/DA Topics
- **CS-only**: File allocation, Unix inodes, and disk scheduling are core **GATE CS** topics.
- **Databases (`CS-DB`)**: File organization, B+ tree indexing, and block I/O cost models share the same disk-block abstraction.

---

## B. Fundamentals

### 1. What is a File System?
Raw storage (HDD/SSD) is just a giant 1D array of fixed-size **blocks** (typically 512 B to 4 KB). A **File System** provides two abstractions over raw blocks:
1. **Files**: Named, persistent collections of bytes (logical view) mapped to physical disk blocks.
2. **Directories**: Hierarchical mappings from human-readable **file names** to internal file identifiers (**inode numbers**).

### 2. Hard Links vs. Soft (Symbolic) Links
- **Hard Link**: Another directory entry pointing to the **exact same inode number**. The OS maintains a **link count** in the inode; the file's data blocks are freed only when the link count drops to `0` and no process has the file open. Cannot span different file systems or link directories (to avoid cycles).
- **Soft (Symbolic) Link**: A special small file whose data is the **path string** of the target file. Has its own inode. If the target is deleted, the symlink becomes a **dangling link**. Can cross file systems and link directories.

### 3. Disk Structure & Access Time
A traditional Magnetic Hard Disk Drive (HDD) consists of rotating **platters** divided into concentric **tracks** (aligned vertically across platters as **cylinders**), and each track is divided into **sectors**.
The time to read/write a disk block has three components:
1. **Seek Time ($T_s$)**: Time to move the disk arm to the target **cylinder/track** (dominant mechanical cost!).
2. **Rotational Latency ($T_r$)**: Time for the target sector to rotate under the read/write head. Average rotational latency $= \frac{1}{2} \times \text{Time for 1 full rotation}$.
3. **Transfer Time ($T_t$)**: Time to actually read/write the bytes once positioned ($= \frac{\text{Bytes}}{\text{Transfer Rate}}$).

---

## C. Complete Conceptual Coverage

### 1. File Allocation Methods
How does the OS track which disk blocks belong to a file?

#### A. Contiguous Allocation
Each file occupies a **single contiguous run** of disk blocks: directory stores `(start_block, length)`.
- **Pros**: Blazingly fast **sequential** and **direct (random)** access (`block i = start + i`).
- **Cons**: **External fragmentation**; hard to grow a file without moving it.

#### B. Linked Allocation
Each block contains a **pointer** to the next block in the file: directory stores `(start_block, end_block)`.
- **Pros**: **No external fragmentation**; files can grow dynamically anywhere.
- **Cons**: **No direct (random) access**—reaching block $i$ requires traversing $i$ blocks sequentially! Pointer overhead per block; reliability risk if one pointer corrupts.
- **FAT (File Allocation Table) Variant**: Moves all `next` pointers out of data blocks into a single cached table in RAM, enabling fast random access!

#### C. Indexed Allocation
Each file has an **Index Block** containing an array of pointers to all its data blocks.
- **Pros**: Supports **direct (random) access** without external fragmentation.
- **Cons**: Overhead of an entire index block even for tiny 1-byte files; a single index block limits maximum file size (solved by *linked index blocks*, *multilevel index*, or *Unix Inodes*).

#### D. Unix Inode (Combined / Hybrid Indexed Allocation)
Used in ext2/ext3/ext4 and classic Unix. An **Inode (Index Node)** stores file metadata (size, permissions, timestamps, link count) plus a fixed number of block pointers:
- **Direct pointers** (e.g., 12): Point directly to data blocks (fast for small files!).
- **Single Indirect pointer** (1): Points to an index block of block pointers.
- **Double Indirect pointer** (1): Points to a block of pointers to single-indirect blocks.
- **Triple Indirect pointer** (1): Points to a 3-level tree of index blocks.

### 2. Free-Space Management
1. **Bit Vector (Bitmap)**: 1 bit per disk block (`1` = free, `0` = allocated, or vice versa). Easy to find contiguous free blocks; must be kept in RAM for speed.
2. **Linked Free List**: Free blocks are linked together; head pointer stored on disk. Zero extra RAM, but slow to find contiguous blocks.
3. **Grouping / Counting**: Store addresses of $n$ free blocks in the first free block, or store `(first_free_block, count)` pairs.

### 3. Disk Scheduling Algorithms
To minimize **total seek distance** (head movement) for a queue of cylinder requests:
1. **FCFS**: Serves requests in arrival order. Fair, no starvation, but poor seek performance.
2. **SSTF (Shortest Seek Time First)**: Always picks the request closest to the current head position. Low seek distance, but can cause **starvation** of distant cylinders.
3. **SCAN (Elevator Algorithm)**: Head sweeps from one end of the disk to the **very end cylinder** (e.g., `0` or `max_cyl`), servicing all requests in its path, then reverses direction.
4. **C-SCAN (Circular SCAN)**: Head sweeps in **one direction only** (e.g., toward `max_cyl`). Upon reaching the end, it jumps back to `0` (counting the return sweep in total head movement!) without servicing requests on the return trip. Provides more **uniform wait time**.
5. **LOOK & C-LOOK**: Like SCAN and C-SCAN, **except** the head reverses (or jumps) immediately after the **last request** in that direction, without needlessly traveling all the way to `0` or `max_cyl`.

---

## D. Mathematical Treatment

### 1. Unix Inode Maximum File Size
Let:
- $B$ = Disk block size (in bytes)
- $P$ = Size of one block pointer (in bytes)
- $k = \lfloor B / P \rfloor$ = Number of pointers that fit in **one** index block
- $N_d$ = Number of direct pointers, $N_s$ = single indirect, $N_{\text{dbl}}$ = double indirect, $N_{\text{trp}}$ = triple indirect

Then the maximum number of **data blocks** a file can address is:
$$\text{Max Data Blocks} = N_d + N_s \cdot k + N_{\text{dbl}} \cdot k^2 + N_{\text{trp}} \cdot k^3$$
$$\text{Max File Size (bytes)} = \text{Max Data Blocks} \times B$$
*(Note: If the disk itself has only $2^a$ blocks, the file size is also capped by the maximum addressable disk capacity, or by the OS's file-size field bit-width.)*

### 2. Bitmap Size
For a disk of total capacity $D$ bytes and block size $B$ bytes:
- Total blocks $= \frac{D}{B}$
- Bitmap size $= \frac{D}{B}$ **bits** $= \frac{D}{8B}$ **bytes**.

### 3. Disk I/O Time & Rotational Latency
If a disk spins at $R$ **RPM** (revolutions per minute):
- Time for 1 full revolution $= \frac{60}{R}\text{ seconds} = \frac{60{,}000}{R}\text{ ms}$
- **Average rotational latency** $= \frac{1}{2} \times \frac{60{,}000}{R}\text{ ms}$

---

## E. Worked Examples

### Example 1 (Beginner): Free-Space Bitmap Size
**Problem:** A **64 GB** disk uses a **4 KB** block size. How much space (in MB) is required to store the free-space **bitmap**?
**Solution:**
- Total blocks $= \frac{64\text{ GB}}{4\text{ KB}} = \frac{2^{36}}{2^{12}} = 2^{24}$ blocks.
- Bitmap size $= 2^{24}\text{ bits} = \frac{2^{24}}{2^3}\text{ bytes} = 2^{21}\text{ bytes} = \mathbf{2\text{ MB}}$.

---

### Example 2 (Intermediate): Unix Inode Max File Size
**Problem:** A Unix-like file system uses **4 KB** blocks and **4-byte** block pointers. Each inode has **12 direct**, **1 single indirect**, **1 double indirect**, and **1 triple indirect** pointer. What is the maximum file size (in TB, approx.)?

**Solution:**
- Pointers per index block: $k = \frac{4096}{4} = 1024 = 2^{10}$.
- Max data blocks:
  $$12 + 1024 + 1024^2 + 1024^3 = 12 + 2^{10} + 2^{20} + 2^{30} = 1{,}074{,}791{,}436\text{ blocks}$$
- Max file size:
  $$1{,}074{,}791{,}436 \times 4096\text{ B} \approx 2^{30} \times 2^{12}\text{ B} = 2^{42}\text{ B} = 4\text{ TB}\quad (\text{exact: } \mathbf{4.0039\text{ TB}})$$

---

### Example 3 (GATE-Level): Disk Scheduling Comparison
**Problem:** A disk has 200 cylinders (`0` to `199`). The head is currently at cylinder **53**, moving **toward 0 (left)** for SCAN, or **toward 199 (right)** for C-SCAN/C-LOOK (as specified). The request queue is:
`98, 183, 37, 122, 14, 124, 65, 67`
Compute total head movement (in cylinders) for **FCFS**, **SSTF**, **SCAN (moving left)**, **C-SCAN (moving right)**, and **C-LOOK (moving right)**.

**Solution:**
1. **FCFS**: `53 -> 98 -> 183 -> 37 -> 122 -> 14 -> 124 -> 65 -> 67`
   $= |98-53| + |183-98| + |37-183| + |122-37| + |14-122| + |124-14| + |65-124| + |67-65|$
   $= 45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = \mathbf{640}$.
2. **SSTF**: `53 -> 65 -> 67 -> 37 -> 14 -> 98 -> 122 -> 124 -> 183`
   $= (65-53) + (67-65) + (67-37) + (37-14) + (98-14) + (122-98) + (124-122) + (183-124)$
   $= 12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = \mathbf{236}$.
3. **SCAN (moving left toward 0)**: `53 -> 37 -> 14 -> 0 -> 65 -> 67 -> 98 -> 122 -> 124 -> 183`
   $= (53 - 0) + (183 - 0) = 53 + 183 = \mathbf{236}$.
4. **C-SCAN (moving right toward 199)**: `53 -> 65 -> 67 -> 98 -> 122 -> 124 -> 183 -> 199 -> 0 -> 14 -> 37`
   $= (199 - 53) + (199 - 0) + (37 - 0) = 146 + 199 + 37 = \mathbf{382}$.
5. **C-LOOK (moving right)**: `53 -> 65 -> 67 -> 98 -> 122 -> 124 -> 183 -> 14 -> 37`
   $= (183 - 53) + (183 - 14) + (37 - 14) = 130 + 169 + 23 = \mathbf{322}$.

---

### Example 4 (Tricky): Disk Block Reads to Access a Byte in an Inode File
**Problem:** Using the inode from Example 2 ($B = 4\text{ KB}$, $k = 1024$, 12 direct, 1 single, 1 double, 1 triple). Suppose the inode is **already in RAM**, and **no index/data blocks are cached**. How many **disk block reads** are needed to read a single byte at file offset `5,000,000`?

**Trace:**
1. Logical block number $= \lfloor 5{,}000{,}000 / 4096 \rfloor = \mathbf{1220}$.
2. Direct blocks cover blocks `0..11` (12 blocks).
3. Single indirect covers blocks `12..(12 + 1024 - 1) = 12..1035`.
4. Block `1220` falls in the **Double Indirect** range (`1036` onward)!
5. To read block `1220`, we must read:
   - Outer double-indirect index block (1 read)
   - Inner single-indirect index block (1 read)
   - Target data block `1220` (1 read)
**Total Disk Block Reads:** **3** (if inode were on disk, it would be $3 + 1 = 4$).

---

## F. GATE Problem-Solving

1. **SCAN/C-SCAN Boundary Trap**:
   - **SCAN** and **C-SCAN** MUST touch the **disk boundary** (`0` or `max_cyl`) even if there is no request there!
   - **LOOK** and **C-LOOK** stop at the **last request** in that direction.
   - In **C-SCAN**, check whether the question says to *include* the return jump (`199 -> 0`) in total head movement (standard GATE/Silberschatz convention: **YES, include it**).
2. **Inode Pointer Math Shortcut**: Keep powers of 2 handy: $k = 2^{10} \implies k^2 = 2^{20}, k^3 = 2^{30}$. In GATE, usually the triple-indirect term $k^3 \cdot B$ dominates and direct/single/double are tiny in comparison—check if the question asks for an *exact* value or *approximate* GB/TB!
3. **File Allocation Access Cost**:
   - **Contiguous**: 1 disk access to read any block $i$.
   - **Linked (on disk)**: $i + 1$ disk accesses to read block $i$.
   - **Indexed (index block on disk)**: 2 disk accesses (1 for index block + 1 for data block).

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Which file allocation method suffers from **external fragmentation** on disk?
- (A) Linked allocation
- (B) Indexed allocation
- (C) Contiguous allocation
- (D) Unix Inode allocation

> **Answer:** **(C)**
> **Explanation:** Contiguous allocation requires finding a single contiguous run of free blocks of length $L$, which leads to external fragmentation as files are created and deleted. Linked, Indexed, and Inode allocations can place blocks anywhere on disk.

---

### Q2. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following statements about **Unix Hard Links** and **Symbolic (Soft) Links** are **TRUE**?
- (A) Deleting the original filename immediately deletes the file's data blocks even if a hard link to it still exists.
- (B) A hard link shares the exact same inode number as the original file.
- (C) A symbolic link has its own inode number, different from the target file.
- (D) Deleting the target file leaves a symbolic link pointing to a non-existent path (dangling link).

> **Answer:** **(B), (C), (D)**
> **Explanation:** (A) is **FALSE**—the file's data blocks are only freed when the inode's link count reaches `0` (and no process holds it open). (B), (C), and (D) are all true.

---

### Q3. [ORIGINAL PRACTICE — NAT, 2 Marks]
A file system uses **1 KB** ($1024\text{ B}$) disk blocks and **4-byte** block pointers. Each inode has **10 direct**, **1 single indirect**, **1 double indirect**, and **1 triple indirect** pointer. What is the **maximum file size in GB** (rounded to 2 decimal places, where $1\text{ GB} = 2^{30}\text{ bytes}$)?

> **Answer:** **16.06**
> **Solution:**
> - Pointers per block: $k = 1024 / 4 = 256 = 2^8$.
> - Total data blocks $= 10 + 256 + 256^2 + 256^3 = 10 + 256 + 65{,}536 + 16{,}777{,}216 = 16{,}843{,}018$.
> - Bytes $= 16{,}843{,}018 \times 1024 = 17{,}247{,}250{,}432\text{ B}$.
> - In GB ($/ 2^{30}$): $\frac{17{,}247{,}250{,}432}{1{,}073{,}741{,}824} \approx \mathbf{16.06\text{ GB}}$.

---

### Q4. [ORIGINAL PRACTICE — NAT, 2 Marks]
A disk has cylinders `0` to `199`. The head is at cylinder **53** and is moving **toward cylinder 199 (right)**. Using the **SCAN** algorithm, what is the total head movement (in cylinders) to service the requests: `98, 183, 37, 122, 14, 124, 65, 67`?

> **Answer:** **331**
> **Solution:**
> - Moving right to `199`: visits `65, 67, 98, 122, 124, 183, 199` $\implies$ distance $= 199 - 53 = 146$.
> - Reversing left: visits `37, 14` $\implies$ distance $= 199 - 14 = 185$.
> - Total head movement $= 146 + 185 = \mathbf{331}$.
> *(Distractor trap: Using LOOK instead of SCAN stops at 183 instead of 199, giving $(183-53) + (183-14) = 130 + 169 = 299$.)*

---

### Q5. [ORIGINAL PRACTICE — NAT, 1 Mark]
A disk rotates at **7200 RPM**. What is its **average rotational latency** (in milliseconds, rounded to 2 decimal places)?

> **Answer:** **4.17**
> **Solution:**
> - Time per revolution $= \frac{60{,}000\text{ ms}}{7200} = 8.3333\text{ ms}$.
> - Average rotational latency $= \frac{8.3333}{2} = \mathbf{4.17\text{ ms}}$.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q54` | CS 2024 | NAT (2M) | Hard Disk Geometry & Cylinder Count | `4096 to 4096` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q51` | CS 2025 | NAT (2M) | Linked File Allocation Internal Fragmentation | `65468 to 65468` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q59` | CS 2026 | NAT (2M) | Hard Disk Seek, Rotational Latency & Transfer Time | `77.3 to 77.3` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Allocation**:
  - Contiguous: Fast random access, external fragmentation.
  - Linked: No external fragmentation, no random access (unless FAT).
  - Indexed / Inode: Fast random access + no external fragmentation.
- **Inode Max Blocks**: $N_d + N_s k + N_{\text{dbl}} k^2 + N_{\text{trp}} k^3$ where $k = \lfloor B / P \rfloor$.
- **Bitmap Size**: $\frac{\text{Disk Size}}{8 \times \text{Block Size}}$ bytes.
- **Disk Scheduling**:
  - **SSTF**: Lowest seek, can starve.
  - **SCAN**: Goes to disk boundary (`0` or `max_cyl`) and reverses.
  - **C-SCAN**: Goes to boundary, jumps to other boundary (1-way service).
  - **LOOK / C-LOOK**: Reverses/jumps at last request (does not hit boundary).

### Quick Recall Questions
1. *Which disk scheduling algorithm gives the most uniform wait time?* **C-SCAN** (or C-LOOK).
2. *If an inode is in memory, how many disk reads are needed to read a block pointed to by a single-indirect pointer?* **2** (1 for the single-indirect block + 1 for the data block).
3. *Does a soft link increment the target file's link count?* **No.**

---

## J. Mastery Test
**Instructions:** 5 questions | **15 minutes** | Total Marks: **8**. Target: **$\ge 6.5 / 8$ ($\ge 80\%$) without notes**.

1. **(1 Mark — MCQ)** In a **Linked Allocation** file system (without FAT), if a file has 100 blocks and the directory entry is already in RAM, how many disk block reads are required to read the **50th block** (1-indexed)?
   - (A) 1
   - (B) 2
   - (C) 50
   - (D) 100
2. **(1 Mark — MCQ)** Which disk scheduling algorithm is equivalent to the **Elevator Algorithm**?
   - (A) SSTF
   - (B) SCAN
   - (C) C-LOOK
   - (D) FCFS
3. **(2 Marks — NAT)** A **128 GB** disk has a block size of **8 KB**. What is the size of the free-space **bitmap** in **MB**?
4. **(2 Marks — MSQ)** Consider a file system with **2 KB** blocks and **8-byte** disk block addresses. An inode has **8 direct** pointers and **1 double indirect** pointer (no single or triple indirect). Which of the following are **TRUE**?
   - (A) Each index block holds 256 pointers.
   - (B) The double indirect pointer alone can address $2^{16}$ data blocks.
   - (C) The maximum file size is $(8 + 2^{16}) \times 2\text{ KB}$.
   - (D) Reading a block addressed by the double indirect pointer (with inode in RAM) takes 3 disk reads.
5. **(2 Marks — NAT)** A disk has 100 cylinders (`0` to `99`). The head is at **40**, moving toward **99**. Requests are `20, 80, 10, 60`. Find the total head movement under **LOOK**.

### Answer Key & Solutions
1. **(C)** Must follow pointers sequentially through blocks $1, 2, \dots, 50$ $\implies$ **50** disk reads.
2. **(B)** SCAN sweeps back and forth like an elevator.
3. **2**: Blocks $= \frac{128\text{ GB}}{8\text{ KB}} = \frac{2^{37}}{2^{13}} = 2^{24}$. Bitmap $= 2^{24}\text{ bits} = 2^{21}\text{ bytes} = \mathbf{2\text{ MB}}$.
4. **(A), (B), (C), (D)**: $k = 2048/8 = 256 = 2^8$ (A). Double indirect $= k^2 = 2^{16}$ blocks (B). Total blocks $= 8 + 2^{16}$ (C). 2 index blocks + 1 data block = 3 reads (D). All 4 are true!
5. **110**: Moving right toward 99, LOOK stops at the last request (`80`), then reverses to the lowest request (`10`):
   `40 -> 60 -> 80 -> 20 -> 10`
   Distance $= (80 - 40) + (80 - 10) = 40 + 70 = \mathbf{110}$.
