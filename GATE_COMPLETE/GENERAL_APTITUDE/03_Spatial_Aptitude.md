# 03. Spatial Aptitude

- **Syllabus IDs**: `GA-SA-001`
- **Paper(s)**: GA (Common to GATE CS & GATE DA)
- **Sources**: `SRC-003` (GATE 2027 GA Official Syllabus)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
- **`GA-SA-001`**: *"Transformation of shapes: translation, rotation, scaling, mirroring, assembling, and grouping paper folding, cutting, and patterns in 2 and 3 dimensions."*

### Unique Syllabus ID
| ID | Sub-Topic | Core Focus |
|---|---|---|
| `GA-SA-001` | 2D/3D Spatial Transformations, Paper Folding & Cutting | Rigid motions (translation, rotation), reflections (mirroring), scaling, 2D/3D assembling, paper folding/punching, cube nets & unfolding, painted cube slicing |

### Prerequisites
- None (foundational visual-geometric module). Basic 2D/3D coordinate intuition helps.

### Related CS/DA Topics
- **GATE Weightage**: Spatial Aptitude was introduced in GATE 2021 and typically contributes **2–4 marks** (1–2 questions) in the General Aptitude section of both **GATE CS** and **GATE DA**.
- **CS/DA Connections**: Transformation matrices ($R_\theta, M$) directly connect to **2D/3D Computer Graphics**, **Linear Algebra** (orthogonal matrices, determinant $\pm 1$, chirality/orientation), and **Data Augmentation** in Computer Vision (DA).

---

## B. Fundamentals

### What Is Spatial Aptitude?
Spatial aptitude is the ability to mentally (and algebraically) track how a 2D or 3D object changes when you move, turn, flip, fold, cut, or assemble it—without losing track of **which part is where**.

### The 4 Elementary Geometric Transformations
1. **Translation (Shift)**: Moves every point by a fixed vector $(t_x, t_y)$. Preserves size, shape, and orientation.
2. **Rotation**: Turns the shape around a pivot point (2D) or axis (3D) by angle $\theta$ (conventionally positive = **counterclockwise (CCW)**, negative = **clockwise (CW)**). Preserves size, shape, and **handedness (orientation)**.
3. **Mirroring (Reflection)**: Flips the shape across a mirror line (2D) or mirror plane (3D). Preserves size and shape, but **reverses orientation (chirality)**—just as your left hand becomes a right hand in a mirror!
4. **Scaling**: Multiplies lengths by a scale factor $k > 0$. Preserves angles and shape (similarity), changes area by $k^2$ and volume by $k^3$.

### Why "Orientation / Chirality" Is the #1 Concept in Spatial Aptitude
Imagine an asymmetric letter **`F`** or **`P`** on a transparent sheet:
- **In 2D**: You can **rotate** `F` in the plane as much as you want, and it will *never* become its mirror image. To get the mirror image, you must **flip (reflect)** it out of the plane.
- **In 3D**: A right-handed screw or a standard die (where $1, 2, 3$ around a corner go clockwise vs counterclockwise) can **never** be rotated in 3D space to match its mirror image!

```
Original 'F'      Rotated 90° CW       Mirrored (Vertical Axis)
   +---               |                   ---+
   |                  +--+                   |
   +--                |  |                 --+
   |                                         |
(Orientation +1)   (Orientation +1)     (Orientation -1)
```

---

## C. Complete Conceptual Coverage

### 1. Mirroring (2D Reflections) & Water Images
- **Vertical Mirror** (placed on the right/left, i.e., reflection across a vertical line $x = c$):
  - **Left $\leftrightarrow$ Right** swaps; **Top and Bottom** stay unchanged.
  - Letters unchanged by vertical mirror: `A, H, I, M, O, T, U, V, W, X, Y`.
- **Horizontal Mirror / Water Image** (placed below/above, i.e., reflection across a horizontal line $y = c$):
  - **Top $\leftrightarrow$ Bottom** swaps; **Left and Right** stay unchanged.
  - Letters unchanged by horizontal mirror: `B, C, D, E, H, I, K, O, X`.
- **Order of Reflection & Rotation**: They do **NOT** commute! Always apply transformations in the exact order stated, or compute the composite matrix.

