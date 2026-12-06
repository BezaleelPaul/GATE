# GATE CS Subject Test — Systems & Theory (OS, CN, COA, TOC, CD) [ORIGINAL PRACTICE]

> [!IMPORTANT]
> **ORIGINAL PRACTICE TEST**: All 25 questions below are original GATE-level problems. None are PYQs.

**Duration:** 65 Minutes | **Total Questions:** 25 | **Total Marks:** 40  
**Subject Distribution:** OS (5), CN (5), COA (5), TOC (5), Compiler Design (5)  
**Marking Scheme:**
- **Q1–Q10 (1 Mark each):** MCQ wrong $= -1/3$; MSQ/NAT wrong $= 0$.
- **Q11–Q25 (2 Marks each):** MCQ wrong $= -2/3$; MSQ/NAT wrong $= 0$.

---

## Section A: 1-Mark Questions (Q1–Q10)

**Q1. [OS | NAT | 1 Mark]**  
Four processes arrive with arrival times and CPU burst times as follows: $P_1(0, 7)$, $P_2(2, 4)$, $P_3(4, 1)$, $P_4(5, 4)$. Under **Preemptive Shortest Job First (SRTF)** scheduling, what is the **average waiting time** (in time units, exact decimal)?

**Q2. [OS | MCQ | 1 Mark]**  
Which of the following page replacement algorithms is guaranteed **never** to suffer from Belady's Anomaly?
- (A) FIFO
- (B) Random
- (C) LRU
- (D) Second-Chance (Clock)

**Q3. [CN | NAT | 1 Mark]**  
A Stop-and-Wait ARQ protocol transmits $1000$-byte data frames over a $10\text{ Mbps}$ link with a round-trip propagation delay $\text{RTT} = 3.2\text{ ms}$. Ignoring ACK transmission time and processing delays, what is the **link utilization (efficiency)** as a decimal (e.g., `0.25`)?

**Q4. [CN | MCQ | 1 Mark]**  
In TCP, if the advertised receiver window is `rwnd = 16 KB` and the congestion window is `cwnd = 12 KB`, what is the maximum amount of unacknowledged data the sender is allowed to have in flight?
- (A) $12\text{ KB}$
- (B) $14\text{ KB}$
- (C) $16\text{ KB}$
- (D) $28\text{ KB}$

**Q5. [COA | NAT | 1 Mark]**  
According to Amdahl's Law, if $60\%$ of a program's execution time can be parallelized across $4$ identical cores with zero communication overhead, what is the overall speedup? (Round to **3 decimal places**.)

**Q6. [COA | MCQ | 1 Mark]**  
In a microprogrammed control unit, **horizontal microprogramming** compared to vertical microprogramming generally exhibits:
- (A) Shorter control words and slower execution due to decoding.
- (B) Wider control words, minimal/no decoding, and higher parallelism of micro-operations.
- (C) Fewer control signals per instruction.
- (D) Smaller control store memory footprint.

**Q7. [TOC | MCQ | 1 Mark]**  
Let $L_1$ be a regular language and $L_2$ be a context-free language. Which of the following languages is **NOT necessarily** context-free?
- (A) $L_1 \cup L_2$
- (B) $L_1 \cap L_2$
- (C) $L_2 \setminus L_1$
- (D) $L_1 \setminus L_2$

**Q8. [TOC | NAT | 1 Mark]**  
What is the minimum number of states in a DFA over $\Sigma = \{0, 1\}$ that accepts all binary strings whose value (interpreted in binary, with $\varepsilon$ excluded) is divisible by $5$?

**Q9. [CD | MCQ | 1 Mark]**  
Which compiler phase is primarily responsible for checking whether variables are declared before use and whether operand types match operator signatures?
- (A) Lexical Analysis
- (B) Syntax Analysis
- (C) Semantic Analysis
- (D) Intermediate Code Generation

**Q10. [CD | MCQ | 1 Mark]**  
An expression $x + y$ computed in a basic block is called **common subexpression** if:
- (A) $x + y$ was previously computed and neither $x$ nor $y$ has been redefined since.
- (B) $x$ and $y$ are both loop invariants.
- (C) $x + y$ is dead at the end of the block.
- (D) $x$ and $y$ are both constants.

---

## Section B: 2-Mark Questions (Q11–Q25)

**Q11. [OS | NAT | 2 Marks]**  
A C program executes the following statements starting from a single process:
```c
fork();
fork() && fork();
```
Assuming all `fork()` calls succeed, how many **total processes** (including the original parent process) exist after this code finishes?

**Q12. [OS | NAT | 2 Marks]**  
A Unix-like filesystem uses an inode with $12$ direct block pointers, $1$ single-indirect pointer, and $1$ double-indirect pointer. Each disk block is $4\text{ KB}$ and each block pointer is $4$ bytes. What is the **maximum number of data blocks** a single file can address?

