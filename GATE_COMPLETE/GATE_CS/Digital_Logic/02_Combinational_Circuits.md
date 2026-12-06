# 02. Combinational Circuits

- **Syllabus IDs**: `CS-DL-003`
- **Paper(s)**: CS
- **Sources**: `SRC-001`, `SRC-013`

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> "Design of combinational and sequential circuits." (`SRC-001`)

### Unique Syllabus ID
- `CS-DL-003`: Combinational Circuits (MUX, Decoder, Adder, Comparator)

### Prerequisites
- `CS-DL-001`: Boolean Algebra & Algebraic Minimization
- `CS-DL-002`: Karnaugh Maps (K-Maps) & Tabular (Quine-McCluskey) Method

### Related CS/DA Topics
- **CS — Sequential Circuits** (`CS-DL-004`): Sequential circuits combine combinational next-state/output logic with memory elements (flip-flops).
- **CS — Computer Organization & Architecture**: The CPU's ALU (adders, shifters, comparators), instruction decoders, and bus multiplexers are all combinational circuits.

---

## B. Fundamentals

### 1. What Is a Combinational Circuit?
A **combinational circuit** is a digital logic network whose output at any instant depends **strictly on the present values of its inputs**—it has **no memory** and **no feedback loops**.

```mermaid
flowchart LR
    I["n Inputs (x₁, x₂, ..., xₙ)"] --> C["Combinational Logic Network (Gates only, no feedback)"]
    C --> O["m Outputs (y₁, y₂, ..., yₘ)"]
```

**Why standard combinational building blocks exist**: Designing every CPU or controller from raw AND/OR/NOT gates would be unmanageable. Instead, hardware engineers use standard, modular MSI (Medium-Scale Integration) building blocks:
- **Arithmetic**: Half Adder, Full Adder, Ripple Carry Adder, Carry Look-Ahead Adder, Subtractor, Magnitude Comparator.
- **Data Routing & Decoding**: Multiplexer (MUX), Demultiplexer (DEMUX), Decoder, Encoder, Priority Encoder.
- **Code Conversion & Error Checking**: Binary-to-Gray, Gray-to-Binary, BCD-to-7-Segment, Parity Generator/Checker.

### 2. Design Procedure (First Principles)
1. **Problem Specification**: Identify number of inputs ($n$) and outputs ($m$).
2. **Truth Table**: Enumerate all $2^n$ input combinations and determine the desired output(s).
3. **Minimization**: Use K-Maps or Quine-McCluskey to obtain minimal SOP/POS expressions for each output.
4. **Implementation**: Draw the logic diagram (often converted to NAND-NAND or NOR-NOR, or realized via MUX/Decoder).

### 3. Propagation Delay & Hazards
- **Propagation Delay ($t_{pd}$)**: The time taken for a change at an input to propagate to the output. For a multi-level circuit, $t_{pd}$ is determined by the **critical path** (longest path of gate delays from any input to any output).
- **Hazard (Glitch)**: A temporary unwanted transition at an output caused by unequal path delays in a combinational circuit.
  - **Static-1 Hazard**: Output should stay `1`, but briefly dips to `0` (`1 -> 0 -> 1`). Fixed in SOP by adding a **redundant consensus term** so every adjacent pair of `1`-minterms is covered by a single product term.
  - **Static-0 Hazard**: Output should stay `0`, but briefly spikes to `1` (`0 -> 1 -> 0`). Fixed in POS by adding redundant sum terms.
  - **Dynamic Hazard**: Output should transition once (`0 -> 1` or `1 -> 0`), but oscillates (`0 -> 1 -> 0 -> 1`).

---

## C. Complete Conceptual Coverage

### 1. Adders and Subtractors

#### Half Adder (HA)
Adds two 1-bit binary numbers $A$ and $B$:
- **Sum**: $S = A \oplus B$
- **Carry**: $C = A \cdot B$
- *Limitation*: Cannot accept a carry-in from a previous bit stage.