### 2. Paper Folding and Cutting / Punching
When a sheet of paper is folded and punched/cut, **unfolding reverses the folds in Last-In, First-Out (LIFO) order**—identical to a **stack**!
- **Key Rule**: Unfolding across a crease line is mathematically a **mirror reflection** across that crease line.
- **Layer Counting**:
  - Each full fold doubles the number of paper layers ($k$ folds $\implies 2^k$ layers).
  - A punch strictly inside the folded region pierces all layers, creating $2^k$ holes upon unfolding.
  - **Edge Case**: A punch/cut **centered on a fold crease** merges pairs of holes across that crease into a single larger cut (e.g., a semicircle cut on a crease unfolds into a full circle!).

```
Step 1: Square      Step 2: Fold Right->Left   Step 3: Fold Top->Bottom   Step 4: Punch at (•)
+-------+           +---+                      +---+                      +---+
|       |    ==>    |   |               ==>    |   |               ==>    | • |
|       |           |   |                      +---+                      +---+
+-------+           +---+
                                        Unfold Top<-Bottom:        Unfold Left->Right:
                                        +---+                      +-------+
                                        | • |                      | •   • |
                                        | • |                      | •   • |
                                        +---+                      +-------+
```

### 3. Cube Unfolding (2D Nets $\leftrightarrow$ 3D Cubes)
A cube has **6 faces, 12 edges, 8 vertices**. There are **11 distinct valid 2D nets** that fold into a cube.
- **Opposite Faces Rule** (works on *every* valid net):
  1. **Straight-line rule**: In any row or column of 3 or 4 squares, two squares separated by **exactly one square** are **opposite** each other when folded.
  2. **Z / L-step rule**: Move 1 step along one axis, turn $90^\circ$ and move 1 step, then turn $90^\circ$ in the opposite direction and move 1 step (a Z-shape of 4 squares) — the two ends of the Z are **opposite** faces!
- **Adjacency Rule**: Opposite faces can **never** share an edge or a vertex in the folded 3D cube! This alone eliminates 70–80% of wrong options in GATE cube-folding MCQs.
- **Face Orientation (Arrows/Symbols on Faces)**:
  - Track the **cyclic order** (CW vs CCW) of 3 faces meeting at a corner. Folding a net *into* the page vs *out of* the page flips the visible face! Usually GATE specifies *"folded to form a cube with printed patterns on the outside"*.

```
Standard 'T' / Cross Net (6 faces: T=Top, Bo=Bottom, F=Front, Ba=Back, L=Left, R=Right)
      [ Ba ]
[ L ] [ T  ] [ R ]
      [ F  ]
      [ Bo ]

Opposite pairs by Straight-Line Rule:
- L <-> R  (separated by T)
- Ba <-> F (separated by T)
- T <-> Bo (separated by F)
```

### 4. Painted Cube Slicing ($n \times n \times n$)
Suppose a large cube of side $n$ (painted on all 6 outer faces) is cut into $n^3$ unit cubes ($n \ge 2$):
- **3 faces painted** (Corners): Always **$8$** (one at each vertex).
- **2 faces painted** (Edge-interiors): Each of the $12$ edges has $n - 2$ non-corner cubes $\implies \mathbf{12(n - 2)}$.
- **1 face painted** (Face-interiors): Each of the $6$ faces has $(n-2)^2$ interior cubes $\implies \mathbf{6(n - 2)^2}$.
- **0 faces painted** (Hidden core): An inner $(n-2)^3$ cube $\implies \mathbf{(n - 2)^3}$.
- **Sanity Check**: $8 + 12(n-2) + 6(n-2)^2 + (n-2)^3 = \big(2 + (n-2)\big)^3 = n^3$.

### 5. Assembling and Grouping Shapes
- **2D Tangram / Jigsaw**: Count **total area**, **number of vertices/edges**, and **interior angles** (e.g., $90^\circ, 45^\circ, 60^\circ$). Two pieces with $45^\circ$ corners can combine to form a $90^\circ$ corner.
- **3D Block Counting / Isometric Views**: Slice the 3D object by **horizontal layers** (bottom to top) or **vertical columns** to avoid missing hidden blocks supporting upper layers.

---

## D. Mathematical Treatment

### 1. Matrix Representation of 2D Rigid Transformations
Every point $(x, y)^T \in \mathbb{R}^2$ transforms linearly around the origin as:
- **CCW Rotation by $\theta$**:
  $$R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}, \qquad \det R(\theta) = \cos^2\theta + \sin^2\theta = +1$$
  Key special cases:
  - $R(90^\circ): (x, y) \mapsto (-y, x)$
  - $R(180^\circ): (x, y) \mapsto (-x, -y)$
  - $R(270^\circ\text{ CCW} = 90^\circ\text{ CW}): (x, y) \mapsto (y, -x)$
