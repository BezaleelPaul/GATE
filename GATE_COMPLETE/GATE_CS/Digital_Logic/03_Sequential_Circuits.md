# 03. Sequential Circuits

- **Syllabus IDs**: `CS-DL-004`
- **Paper(s)**: CS
- **Sources**: `SRC-001`, `SRC-013`

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> "Design of combinational and sequential circuits." (`SRC-001`)

### Unique Syllabus ID
- `CS-DL-004`: Sequential Circuits (Latches, Flip-Flops, Counters, Registers, FSM)

### Prerequisites
- `CS-DL-003`: Combinational Circuits (MUX, Decoder, Adder, Comparator)

### Related CS/DA Topics
- **CS — Computer Organization & Architecture**: CPU registers, program counter (PC), pipelined latches, and hardwired control units (FSMs) are direct applications of sequential circuits.
- **CS — Theory of Computation**: Mealy and Moore Finite State Machines (FSMs) in Digital Logic are the hardware realization of Finite Automata / transducers.

---

## B. Fundamentals

### 1. Why Sequential Circuits Exist
A combinational circuit forgets its inputs the moment they change. To build a computer, counter, or protocol controller, hardware must **remember past events** (state). A **sequential circuit** combines:
1. A **combinational logic network**, and
2. **Memory elements** (latches or flip-flops) connected in a **feedback loop**.

```mermaid
flowchart LR
    X["External Inputs (X)"] --> CL["Combinational Logic"]
    CL --> Z["Outputs (Z)"]
    CL --> NS["Next State"]
    NS --> MEM["Memory Elements (Flip-Flops)"]
    CLK["Clock"] --> MEM
    MEM -->|"Present State (Q)"| CL
```

### 2. Synchronous vs Asynchronous Sequential Circuits
- **Asynchronous**: State changes immediately whenever inputs change (governed by gate propagation delays). Fast, but vulnerable to races and glitches.
- **Synchronous**: State changes **only at discrete instants** synchronized by a periodic **clock signal** (rising edge $\uparrow$ or falling edge $\downarrow$). Predictable and used in almost all modern processors.

### 3. Bistable Element & Latch vs Flip-Flop
- **Bistable Element**: Two cross-coupled inverters (or NOR/NAND gates) that hold `0` or `1` indefinitely as long as power is applied.
- **Latch (Level-Triggered)**: Transparent whenever the Enable/Clock signal is active (`1` for active-high, `0` for active-low). Output changes continuously if inputs change while enabled.
- **Flip-Flop (Edge-Triggered)**: Samples inputs and updates output **only at a clock edge** (positive-edge `0 -> 1` or negative-edge `1 -> 0`). Prevents uncontrolled feedback loops within a single clock cycle.

---

## C. Complete Conceptual Coverage

### 1. Latches

#### SR Latch (Active-High with NOR Gates)
- Cross-coupled NOR gates: $Q = \overline{R + \overline{Q}}$, $\overline{Q} = \overline{S + Q}$.
- $S=1, R=0 \implies \text{Set } (Q=1)$.
- $S=0, R=1 \implies \text{Reset } (Q=0)$.
- $S=0, R=0 \implies \text{Hold } (Q_{next} = Q)$.
- $S=1, R=1 \implies \text{Forbidden/Invalid}$ (both $Q=0, \overline{Q}=0$, violating complementarity; if both drop to `0` simultaneously, a **race condition** ensues).

#### SR Latch (Active-Low $\overline{S}\overline{R}$ with NAND Gates)
- $\overline{S}=0, \overline{R}=1 \implies \text{Set } (Q=1)$.
- $\overline{S}=1, \overline{R}=0 \implies \text{Reset } (Q=0)$.
- $\overline{S}=1, \overline{R}=1 \implies \text{Hold}$.
- $\overline{S}=0, \overline{R}=0 \implies \text{Forbidden}$ (both $Q=\overline{Q}=1$).