#### Full Adder (FA)
Adds three 1-bit inputs ($A, B, C_{in}$):
- **Sum**: $S = A \oplus B \oplus C_{in}$
- **Carry-Out**: $C_{out} = AB + BC_{in} + AC_{in} = AB + C_{in}(A \oplus B)$
- **Realization using 2 Half Adders + 1 OR gate**:
  - HA1 computes $S_1 = A \oplus B$, $C_1 = AB$.
  - HA2 computes $S = S_1 \oplus C_{in}$, $C_2 = S_1 \cdot C_{in}$.
  - OR gate computes $C_{out} = C_1 + C_2$.
- **Minimum 2-input NAND gates for a Full Adder**: **9** NAND gates (4 for first XOR, 4 for second XOR, 1 to combine carry signals).

#### Ripple Carry Adder (RCA)
Cascades $n$ Full Adders in series, connecting $C_{out}$ of stage $i$ to $C_{in}$ of stage $i+1$.
- **Advantage**: Simple, $O(n)$ hardware.
- **Disadvantage**: Linear $O(n)$ carry propagation delay—stage $n-1$ must wait for the carry to ripple through all $n-1$ preceding stages!

#### Carry Look-Ahead Adder (CLA)
Eliminates carry rippling by computing all carries **in parallel** using two intermediate signals per bit $i$:
- **Carry Generate ($G_i$)**: $G_i = A_i \cdot B_i$ *(Generates a carry regardless of $C_i$)*
- **Carry Propagate ($P_i$)**: $P_i = A_i \oplus B_i$ *(or $A_i + B_i$; propagates $C_i$ to $C_{i+1}$)*
- **Carry Recurrence**: $C_{i+1} = G_i + P_i C_i$
- **Expanded Carries** (for a 4-bit CLA):
  - $C_1 = G_0 + P_0 C_0$
  - $C_2 = G_1 + P_1 G_0 + P_1 P_0 C_0$
  - $C_3 = G_2 + P_2 G_1 + P_2 P_1 G_0 + P_2 P_1 P_0 C_0$
  - $C_4 = G_3 + P_3 G_2 + P_3 P_2 G_1 + P_3 P_2 P_1 G_0 + P_3 P_2 P_1 P_0 C_0$
- **Delay**: Constant $O(1)$ gate levels (assuming multi-input gates up to $n+1$ fan-in), vs $O(n)$ for RCA!

#### Binary Adder-Subtractor
Using 2's complement subtraction: $A - B = A + \overline{B} + 1$.
Feed $B_i \oplus M$ into each Full Adder and set $C_0 = M$, where $M$ is the mode bit ($M=0 \implies$ Add, $M=1 \implies$ Subtract).

---

### 2. Magnitude Comparators
Compares two $n$-bit unsigned numbers $A = A_{n-1}\dots A_0$ and $B = B_{n-1}\dots B_0$ to produce three outputs: $(A > B)$, $(A = B)$, $(A < B)$.
- **1-bit Comparator**:
  - $(A > B) = A\overline{B}$
  - $(A < B) = \overline{A}B$
  - $(A = B) = A \odot B = \overline{A}\overline{B} + AB$
- **4-bit Comparator**: Define $x_i = A_i \odot B_i$ (bit equality).
  - $(A = B) = x_3 x_2 x_1 x_0$
  - $(A > B) = A_3\overline{B}_3 + x_3 A_2\overline{B}_2 + x_3 x_2 A_1\overline{B}_1 + x_3 x_2 x_1 A_0\overline{B}_0$
  - $(A < B) = \overline{A}_3 B_3 + x_3 \overline{A}_2 B_2 + x_3 x_2 \overline{A}_1 B_1 + x_3 x_2 x_1 \overline{A}_0 B_0$

---

### 3. Decoders and Encoders

