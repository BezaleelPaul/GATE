# Standalone Topic Test 01 — CS: Pointers, Recursion & Memory Hierarchy (ORIGINAL PRACTICE)

> **Label:** `ORIGINAL PRACTICE` | **Duration:** 20 Minutes | **Total Marks:** 10 (6 Questions)  
> **Marking Scheme:** Q1–Q2 (1 Mark each; MCQ: $-1/3$, NAT: $0$); Q3–Q6 (2 Marks each; MCQ: $-2/3$, MSQ/NAT: $0$).

---

## Questions

**Q1. [ORIGINAL PRACTICE | NAT | 1 Mark]**  
What is the output printed by the following C code?
```c
#include <stdio.h>
int main() {
    int a[4] = {2, 4, 8, 16};
    int *p = a + 1;
    *p += 3;
    *(p + 1) *= 2;
    printf("%d", a[0] + a[1] + a[2] + a[3]);
    return 0;
}
```

**Q2. [ORIGINAL PRACTICE | NAT | 1 Mark]**  
Consider `int b[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};`. What is the value of `*(*(b + 1) + 2) + **(b + 2)`?

**Q3. [ORIGINAL PRACTICE | NAT | 2 Marks]**  
Consider the C function:
```c
int g(int n) {
    if (n <= 0) return 0;
    return n + g(n - 2);
}
```
What is the return value of `g(7)`?

**Q4. [ORIGINAL PRACTICE | MCQ | 2 Marks]**  
A 32-bit byte-addressable CPU has a $16\text{ KB}$, 4-way set-associative cache with $64$-byte cache lines. Each cache line stores 1 valid bit and 1 dirty bit in addition to its tag. What is the total size (in **bytes**) of the **tag + metadata array** (excluding data)?
- (A) $640$ bytes
- (B) $704$ bytes
- (C) $768$ bytes
- (D) $1408$ bytes

**Q5. [ORIGINAL PRACTICE | MSQ | 2 Marks]**  
A system uses 40-bit virtual addresses and an $8\text{ KB}$ page size. Each page table entry (PTE) is $8$ bytes. Which of the following statements is/are **TRUE**?
- (A) The page offset is $13$ bits and the Virtual Page Number (VPN) is $27$ bits.
- (B) A single-level page table for one process would require $2^{27}$ entries, or $1\text{ GB}$ of memory.
- (C) One $8\text{ KB}$ page can hold $1024$ PTEs (requiring $10$ index bits per level).
- (D) A 3-level page table with a 9-9-9 bit split uses $512$ entries per page table page, leaving half of each page table page unused.

**Q6. [ORIGINAL PRACTICE | MCQ | 2 Marks]**  
In C, if `int x = 10; int *p = &x; int **q = &p;`, which expression is **invalid** (causes a compilation error)?
- (A) `**q`
- (B) `*(*q)`
- (C) `&(*p)`
- (D) `&(&x)`

---

## Answer Key & Solutions

| Q | Type | Marks | Answer |
|---|---|---|---|
| Q1 | NAT | 1 | `41` |
| Q2 | NAT | 1 | `13` |
| Q3 | NAT | 2 | `16` |
| Q4 | MCQ | 2 | `(B)` |
| Q5 | MSQ | 2 | `(A), (B), (C), (D)` |
| Q6 | MCQ | 2 | `(D)` |

- **Q1:** `p` points to `a[1]`. `*p += 3` sets `a[1] = 7`. `*(p+1) *= 2` sets `a[2] = 16`. Sum $= 2 + 7 + 16 + 16 = 41$.
- **Q2:** `*(*(b+1)+2)` $= b[1][2] = 6$; `**(b+2)` $= b[2][0] = 7$. Sum $= 6 + 7 = 13$.
- **Q3:** `g(7) = 7 + g(5) = 7 + 5 + g(3) = 7 + 5 + 3 + g(1) = 7 + 5 + 3 + 1 + g(-1) = 16`.
- **Q4:** Number of lines $= 16\text{ KB} / 64\text{ B} = 256$. Number of sets $= 256 / 4 = 64$ ($6$ index bits). Offset $= 6$ bits. Tag $= 32 - 6 - 6 = 20$ bits. Metadata per line $= 20 + 2 = 22$ bits. Total $= 256 \times 22 = 5632\text{ bits} = 704\text{ bytes}$.
- **Q5:** $8\text{ KB} = 2^{13}\text{ B} \implies 13$-bit offset, $40-13=27$-bit VPN. Single-level PT $= 2^{27} \times 8\text{ B} = 2^{30}\text{ B} = 1\text{ GB}$. Each $8\text{ KB}$ page holds $8192/8 = 1024 = 2^{10}$ PTEs; a 9-bit split uses $2^9 = 512$ entries ($4\text{ KB}$). All 4 options are true.
- **Q6:** `&x` is an rvalue (temporary address), so taking the address of `&x` (`&(&x)`) is illegal in C.
