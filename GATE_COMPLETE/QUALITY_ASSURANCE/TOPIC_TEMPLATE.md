# Standard Topic Module Template (Sections A–J)

Every study module in `GATE_CS/`, `GATE_DA/`, `SHARED_CONCEPTS/`, and `GENERAL_APTITUDE/` MUST follow this exact structure.

## Required Header Metadata
- **Syllabus IDs**: Exact IDs from `MASTER_SYLLABUS_COVERAGE.csv`
- **Paper(s)**: CS / DA / Shared (CS + DA) / GA
- **Sources**: Referenced source IDs from `SOURCE_REGISTER.csv`

## Sections

### A. Syllabus Mapping
- Official syllabus wording (verbatim from `OFFICIAL_SOURCES/`)
- Unique syllabus ID(s)
- Prerequisites (with links to prerequisite modules)
- Related CS/DA topics (explicitly distinguishing CS vs DA depth/style if shared)

### B. Fundamentals
- Explain from absolute basics (assume gaps in fundamentals)
- Define every technical term
- Explain *why* the concept exists
- Explain the intuition behind it
- Use concrete examples and ASCII/Mermaid diagrams where helpful

### C. Complete Conceptual Coverage
- Detailed explanations
- Important definitions, properties, and rules
- Algorithms and pseudocode (for programming/CS/DA)
- Edge cases, exceptions, limitations, special cases
- Connections to other topics

### D. Mathematical Treatment
- Equations and step-by-step derivations (never jump directly to formulas)
- Formula explanations and conditions/assumptions under which they apply
- Common mistakes
- Numerical examples

### E. Worked Examples
- Beginner example(s)
- Intermediate example(s)
- GATE-level example(s)
- Tricky example(s)
- Multiple approaches where useful (with line-by-line code traces for programming)

### F. GATE Problem-Solving
- How questions are framed in CS and/or DA
- Common patterns & how to recognize question types
- Mathematically valid shortcuts & elimination strategies
- Common traps & time-saving techniques

### G. Practice (ORIGINAL PRACTICE)
- Clearly labeled `ORIGINAL PRACTICE` (never PYQ)
- Mix of basic conceptual, numerical, MCQ, MSQ, and NAT-style questions
- Detailed solutions + explanations of why tempting distractors are wrong

### H. Previous-Year Questions (PYQs)
- Link all verified relevant PYQs from `PYQ_DATABASE/` by their unique ID (e.g. `CS-2024-Q01`, `DA-2024-Q01`)
- If no verified PYQ is yet mapped, explicitly state `Pending PYQ verification` (never fabricate)

### I. Final Revision
- One-page summary
- Formula / property sheet
- Important observations & mistakes to avoid
- Quick recall questions (with brief answers)

### J. Mastery Test
- Timed mini-test (e.g., 5–8 questions, 15–20 mins, with marks & negative marking)
- Complete answer key & step-by-step solutions
- Mastery criteria (e.g., >= 80% without notes)