#### Decoder ($n$-to-$2^n$)
Converts an $n$-bit binary code into $2^n$ mutually exclusive output lines (each output corresponds to one minterm $m_i$).
- **Active-High Decoder** (AND-based): Output $D_i = m_i$ (or $E \cdot m_i$ with Enable $E$).
- **Active-Low Decoder** (NAND-based, e.g., 74LS138): Output $\overline{D}_i = \overline{m_i} = M_i$.
- **Implementing Boolean Functions**:
  - Active-High Decoder + **OR** gate: OR the minterms where $F = 1$.
  - Active-Low Decoder + **NAND** gate: NAND the active-low minterm lines where $F = 1$ (since $\overline{\prod \overline{m_i}} = \sum m_i$).
  - Active-High Decoder + **NOR** gate: NOR the minterms where $F = 0$ (implements $F$ via maxterms).
- **Cascading Decoders**: To build an $n$-to-$2^n$ decoder using smaller $k$-to-$2^k$ decoders with Enable, use the higher-order bits to drive Enable lines (or a smaller pre-decoder).

#### Encoder ($2^n$-to-$n$) & Priority Encoder
- **Simple Encoder**: Inverse of a decoder. Assumes **at most one** input is active at a time; otherwise output is garbage.
- **Priority Encoder**: Resolves simultaneous active inputs by assigning priority (usually highest index wins, e.g., $I_3 > I_2 > I_1 > I_0$). Includes a **Valid ($V$)** output bit ($V = I_0 + I_1 + I_2 + I_3$) to distinguish "no input active" from "$I_0$ active" (both output `00`!).
  - **4-to-2 Priority Encoder** ($I_3$ highest):
    - $Y_1 = I_3 + I_2$
    - $Y_0 = I_3 + \overline{I_2}I_1$
    - $V = I_0 + I_1 + I_2 + I_3$

---

### 4. Multiplexers (MUX) and Demultiplexers (DEMUX)

#### Multiplexer ($2^n$-to-$1$ Data Selector)
Selects one of $2^n$ data inputs ($I_0, \dots, I_{2^n-1}$) based on $n$ select lines ($S_{n-1}, \dots, S_0$):
$$Y = \sum_{i=0}^{2^n-1} m_i(S_{n-1}, \dots, S_0) \cdot I_i$$

#### MUX as a Universal Logic Block
- A **$2^n$-to-$1$ MUX** can implement **ANY $n$-variable Boolean function** directly by tying $I_i \in \{0, 1\}$.
- A **$2^n$-to-$1$ MUX** can implement **ANY $(n+1)$-variable Boolean function** without any external gates (provided complemented inputs are available, or with at most 1 inverter) by using $n$ variables as select lines and setting each $I_i \in \{0, 1, V, \overline{V}\}$ for the remaining variable $V$!
- **Even a 2:1 MUX is functionally complete** (universal):
  - $\text{NOT}(A)$: $S=A, I_0=1, I_1=0 \implies Y = \overline{A}$.
  - $\text{AND}(A, B)$: $S=A, I_0=0, I_1=B \implies Y = AB$.
  - $\text{OR}(A, B)$: $S=A, I_0=B, I_1=1 \implies Y = A + B$.

#### Demultiplexer ($1$-to-$2^n$)
Routes a single data input $D$ to one of $2^n$ outputs selected by $n$ select lines. Notice that a **$1$-to-$2^n$ DEMUX is identical to an $n$-to-$2^n$ Decoder with Enable**, where $D$ is connected to the Enable pin!

---

### 5. Code Converters & Parity Circuits
- **Binary to Gray** ($B_{n-1}\dots B_0 \to G_{n-1}\dots G_0$):
  - $G_{n-1} = B_{n-1}$
  - $G_i = B_{i+1} \oplus B_i$ for $i = n-2, \dots, 0$.
- **Gray to Binary**:
  - $B_{n-1} = G_{n-1}$
  - $B_i = B_{i+1} \oplus G_i$ for $i = n-2, \dots, 0$.
- **Parity Generator / Checker**:
  - **Even Parity bit**: $P_{even} = x_1 \oplus x_2 \oplus \dots \oplus x_n$.
  - **Odd Parity bit**: $P_{odd} = \overline{x_1 \oplus x_2 \oplus \dots \oplus x_n}$.

---

## D. Mathematical Treatment

### 1. Delay Analysis: Ripple Carry vs Carry Look-Ahead Adder
Let each 2-input basic gate (AND, OR, NAND, NOR) have delay $\tau$, and an XOR gate have delay $2\tau$ (or $1\tau$ if specified; always check the problem statement!).