- **Reflections**:
  - Across $x$-axis ($y=0$): $M_x = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, $(x,y) \mapsto (x, -y)$, $\det M_x = -1$.
  - Across $y$-axis ($x=0$): $M_y = \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}$, $(x,y) \mapsto (-x, y)$, $\det M_y = -1$.
  - Across $y = x$: $M_{y=x} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, $(x,y) \mapsto (y, x)$, $\det = -1$.
  - Across $y = -x$: $M_{y=-x} = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}$, $(x,y) \mapsto (-y, -x)$, $\det = -1$.

### 2. Determinant Invariant & Composition Law
Because $\det(AB) = \det(A)\det(B)$:
- **Any composition of rotations** has $\det = (+1)(+1) = +1$ (orientation-preserving).
- **Two reflections** have $\det = (-1)(-1) = +1$, so **two reflections across intersecting lines equal a rotation** (by $2\alpha$, where $\alpha$ is the angle between the lines!).
- **A rotation + a reflection** has $\det = (+1)(-1) = -1$ (orientation-reversing $\implies$ still a reflection!).

**Example**: $90^\circ$ CCW rotation followed by reflection across the $x$-axis:
$$M_x R(90^\circ) = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} = M_{y=-x}$$
Notice $\det = -1$: the net result is a **reflection across the line $y = -x$**.

### 3. Common Mistakes
1. **Confusing CW vs CCW rotation**: Always verify with a single vector like $(1, 0)$ ($+x$ axis): $90^\circ$ CCW sends $(1, 0) \to (0, 1)$ ($+y$ axis).
2. **Unfolding paper in the wrong order**: Unfolding Fold 1 before Fold 2 gives the wrong symmetry when folds are asymmetric (e.g., diagonal + vertical fold). Always unfold **LIFO**!
3. **Painted cube with $n=1$**: The formulas $12(n-2), 6(n-2)^2, (n-2)^3$ assume $n \ge 2$ (for $n=1$, there is 1 cube with all 6 faces painted).
4. **Assuming 2D area conservation fails**: Assembling/rearranging pieces without overlap **always** preserves total area (2D) or total volume (3D).

---

## E. Worked Examples

### Example 1 (Beginner — 2D Rotation & Mirroring)
**Question**: A point $P = (3, 1)$ is first rotated by $90^\circ$ counterclockwise about the origin, and then reflected across the $x$-axis. What are its final coordinates?

**Solution**:
1. Rotate $(3, 1)$ by $90^\circ$ CCW: $(x, y) \mapsto (-y, x) \implies (-1, 3)$.
2. Reflect $(-1, 3)$ across the $x$-axis: $(x, y) \mapsto (x, -y) \implies \mathbf{(-1, -3)}$.
*(Matches $M_{y=-x}(3, 1) = (-1, -3)$.)*

---

### Example 2 (Intermediate — Diagonal Paper Folding & Punching)
**Question**: A square sheet of paper occupies $[0, 8] \times [0, 8]$.
1. First, it is folded along the main diagonal $y = x$ (bringing the bottom-right triangle onto the top-left triangle, so $x \le y$).
2. Second, it is folded along the other diagonal $y = 8 - x$ (bringing the top-right onto the bottom-left, so $x + y \le 8$).
3. A single hole is punched at $(2, 4)$.

List the coordinates of all holes when the paper is completely unfolded.

**Solution**:
Unfold in **LIFO order** (undo Fold 2, then undo Fold 1):
1. Start with hole: $(2, 4)$.
2. Undo Fold 2 (reflect across $y = 8 - x$, which maps $(x, y) \mapsto (8 - y, 8 - x)$):
   $$(2, 4) \mapsto (8 - 4, 8 - 2) = (4, 6)$$
   Current holes: $\{(2, 4), (4, 6)\}$.
3. Undo Fold 1 (reflect across $y = x$, which maps $(x, y) \mapsto (y, x)$):
   $$(2, 4) \mapsto (4, 2), \qquad (4, 6) \mapsto (6, 4)$$
4. Final 4 holes: **$(2, 4), (4, 6), (4, 2), (6, 4)$** — forming a diamond centered at $(4, 4)$.

---

