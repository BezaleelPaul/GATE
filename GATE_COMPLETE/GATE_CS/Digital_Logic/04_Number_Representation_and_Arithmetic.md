# 04. Number Representation and Arithmetic

- **Syllabus IDs**: `CS-DL-005`, `CS-DL-006`
- **Paper(s)**: CS
- **Sources**: `SRC-001`, `SRC-013`

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> "Number representation and arithmetic (fixed and floating point)." (`SRC-001`)

### Unique Syllabus IDs
- `CS-DL-005`: Number Systems, Complements & Fixed-Point Arithmetic
- `CS-DL-006`: IEEE 754 Floating-Point Representation & Arithmetic

### Prerequisites
- Basic binary positional notation (`0` and `1` weights as powers of $2$)

### Related CS/DA Topics
- **CS — Programming in C**: `int` overflow (undefined behavior in C for signed integers, modular wrap-around for unsigned), `float`/`double` precision loss (`IEEE 754`).
- **CS — Computer Organization & Architecture**: ALU signed/unsigned flags (`N, Z, V, C`), Booth's multiplication, FPU pipeline.
- **DA — Linear Algebra / ML**: Numerical stability, catastrophic cancellation, `float32` vs `float64` (and `bfloat16`/`float16`) precision trade-offs in gradient descent.

---

## B. Fundamentals

### 1. Why Multiple Representations Exist
Digital hardware only stores finite strings of bits (`0` and `1`). Yet programs need:
1. **Unsigned integers** (memory addresses, array indices),
2. **Signed integers** (temperatures, offsets, balances),
3. **Fractional numbers** with fixed precision (fixed-point DSP/embedded systems), and
4. **Scientific-scale real numbers** spanning tiny ($10^{-38}$) to huge ($10^{38}$) magnitudes (floating-point).

### 2. Positional Number Systems (Base-$r$)
A number $(d_{n-1}\dots d_1 d_0 \,.\, d_{-1}\dots d_{-k})_r$ in radix $r$ has value:
$$V = \sum_{i=-k}^{n-1} d_i \cdot r^i, \qquad 0 \le d_i < r$$
- **Base Conversion**:
  - **Integer part (Decimal $\to$ Base $r$)**: Repeatedly divide by $r$ and record remainders from bottom to top.
  - **Fractional part (Decimal $\to$ Base $r$)**: Repeatedly multiply by $r$ and record integer parts from top to bottom. *(Note: Some terminating decimal fractions like $0.1_{10}$ become non-terminating repeating binary fractions $0.0001100110011\dots_2$!)*

### 3. The Core Challenge of Signed Numbers
With $n$ bits, there are $2^n$ distinct bit patterns. How should we assign negative numbers so that:
- There is a **single representation of `0`**,
- **Addition and subtraction** use the **exact same adder hardware** for both signed and unsigned numbers, and
- **Overflow** is easy to detect?

---

## C. Complete Conceptual Coverage

### 1. Signed Integer Representations ($n$-bit)

| Property | Sign-Magnitude (SM) | 1's Complement | 2's Complement |
| :--- | :--- | :--- | :--- |
| **Representation of $+0$ / $-0$** | `000...0` / `100...0` (Two zeros!) | `000...0` / `111...1` (Two zeros!) | `000...0` only (Unique zero!) |
| **Range ($n$ bits)** | $[-(2^{n-1}-1),\; +(2^{n-1}-1)]$ | $[-(2^{n-1}-1),\; +(2^{n-1}-1)]$ | $[-2^{n-1},\; +(2^{n-1}-1)]$ |
| **8-bit Range** | $[-127,\; +127]$ | $[-127,\; +127]$ | $[-128,\; +127]$ |
| **Negation ($-x$)** | Flip MSB | Flip all $n$ bits ($\overline{x}$) | Flip all bits and add $1$ ($\overline{x} + 1$) |
| **Addition Hardware** | Complex (depends on signs & magnitudes) | Standard adder + **end-around carry** | Standard $n$-bit binary adder (ignore $C_{out}$) |
| **Sign Extension ($n \to m$)** | Move MSB, pad `0`s in middle | Copy MSB into all new upper bits | Copy MSB into all new upper bits |