#### Ripple Carry Adder ($n$-bit, using basic gate delay $\tau$ and XOR = $2\tau$):
- In stage 0: $C_1 = A_0 B_0 + C_0(A_0 \oplus B_0)$.
  - $A_0 \oplus B_0$ takes $2\tau$.
  - $C_0(A_0 \oplus B_0)$ takes $+1\tau = 3\tau$.
  - Final OR takes $+1\tau = 4\tau$.
  - However, for stage $i \ge 1$, $A_i \oplus B_i$ and $A_i B_i$ are already computed in parallel by $t = 2\tau$!
  - So each subsequent carry $C_{i+1}$ waits only for $C_i \to \text{AND} \to \text{OR}$, which is **$2\tau$ per stage**.
  - Total carry delay to $C_n$: $4\tau + (n-1) \cdot 2\tau = (2n + 2)\tau$.
  - Sum $S_{n-1} = (A_{n-1} \oplus B_{n-1}) \oplus C_{n-1}$ takes $+2\tau$ after $C_{n-1}$ arrives.
  - **Key Takeaway**: RCA delay scales linearly as $\Theta(n)$.

#### Carry Look-Ahead Adder ($n$-bit):
1. All $P_i = A_i \oplus B_i$ and $G_i = A_i B_i$ are computed simultaneously in $2\tau$ (or $1\tau$ for $G_i$).
2. Every carry $C_k = G_{k-1} + P_{k-1}G_{k-2} + \dots + P_{k-1}\dots P_0 C_0$ is a **2-level AND-OR** expression $\implies +2\tau$ (total $4\tau$ for ALL carries!).
3. Every sum $S_i = P_i \oplus C_i$ takes $+2\tau$ after $C_i$ arrives $\implies$ **$6\tau$ total**, regardless of $n$ (for 4-bit CLA)!

### 2. Number of Smaller Decoders to Build a Larger Decoder
To build an $n$-to-$2^n$ decoder using $k$-to-$2^k$ decoders (each having an Enable input):
- Level 1 (Output level): Requires $2^{n-k}$ decoders.
- Each level reduces the remaining $n-k$ address bits by $k$ bits, until $\le k$ bits remain.
- **Total decoders** $= \sum_{j=1}^{\lceil n/k \rceil} \left\lceil \frac{2^n}{2^{jk}} \right\rceil$ (for exact powers where $k \mid n$, e.g., 4-to-16 using 2-to-4: $4 + 1 = 5$; 5-to-32 using 3-to-8 and 2-to-4: four 3-to-8 + one 2-to-4).

### 3. Number of 2:1 MUXes to Build a $2^n$:1 MUX
A $2^n$-to-$1$ MUX built as a binary tree of $2:1$ MUXes has $2^n$ leaves and $1$ root:
$$\text{Number of } 2:1 \text{ MUXes} = 2^{n-1} + 2^{n-2} + \dots + 1 = 2^n - 1$$
For example, a $16:1$ MUX requires $16 - 1 = 15$ $2:1$ MUXes.

### 4. Common Mistakes
1. **Reversed Select Lines in MUX**: In $I_0 \dots I_3$, $S_1$ is the MSB and $S_0$ is the LSB. Swapping $S_1$ and $S_0$ transposes the truth table!
2. **Active-Low Decoder Output Polarity**: Using an OR gate instead of a NAND gate on an active-low decoder computes $\sum \overline{m_i} = 1$ (almost always `1`) instead of $\sum m_i$!
3. **Forgetting the Valid ($V$) Bit in Priority Encoders**: Input `0001` ($I_0=1$) and `0000` (none active) both produce `00` on $Y_1 Y_0$.

---

## E. Worked Examples

### Example 1 (Beginner): Implementing a 3-Variable Function with a 4:1 MUX
Implement $F(A, B, C) = \sum m(1, 2, 4, 7)$ using a $4:1$ MUX with select lines $S_1 = A, S_0 = B$.