### Example 3 (GATE-Level — Cube Net & Opposite Faces)
**Question**: A cube net consists of 6 squares numbered 1 to 6:
```
      [ 1 ]
[ 2 ] [ 3 ] [ 4 ]
            [ 5 ] [ 6 ]
```
Which face is opposite to face **2**, and which face is opposite to face **1**?

**Solution**:
- **Straight-line rule** in row 2 (`[2][3][4]`): `2` and `4` are separated by `3` $\implies$ **2 is opposite to 4**.
- **Z-step rule** for `1–3–4–5`: `1` $\to$ down to `3` $\to$ right to `4` $\to$ down to `5` forms a Z-shape $\implies$ **1 is opposite to 5**.
- By elimination, the remaining pair **3 is opposite to 6** (also confirmed by Z-step `3–4–5–6`: `3` $\to$ right to `4` $\to$ down to `5` $\to$ right to `6`).

---

### Example 4 (Tricky — Painted Cube Slicing)
**Question**: A $4 \times 4 \times 4$ wooden cube is painted red on all 6 faces and then cut into $64$ unit cubes ($1 \times 1 \times 1$). How many unit cubes have **at least two** faces painted red?

**Solution**:
Using the formulas for $n = 4$:
- $3$ faces painted (corners) $= 8$.
- $2$ faces painted (edge interiors) $= 12(4 - 2) = 24$.
- **"At least two"** $= 8 + 24 = \mathbf{32}$ unit cubes.
*(Trap: Giving $24$ as the answer forgets the $8$ corner cubes which have 3 faces painted, and $3 \ge 2$!)*

---

## F. GATE Problem-Solving Strategies

1. **Test Chirality (Orientation) First**:
   In 2D/3D rotation questions, pick an asymmetric feature (like an arrow, `L`-shape, or corner label) and check whether the option is a **rotation** ($\det = +1$) or a **mirror** ($\det = -1$). This eliminates mirror-image traps immediately.
2. **Coordinate-Tagging for Paper Folding**:
   If visualising diagonal or multi-step folds feels error-prone, assign simple coordinates like $[0, 4] \times [0, 4]$ and apply exact reflection formulas! It takes 20 seconds and is 100% error-proof.