#### D (Data/Transparent) Latch
Eliminates the $S=R=1$ forbidden state by setting $S = D$ and $R = \overline{D}$ (with Enable $E$):
- When $E=1$: $Q_{next} = D$ (transparent).
- When $E=0$: $Q_{next} = Q$ (latched).

---

### 2. Flip-Flops: Characteristic & Excitation Tables

| Flip-Flop | Inputs | Characteristic Equation ($Q^+$) | Behavior Summary |
| :--- | :--- | :--- | :--- |
| **SR** | $S, R$ | $Q^+ = S + \overline{R}Q \quad (SR = 0)$ | $00$: Hold, $01$: Reset, $10$: Set, $11$: Invalid |
| **D** | $D$ | $Q^+ = D$ | Delay / Data transfer on clock edge |
| **JK** | $J, K$ | $Q^+ = J\overline{Q} + \overline{K}Q$ | $00$: Hold, $01$: Reset, $10$: Set, $11$: **Toggle** ($\overline{Q}$) |
| **T** | $T$ | $Q^+ = T \oplus Q = T\overline{Q} + \overline{T}Q$ | $0$: Hold, $1$: Toggle |

#### Excitation Tables (Used for Designing Counters/FSMs)
Given desired transition $Q \to Q^+$, what inputs are required? (`X` = Don't Care)

| $Q \to Q^+$ | $S$ | $R$ | $D$ | $J$ | $K$ | $T$ |
| :---: | :-: | :-: | :-: | :-: | :-: | :-: |
| $0 \to 0$ | 0 | X | 0 | 0 | X | 0 |
| $0 \to 1$ | 1 | 0 | 1 | 1 | X | 1 |
| $1 \to 0$ | 0 | 1 | 0 | X | 1 | 1 |
| $1 \to 1$ | X | 0 | 1 | X | 0 | 0 |

#### Race-Around Condition (Level-Triggered JK Latch)
If a JK latch is **level-triggered** (not edge-triggered) and $J = K = 1$ while $\text{CLK} = 1$ for duration $t_{on} > t_{pd}$ (propagation delay of the latch), the output toggles repeatedly (`0 -> 1 -> 0 -> ...`) during the same clock pulse, leaving the final state unpredictable.
- **Solutions**:
  1. **Edge-triggered JK Flip-Flop** (pulse-narrowing / edge detector).
  2. **Master-Slave JK Flip-Flop**: Master is enabled on $\text{CLK}=1$, Slave on $\text{CLK}=0$ (isolated!). *(Note: Master-Slave still suffers from **1s-catching** if $J$ or $K$ glitches while $\text{CLK}=1$; true edge-triggering avoids this.)*

---

### 3. Flip-Flop Timing Parameters
- **Setup Time ($t_{su}$)**: Minimum time data input $D$ must be stable **before** the active clock edge.
- **Hold Time ($t_h$)**: Minimum time data input $D$ must remain stable **after** the active clock edge.
- **Clock-to-Q Propagation Delay ($t_{cq}$ or $t_{pd,FF}$)**: Time from active clock edge until $Q$ stabilizes.
- **Contamination Delay ($t_{cd}$)**: Minimum time after clock edge/input change before output *starts* to change.
- **Clock Skew ($t_{skew}$)**: Arrival time difference of the clock edge between two flip-flops: $t_{skew} = t_{clk,dest} - t_{clk,src}$.

---

### 4. Registers and Shift Registers
An $n$-bit register is a group of $n$ flip-flops sharing a common clock.
- **Modes**: SISO (Serial-In Serial-Out), SIPO (Serial-In Parallel-Out), PISO (Parallel-In Serial-Out), PIPO (Parallel-In Parallel-Out).
- **Ring Counter ($n$-bit)**: Feedback $D_{in} = Q_{n-1}$ (MSB fed back to LSB), initialized with a single `1` (`1000`).
  - **Modulus** $= n$ ($n$ valid states out of $2^n$).
- **Johnson / Twisted Ring Counter ($n$-bit)**: Feedback $D_{in} = \overline{Q_{n-1}}$ (complemented MSB fed back to LSB), initialized at `0000`.
  - **Modulus** $= 2n$ ($2n$ valid states out of $2^n$; unused states $= 2^n - 2n$).
  - For $n=4$: `0000 -> 1000 -> 1100 -> 1110 -> 1111 -> 0111 -> 0011 -> 0001 -> 0000` (8 states).

---

### 5. Counters

#### Asynchronous (Ripple) Counters
- Output $Q$ of stage $i$ drives the Clock input of stage $i+1$ (with $J=K=1$ or $T=1$).
- **Up vs Down**:
  - Negative-edge triggered FF: $Q \to \text{CLK}$ gives **Up** counter; $\overline{Q} \to \text{CLK}$ gives **Down** counter.
  - Positive-edge triggered FF: $\overline{Q} \to \text{CLK}$ gives **Up** counter; $Q \to \text{CLK}$ gives **Down** counter.
- **Pros/Cons**: Minimal hardware, but **cumulative delay** $n \cdot t_{pd,FF}$ limits $f_{max}$ and causes decoding glitches.

#### Synchronous Counters
- All flip-flops share the **same clock**. Combinational logic computes each $T_i, J_i, K_i,$ or $D_i$.
- **Mod-$N$ Counter**: Requires $\lceil \log_2 N \rceil$ flip-flops.
- **Frequency Division**: A Mod-$N$ counter divides the input clock frequency by $N$: $f_{out} = f_{clk} / N$.
- **Self-Starting vs Lockout**: If a counter has unused states ($2^k - N > 0$), check where unused states transition. If an unused state transitions back into the main cycle, it is **self-starting**; if unused states trap the counter in a separate loop, it has a **lockout** condition.

---

### 6. Finite State Machines (FSM): Mealy vs Moore

| Feature | Moore Machine | Mealy Machine |
| :--- | :--- | :--- |
| **Output depends on** | Present State ($Q$) **only** | Present State ($Q$) **and** Present Input ($X$) |
| **Output changes** | Synchronized with clock edges | Asynchronous to clock (if $X$ changes mid-cycle) |
| **State count** | Generally needs **more** states (often $+1$ state) | Generally needs **fewer** states |
| **Glitches** | Glitch-free outputs (registered) | Vulnerable to input glitches |

#### Sequence Detector Design (Overlapping vs Non-Overlapping)
- **Overlapping** (e.g., detect `101` in `10101`): Outputs `1` at index 3 AND index 5 (the trailing `1` of the first `101` serves as the leading `1` of the second `101`).
- **Non-Overlapping**: After detecting `101`, resets to the initial state (does not reuse the trailing `1`).

---

## D. Mathematical Treatment

### 1. Maximum Clock Frequency ($f_{max}$) & Hold-Time Constraint
Consider a synchronous path from Flip-Flop 1 (FF1) through combinational logic (max delay $t_{comb,max}$, min delay $t_{comb,min}$) to Flip-Flop 2 (FF2):

1. **Setup Time Constraint (Determines $T_{min}$ and $f_{max}$)**:
   Data launched by FF1 at $t = 0$ must arrive at FF2 at least $t_{su}$ before the next clock edge at $T + t_{skew}$:
   $$t_{cq,max} + t_{comb,max} + t_{su} \le T + t_{skew}$$
   $$\implies T_{min} = t_{cq,max} + t_{comb,max} + t_{su} - t_{skew}, \qquad f_{max} = \frac{1}{T_{min}}$$
   *(Note: Positive clock skew $t_{skew} > 0$, where clock arrives later at FF2 than FF1, helps setup time; negative skew hurts setup time. If skew is unknown/worst-case, subtract $|t_{skew}|$.)*

2. **Hold Time Constraint (Independent of Clock Period $T$!)**:
   New data launched by FF1 at $t = 0$ must NOT overwrite FF2's old data before $t_h$ after FF2's clock edge ($t_{skew}$):
   $$t_{cq,min} + t_{comb,min} \ge t_h + t_{skew}$$
   *(Note: Positive skew hurts hold time! If violated, no slowing down of the clock can fix it—you must add delay buffers.)*

### 2. Ripple Counter Maximum Clock Frequency
In an $n$-bit ripple counter, the worst-case transition ripples through all $n$ flip-flops:
$$T_{min} \ge n \cdot t_{pd,FF} \quad (\text{plus } t_{su} \text{ if sampled by external logic})$$
Whereas in an $n$-bit synchronous counter:
$$T_{min} \ge t_{pd,FF} + t_{comb,max} + t_{su}$$

### 3. Flip-Flop Conversion Formula
To convert a given flip-flop (say **JK**) to behave like a target flip-flop (say **D**):
1. Write the target characteristic equation: $Q^+ = D$.
2. Equate to the given FF's characteristic equation: $J\overline{Q} + \overline{K}Q = D$.
3. Solve for $(J, K)$ in terms of $(D, Q)$ using K-maps from the excitation table:
   - $J = D$, $K = \overline{D}$ (just an inverter between $J$ and $K$!).

### 4. Common Mistakes
1. **Dividing by $T_{min}$ Without Accounting for $t_{su}$**: Forgetting $t_{su}$ in $T_{min} = t_{cq} + t_{comb} + t_{su}$ overestimates $f_{max}$.
2. **Thinking Hold Violation Can Be Fixed by Lowering $f_{clk}$**: Hold time depends on the *same* clock edge, not $T$!
3. **Confusing Moore vs Mealy State Counts**: A Moore detector for an $m$-bit sequence typically needs $m+1$ states, whereas a Mealy detector needs $m$ states.

---

## E. Worked Examples

### Example 1 (Beginner): Converting a D Flip-Flop to a T Flip-Flop
Design a T flip-flop using a D flip-flop and basic gates.

**Solution**:
- Target characteristic equation: $Q^+ = T \oplus Q$.
- Available FF equation: $Q^+ = D$.
- Equate them: $D = T \oplus Q$.
- **Circuit**: Connect an XOR gate with inputs $T$ and $Q$ to the $D$ input!

### Example 2 (Intermediate): Designing a Custom Synchronous Counter
Design a synchronous 2-bit Gray-code up-counter (`00 -> 01 -> 11 -> 10 -> 00`) using D flip-flops.

**Solution**:
| Present ($Q_1 Q_0$) | Next ($Q_1^+ Q_0^+$) | $D_1 = Q_1^+$ | $D_0 = Q_0^+$ |
| :-: | :-: | :-: | :-: |
| `00` | `01` | 0 | 1 |
| `01` | `11` | 1 | 1 |
| `11` | `10` | 1 | 0 |
| `10` | `00` | 0 | 0 |

By inspection:
- $D_1 = Q_0$
- $D_0 = \overline{Q_1}$
Verify: `00 -> (0,1)=01 -> (1,1)=11 -> (1,0)=10 -> (0,0)=00`.

### Example 3 (GATE-Level): Maximum Clock Frequency with Clock Skew
Two rising-edge D flip-flops are connected in series through a combinational block with $t_{comb,max} = 7\text{ ns}$ and $t_{comb,min} = 2\text{ ns}$. Each FF has $t_{cq,max} = 3\text{ ns}$, $t_{cq,min} = 1\text{ ns}$, $t_{su} = 2\text{ ns}$, $t_h = 1.5\text{ ns}$. The clock arrives at FF2 $0.5\text{ ns}$ **later** than FF1 ($t_{skew} = +0.5\text{ ns}$).
1. Is there a hold-time violation?
2. What is $f_{max}$?

**Solution**:
1. **Hold Check**:
   - Data arrival min $= t_{cq,min} + t_{comb,min} = 1 + 2 = 3\text{ ns}$.
   - Required hold $= t_h + t_{skew} = 1.5 + 0.5 = 2.0\text{ ns}$.
   - Since $3\text{ ns} \ge 2.0\text{ ns}$, **NO hold-time violation**.
2. **Setup Check**:
   - $T_{min} = t_{cq,max} + t_{comb,max} + t_{su} - t_{skew} = 3 + 7 + 2 - 0.5 = 11.5\text{ ns}$.
   - $f_{max} = \frac{1}{11.5 \times 10^{-9}\text{ s}} \approx \mathbf{86.96\text{ MHz}}$.

### Example 4 (Tricky): 3-Bit LFSR / Shift-Register Counter Analysis
A 3-bit shift register ($Q_2 Q_1 Q_0$, shifting right $Q_2 \to Q_1 \to Q_0$) has feedback $D_2 = Q_1 \oplus Q_0$. If initialized to `001`, after how many clock pulses does it return to `001`?

**Solution (Trace Clock-by-Clock)**:
- Initial: `001` ($Q_2=0, Q_1=0, Q_0=1$)
- Clk 1: $D_2 = 0 \oplus 1 = 1 \implies$ `100`
- Clk 2: $D_2 = 0 \oplus 0 = 0 \implies$ `010`
- Clk 3: $D_2 = 1 \oplus 0 = 1 \implies$ `101`
- Clk 4: $D_2 = 0 \oplus 1 = 1 \implies$ `110`
- Clk 5: $D_2 = 1 \oplus 0 = 1 \implies$ `111`
- Clk 6: $D_2 = 1 \oplus 1 = 0 \implies$ `011`
- Clk 7: $D_2 = 1 \oplus 1 = 0 \implies$ `001`
It visits all $2^3 - 1 = 7$ non-zero states (a maximal-length LFSR!) and returns to `001` after **7** clock pulses. (`000` is a self-loop lockout state.)

---

## F. GATE Problem-Solving

1. **Mod-$N$ Ripple Counter with Asynchronous Clear**:
   - Look at what state drives the $\overline{\text{CLR}}$ (or $\overline{\text{PRESET}}$) NAND gate.
   - E.g., if a 4-bit up-counter clears when $Q_3 Q_1 = 11$ (`1010_2 = 10`), the counter counts `0` to `9` and transiently hits `10` before clearing to `0` $\implies$ **Mod-10 (BCD) counter**.
2. **State Reduction / Equivalent States**:
   - Two states $S_i, S_j$ are equivalent iff for every input $X$, they produce the **same output** AND transition to **equivalent next states**.
3. **Flip-Flop Input Tracing**:
   - Never assume $Q^+ = D$ if the circuit uses JK or T FFs—write the $J, K$ or $T$ equations first, then evaluate $Q^+ = J\overline{Q} + \overline{K}Q$ for each state!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1 (ORIGINAL PRACTICE — MCQ)
A 4-bit Johnson (twisted-ring) counter is initialized to `0000`. What is the output state after 13 clock pulses, and how many unused states exist in this counter?
- (A) `0111`, 8 unused states
- (B) `0011`, 8 unused states
- (C) `1111`, 12 unused states
- (D) `0111`, 12 unused states

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(A) `0111`, 8 unused states**
- **Derivation**:
  - A 4-bit Johnson counter has modulus $2n = 8$.
  - Unused states $= 2^4 - 8 = 16 - 8 = 8$.
  - $13 \bmod 8 = 5$.
  - Sequence from `0000`: (0) `0000` $\to$ (1) `1000` $\to$ (2) `1100` $\to$ (3) `1110` $\to$ (4) `1111` $\to$ (5) `0111`.
  - State at pulse 13 is `0111`.
- **Why distractors are wrong**:
  - (B) `0011` is state 6 ($14 \bmod 8$).
  - (C), (D) 12 unused states corresponds to a 4-bit *Ring* counter (Mod-4, $16-4=12$), not a Johnson counter.
</details>

### Q2 (ORIGINAL PRACTICE — MSQ)
Which of the following statements about Finite State Machines (FSMs) are TRUE?
- (A) A Moore machine's output is strictly a function of its present state.
- (B) An overlapping Mealy sequence detector for the 4-bit pattern `1101` requires a minimum of 4 states.
- (C) An overlapping Moore sequence detector for the 4-bit pattern `1101` requires a minimum of 5 states.
- (D) Every Mealy machine can be converted to an equivalent Moore machine with the exact same number of states.

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(A), (B), (C)**
- **Derivation**:
  - (A) True by definition.
  - (B) True: Mealy detector for an $m$-bit pattern needs $m$ states (representing prefixes $\epsilon$, `1`, `11`, `110`; on receiving the 4th bit `1` in state `110`, it outputs `1` and transitions to `1`).
  - (C) True: Moore detector needs $m+1 = 5$ states ($\epsilon$, `1`, `11`, `110`, `1101` where output is `1`).
  - (D) False: Converting Mealy to Moore often increases the number of states (splitting any state that can be entered with different outputs).
</details>

### Q3 (ORIGINAL PRACTICE — NAT)
A synchronous circuit has two D flip-flops connected back-to-back through combinational logic with $t_{comb,max} = 12\text{ ns}$. Each flip-flop has $t_{cq,max} = 4\text{ ns}$ and $t_{su} = 2\text{ ns}$. Assuming zero clock skew, what is the maximum clock frequency $f_{max}$ (in MHz, rounded to 2 decimal places)?

<details>
<summary>Solution</summary>

- **Answer**: **55.56**
- **Derivation**:
  - $T_{min} = t_{cq,max} + t_{comb,max} + t_{su} = 4 + 12 + 2 = 18\text{ ns}$.
  - $f_{max} = \frac{1}{18 \times 10^{-9}} = \frac{1000}{18}\text{ MHz} = 55.555\dots\text{ MHz} \approx \mathbf{55.56\text{ MHz}}$.
</details>

### Q4 (ORIGINAL PRACTICE — MCQ)
A 10-MHz clock is applied to a cascade of a Mod-5 counter followed by a Mod-8 counter, followed by a single T flip-flop (with $T=1$). What is the frequency (in kHz) of the output of the final T flip-flop?
- (A) 125 kHz
- (B) 250 kHz
- (C) 500 kHz
- (D) 1000 kHz

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(A) 125 kHz**
- **Derivation**:
  - Total division factor $= 5 \times 8 \times 2 = 80$.
  - $f_{out} = \frac{10\text{ MHz}}{80} = \frac{10,000\text{ kHz}}{80} = 125\text{ kHz}$.
- **Why distractors are wrong**:
  - (B) 250 kHz: Forgetting the final T flip-flop (Mod-2).
  - (C) 500 kHz: Miscomputing $5 \times 8$ or dividing by 20.
  - (D) 1000 kHz: Only dividing by 10.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2025-Q59` | CS 2025 | NAT (2M) | FSM / Mealy Machine State Minimization | `5 to 5` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q37` | CS 2026 | MCQ (2M) | 2-Bit Saturating Up/Down Counter with D Flip-Flops | `B` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Characteristic Equations**:
  - SR: $Q^+ = S + \overline{R}Q$ ($SR=0$)
  - D: $Q^+ = D$
  - JK: $Q^+ = J\overline{Q} + \overline{K}Q$
  - T: $Q^+ = T \oplus Q$
- **Timing**:
  - Setup: $T_{min} = t_{cq,max} + t_{comb,max} + t_{su} - t_{skew}$; $f_{max} = 1/T_{min}$.
  - Hold: $t_{cq,min} + t_{comb,min} \ge t_h + t_{skew}$.
- **Counters**:
  - $n$-bit Ring: Mod-$n$, $2^n - n$ unused states.
  - $n$-bit Johnson: Mod-$2n$, $2^n - 2n$ unused states.
  - Mod-$N$ needs $\lceil \log_2 N \rceil$ FFs; divides $f_{clk}$ by $N$.
- **FSM**: Moore output $= f(Q)$; Mealy output $= f(Q, X)$.

### Mistakes to Avoid
1. Forgetting $t_{su}$ when computing $T_{min}$.
2. Thinking $n$-bit Johnson counter has Mod-$n$ (it is Mod-$2n$; Ring is Mod-$n$).
3. Using the wrong edge/output polarity in ripple up/down counters.

### Quick Recall Questions
1. *What causes the race-around condition in a JK latch?* $\to J=K=1$ while $\text{CLK}=1$ for longer than $t_{pd}$.
2. *How do you convert a JK FF to a T FF?* $\to$ Tie $J = K = T$.
3. *How many FFs are needed for a Mod-25 counter?* $\to \lceil \log_2 25 \rceil = 5$.

---

## J. Mastery Test

**Time**: 15 Minutes | **Total Marks**: 10 | **Negative Marking**: $-1/3$ for MCQs, $0$ for MSQ/NAT.

1. **(2 Marks — MCQ)** Which input combination on an active-low $\overline{S}\overline{R}$ NAND latch puts it in the **Hold** state?
   - (A) $\overline{S}=0, \overline{R}=0$
   - (B) $\overline{S}=0, \overline{R}=1$
   - (C) $\overline{S}=1, \overline{R}=0$
   - (D) $\overline{S}=1, \overline{R}=1$

2. **(2 Marks — NAT)** A 2-bit synchronous counter uses JK flip-flops $A$ (MSB) and $B$ (LSB) with $J_A = B, K_A = \overline{B}, J_B = \overline{A}, K_B = A$. Starting from $AB = 00$, how many distinct states are in its main cycle?

3. **(2 Marks — MSQ)** Which of the following statements about flip-flop timing are TRUE?
   - (A) A hold-time violation can always be fixed by decreasing the clock frequency.
   - (B) Positive clock skew (clock arrives later at destination FF) relaxes the setup-time constraint.
   - (C) Positive clock skew tightens (worsens) the hold-time constraint.
   - (D) A D-latch is transparent when its Enable signal is active.

4. **(2 Marks — MCQ)** To convert an SR flip-flop into a D flip-flop, how should $S$ and $R$ be driven?
   - (A) $S = D, R = D$
   - (B) $S = D, R = \overline{D}$
   - (C) $S = \overline{D}, R = D$
   - (D) $S = D \oplus Q, R = \overline{D}$

5. **(2 Marks — NAT)** What is the minimum number of D flip-flops required to implement a Mod-18 Johnson counter?

---

### Mastery Test Answer Key & Solutions
1. **Answer: (D) $\overline{S}=1, \overline{R}=1$**
   - In an active-low NAND latch, inputs are active when `0`. Thus `11` is inactive (Hold), and `00` is forbidden.
2. **Answer: 4**
   - Trace from `00`:
     - `00`: $J_A=0, K_A=1 \to A^+=0$; $J_B=1, K_B=0 \to B^+=1 \implies$ `01`.
     - `01`: $J_A=1, K_A=0 \to A^+=1$; $J_B=1, K_B=0 \to B^+=1 \implies$ `11`.
     - `11`: $J_A=1, K_A=0 \to A^+=1$; $J_B=0, K_B=1 \to B^+=0 \implies$ `10`.
     - `10`: $J_A=0, K_A=1 \to A^+=0$; $J_B=0, K_B=1 \to B^+=0 \implies$ `00`.
   - Cycle: `00 -> 01 -> 11 -> 10 -> 00` (4 distinct states).
3. **Answer: (B), (C), (D)**
   - (A) False: Hold-time constraint $t_{cq,min} + t_{comb,min} \ge t_h + t_{skew}$ is independent of $T$.
   - (B), (C), (D) True.
4. **Answer: (B) $S = D, R = \overline{D}$**
   - When $D=1 \implies S=1, R=0 \implies Q^+=1$; when $D=0 \implies S=0, R=1 \implies Q^+=0$.
5. **Answer: 9**
   - An $n$-bit Johnson counter has modulus $2n$. For Mod-18, $2n = 18 \implies n = 9$ flip-flops.

**Mastery Criteria**: Score $\ge 8/10$ without notes before moving to `04_Number_Representation_and_Arithmetic.md`.