**Solution (Implementation Table)**:
Group minterms by $(A, B)$:
- $(A, B) = 00$: $m_0$ ($C=0$, $F=0$), $m_1$ ($C=1$, $F=1$) $\implies I_0 = C$
- $(A, B) = 01$: $m_2$ ($C=0$, $F=1$), $m_3$ ($C=1$, $F=0$) $\implies I_1 = \overline{C}$
- $(A, B) = 10$: $m_4$ ($C=0$, $F=1$), $m_5$ ($C=1$, $F=0$) $\implies I_2 = \overline{C}$
- $(A, B) = 11$: $m_6$ ($C=0$, $F=0$), $m_7$ ($C=1$, $F=1$) $\implies I_3 = C$

*(Bonus insight: $F = A \oplus B \oplus C$, the 3-bit XOR / Full Adder Sum!)*

### Example 2 (Intermediate): Implementing a 4-Variable Function with a 4:1 MUX + Minimal External Gates
Implement $F(A, B, C, D) = \sum m(0, 1, 3, 4, 8, 9, 15)$ using a $4:1$ MUX with $S_1 = A, S_0 = B$.

**Solution**:
- $AB = 00$ ($m_0, m_1, m_2, m_3$): $F=1$ for $CD \in \{00, 01, 11\} \implies I_0 = \overline{C} + D$
- $AB = 01$ ($m_4, m_5, m_6, m_7$): $F=1$ for $CD = 00 \implies I_1 = \overline{C}\overline{D}$
- $AB = 10$ ($m_8, m_9, m_{10}, m_{11}$): $F=1$ for $CD \in \{00, 01\} \implies I_2 = \overline{C}$
- $AB = 11$ ($m_{12}, m_{13}, m_{14}, m_{15}$): $F=1$ for $CD = 11 \implies I_3 = CD$

### Example 3 (GATE-Level): Cascaded MUX Analysis
Consider two $2:1$ MUXes in cascade:
- MUX 1 has select $S = A$, inputs $I_0 = B, I_1 = \overline{B}$.
- MUX 2 has select $S = C$, inputs $I_0 = Y_1$ (output of MUX 1), $I_1 = \overline{Y_1}$.
What Boolean function $F(A, B, C)$ does the output of MUX 2 compute?

**Solution**:
1. $Y_1 = \overline{A}B + A\overline{B} = A \oplus B$.
2. $F = \overline{C}Y_1 + C\overline{Y_1} = C \oplus Y_1 = A \oplus B \oplus C$.
Thus, two $2:1$ MUXes (with complemented inputs) implement a 3-input XOR!

### Example 4 (Tricky): 4-Bit Ripple Carry Adder Delay with Asymmetric Gate Delays
In a 4-bit RCA, each Full Adder has:
- Sum delay (from any input $A_i, B_i, C_i$ to $S_i$): $3\text{ ns}$
- Carry delay (from $A_i, B_i$ to $C_{i+1}$): $2\text{ ns}$
- Carry-in to Carry-out delay ($C_i$ to $C_{i+1}$): $1.5\text{ ns}$
Find the worst-case time until **all** outputs ($S_3, S_2, S_1, S_0, C_4$) are stable, assuming all inputs $A_3..A_0, B_3..B_0, C_0$ arrive at $t = 0$.

**Solution**:
- $C_1$ stabilizes at $\max(2, 1.5) = 2\text{ ns}$ (Wait: $C_0$ arrives at $t=0$, so $C_1$ via $A_0, B_0$ takes $2\text{ ns}$, via $C_0$ takes $1.5\text{ ns} \implies C_1$ is ready at $t = 2\text{ ns}$!).
- $C_2$ stabilizes at $\max(2, 2 + 1.5) = 3.5\text{ ns}$.
- $C_3$ stabilizes at $\max(2, 3.5 + 1.5) = 5.0\text{ ns}$.
- $C_4$ stabilizes at $\max(2, 5.0 + 1.5) = 6.5\text{ ns}$.
- $S_3$ depends on $C_3$ (arriving at $5.0\text{ ns}$) and takes $3\text{ ns}$ from $C_3 \implies S_3$ stabilizes at $5.0 + 3.0 = 8.0\text{ ns}$!
- **Worst-case total delay** $= \max(6.5, 8.0) = \mathbf{8.0\text{ ns}}$.