3. **Opposite-Pair Elimination in Cube Nets**:
   Find the 3 opposite pairs $(A, A'), (B, B'), (C, C')$ from the net. Any 3D cube option showing *both* $A$ and $A'$ as visible adjacent faces is **impossible** (eliminate it!).
4. **Angle-Tracking on Clockwise/Counterclockwise Faces**:
   If a 3D cube option has valid non-opposite visible faces, check their **cyclic order** (CW vs CCW) around the shared vertex against the net.

---

## G. Practice (`ORIGINAL PRACTICE`)

> All questions below are **ORIGINAL PRACTICE** problems.

### Q1 (MCQ — 1 Mark — Mirroring & Rotation)
A 2D shape in the $xy$-plane is first reflected across the $y$-axis, and then rotated by $180^\circ$ about the origin. This combined transformation is equivalent to:
(A) Rotation by $90^\circ$ clockwise about the origin
(B) Reflection across the $x$-axis
(C) Reflection across the line $y = x$
(D) Rotation by $180^\circ$ about the origin

### Q2 (MCQ — 1 Mark — Cube Unfolding)
In the cube net below, which face is opposite to face **P**?
```
[ P ] [ Q ]
      [ R ] [ S ] [ T ]
                  [ U ]
```
(A) R
(B) S
(C) T
(D) U

### Q3 (NAT — 2 Marks — Painted Cube)
A solid $5 \times 5 \times 5$ cube is painted blue on all 6 faces and cut into $125$ identical $1 \times 1 \times 1$ unit cubes. How many unit cubes have **exactly one** face painted blue?

### Q4 (NAT — 2 Marks — Paper Folding & Punching)
A rectangular sheet of paper is folded **3 times**, each time halving the area completely (right-to-left, top-to-bottom, and again right-to-left). A circular hole is punched strictly in the interior of the final folded region (not touching any edge or crease). How many holes will appear when the sheet is completely unfolded?

### Q5 (MSQ — 2 Marks — Transformation Invariants)
Which of the following statements are **ALWAYS TRUE** for any 2D polygon?
(A) Rotating a polygon preserves its orientation (clockwise vs counterclockwise vertex order).
(B) Reflecting a polygon across a line preserves its area and perimeter.
(C) Two consecutive reflections across two perpendicular lines are equivalent to a $180^\circ$ rotation about their intersection point.
(D) Scaling a polygon by a factor of $3$ triples its area.

### Q6 (MCQ — 2 Marks — 2D Assembling)
You are given four identical right-angled isosceles triangles, each with legs of length $2\text{ cm}$ and hypotenuse $2\sqrt{2}\text{ cm}$. Which of the following shapes **CANNOT** be formed by arranging all four triangles without overlap?
(A) A square of side $2\sqrt{2}\text{ cm}$
(B) A rectangle of dimensions $4\text{ cm} \times 2\text{ cm}$
(C) A right-angled isosceles triangle of legs $4\text{ cm}$
(D) A square of side $4\text{ cm}$

---

### Detailed Solutions (Section G)

- **Q1 — Answer: (B)**
  - **Explanation**: Reflect $(x, y)$ across $y$-axis $\to (-x, y)$. Rotate $(-x, y)$ by $180^\circ$ $\to (x, -y)$, which is **reflection across the $x$-axis**.
  - **Check via $\det$**: $\det = (-1)(+1) = -1$ (must be a reflection, eliminating A and D).

- **Q2 — Answer: (B)**
  - **Explanation**: Using the Z-step rule on `P–Q–R–S`: `P` $\to$ right to `Q` $\to$ down to `R` $\to$ right to `S` $\implies$ **P is opposite to S**. (Also `Q` is opposite to `T` via `Q–R–S–T`? Wait: `Q–R–S–T` is an L-turn at R and continues straight `R–S–T`, so `R` is opposite to `T`, and `Q` is opposite to `U` via `Q–R–S–T–U`.)

- **Q3 — Answer: `54`**
  - **Explanation**: For $n = 5$, cubes with exactly 1 face painted $= 6(n - 2)^2 = 6(5 - 2)^2 = 6 \times 9 = \mathbf{54}$.

- **Q4 — Answer: `8`**
  - **Explanation**: Each full fold doubles the number of layers: $2^3 = 8$ layers. Since the hole is strictly interior (not on a crease), it pierces all $8$ layers cleanly, producing $\mathbf{8}$ holes.

- **Q5 — Answer: (A), (B), (C)**
  - **Explanation**:
    - (A) **True**: Rotations have $\det = +1$ (orientation-preserving).
    - (B) **True**: Reflections are isometries (preserve lengths and areas).
    - (C) **True**: $M_y M_x(x, y) = (-x, -y) = R(180^\circ)(x, y)$ (angle between perpendicular lines is $90^\circ$, so $2 \times 90^\circ = 180^\circ$).
    - (D) **False**: Scaling lengths by $3$ multiplies area by $3^2 = 9$, not $3$.

- **Q6 — Answer: (D)**
  - **Explanation**: Area of each triangle $= \frac{1}{2}(2)(2) = 2\text{ cm}^2$. Total area of 4 triangles $= 4 \times 2 = 8\text{ cm}^2$.
    - (A) Area $= (2\sqrt{2})^2 = 8\text{ cm}^2$ (possible: place the 4 hypotenuses as outer sides).
    - (B) Area $= 4 \times 2 = 8\text{ cm}^2$ (possible: two $2\times 2$ squares side-by-side).
    - (C) Area $= \frac{1}{2}(4)(4) = 8\text{ cm}^2$ (possible).
    - (D) Area $= 4^2 = 16\text{ cm}^2 \neq 8\text{ cm}^2$ $\implies$ **Impossible**!

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2026-Q03` | DA 2026 | MCQ (1M) | 2D Spatial Puzzle Assembly (Figure) | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Formula & Property Sheet
- **2D Rotations**: $90^\circ\text{ CCW}: (x,y)\mapsto(-y,x)$; $180^\circ: (-x,-y)$; $90^\circ\text{ CW}: (y,-x)$.
- **2D Reflections**: $x$-axis $(x,-y)$; $y$-axis $(-x,y)$; $y=x$: $(y,x)$; $y=-x$: $(-y,-x)$.
- **Orientation**: $\det = +1$ (rotation/translation), $\det = -1$ (reflection). Two reflections = rotation by $2\alpha$.
- **Paper Folding**: $k$ full folds $\implies 2^k$ layers; unfold in **LIFO** order.
- **Painted Cube ($n\ge 2$)**: 3-face $= 8$; 2-face $= 12(n-2)$; 1-face $= 6(n-2)^2$; 0-face $= (n-2)^3$.

### Quick Recall Questions
1. *How many distinct 2D nets can fold into a cube?* $\rightarrow$ **11**.
2. *If a $3 \times 3 \times 3$ painted cube is cut into 27 unit cubes, how many have 0 faces painted?* $\rightarrow$ **$(3-2)^3 = 1$**.
3. *Which capital letters look identical in a horizontal mirror (water image)?* $\rightarrow$ **`B, C, D, E, H, I, K, O, X`**.
4. *Area scaling factor when side lengths are halved?* $\rightarrow$ **$(1/2)^2 = 1/4$**.

---

## J. Mastery Test

**Instructions**: 5 Questions | **Time**: 12 Minutes | **Max Marks**: 8
- **Marking Scheme**: M1–M2 carry **1 mark** ($-1/3$ for wrong MCQ); M3–M5 carry **2 marks** ($-2/3$ for wrong MCQ; $0$ negative marking for NAT).

### Questions

**M1 (MCQ — 1 Mark)**:
A point $(4, -2)$ is reflected across the line $y = x$, and then rotated by $90^\circ$ clockwise about the origin. What are its final coordinates?
(A) $(4, 2)$
(B) $(-2, 4)$
(C) $(4, -2)$
(D) $(-4, -2)$

**M2 (MCQ — 1 Mark)**:
Which of the following nets **CANNOT** fold into a closed cube?
```
(A) [ ][ ][ ][ ]       (B) [ ][ ][ ]           (C) [ ][ ][ ]           (D)    [ ]
       [ ]   [ ]                 [ ][ ][ ]               [ ]               [ ][ ][ ][ ]
                                                         [ ][ ]                  [ ]
```
*(Hint: Check if any net has overlapping faces or fails the 6-face count/opposite rule.)*

**M3 (NAT — 2 Marks)**:
A $4 \times 4 \times 4$ cube is painted on all 6 faces and cut into $64$ unit cubes. How many unit cubes have **at most 1** face painted?

**M4 (NAT — 2 Marks)**:
A square sheet of paper $[0, 10] \times [0, 10]$ is folded in half along $x = 5$ (right onto left), and then folded in half along $y = 5$ (top onto bottom). A single circular punch is made at $(2, 5)$ (exactly on the second crease $y = 5$, away from the edges). How many distinct holes appear after completely unfolding the sheet?

**M5 (MCQ — 2 Marks)**:
A polygon of area $12\text{ cm}^2$ is scaled uniformly by a factor of $2.5$, rotated by $47^\circ$ counterclockwise, and reflected across the $y$-axis. What is the area (in $\text{cm}^2$) of the resulting polygon?
(A) $30$
(B) $60$
(C) $75$
(D) $187.5$

---

### Answer Key & Step-by-Step Solutions

| Q | Type | Answer | Marks |
|---|---|---|---|
| M1 | MCQ | **(A)** | 1 |
| M2 | MCQ | **(B)** | 1 |
| M3 | NAT | **`32`** | 2 |
| M4 | NAT | **`2`** | 2 |
| M5 | MCQ | **(C)** | 2 |

- **M1**: Reflect $(4, -2)$ across $y = x \to (-2, 4)$. Rotate $(-2, 4)$ by $90^\circ$ CW $(x, y) \mapsto (y, -x) \implies \mathbf{(4, 2)}$ **(A)**.
- **M2**: In **(B)**, the two rows of 3 squares `[ ][ ][ ]` shifted by 2 units create a $2\times 2$ block of 4 squares meeting at a single vertex, which folds onto itself (overlapping faces) and cannot form a closed cube. (A), (C), and (D) are valid cube nets.
- **M3**: "At most 1 face painted" = (1 face) + (0 faces) $= 6(4-2)^2 + (4-2)^3 = 24 + 8 = \mathbf{32}$.
- **M4**: Punching at $(2, 5)$ on the crease $y = 5$ produces a single hole at $(2, 5)$ when unfolded across $y = 5$ (the two halves of the hole merge on the crease!). Unfolding across $x = 5$ reflects $(2, 5) \to (8, 5)$. Total distinct holes $= \mathbf{2}$.
- **M5**: Rotation and reflection preserve area. Scaling by $k = 2.5$ multiplies area by $k^2 = 2.5^2 = 6.25$. New area $= 12 \times 6.25 = \mathbf{75\text{ cm}^2}$ **(C)**.

### Mastery Criteria
- **Target**: $\ge 6.5 / 8$ marks ($\ge 80\%$) within 12 minutes without notes.