**Q13. [OS | MSQ | 2 Marks]**  
Which of the following statements about deadlocks and synchronization is/are **TRUE**?
- (A) A single-instance-per-resource-type system has a deadlock **if and only if** the Resource Allocation Graph (RAG) contains a cycle.
- (B) Binary semaphores can be used to implement counting semaphores.
- (C) Busy-waiting (spinlocks) is always inferior to blocking locks, even on multiprocessors with ultra-short critical sections.
- (D) Eliminating "Hold and Wait" prevents deadlock, though it may cause starvation and low resource utilization.

**Q14. [CN | MCQ | 2 Marks]**  
A sender transmits the 7-bit dataword `1011001` using CRC with generator polynomial $G(x) = x^3 + x + 1$ (`1011`). What is the 3-bit **CRC remainder** appended to the dataword?
- (A) `010`
- (B) `011`
- (C) `101`
- (D) `110`

**Q15. [CN | NAT | 2 Marks]**  
An IPv4 datagram of total size $4000$ bytes (including a $20$-byte IP header and $3980$-byte payload) must traverse a link with $\text{MTU} = 1500$ bytes. Using maximal fragment sizes (where payload is a multiple of 8 bytes), what is the **Fragment Offset** field value (in 8-byte units) of the **last** fragment?

**Q16. [CN | MSQ | 2 Marks]**  
Which of the following statements regarding routing and transport protocols is/are **TRUE**?
- (A) Distance Vector routing (RIP) can suffer from the count-to-infinity problem on link failures.
- (B) Link State routing (OSPF) uses Dijkstra's shortest-path algorithm locally at each router.
- (C) UDP provides congestion control and guaranteed in-order delivery.
- (D) In Go-Back-N with $k$-bit sequence numbers, the maximum sender window size is $2^k - 1$.

**Q17. [COA | NAT | 2 Marks]**  
A 5-stage pipelined processor has a clock cycle of $1\text{ ns}$. A non-pipelined version of the same processor takes $4.5\text{ ns}$ per instruction. Assuming zero pipeline stalls, what is the speedup of the pipelined processor over the non-pipelined processor for executing $1000$ independent instructions? (Round to **3 decimal places**.)

**Q18. [COA | NAT | 2 Marks]**  
A memory hierarchy has an L1 cache with $1\text{ ns}$ hit time and $5\%$ miss rate, an L2 cache with $10\text{ ns}$ hit time and $20\%$ **local** miss rate, and main memory with $100\text{ ns}$ access time. Compute the **Average Memory Access Time (AMAT)** in nanoseconds (exact decimal).

**Q19. [COA | MSQ | 2 Marks]**  
Which of the following hazards can occur in a classic 5-stage RISC pipeline (`IF, ID, EX, MEM, WB`)?
- (A) RAW (Read-After-Write) data hazard
- (B) Load-use data hazard requiring at least 1 stall cycle even with full forwarding
- (C) Control hazard on conditional branch instructions
- (D) WAW (Write-After-Write) hazard when all instructions write in `WB` in program order

**Q20. [TOC | MSQ | 2 Marks]**  
Which of the following problems is/are **UNDECIDABLE** for arbitrary Turing Machines $M$?
- (A) Whether $M$ accepts the empty string $\varepsilon$.
- (B) Whether $L(M) = \emptyset$.
- (C) Whether $M$ halts on $\varepsilon$ within $100$ steps.
- (D) Whether $L(M)$ is regular.

**Q21. [TOC | MCQ | 2 Marks]**  
Consider the language $L = \{ a^n b^n c^m \mid n, m \ge 1 \} \cup \{ a^m b^n c^n \mid n, m \ge 1 \}$. Which of the following is **TRUE**?
- (A) $L$ is regular.
- (B) $L$ is deterministic context-free (DCFL).
- (C) $L$ is context-free (CFL) and inherently ambiguous.
- (D) $L$ is not context-free.

**Q22. [TOC | NAT | 2 Marks]**  
Consider a Context-Free Grammar in Chomsky Normal Form (CNF) generating a string $w$ of length $|w| = 12$. How many **derivation steps** are required to derive $w$ from the start symbol $S$?

**Q23. [CD | NAT | 2 Marks]**  
For the grammar:
$$S \to A B c$$
$$A \to a \mid \varepsilon$$
$$B \to b \mid \varepsilon$$
How many terminals are in $\text{FIRST}(S)$?

**Q24. [CD | MCQ | 2 Marks]**  
A Three-Address Code (TAC) sequence is:
```
t1 = a + b
t2 = t1 * c
d = t2
e = a + b
```
How many **minimum registers** are needed to evaluate this block if `a, b, c` are live on entry and only `d, e` are live on exit (and common subexpression elimination is applied)?
- (A) $1$
- (B) $2$
- (C) $3$
- (D) $4$