---

## F. GATE Problem-Solving

1. **"Output of MUX circuit"**: Never expand blindly if the MUX has $A, \overline{A}$ patterns—recognize $A \oplus B$, $A \odot B$, or Shannon's expansion immediately.
2. **Minimum 2:1 MUXes for a Function**:
   - Check if the function depends on all variables (eliminate dummy variables first!).
   - Use Shannon's expansion on each variable and pick the decomposition that shares subfunctions or reduces to $\{0, 1, x, \overline{x}\}$.
3. **Carry Look-Ahead Adder (CLA) Gate Count / Delay**:
   - Remember $C_i$ is ALWAYS a 2-level SOP of $G$ and $P$ signals.
   - For $n$-bit CLA, the widest AND gate has $n+1$ inputs, and the OR gate for $C_n$ has $n+1$ inputs.
4. **Hazard Removal**:
   - Look at the K-map: if two adjacent `1`-cells are NOT covered by a common implicant, there is a **static-1 hazard** between them. Add the consensus PI bridging them!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1 (ORIGINAL PRACTICE — MCQ)
A $3$-variable Boolean function $F(A, B, C)$ is implemented using a $3$-to-$8$ active-low decoder (outputs $\overline{m_0}$ through $\overline{m_7}$) and a single 4-input NAND gate connected to decoder outputs $\overline{m_1}, \overline{m_2}, \overline{m_4}, \overline{m_7}$. What is $F(A, B, C)$?
- (A) $A \oplus B \oplus C$
- (B) $\overline{A \oplus B \oplus C}$
- (C) $AB + BC + AC$
- (D) $\overline{AB + BC + AC}$

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(A) $A \oplus B \oplus C$**
- **Derivation**:
  - Active-low outputs are $\overline{m_1}, \overline{m_2}, \overline{m_4}, \overline{m_7}$.
  - Feeding them to a NAND gate gives: $F = \overline{\overline{m_1} \cdot \overline{m_2} \cdot \overline{m_4} \cdot \overline{m_7}} = m_1 + m_2 + m_4 + m_7 = \sum m(1, 2, 4, 7)$.
  - Minterms `001, 010, 100, 111` are the odd-parity inputs, which is $A \oplus B \oplus C$.
- **Why distractors are wrong**:
  - (B) Would require outputs $\overline{m_0}, \overline{m_3}, \overline{m_5}, \overline{m_6}$ (or an AND gate instead of NAND).
  - (C) Carry of Full Adder is $\sum m(3, 5, 6, 7)$.
  - (D) Complement of Carry is $\sum m(0, 1, 2, 4)$.
</details>

### Q2 (ORIGINAL PRACTICE — MSQ)
Which of the following statements about a 4-bit Carry Look-Ahead Adder (CLA) are TRUE?
- (A) The carry generate signal $G_i = A_i B_i$ is independent of $C_0$.
- (B) If $P_i = A_i \oplus B_i$ and $G_i = A_i B_i$, then $C_{i+1} = G_i + P_i C_i$ is logically equivalent to $A_i B_i + (A_i + B_i) C_i$.
- (C) A 4-bit CLA requires 10 AND gates and 4 OR gates to compute $C_1, C_2, C_3, C_4$ from $P_i, G_i, C_0$.
- (D) The delay of $C_4$ in a 4-bit CLA is 4 times the delay of $C_1$.

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(A), (B), (C)**
- **Derivation**:
  - (A) True: $G_i = A_i B_i$ depends only on operand bits $A_i, B_i$.
  - (B) True: $A_i B_i + (A_i \oplus B_i)C_i = A_i B_i + A_i \overline{B_i} C_i + \overline{A_i} B_i C_i = A_i B_i + A_i C_i + B_i C_i = A_i B_i + (A_i + B_i)C_i$.
  - (C) True: $C_1$ uses 1 AND + 1 OR; $C_2$ uses 2 AND + 1 OR; $C_3$ uses 3 AND + 1 OR; $C_4$ uses 4 AND + 1 OR. Total $= (1+2+3+4) = 10$ AND gates and $4$ OR gates.
  - (D) False: All carries $C_1, C_2, C_3, C_4$ are computed in parallel in 2 gate levels from $P_i, G_i, C_0$ (that is the entire point of CLA!).
