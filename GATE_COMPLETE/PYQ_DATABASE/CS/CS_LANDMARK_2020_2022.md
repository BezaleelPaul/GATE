# Landmark Earlier GATE CS PYQs (2020–2022)

- **Retrieval Date:** 2026-12-06
- **Verified Questions in This File:** 4

---

## CS-2020-Q54

| Field | Value |
|---|---|
| **Paper / Year / Q.No** | CS / 2020 / 54 |
| **Type / Marks** | NAT / 2 Mark(s) |
| **Syllabus IDs** | `CS-DB-004` |
| **Primary Concept** | B+ Tree Height and Disk Accesses |
| **Secondary Concepts** | Block Size; Fanout; Indexing |
| **Difficulty** | Medium |
| **Answer** | **4 to 4** (`VERIFIED_COMMUNITY_GO`) |
| **Source URL** | https://gateoverflow.in/333177/gate2020-cs-54 |
| **Retrieval Date** | 2026-12-06 |

### Question

Consider a database implemented using a B+ tree for file indexing on a disk drive with a block size of 4 KB. The search key size is 12 bytes, the tree/disk pointer size is 8 bytes, and the database has one million (10^6) records, where each record fits into one disk block. What is the minimum number of disk accesses required to retrieve any record?

### Verified Solution

Order (max children) of internal node p satisfies: p*8 + (p-1)*12 <= 4096 -> 20p <= 4108 -> p = 205.
Wait: leaf node pointer to data record + key = 12 + 8 = 20 bytes, plus 1 block pointer (8 bytes): 20*k + 8 <= 4096 -> k = 204 keys per leaf.
With 10^6 records: min leaves = ceil(10^6 / 204) = 4902 leaves. At height 3 (root -> internal -> leaf -> data), max leaves = 205^2 = 42,025 >= 4902.
Thus tree has 3 levels (root, internal, leaf) + 1 access to the data block = 4 disk accesses.

---

## CS-2021-S1-TOC

| Field | Value |
|---|---|
| **Paper / Year / Q.No** | CS / 2021 / S1-TOC |
| **Type / Marks** | MCQ / 1 Mark(s) |
| **Syllabus IDs** | `CS-TOC-005` |
| **Primary Concept** | Closure Properties of Context-Free Languages |
| **Secondary Concepts** | Regular Intersection; Set Difference |
| **Difficulty** | Easy |
| **Answer** | **C** (`VERIFIED_COMMUNITY_GO`) |
| **Source URL** | https://gateoverflow.in/previous-years |
| **Retrieval Date** | 2026-12-06 |

### Question

Suppose that L1 is a regular language and L2 is a context-free language. Which one of the following languages is NOT necessarily context-free?
(A) L1 intersect L2
(B) L1 . L2
(C) L1 - L2
(D) L1 union L2

### Verified Solution

CFLs are closed under union, concatenation, and intersection with a regular language. However, L1 - L2 = L1 intersect complement(L2). Taking L1 = Sigma* (regular), L1 - L2 = complement(L2), which is not necessarily context-free because CFLs are not closed under complementation. Hence (C).

---

## CS-2021-S1-OS

| Field | Value |
|---|---|
| **Paper / Year / Q.No** | CS / 2021 / S1-OS |
| **Type / Marks** | MSQ / 2 Mark(s) |
| **Syllabus IDs** | `CS-OS-003;CS-OS-004` |
| **Primary Concept** | Counting Semaphore Deadlock and Race Condition |
| **Secondary Concepts** | Non-Atomic Increment; Concurrency |
| **Difficulty** | Medium |
| **Answer** | **A;B;D** (`VERIFIED_COMMUNITY_GO`) |
| **Source URL** | https://gateoverflow.in/previous-years |
| **Retrieval Date** | 2026-12-06 |

### Question

Consider the pseudocode where S is a semaphore initialized to 5 and counter is a shared variable initialized to 0. Assume that counter++ is not atomic:
void parop(void) { wait(S); wait(S); counter++; signal(S); signal(S); }
If five threads execute parop concurrently, which of the following program behavior(s) is/are possible?
(A) The value of counter is 5 after all threads successfully complete.
(B) The value of counter is 1 after all threads successfully complete.
(C) The value of counter is 0 after all threads successfully complete.
(D) There is a deadlock involving all the threads.

### Verified Solution

(A) Sequential execution yields counter = 5. (B) Two threads can enter the critical section simultaneously (since S=5 allows two threads to pass wait(S);wait(S)), and with lost updates all 5 increments can overwrite to 1, but never 0 since at least one write commits. (D) If all 5 threads execute the first wait(S) before any executes the second wait(S), S becomes 0 and all 5 block forever (deadlock).

---

## CS-2022-COA

| Field | Value |
|---|---|
| **Paper / Year / Q.No** | CS / 2022 / COA-CACHE |
| **Type / Marks** | MSQ / 2 Mark(s) |
| **Syllabus IDs** | `CS-COA-004` |
| **Primary Concept** | Write-Back vs Write-Through Cache Policies |
| **Secondary Concepts** | LRU Replacement; Dirty Bit |
| **Difficulty** | Medium |
| **Answer** | **A;B;D** (`VERIFIED_COMMUNITY_GO`) |
| **Source URL** | https://gateoverflow.in/previous-years |
| **Retrieval Date** | 2026-12-06 |

### Question

Let WB and WT be two set-associative cache organizations that use the LRU algorithm for cache block replacement. WB is a write-back cache and WT is a write-through cache. Which of the following statements is/are FALSE?
(A) Each cache block in WB and WT has a dirty bit.
(B) Every write hit in WB leads to a data transfer from cache to main memory.
(C) Eviction of a block from WT will not lead to data transfer from cache to main memory.
(D) A read miss in WB will never lead to eviction of a dirty block from WB.

### Verified Solution

(A) False: WT does not require a dirty bit. (B) False: Write hits in WB only update the cache and set the dirty bit. (C) True: WT already keeps main memory up to date. (D) False: A read miss in a full set in WB can evict the LRU block, which may be dirty.

---