**Q25. [CD | MSQ | 2 Marks]**  
Which of the following statements about LR parsers is/are **TRUE**?
- (A) Every $\text{LL}(1)$ grammar is also $\text{LR}(1)$.
- (B) Every $\text{SLR}(1)$ grammar is also $\text{LALR}(1)$.
- (C) $\text{LR}(1)$ and $\text{LALR}(1)$ parsers always have the exact same number of states for any grammar.
- (D) Shift-reduce parsing can handle left-recursive grammars without infinite recursion.

---
---

## Answer Key & Solutions

| Q | Answer | Q | Answer | Q | Answer |
|---|---|---|---|---|---|
| 1 | `3` (or `3.0`) | 10 | `(A)` | 19 | `(A), (B), (C)` |
| 2 | `(C)` | 11 | `6` | 20 | `(A), (B), (D)` |
| 3 | `0.2` | 12 | `1049612` | 21 | `(C)` |
| 4 | `(A)` | 13 | `(A), (B), (D)` | 22 | `23` |
| 5 | `1.818` | 14 | `(B)` | 23 | `3` |
| 6 | `(B)` | 15 | `370` | 24 | `(C)` |
| 7 | `(D)` | 16 | `(A), (B), (D)` | 25 | `(A), (B), (D)` |
| 8 | `5` | 17 | `4.482` | | |
| 9 | `(C)` | 18 | `2.5` | | |

### Brief Solutions
- **Q1:** Completion times: $P_3=5, P_2=7, P_4=11, P_1=16$. Waiting times $= \text{CT} - \text{AT} - \text{BT}$: $P_1=9, P_2=1, P_3=0, P_4=2$. Avg $= 12/4 = 3.0$.
- **Q2:** LRU is a stack algorithm, hence immune to Belady's anomaly.
- **Q3:** $T_{\text{tx}} = 8000 / 10^7 = 0.8\text{ ms}$. $\eta = 0.8 / (0.8 + 3.2) = 0.2$.
- **Q4:** Effective window $= \min(\text{cwnd}, \text{rwnd}) = \min(12, 16) = 12\text{ KB}$.
- **Q5:** $S = \frac{1}{0.4 + 0.6/4} = \frac{1}{0.55} \approx 1.818$.
- **Q7:** $L_1 \setminus L_2 = L_1 \cap \overline{L_2}$; CFLs are not closed under complementation.
- **Q8:** Remainders modulo $5$ are $\{0, 1, 2, 3, 4\} \implies 5$ states.
- **Q11:** First `fork()` creates 2 processes. Each executes `fork() && fork()`: parent of first `fork` gets non-zero PID so it runs the second `fork` (+1 child), while child of first `fork` gets `0` and short-circuits. Each of the 2 processes becomes 3 $\implies 2 \times 3 = 6$ total processes.
- **Q12:** Pointers per block $= 4096 / 4 = 1024$. Total $= 12 + 1024 + 1024^2 = 1{,}049{,}612$ blocks.
- **Q14:** Dividing `1011001000` by `1011` in $\text{GF}(2)$ yields remainder `011`.
- **Q15:** Max payload per fragment $\le 1480$ (multiple of 8) $= 1480$. Frag 1: 1480B (offset 0); Frag 2: 1480B (offset $1480/8 = 185$); Frag 3: $3980 - 2960 = 1020$B (offset $2960/8 = 370$).
- **Q17:** Pipelined time $= (5 + 999) \times 1 = 1004\text{ ns}$. Non-pipelined $= 4500\text{ ns}$. Speedup $= 4500 / 1004 \approx 4.482$.
- **Q18:** $\text{AMAT} = 1 + 0.05 \times (10 + 0.20 \times 100) = 1 + 0.05(30) = 2.5\text{ ns}$.
- **Q20:** (C) is decidable by simulating $M$ for 100 steps; (A), (B), (D) are undecidable by Rice's Theorem / reduction from Halting.
- **Q22:** A CNF derivation of a string of length $n \ge 1$ always takes exactly $2n - 1 = 2(12) - 1 = 23$ steps.
- **Q23:** $\text{FIRST}(S) = \{a, b, c\}$ ($3$ terminals, since $A \Rightarrow^* \varepsilon$ and $B \Rightarrow^* \varepsilon$).
- **Q24:** With CSE, `t1 = a + b` is kept for `e = t1` while `t2 = t1 * c` is computed. We need 1 register for `t1`, 1 for `c` (or `b`), and 1 for `t2` $\implies 3$ registers.
- **Q25:** (C) is false because $\text{LALR}(1)$ merges $\text{LR}(1)$ states with identical cores, usually having far fewer states.
