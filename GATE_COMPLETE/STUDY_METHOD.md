# How to Study Using `GATE_COMPLETE` (2026–2028)

This library is designed for a **2nd-year B.Tech CS + IITM BS Data Science student** preparing for **GATE 2028 (CS + DA)** from first principles.

## 1. The 5-Step Mastery Loop per Topic
1. **Check Prerequisites (Section A)**: Never jump into a topic if its prerequisites are `NOT RESEARCHED` or unmastered.
2. **Build Intuition & Derivations (Sections B–D)**: Read the fundamentals and derive every formula yourself on paper. Do not memorize formulas without knowing *when* they fail.
3. **Trace Worked Examples (Section E–F)**: Cover the solution and attempt the GATE-level and tricky examples first. For C/Python code, trace memory/stack frames line by line.
4. **Solve Original Practice + PYQs (Sections G–H)**: Solve `ORIGINAL PRACTICE` first to test understanding, then solve all linked verified PYQs under a 2-minute/question timer.
5. **Pass the Mastery Test (Section J)**: Take the timed Mastery Test without notes. Only mark the topic `MASTERED` in `MASTER_SYLLABUS_COVERAGE.csv` if you score **>= 80%** and log any mistakes in `ASSESSMENT/ERROR_ANALYSIS_TEMPLATE.md`.

## 2. Dual-Paper Strategy (CS + DA)
- **Shared Foundations First**: Start with `SHARED_CONCEPTS/` (Probability, Linear Algebra, Calculus, Data Structures, Algorithms, Databases). Every hour spent here pays off in **both** papers.
- **Notice Paper Differences**:
  - **Programming**: CS tests **C** (pointers, undefined behavior, static/dynamic scoping, recursion stack); DA tests **Python** (mutability, slicing, generators, OOP, dict/set hashing).
  - **Math Depth**: DA goes deeper into **Statistics** (CLT, confidence intervals, $z$/$t$/$\chi^2$ tests, conditional expectation), **Linear Algebra** (SVD, quadratic forms, projection/idempotent matrices), and **Optimization**; CS goes deeper into **Discrete Math** (lattices, groups, generating functions, graph colouring).
  - **Core CS vs Core DA**: Allocate dedicated blocks for CS-only systems/theory (Digital Logic, COA, TOC, Compiler, OS, CN) and DA-only modeling (Warehousing, ML, AI).

## 3. Spaced Revision & Error Logging
- After every test, categorize every wrong or guessed question in `ASSESSMENT/ERROR_ANALYSIS_TEMPLATE.md` as:
  1. **Conceptual Gap** -> Re-read Section B/C.
  2. **Formula / Condition Error** -> Review Section D & `FORMULA_BOOK/`.
  3. **Trap / Misread** -> Review Section F.
  4. **Calculation / Silly Mistake** -> Practice virtual-calculator discipline.