</details>

### Q3 (ORIGINAL PRACTICE — NAT)
What is the minimum number of $2:1$ multiplexers (with NO external logic gates, assuming constants `0`, `1`, and complemented literals are available) required to implement $F(A, B, C) = AB + BC + AC$?

<details>
<summary>Solution</summary>

- **Answer**: **2**
- **Derivation**:
  - 1 MUX cannot implement a 3-variable non-trivial majority function.
  - With **2** MUXes, use MUX 1 as an XOR gate to drive the select line of MUX 2:
    - **MUX 1**: $S = A$, $I_0 = B$, $I_1 = \overline{B} \implies Y_1 = A \oplus B$.
    - **MUX 2**: $S = Y_1 = A \oplus B$, $I_0 = A$, $I_1 = C$.
    - *Check*: When $A = B$ ($Y_1 = 0$), MUX 2 outputs $A$ (since at least two inputs equal $A$). When $A \neq B$ ($Y_1 = 1$), $A$ and $B$ are one `0` and one `1`, so the majority equals $C$!
</details>

### Q4 (ORIGINAL PRACTICE — MCQ)
A 4-bit Gray code `1011` is converted to standard 4-bit unsigned binary. What is the resulting decimal value?
- (A) 11
- (B) 12
- (C) 13
- (D) 14

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(C) 13**
- **Derivation**:
  - $G_3 G_2 G_1 G_0 = 1011$.
  - $B_3 = G_3 = 1$
  - $B_2 = B_3 \oplus G_2 = 1 \oplus 0 = 1$
  - $B_1 = B_2 \oplus G_1 = 1 \oplus 1 = 0$
  - $B_0 = B_1 \oplus G_0 = 0 \oplus 1 = 1$
  - Binary $= 1101_2 = 8 + 4 + 0 + 1 = 13$.
- **Why distractors are wrong**:
  - (A) 11: Treating Gray `1011` directly as binary.
  - (B) 12: Converting binary `1011` to Gray (`1110` = 14) or mis-XORing $B_0$.
  - (D) 14: Computing Binary-to-Gray of `1011` (`1110_2 = 14`) instead of Gray-to-Binary!
</details>

---

## H. Previous-Year Questions (PYQs)

Pending PYQ verification (Pending PYQ database cross-link).

---

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Half Adder**: $S = A \oplus B$, $C = AB$.
- **Full Adder**: $S = A \oplus B \oplus C_{in}$, $C_{out} = AB + C_{in}(A \oplus B)$ (9 NAND gates).
- **CLA**: $G_i = A_i B_i$, $P_i = A_i \oplus B_i$, $C_{i+1} = G_i + P_i C_i$.
- **Decoder ($n \to 2^n$)**: Active-high + OR = SOP; Active-low + NAND = SOP.
- **$2^n:1$ MUX**: Implements any $n$-var function directly, any $(n+1)$-var function with 1 extra variable/complement. Requires $2^n - 1$ $2:1$ MUXes.
- **Gray $\leftrightarrow$ Binary**: $G_i = B_{i+1} \oplus B_i$; $B_i = B_{i+1} \oplus G_i$ (with $G_{n-1} = B_{n-1}$).
- **Static-1 Hazard**: Fixed by adding consensus term in SOP.

### Mistakes to Avoid
1. Forgetting the Valid ($V$) bit on a priority encoder.
2. Using an OR gate with an active-low decoder.
3. Assuming $C_4$ delay in a CLA scales with $n$ like an RCA.