**Why 2's Complement Dominates**:
1. Unique zero (`000...0`), eliminating `if (x == +0 || x == -0)` checks.
2. One extra negative number ($-2^{n-1}$, e.g., `-128` in 8-bit, which is its own 2's complement!).
3. Identical addition/subtraction circuitry to unsigned binary!

### 2. 2's Complement Overflow Detection
Overflow occurs when the true mathematical result of an addition/subtraction falls **outside** $[-2^{n-1},\; 2^{n-1}-1]$.
- **Key Rule 1 (Sign-Bit Observation)**:
  - Adding a positive and a negative number **can NEVER overflow**.
  - Adding two positive numbers overflows iff the result is negative (`MSB = 1`).
  - Adding two negative numbers overflows iff the result is positive (`MSB = 0`).
- **Key Rule 2 (Hardware Flag $V$)**:
  $$V = C_{n} \oplus C_{n-1}$$
  where $C_{n-1}$ is the carry **into** the MSB (sign bit) and $C_n$ is the carry **out of** the MSB!
  *(Note: Unsigned overflow is simply $C_n = 1$, whereas signed overflow is $C_n \oplus C_{n-1} = 1$.)*

### 3. Fixed-Point Representation ($Q_{m.f}$ Format)
A fixed-point number fixes the binary point at a predetermined position: $m$ integer bits (including sign bit if signed) and $f$ fractional bits, total width $n = m + f$.
- **Value (Signed 2's Complement $Q_{m.f}$)**:
  $$V = \text{Int}_{2\text{'s comp}}(B_{n-1}\dots B_0) \times 2^{-f}$$
- **Range**: $[-2^{m-1},\; 2^{m-1} - 2^{-f}]$
- **Resolution (Precision / Step Size)**: $2^{-f}$ (constant across the entire range!).
- **Limitation**: Cannot simultaneously represent very large ($10^{20}$) and very small ($10^{-20}$) numbers without a huge bit width.

### 4. IEEE 754 Floating-Point Standard
Floating-point represents numbers in normalized binary scientific notation:
$$V = (-1)^S \times (1.\text{Mantissa})_2 \times 2^{E - \text{Bias}}$$

#### Format Specifications
| Parameter | Single Precision (`float32`) | Double Precision (`float64`) |
| :--- | :--- | :--- |
| **Total Bits** | 32 bits | 64 bits |
| **Sign ($S$)** | 1 bit (bit 31) | 1 bit (bit 63) |
| **Biased Exponent ($E$)** | 8 bits (bits 30–23) | 11 bits (bits 62–52) |
| **Mantissa / Fraction ($M$)** | 23 bits (bits 22–0) | 52 bits (bits 51–0) |
| **Bias** | $2^{8-1} - 1 = \mathbf{127}$ | $2^{11-1} - 1 = \mathbf{1023}$ |
| **Normal $E$ Range** | $1 \le E \le 254$ ($e \in [-126, +127]$) | $1 \le E \le 2046$ ($e \in [-1022, +1023]$) |
| **Machine Epsilon ($\epsilon$)** | $2^{-23} \approx 1.19 \times 10^{-7}$ | $2^{-52} \approx 2.22 \times 10^{-16}$ |

#### All 5 Special / Normal Categories (IEEE 754)
Let $E_{max} = 255$ (single) or $2047$ (double):

| $E$ | $M$ | Category | Mathematical Value |
| :---: | :---: | :--- | :--- |
| $0$ | $0$ | **Signed Zero** | $(-1)^S \cdot 0$ (`+0.0` or `-0.0`) |
| $0$ | $\neq 0$ | **Denormalized (Subnormal)** | $(-1)^S \times (0.M)_2 \times 2^{1 - \text{Bias}}$ *(No implicit leading `1`! Smooth underflow to 0.)* |
| $1 \dots E_{max}-1$ | Any | **Normalized** | $(-1)^S \times (1.M)_2 \times 2^{E - \text{Bias}}$ *(Implicit leading `1` gives 24 / 53 bits of significand precision!)* |
| $E_{max}$ | $0$ | **Signed Infinity** | $(-1)^S \cdot \infty$ (`+Inf` or `-Inf`) |
| $E_{max}$ | $\neq 0$ | **NaN (Not a Number)** | Invalid results (e.g., $0/0$, $\sqrt{-1}$, $\infty - \infty$) |

#### Key Floating-Point Extremes (Single Precision)
- **Smallest positive subnormal**: $2^{-23} \times 2^{-126} = 2^{-149} \approx 1.40 \times 10^{-45}$.
- **Largest positive subnormal**: $(1 - 2^{-23}) \times 2^{-126}$.
- **Smallest positive normal**: $1.0 \times 2^{-126} \approx 1.18 \times 10^{-38}$.
- **Largest finite normal**: $(2 - 2^{-23}) \times 2^{127} \approx 3.40 \times 10^{38}$.

#### Floating-Point Arithmetic & Precision Pitfalls
1. **Addition/Subtraction**: Align exponents to the larger exponent (shift smaller mantissa right) $\to$ add/subtract mantissas $\to$ normalize $\to$ round (default IEEE 754 mode: **Round to Nearest, Ties to Even**).
2. **Swamping / Absorption**: Adding a tiny number to a huge number can lose the tiny number completely (e.g., in `float32`, $2^{24} + 1.0 = 2^{24}$ because $2^{24}$ has ULP $= 2.0$!).
3. **Non-Associativity**: $(a + b) + c \neq a + (b + c)$ in floating-point! (E.g., $(-10^{20} + 10^{20}) + 1 = 1$, whereas $-10^{20} + (10^{20} + 1) = 0$.)

---

## D. Mathematical Treatment

### 1. Value Formula for $n$-Bit 2's Complement
In an $n$-bit 2's complement number $B = b_{n-1}b_{n-2}\dots b_1 b_0$, the MSB $b_{n-1}$ has **negative weight** $-2^{n-1}$:
$$V(B) = -b_{n-1} \cdot 2^{n-1} + \sum_{i=0}^{n-2} b_i \cdot 2^i$$
**Proof that $\overline{B} + 1 = -V(B)$**:
Since $\overline{b_i} = 1 - b_i$:
$$\begin{aligned}
V(\overline{B}) + 1 &= -(1 - b_{n-1})2^{n-1} + \sum_{i=0}^{n-2}(1 - b_i)2^i + 1 \\
&= \left(-2^{n-1} + \sum_{i=0}^{n-2} 2^i + 1\right) + b_{n-1}2^{n-1} - \sum_{i=0}^{n-2} b_i 2^i \\
&= \left(-2^{n-1} + (2^{n-1} - 1) + 1\right) - V(B) = -V(B)
\end{aligned}$$

### 2. Proof of Overflow Formula $V = C_n \oplus C_{n-1}$
At the sign-bit Full Adder (bit $n-1$), the inputs are $A_{n-1}, B_{n-1}, C_{n-1}$ and the outputs are $S_{n-1}, C_n$:
$$2 C_n + S_{n-1} = A_{n-1} + B_{n-1} + C_{n-1}$$
- Case 1: $A_{n-1} = B_{n-1} = 0$ (both non-negative). Then $2 C_n + S_{n-1} = C_{n-1} \in \{0, 1\}$, so $C_n = 0$ always. Overflow occurs iff $S_{n-1} = 1$, which happens iff $C_{n-1} = 1 \implies C_n \oplus C_{n-1} = 0 \oplus 1 = 1$.
- Case 2: $A_{n-1} = B_{n-1} = 1$ (both negative). Then $2 C_n + S_{n-1} = 2 + C_{n-1} \in \{2, 3\}$, so $C_n = 1$ always. Overflow occurs iff $S_{n-1} = 0$, which happens iff $C_{n-1} = 0 \implies C_n \oplus C_{n-1} = 1 \oplus 0 = 1$.
- Case 3: $A_{n-1} \neq B_{n-1}$ (opposite signs). Then $2 C_n + S_{n-1} = 1 + C_{n-1} \in \{1, 2\}$. If $C_{n-1} = 0 \implies C_n = 0$; if $C_{n-1} = 1 \implies C_n = 1$. Thus $C_n = C_{n-1}$ always, so $C_n \oplus C_{n-1} = 0$ (never overflows!).

### 3. Common Mistakes
1. **Forgetting the Implicit `1` in Normalized IEEE 754**: Writing $(0.M)_2$ instead of $(1.M)_2$ when $1 \le E \le E_{max}-1$.
2. **Using Bias $127$ for Subnormal Exponents**: Subnormal numbers ($E=0$) use exponent $2^{1 - \text{Bias}} = 2^{-126}$ (NOT $2^{-127}$!), so that the transition between largest subnormal and smallest normal is continuous!
3. **Treating $C_{out} = 1$ as Signed Overflow**: In 2's complement, `(-1) + (+1) = 1111 + 0001 = (1)0000` has $C_{out} = 1$ and $C_{n-1} = 1 \implies V = 1 \oplus 1 = 0$ (no overflow!).

---

## E. Worked Examples

### Example 1 (Beginner): 2's Complement Overflow Check
Perform $(-100)_{10} + (-40)_{10}$ in 8-bit 2's complement and check for overflow.

**Solution**:
- $+100 = 01100100_2 \implies -100 = 10011100_2$ (`0x9C`).
- $+40 = 00101000_2 \implies -40 = 11011000_2$ (`0xD8`).
- Add bit-by-bit:
  ```
    1 1 0 0 1 0 0 0  (carries: C8=1, C7=0!)
      1 0 0 1 1 1 0 0  (-100)
    + 1 1 0 1 1 0 0 0  (-40)
    -----------------
  (1) 0 1 1 1 0 1 0 0  (0x74 = +116!)
  ```
- $C_8 = 1$, $C_7 = 0 \implies V = 1 \oplus 0 = 1$ (**Overflow!** Both operands negative, result `+116` is positive because $-140 < -128$).

### Example 2 (Intermediate): Fixed-Point $Q_{4.4}$ Representation
Represent $-3.375_{10}$ in 8-bit signed $Q_{4.4}$ format (4 integer bits including sign, 4 fractional bits) in hex.

**Solution**:
- Scale by $2^4 = 16$: $-3.375 \times 16 = -54$.
- $+54_{10} = 00110110_2$.
- 2's complement of $54$: `11001001 + 1 = 11001010_2` = **`0xCA`**.
- *Check*: $(-128 + 64 + 8 + 2) / 16 = -54 / 16 = -3.375$.

### Example 3 (GATE-Level): Decimal $\to$ IEEE 754 Single & Double Precision
Convert $-13.625_{10}$ to IEEE 754 Single Precision (32-bit) and Double Precision (64-bit) hexadecimal.

**Solution**:
1. **Sign**: Negative $\implies S = 1$.
2. **Binary Magnitude**:
   - $13_{10} = 1101_2$.
   - $0.625_{10} = 0.5 + 0.125 = 0.101_2$.
   - $13.625_{10} = 1101.101_2$.
3. **Normalize**: $1101.101_2 = 1.101101_2 \times 2^3$ ($e = 3$, fraction $= 101101$).
4. **Single Precision (32-bit, Bias = 127)**:
   - $E = 3 + 127 = 130 = 10000010_2$.
   - Bits: `1 | 10000010 | 10110100000000000000000`
   - Group into nibbles: `1100 0001 0101 1010 0000 0000 0000 0000` = **`0xC15A0000`**.
5. **Double Precision (64-bit, Bias = 1023)**:
   - $E = 3 + 1023 = 1026 = 10000000010_2$.
   - Bits: `1 | 10000000010 | 10110100...0` (52 mantissa bits).
   - First 16 bits: `1100 0000 0010 1011` (`C02B`), next `0100` (`4`), rest `0` = **`0xC02B400000000000`**.

### Example 4 (Tricky): IEEE 754 Hex $\to$ Decimal & Precision Loss
1. Decode IEEE 754 single-precision `0xC2368000`.
2. What is the value of `(float32)(2^24 + 1) - (float32)(2^24)`?

**Solution**:
1. `0xC2368000` in binary: `1100 0010 0011 0110 1000 0000 0000 0000`.
   - $S = 1$ (negative)
   - $E = 10000100_2 = 132 \implies e = 132 - 127 = 5$.
   - $M = 0110110100\dots_2$.
   - Value $= -1 \times (1.01101101)_2 \times 2^5 = -(101101.101)_2 = -(32 + 8 + 4 + 1 + 0.5 + 0.125) = \mathbf{-45.625}$.
2. For $2^{24}$ (`1.0 x 2^24`), the LSB of the 23-bit mantissa has weight $2^{-23} \times 2^{24} = 2^1 = 2$.
   - The next representable `float32` after $2^{24}$ is $2^{24} + 2$!
   - Under Round-to-Nearest-Even, $2^{24} + 1$ is halfway between $2^{24}$ (even LSB `0`) and $2^{24} + 2$ (odd LSB `1`), so it rounds to **$2^{24}$**.
   - Therefore, `(float32)(2^24 + 1) - (float32)(2^24) = 0.0`!

---

## F. GATE Problem-Solving

1. **Fast IEEE 754 Hex Decoding**:
   - Write only the first 3–4 hex digits in binary (the rest are usually zeros).
   - Bit 31 = Sign; Bits 30–23 = $E$; subtract 127 to get $e$.
   - Shift the binary point of `1.M` right by $e$ places (if $e \ge 0$) or left by $|e|$ places (if $e < 0$).
2. **Count of Representable Numbers in IEEE 754**:
   - Between $2^k$ and $2^{k+1}$ (for normal range), there are exactly $2^{23}$ (`float32`) or $2^{52}$ (`float64`) evenly spaced numbers with spacing (ULP) $= 2^{k - 23}$.
3. **Minimum Bits for 2's Complement**:
   - If you need to represent $X$, check $[-2^{n-1}, 2^{n-1}-1]$. Watch the asymmetry: `+128` needs **9 bits**, while `-128` fits in **8 bits**!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1 (ORIGINAL PRACTICE — MCQ)
What is the IEEE 754 single-precision hexadecimal representation of $-0.375_{10}$?
- (A) `0x3EC00000`
- (B) `0xBEC00000`
- (C) `0xBE400000`
- (D) `0xBF400000`

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(B) `0xBEC00000`**
- **Derivation**:
  - $S = 1$.
  - $0.375 = \frac{3}{8} = 0.011_2 = 1.1_2 \times 2^{-2}$.
  - $E = -2 + 127 = 125 = 01111101_2$.
  - $M = 1000\dots_2$.
  - Bits: `1 | 01111101 | 1000...` = `1011 1110 1100 0000 ...` = `0xBEC00000`.
- **Why distractors are wrong**:
  - (A) `+0.375` ($S=0$).
  - (C) `0xBE400000` has $E=124$ ($e=-3$), giving $-1.5 \times 2^{-3} = -0.1875$.
  - (D) `0xBF400000` has $E=126$ ($e=-1$), giving $-1.5 \times 2^{-1} = -0.75$.
</details>

### Q2 (ORIGINAL PRACTICE — MSQ)
Which of the following statements about 8-bit 2's complement arithmetic are TRUE?
- (A) Adding `0x7F` and `0x01` sets the overflow flag $V = 1$.
- (B) Adding `0xFF` and `0x01` sets the carry-out $C_8 = 1$ and overflow flag $V = 0$.
- (C) The 2's complement of `-128` (`0x80`) is `-128` (`0x80`).
- (D) Adding `-60` and `-68` causes signed overflow.

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(A), (B), (C)**
- **Derivation**:
  - (A) `0x7F` ($+127$) + `0x01` ($+1$) = `0x80` ($-128$). True: $+128$ overflows 8-bit 2's complement, $V=1$.
  - (B) `0xFF` ($-1$) + `0x01` ($+1$) = `(1)00000000` ($0$). $C_8=1$, $C_7=1 \implies V = 1 \oplus 1 = 0$. True.
  - (C) `~0x80 + 1 = 0x7F + 1 = 0x80`. True.
  - (D) $-60 + (-68) = -128$, which IS within $[-128, +127]$! No overflow. False.
</details>

### Q3 (ORIGINAL PRACTICE — NAT)
What decimal value is represented by the IEEE 754 single-precision hexadecimal number `0x41A40000`?

<details>
<summary>Solution</summary>

- **Answer**: **20.5**
- **Derivation**:
  - `0x41A40000` = `0100 0001 1010 0100 0000 ...`
  - $S = 0$ (positive).
  - $E = 10000011_2 = 131 \implies e = 131 - 127 = 4$.
  - $M = 0100100\dots_2$.
  - Value $= 1.01001_2 \times 2^4 = 10100.1_2 = 16 + 4 + 0.5 = \mathbf{20.5}$.
</details>

### Q4 (ORIGINAL PRACTICE — MCQ)
How many distinct positive normal numbers are representable in IEEE 754 single-precision (`float32`) strictly between $4.0$ and $8.0$ (excluding $4.0$ and $8.0$)?
- (A) $2^{22} - 1$
- (B) $2^{23} - 1$
- (C) $2^{23}$
- (D) $2^{24} - 1$

<details>
<summary>Solution & Distractor Analysis</summary>

- **Answer**: **(B) $2^{23} - 1$**
- **Derivation**:
  - $4.0 = 1.0 \times 2^2$ ($E = 129, M = 0$).
  - $8.0 = 1.0 \times 2^3$ ($E = 130, M = 0$).
  - All numbers in $[4.0, 8.0)$ share $E = 129$, with $2^{23}$ possible mantissas $M \in \{0, 1, \dots, 2^{23}-1\}$.
  - Excluding $M = 0$ (which is $4.0$), there are $2^{23} - 1$ numbers strictly between $4.0$ and $8.0$.
- **Why distractors are wrong**:
  - (C) $2^{23}$ includes $4.0$ itself.
  - (A), (D) Off-by-one exponent/mantissa bit count errors.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q13` | CS 2024 | MCQ (1M) | 2's Complement Overflow/Underflow | `B` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q25` | CS 2025 | MSQ (1M) | Sign Extension in 2's Complement Representation | `B;D` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q22` | CS 2026 | MSQ (1M) | 8-Bit Sign-Magnitude Arithmetic Overflow | `B;C` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q36` | CS 2026 | MCQ (2M) | IEEE 754 Single-Precision Floating-Point Addition | `C` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **8-bit 2's Complement Range**: $[-128, +127]$ ($[-2^{n-1}, 2^{n-1}-1]$).
- **Signed Overflow**: $V = C_n \oplus C_{n-1}$.
- **IEEE 754 Single (32-bit)**: $1\text{ S} + 8\text{ E (Bias 127)} + 23\text{ M}$.
- **IEEE 754 Double (64-bit)**: $1\text{ S} + 11\text{ E (Bias 1023)} + 52\text{ M}$.
- **Normal Value**: $(-1)^S (1.M)_2 \times 2^{E - \text{Bias}}$ ($1 \le E \le E_{max}-1$).
- **Subnormal Value**: $(-1)^S (0.M)_2 \times 2^{1 - \text{Bias}}$ ($E = 0, M \neq 0$).
- **Specials**: $E=0, M=0 \to \pm 0$; $E=E_{max}, M=0 \to \pm \infty$; $E=E_{max}, M\neq 0 \to \text{NaN}$.

### Mistakes to Avoid
1. Using $2^{-127}$ instead of $2^{-126}$ for single-precision subnormal numbers.
2. Confusing unsigned carry-out ($C_n$) with signed overflow ($C_n \oplus C_{n-1}$).
3. Forgetting that `+128` requires 9 bits in 2's complement (8 bits only goes up to `+127`).

### Quick Recall Questions
1. *What is the bias in IEEE 754 double precision?* $\to 1023$.
2. *Which signed representation has two zeros (`+0` and `-0`)?* $\to$ Sign-Magnitude and 1's Complement (and IEEE 754 floating-point!).
3. *What is the ULP (spacing) between consecutive `float32` numbers in $[1.0, 2.0)$?* $\to 2^{-23}$.

---

## J. Mastery Test

**Time**: 15 Minutes | **Total Marks**: 10 | **Negative Marking**: $-1/3$ for MCQs, $0$ for MSQ/NAT.

1. **(2 Marks — MCQ)** What is the IEEE 754 single-precision representation of $25.125_{10}$ in hexadecimal?
   - (A) `0x41C90000`
   - (B) `0x41C88000`
   - (C) `0x42490000`
   - (D) `0xC1C90000`

2. **(2 Marks — NAT)** What is the smallest positive **normal** number in a custom 10-bit IEEE-754-like floating-point format with 1 sign bit, 4 exponent bits (bias $= 7$), and 5 mantissa bits? Express your answer as a decimal fraction $1/N$ and enter $N$.

3. **(2 Marks — MSQ)** Which of the following statements are TRUE?
   - (A) In 6-bit 2's complement, the number `-32` is representable.
   - (B) In 6-bit 1's complement, the number `-32` is representable.
   - (C) Sign-extending the 4-bit 2's complement number `1011` to 8 bits gives `11111011`.
   - (D) IEEE 754 `float32` addition is associative.

4. **(2 Marks — MCQ)** In 8-bit 2's complement arithmetic, two numbers $X = \text{0x64}$ ($+100$) and $Y = \text{0x32}$ ($+50$) are added. What are the Carry-out ($C_8$) and Overflow ($V$) flags?
   - (A) $C_8 = 0, V = 0$
   - (B) $C_8 = 0, V = 1$
   - (C) $C_8 = 1, V = 0$
   - (D) $C_8 = 1, V = 1$

5. **(2 Marks — NAT)** In a signed 8-bit $Q_{3.5}$ fixed-point format (3 integer bits including sign, 5 fractional bits), what is the decimal value of the bit pattern `11101000`? (Enter as a negative decimal number, e.g., `-1.25`.)

---

### Mastery Test Answer Key & Solutions
1. **Answer: (A) `0x41C90000`**
   - $25.125 = 11001.001_2 = 1.1001001_2 \times 2^4$.
   - $S = 0$, $E = 4 + 127 = 131 = 10000011_2$, $M = 10010010\dots_2$.
   - `0 | 10000011 | 1001001000...` = `0100 0001 1100 1001 0000 ...` = `0x41C90000`.
2. **Answer: 64**
   - Smallest positive normal has $E = 1$, $M = 0 \implies e = 1 - \text{Bias} = 1 - 7 = -6$.
   - Value $= 1.0 \times 2^{-6} = 1/64 \implies N = 64$.
3. **Answer: (A), (C)**
   - (A) True: 6-bit 2's complement range is $[-32, +31]$.
   - (B) False: 6-bit 1's complement range is $[-31, +31]$.
   - (C) True: Sign extension replicates the MSB (`1`) into upper bits.
   - (D) False: Floating-point addition is NOT associative due to rounding.
4. **Answer: (B) $C_8 = 0, V = 1$**
   - $100 + 50 = 150 = 10010110_2$ (`0x96`). It fits in 8 unsigned bits ($C_8 = 0$), but overflows 8-bit signed 2's complement ($150 > 127$), so $V = 1$.
5. **Answer: -0.75**
   - `11101000` in 8-bit 2's complement is $-24$ (since `~11101000 + 1 = 00010111 + 1 = 00011000 = 24`).
   - Divide by $2^5 = 32$: $-24 / 32 = -3/4 = \mathbf{-0.75}$.

**Mastery Criteria**: Score $\ge 8/10$ without notes before moving to Computer Organization & Architecture.