### Quick Recall Questions
1. *How many $2:1$ MUXes are needed to build a $32:1$ MUX?* $\to 32 - 1 = 31$.
2. *What is the minimum number of 4-to-16 decoders (with Enable) and 2-to-4 decoders needed to build a 6-to-64 decoder?* $\to$ Four 4-to-16 decoders + one 2-to-4 decoder $= 5$.
3. *What hazard occurs when a SOP circuit dips `1 -> 0 -> 1`?* $\to$ Static-1 hazard.

---

## J. Mastery Test

**Time**: 15 Minutes | **Total Marks**: 10 | **Negative Marking**: $-1/3$ for MCQs, $0$ for MSQ/NAT.

1. **(2 Marks — MCQ)** How many $2\text{-to-}4$ decoders with Enable are required to construct a $4\text{-to-}16$ decoder?
   - (A) 4
   - (B) 5
   - (C) 6
   - (D) 8

2. **(2 Marks — NAT)** A 4-bit Ripple Carry Adder uses Full Adders where each Carry-out ($C_i \to C_{i+1}$) delay is $2\text{ ns}$, $A_i/B_i \to C_{i+1}$ delay is $3\text{ ns}$, and $C_i \to S_i$ delay is $2.5\text{ ns}$. All inputs arrive at $t = 0$. At what time (in ns) is the entire 4-bit sum and carry output guaranteed to be valid?

3. **(2 Marks — MCQ)** Which combinational circuit is equivalent to a $1\text{-to-}8$ Demultiplexer?
   - (A) $8\text{-to-}3$ Priority Encoder
   - (B) $3\text{-to-}8$ Decoder with Enable
   - (C) $8\text{-to-}1$ Multiplexer
   - (D) $3\text{-bit}$ Magnitude Comparator

4. **(2 Marks — MSQ)** Which of the following functions can be implemented using a **single** $4:1$ MUX (with select lines $A, B$, and inputs from $\{0, 1, C, \overline{C}\}$)?
   - (A) $F(A, B, C) = \sum m(0, 3, 5, 6)$
   - (B) $F(A, B, C, D) = \sum m(0, 1, 5, 15)$
   - (C) $F(A, B, C) = A \oplus B \oplus C$
   - (D) $F(A, B, C) = AB + BC + AC$

5. **(2 Marks — NAT)** Consider $F(A, B, C) = \overline{A}B + AC$. Between which two minterms (give the smaller minterm index) does a static-1 hazard exist when $A$ transitions while $B=1, C=1$?

---

### Mastery Test Answer Key & Solutions
1. **Answer: (B) 5**
   - Four $2\text{-to-}4$ decoders generate the 16 outputs, and one $2\text{-to-}4$ decoder decodes the 2 MSB bits to drive their Enable pins ($4 + 1 = 5$).
2. **Answer: 9.5**
   - $C_1$ is ready at $\max(3, 2) = 3\text{ ns}$.
   - $C_2$ is ready at $3 + 2 = 5\text{ ns}$, $C_3$ at $5 + 2 = 7\text{ ns}$, and $C_4$ at $7 + 2 = 9\text{ ns}$.
   - $S_3$ depends on $C_3$ ($7\text{ ns}$) plus $2.5\text{ ns} = 9.5\text{ ns}$. Since $9.5 > 9$, the worst-case stabilization time is **9.5 ns**.
3. **Answer: (B) $3\text{-to-}8$ Decoder with Enable**
   - The data input of the DEMUX acts as the Enable input of the decoder.
4. **Answer: (A), (C), (D)**
   - A $4:1$ MUX can implement ANY 3-variable function, so (A), (C), and (D) are all possible. (B) is a 4-variable function whose cofactors for $AB=00$ ($CD \in \{00, 01\} \implies \overline{C}$) and $AB=11$ ($CD=11 \implies CD$) require external gates for $CD$.
5. **Answer: 3**
   - When $B=1, C=1$, $A$ transitions between $011_2$ ($m_3$) and $111_2$ ($m_7$). Without the consensus term $BC$, $F$ can glitch `1 -> 0 -> 1` between $m_3$ and $m_7$. Smaller minterm index = **3**.

**Mastery Criteria**: Score $\ge 8/10$ without notes before moving to `03_Sequential_Circuits.md`.
