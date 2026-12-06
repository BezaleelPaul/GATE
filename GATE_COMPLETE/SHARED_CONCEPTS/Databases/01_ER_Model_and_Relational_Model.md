# ER Model and Relational Model

- **Syllabus IDs**: `CS-DB-001`, `DA-DBW-001`
- **Paper(s)**: Shared (CS + DA)
- **Sources**: `SRC-001` (GATE 2027 CS Syllabus), `SRC-002` (GATE 2027 DA Syllabus), `SRC-008` (Silberschatz, Korth & Sudarshan — *Database System Concepts*, 7th Ed.)

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`CS-DB-001`)**: *"ER-model."* (under Section 9: Databases)
- **GATE DA (`DA-DBW-001`)**: *"ER-model, relational model: relational algebra, tuple calculus, SQL,"* (under Section 5: Database Management and Warehousing)

### Unique Syllabus IDs
- `CS-DB-001`: ER Model & ER-to-Relational Mapping
- `DA-DBW-001`: ER Model, Relational Algebra, Tuple Calculus & SQL (ER & Relational Model foundational portion covered here; RA/TRC/SQL covered in Module 02)

### Prerequisites
- Basic Set Theory: Sets, Cartesian products ($A \times B$), relations as subsets of Cartesian products, functions/mappings (one-to-one, many-to-one, onto/total) — see `CS-EM-DM-003` (Sets, Relations & Functions).

### Related CS / DA Topics
- **Shared Foundation**: Both GATE CS and GATE DA test ER diagram interpretation, cardinality/participation constraints, weak entities, minimum number of tables after ER-to-relational mapping, and key counting (superkeys, candidate keys, foreign keys).
- **CS Emphasis**: Often combines ER-to-relational mapping with normalization (Module 03) and BCNF/3NF table count questions, or asks subtle questions on ternary relationships and weak entity primary keys.
- **DA Emphasis**: Uses ER and relational modeling as the foundation for data warehousing schemas (star/snowflake schemas built on foreign-key fact-dimension tables) and SQL/RA querying (Module 02).

---

## B. Fundamentals

### 1. Why Does the ER Model Exist?
Before writing a single `CREATE TABLE` statement in SQL, database designers face a communication gap:
- **Domain experts** (bankers, doctors, university registrars) think in terms of real-world objects ("Students enroll in Courses taught by Professors").
- **Database engines** store flat, mathematical tables of rows and columns.

The **Entity-Relationship (ER) Model** (introduced by Peter Chen in 1976) is a **conceptual data model** that bridges this gap. It lets us draw a high-level blueprint of the real world—independent of any specific DBMS—and then systematically translate that blueprint into relational tables.

### 2. Core ER Building Blocks (Definitions & Intuition)

1. **Entity**: A distinguishable real-world object or concept (e.g., a specific student `Alice` with Roll No `101`, or a specific course `CS301`).
2. **Entity Set**: A collection of entities of the same type that share the same properties (e.g., `Student`, `Course`).
   - *Notation*: **Rectangle** (`[ Student ]`).
3. **Attribute**: A property or characteristic that describes an entity (e.g., `RollNo`, `Name`, `DOB`).
   - *Notation*: **Oval/Ellipse** connected to its entity set.
   - **Types of Attributes**:
     - **Simple (Atomic) vs. Composite**: Simple cannot be divided further (`Age`, `RollNo`); Composite can be divided into sub-parts (`Name` $\to$ `FirstName`, `MiddleName`, `LastName`; `Address` $\to$ `Street`, `City`, `Pin`).
     - **Single-valued vs. Multivalued**: Single-valued holds at most one value per entity (`DOB`); Multivalued can hold a set of values (`PhoneNumbers`, `Degrees`). *Notation*: **Double oval**.
     - **Stored vs. Derived**: Stored is physically saved (`DOB`); Derived is computed from other attributes (`Age` computed from `DOB` and `CurrentDate`). *Notation*: **Dashed oval**.
     - **Key Attribute**: An attribute (or minimal set of attributes) whose values uniquely identify each entity in an entity set (`RollNo` for `Student`). *Notation*: **Underlined** attribute name.
     - **NULL Value**: A special marker meaning "not applicable", "unknown", or "missing" (not zero and not empty string).
4. **Relationship**: An association among two or more entities (e.g., `Alice` *enrolls in* `CS301`).
5. **Relationship Set**: A mathematical relation among $n \ge 2$ entity sets:
   $$R \subseteq \{ (e_1, e_2, \dots, e_n) \mid e_1 \in E_1, e_2 \in E_2, \dots, e_n \in E_n \}$$
   - *Notation*: **Diamond** (`< Enrolls >`).
   - A relationship set can also have **descriptive attributes** (e.g., `Grade` or `EnrollDate` on `< Enrolls >`).

```mermaid
erDiagram
    STUDENT ||--o{ ENROLLS : participates
    COURSE ||--o{ ENROLLS : has
    STUDENT {
        int RollNo PK
        string Name
        date DOB
    }
    COURSE {
        string CourseID PK
        string Title
        int Credits
    }
    ENROLLS {
        int RollNo FK
        string CourseID FK
        string Grade
    }
```

### 3. The Relational Model (First Principles)
Proposed by E. F. Codd (1970), the **Relational Model** represents all data as mathematical **relations** (visually, 2D tables):
- **Domain ($D$)**: A set of atomic (indivisible) values (e.g., `Integers`, `Strings`).
- **Relation Schema $R(A_1, A_2, \dots, A_n)$**: The structure/header of a table, where $R$ is the relation name and $A_i$ are attribute names with domains $D_i = \text{dom}(A_i)$.
- **Degree (Arity)**: Number of attributes $n$ in the schema.
- **Relation Instance $r(R)$**: A finite subset of the Cartesian product of the domains:
  $$r \subseteq D_1 \times D_2 \times \dots \times D_n$$
- **Tuple**: A single row in the relation instance (an ordered $n$-tuple, though in SQL/relational theory attributes are named so column order doesn't matter logically).
- **Cardinality**: Number of tuples $|r|$ in the current relation instance.
- **Set Property**: Because a relation is a *set* of tuples, **no two tuples in a valid relation can be identical** (duplicate rows are forbidden in the pure relational model, though SQL tables are multisets unless a key is declared).

---

## C. Complete Conceptual Coverage

### 1. Mapping Cardinalities & Participation Constraints
Consider a binary relationship set $R$ between entity sets $E_1$ and $E_2$:

1. **One-to-One (1:1)**: An entity in $E_1$ is associated with at most one entity in $E_2$, and an entity in $E_2$ is associated with at most one entity in $E_1$.
   - *Example*: `Citizen` — `Passport` (each citizen has at most one passport; each passport belongs to at most one citizen).
2. **One-to-Many (1:N)**: An entity in $E_1$ is associated with any number ($0$ or more) of entities in $E_2$, while an entity in $E_2$ is associated with at most one entity in $E_1$.
   - *Example*: `Department` (1) — `Employee` (N).
3. **Many-to-One (N:1)**: Symmetric to 1:N (`Employee` N — 1 `Department`).
4. **Many-to-Many (M:N)**: An entity in $E_1$ can be associated with any number of entities in $E_2$, and vice versa.
   - *Example*: `Student` (M) — `Course` (N).

**Notation Convention (Crucial for GATE!)**:
- In **Silberschatz / Korth (ER arrow notation)**:
  - **Arrow ($\to$)** pointing to $E$ means "at most one" (1).
  - **Undirected line (—)** to $E$ means "many" ($N$).
  - Double line (`===`) means **total participation**; single line (`---`) means **partial participation**.
- In **(min, max) notation**:
  - Label `(min, max)` on the edge between entity $E$ and relationship $R$ means *each entity in $E$ participates in at least `min` and at most `max` relationship instances in $R$*.
  - `min = 0` $\implies$ Partial participation; `min >= 1` $\implies$ Total participation.
  - `max = 1` $\implies$ "1" side (at most one); `max = *` (or $N$) $\implies$ "Many" side.
  - **Warning**: In `(min, max)` notation, the `(min, max)` next to `Employee` describes how many times an `Employee` participates, whereas in arrow notation the arrow *away* from `Employee` toward `Department` means each `Employee` has at most one `Department`! Always read the diagram's legend carefully.

**Participation Constraints**:
- **Total Participation (Existence Dependency)**: Every entity in $E$ participates in *at least one* relationship in $R$ (e.g., every `Employee` must belong to a `Department`).
- **Partial Participation**: Some entities in $E$ may not participate in any relationship in $R$ (e.g., a newly created `Department` might have 0 employees).

### 2. Weak Entity Sets
A **Weak Entity Set** $W$ does not have enough attributes of its own to form a primary key.
- It depends on an **Identifying (Owner) Entity Set** $E$ via an **Identifying Relationship** $R$ (drawn as a **double diamond**).
- $W$ has a **Discriminator (Partial Key)** (drawn with a **dashed underline**), which uniquely identifies a weak entity *only among those sharing the same owner*.
- **Primary Key of $W$** = $(\text{Primary Key of Owner } E) \cup (\text{Discriminator of } W)$.
- **Mandatory Rules**:
  1. Participation of $W$ in $R$ MUST be **total** (every weak entity must have an owner).
  2. The cardinality from $W$ to $E$ is **N:1** (or 1:1)—a weak entity has *exactly one* owner, while an owner can have many weak entities.
- *Example*: `Loan` (Owner, PK: `LoanNo`) — `<Payment_Loan>` — `Payment` (Weak Entity, Discriminator: `PaymentNo`). Primary key of `Payment` is `(LoanNo, PaymentNo)`.

### 3. Extended ER (EER) Features
1. **Specialization (Top-Down) & Generalization (Bottom-Up)**:
   - Modeling `IS-A` relationships (e.g., `Person` $\leftarrow$ `Student`, `Employee`).
   - **Disjointness constraint**:
     - *Disjoint (`d`)*: An entity can belong to at most one lower-level entity set.
     - *Overlapping (`o`)*: An entity can belong to multiple lower-level entity sets (e.g., a `Person` can be both `Student` and `Employee`).
   - **Completeness constraint**:
     - *Total*: Every higher-level entity MUST belong to at least one lower-level entity set.
     - *Partial*: Some higher-level entities may belong to none.
2. **Aggregation**:
   - ER model does not allow a relationship directly to another relationship.
   - **Aggregation** treats a relationship set (and its participating entity sets) as a higher-level abstract entity so it can participate in another relationship.
   - *Example*: `(Employee works_on Project)` aggregated as a unit, which then `<Uses>` `Machinery`.

### 4. Keys in the Relational Model
Let $R$ be a relation schema with attribute set $U$.
- **Superkey ($SK$)**: Any subset $K \subseteq U$ such that no two distinct tuples in any valid instance of $R$ can have the same values for all attributes in $K$.
- **Candidate Key ($CK$)**: A **minimal** superkey—i.e., $K$ is a superkey, and no proper subset $K' \subsetneq K$ is a superkey.
- **Primary Key ($PK$)**: One chosen candidate key designated by the database designer (cannot contain `NULL`—**Entity Integrity Constraint**).
- **Alternate Key**: Any candidate key that is *not* chosen as the primary key.
- **Prime Attribute**: An attribute that belongs to *at least one* candidate key.
- **Non-Prime Attribute**: An attribute that does *not* belong to any candidate key.
- **Foreign Key ($FK$)**: A set of attributes in referencing relation $R_1$ whose values must either match the primary key (or candidate key) of some tuple in referenced relation $R_2$, or be completely `NULL` (**Referential Integrity Constraint**).

### 5. Complete ER-to-Relational Mapping Algorithm (7 Steps + Table Minimization)

**Step 1: Regular (Strong) Entity Sets**
For each strong entity set $E$, create a relation $R$ containing all **simple** attributes of $E$. For **composite** attributes, include only their simple component attributes (flatten them). Choose one key attribute as the Primary Key.

**Step 2: Weak Entity Sets**
For each weak entity set $W$ with owner $E$, create a relation $R_W$ containing all simple attributes of $W$, plus the **Primary Key attributes of $E$** as a Foreign Key referencing $R_E$. The Primary Key of $R_W$ is $(\text{PK}(E) \cup \text{Discriminator}(W))$. *(Note: The identifying relationship does NOT get its own table!)*

**Step 3: Binary 1:1 Relationship Types**
Three options (prefer merging to minimize tables):
- **Case A (Total participation on one side, say $E_1$)**: Merge $R$ into $E_1$. Add $\text{PK}(E_2)$ as a Foreign Key in $E_1$ (with `NOT NULL` if total) + descriptive attributes of $R$. **Tables = 2**.
- **Case B (Total participation on BOTH sides)**: Can merge $E_1$, $R$, and $E_2$ into a **single relation** (1 table) if they represent the same real-world entity lifecycle, or keep 2 tables as in Case A.
- **Case C (Partial participation on BOTH sides)**: Either merge into $E_1$ or $E_2$ (accepting some `NULL`s in the FK), OR create a separate 3rd table $R(\text{PK}(E_1), \text{PK}(E_2), \text{attrs}(R))$ to avoid `NULL`s. **Minimum tables = 2** (if `NULL`s allowed), **3** (if `NULL`s strictly avoided).

**Step 4: Binary 1:N (or N:1) Relationship Types**
Suppose $E_1$ is the `1`-side and $E_N$ is the `N`-side.
- **Merge $R$ into the `N`-side ($E_N$)**! Add $\text{PK}(E_1)$ as a Foreign Key in $E_N$ + descriptive attributes of $R$.
- *Why `N`-side and NEVER `1`-side?* Because each $E_N$ entity maps to *at most one* $E_1$ entity (single atomic FK value), whereas an $E_1$ entity maps to *many* $E_N$ entities (putting multiple FKs in $E_1$ would violate 1NF!).
- **Minimum tables = 2** (if `NULL`s allowed when $E_N$ has partial participation). If $E_N$ has partial participation and `NULL`s are strictly forbidden, a 3rd table is needed.

**Step 5: Binary M:N Relationship Types**
- **Cannot merge** into either $E_1$ or $E_2$ without violating 1NF (each side can map to many on the other side).
- Must create a **new relation** $R_{rel}$ with $\text{PK}(E_1)$ and $\text{PK}(E_2)$ as Foreign Keys, plus descriptive attributes of $R$.
- Primary Key of $R_{rel}$ = $\text{PK}(E_1) \cup \text{PK}(E_2)$ (unless a descriptive attribute or subset uniquely identifies it, e.g., timestamp in a multi-edge).
- **Minimum tables = 3**.

**Step 6: Multivalued Attributes**
- For each multivalued attribute $A$ of entity $E$, create a **separate relation** $R_A$ containing $A$ and $\text{PK}(E)$ (as FK).
- Primary Key of $R_A$ = $(\text{PK}(E), A)$.
- *Example*: `Student(RollNo, Name)` + multivalued `Phone` $\implies$ `Student_Phone(RollNo, Phone)`.

**Step 7: $n$-ary ($n \ge 3$) Relationship Types**
- Create a new relation $R_{rel}$ containing $\text{PK}(E_1), \text{PK}(E_2), \dots, \text{PK}(E_n)$ as FKs + descriptive attributes.
- **Primary Key of $R_{rel}$**:
  - If all participations are "many", PK is $\bigcup_{i=1}^n \text{PK}(E_i)$.
  - If an entity $E_k$ has a "1" (arrow) constraint—meaning a combination of the other $n-1$ entities determines at most one $E_k$—then $\bigcup_{i \ne k} \text{PK}(E_i)$ is a candidate key (so $\text{PK}(E_k)$ is *not* needed in the PK!).

**Step 8 (EER): Specialization / Generalization**
- **Option 8A (Multiple relations: Superclass + Subclasses)**: 1 table for superclass $C$ (with $\text{PK}(C)$ and shared attrs) + 1 table for each subclass $S_i$ (with $\text{PK}(C)$ as PK/FK + specific attrs). Works for *all* combinations (disjoint/overlapping, total/partial).
- **Option 8B (Subclass relations only)**: Create tables only for subclasses $S_i$, each inheriting all attributes of $C$. Works **only if Total** (and best if Disjoint, otherwise superclass data is duplicated!).
- **Option 8C (Single relation with Type/Flag attributes)**: Put all attributes into 1 table. Best for Disjoint; causes many `NULL`s.

---

## D. Mathematical Treatment

### 1. Counting Superkeys (Inclusion-Exclusion Principle)
Let relation $R$ have $n$ attributes.
- **Case 1: Single Candidate Key $K$ of size $k$**
  Every superkey must contain all $k$ attributes of $K$, and can independently include or exclude each of the remaining $n - k$ attributes.
  $$\text{Number of Superkeys} = 2^{n - k}$$
  *Condition*: Valid only when $K$ is the *unique* candidate key of $R$.

- **Case 2: Two Candidate Keys $K_1, K_2$**
  Let $S(X)$ be the set of superkeys containing $X$. Then $|S(X)| = 2^{n - |X|}$.
  By the **Principle of Inclusion-Exclusion**:
  $$|S(K_1) \cup S(K_2)| = |S(K_1)| + |S(K_2)| - |S(K_1 \cup K_2)| = 2^{n - |K_1|} + 2^{n - |K_2|} - 2^{n - |K_1 \cup K_2|}$$
  **Common Mistake**: Subtracting $2^{n - (|K_1| + |K_2|)}$ instead of $2^{n - |K_1 \cup K_2|}$! If $K_1$ and $K_2$ overlap (e.g., $AB$ and $BC$), $|K_1 \cup K_2| = |ABC| = 3$, NOT $2 + 2 = 4$!

- **Case 3: $m$ Candidate Keys $K_1, \dots, K_m$**
  $$\left|\bigcup_{i=1}^m S(K_i)\right| = \sum_{i} 2^{n-|K_i|} - \sum_{i<j} 2^{n-|K_i \cup K_j|} + \sum_{i<j<l} 2^{n-|K_i \cup K_j \cup K_l|} - \dots$$

### 2. Maximum Number of Candidate Keys (Sperner's Theorem)
Because no candidate key can be a proper subset of another candidate key, the family of candidate keys forms an **antichain** on the power set of $n$ attributes. By **Sperner's Theorem**:
$$\text{Max number of Candidate Keys in } n \text{ attributes} = \binom{n}{\lfloor n/2 \rfloor}$$
*(Example: For $n = 4$, max CKs = $\binom{4}{2} = 6$, all of size 2.)*

### 3. Relationship Cardinality Bounds & Foreign Key Cardinality
Let $|E_1| = m$ and $|E_2| = k$ for a binary relationship $R(E_1, E_2)$:
- **M:N**: $0 \le |R| \le m \cdot k$.
- **N:1** ($E_1$ is `N`-side, $E_2$ is `1`-side):
  - Partial participation of $E_1$: $0 \le |R| \le m$.
  - Total participation of $E_1$: $|R| = m$ (every $E_1$ maps to *exactly one* $E_2$).
- **1:1**: $0 \le |R| \le \min(m, k)$. If total on $E_1$, then $|R| = m$ (which forces $m \le k$!).

---

## E. Worked Examples

### Example 1 (Beginner): Counting Superkeys with Overlapping Candidate Keys
**Problem**: A relation $R(A, B, C, D)$ has candidate keys $AB$, $BC$, and $CD$. How many superkeys does $R$ have?

**Solution**:
Here $n = 4$. Let $K_1 = \{A, B\}$, $K_2 = \{B, C\}$, $K_3 = \{C, D\}$.
Using Inclusion-Exclusion:
1. Singletons:
   - $|S(K_1)| = 2^{4 - 2} = 4$
   - $|S(K_2)| = 2^{4 - 2} = 4$
   - $|S(K_3)| = 2^{4 - 2} = 4$
   Sum $= 4 + 4 + 4 = 12$.
2. Pairwise intersections (unions of keys):
   - $K_1 \cup K_2 = \{A, B, C\} \implies |S(ABC)| = 2^{4 - 3} = 2$
   - $K_1 \cup K_3 = \{A, B, C, D\} \implies |S(ABCD)| = 2^{4 - 4} = 1$
   - $K_2 \cup K_3 = \{B, C, D\} \implies |S(BCD)| = 2^{4 - 3} = 2$
   Sum $= 2 + 1 + 2 = 5$.
3. Triple intersection:
   - $K_1 \cup K_2 \cup K_3 = \{A, B, C, D\} \implies |S(ABCD)| = 2^{4 - 4} = 1$.

Total Superkeys $= 12 - 5 + 1 = \mathbf{8}$.
*(Verification by listing: $AB, ABC, ABD, ABCD, BC, BCD, CD, ACD$ — exactly 8 subsets.)*

---

### Example 2 (Intermediate): ER-to-Relational Table Minimization
**Problem**: Consider an ER diagram with:
- Strong entities: `Student(RollNo, Name)` (with multivalued attribute `Email`), `Course(CID, Title)`, `Dept(DID, DName)`.
- Weak entity: `Guardian(GName, Relation)` owned by `Student` via identifying relationship `Has_Guardian`.
- Relationships:
  - `Enrolls(Student, Course)` is M:N with attribute `Grade`.
  - `Belongs_To(Student, Dept)` is N:1 (many students to one dept), total participation on `Student`.
  - `Offers(Dept, Course)` is 1:N (one dept offers many courses), partial participation on `Course`.
What is the **minimum number of tables** required (assuming `NULL`s are permitted for partial participation)?

**Solution**:
1. `Student` $\to$ Table 1: `Student(RollNo, Name, DID)` — we merge `Belongs_To` (N:1, `Student` is N-side) into `Student`!
2. Multivalued `Email` $\to$ Table 2: `Student_Email(RollNo, Email)`.
3. `Dept` $\to$ Table 3: `Dept(DID, DName)`.
4. `Course` $\to$ Table 4: `Course(CID, Title, DID)` — we merge `Offers` (1:N, `Course` is N-side) into `Course`! (`DID` can be `NULL` since participation is partial).
5. `Guardian` (weak entity) $\to$ Table 5: `Guardian(RollNo, GName, Relation)` — `Has_Guardian` is absorbed into `Guardian`.
6. `Enrolls` (M:N) $\to$ Table 6: `Enrolls(RollNo, CID, Grade)` — cannot be merged.

**Minimum number of tables = 6**.

---

### Example 3 (GATE-Level): Ternary Relationship Primary Key & Cardinality
**Problem**: Consider a ternary relationship $R$ among entity sets $A(a_1, a_2)$, $B(b_1, b_2)$, and $C(c_1, c_2)$ where $a_1, b_1, c_1$ are primary keys. In the ER diagram, there is an arrow from $R$ to $C$ (meaning each $(A, B)$ pair is associated with at most one $C$), and undirected lines to $A$ and $B$.
1. What is the primary key of the table for $R$?
2. Can $R$ be merged into $A$, $B$, or $C$?

**Solution**:
1. The table for $R$ has attributes $(a_1, b_1, c_1)$. Because each $(a_1, b_1)$ pair maps to *at most one* $c_1$, we have the functional dependency $a_1 b_1 \to c_1$. Thus, $\{a_1, b_1\}$ uniquely determines the entire tuple $(a_1, b_1, c_1)$, and neither $a_1$ nor $b_1$ alone can determine the rest. Therefore, the **Primary Key is $(a_1, b_1)$**.
2. **No, $R$ cannot be merged** into $A$, $B$, or $C$! Why?
   - An entity in $A$ can appear with many $(B, C)$ pairs $\implies$ cannot merge into $A$.
   - An entity in $B$ can appear with many $(A, C)$ pairs $\implies$ cannot merge into $B$.
   - An entity in $C$ can be associated with many $(A, B)$ pairs $\implies$ cannot merge into $C$.
   Thus, $R$ requires its own separate table (total 4 tables).

---

### Example 4 (Tricky): 1:1 Relationship with Total Participation vs. No-NULL Constraint
**Problem**: Entity sets $E_1$ and $E_2$ are connected by a 1:1 relationship $R$. $E_1$ has *partial* participation in $R$, and $E_2$ has *total* participation in $R$.
- Where should the foreign key be placed to minimize tables AND avoid `NULL` values?

**Solution**:
- If we merge $R$ into $E_1$ (by putting $\text{PK}(E_2)$ as FK in $E_1$), then since $E_1$ has *partial* participation, some entities in $E_1$ do not participate in $R$, so their FK column will contain `NULL`.
- If we merge $R$ into $E_2$ (by putting $\text{PK}(E_1)$ as FK in $E_2$), then since $E_2$ has **total participation**, *every* entity in $E_2$ participates in $R$, so $\text{PK}(E_1)$ is **never `NULL`**!
- **Answer**: Merge $R$ into $E_2$ (the total-participation side). Total tables = 2, with zero `NULL`s.

---

## F. GATE Problem-Solving

### Common Question Patterns
1. **"Find the minimum number of tables required to represent this ER diagram"**:
   - Count all strong entities + weak entities + multivalued attributes + M:N relationships + $n$-ary ($n \ge 3$) relationships.
   - Check 1:N relationships: merge into N-side (0 extra tables).
   - Check 1:1 relationships: merge into total-participation side (0 extra tables; or if BOTH sides are total and question asks for *absolute* minimum, 1:1 with both total can merge into 1 table—read carefully whether entity tables are kept separate).
2. **"Which of the following is/are Candidate Keys / Superkeys?"**:
   - Use Inclusion-Exclusion for superkey counting.
   - Watch out for overlapping candidate keys!
3. **"Identify the Primary Key of a Weak Entity or Ternary Relationship"**:
   - Weak entity PK = Owner PK + Discriminator.
   - Ternary relationship PK = All participating PKs *except* any entity with a `1`-arrow pointing to it (if only one arrow, omit that one; if multiple arrows, each subset omitting one arrow is a candidate key!).

### Common Traps
- **Trap 1**: Creating a separate table for an **identifying relationship** of a weak entity. *Never* do this—the weak entity table already holds the owner's PK.
- **Trap 2**: Merging a **1:N** relationship into the **1-side**. Always merge into the **N-side**!
- **Trap 3**: Assuming a Foreign Key cannot be `NULL`. A Foreign Key *can* be `NULL` (unless `NOT NULL` is specified, e.g., for total participation or when the FK is part of the PK).
- **Trap 4**: Confusing `(min, max)` notation with arrow notation. In `(min, max)` next to entity $E$, `max = 1` means $E$ participates at most once (so the *other* entity is on the `1`-side of the arrow!).

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ]
Consider an ER diagram with two entity sets $E_1(K_1, A)$ and $E_2(K_2, B)$ connected by a binary relationship $R$. In `(min, max)` notation, the edge from $E_1$ to $R$ is labeled `(1, 1)` and the edge from $E_2$ to $R$ is labeled `(0, N)`. Which of the following statements is TRUE?
- (A) $R$ is 1:N from $E_1$ to $E_2$, and $E_1$ has partial participation.
- (B) $R$ is N:1 from $E_1$ to $E_2$, and $E_1$ has total participation.
- (C) $R$ is 1:N from $E_1$ to $E_2$, and $E_2$ has total participation.
- (D) $R$ is M:N, and $R$ requires a separate table.

**Solution**:
- Label `(1, 1)` on $E_1$: each entity in $E_1$ participates at least 1 time (**total participation**) and at most 1 time (maps to at most one $E_2$).
- Label `(0, N)` on $E_2$: each entity in $E_2$ participates at least 0 times (**partial participation**) and at most $N$ times (many $E_1$'s can map to one $E_2$).
- Thus, many $E_1$ map to one $E_2$ $\implies$ **N:1 from $E_1$ to $E_2$**, with total participation on $E_1$.
- **Correct Answer: (B)**.
- *Why distractors are wrong*: (A) and (C) reverse the 1:N direction (a classic `(min, max)` trap); (D) misreads `max = 1` on $E_1$ as M:N.

### Q2. [ORIGINAL PRACTICE — NAT]
A relation $R(A, B, C, D, E)$ has exactly two candidate keys: $\{A, B\}$ and $\{B, C, D\}$. How many superkeys does $R$ have?

**Solution**:
Here $n = 5$, $K_1 = \{A, B\}$ ($|K_1| = 2$), $K_2 = \{B, C, D\}$ ($|K_2| = 3$).
$K_1 \cup K_2 = \{A, B, C, D\}$, so $|K_1 \cup K_2| = 4$.
$$\text{Superkeys} = 2^{5-2} + 2^{5-3} - 2^{5-4} = 2^3 + 2^2 - 2^1 = 8 + 4 - 2 = \mathbf{10}$$
**Answer: 10**.

### Q3. [ORIGINAL PRACTICE — MSQ]
Which of the following statements about **Weak Entity Sets** are ALWAYS TRUE?
- (A) A weak entity set must have total participation in its identifying relationship.
- (B) The discriminator of a weak entity set is globally unique across all entities in the weak entity set.
- (C) A weak entity set can itself be the owner of another weak entity set.
- (D) The identifying relationship of a weak entity set is mapped to a separate relational table.

**Solution**:
- **(A) TRUE**: By definition, a weak entity cannot exist without its owner.
- **(B) FALSE**: The discriminator (partial key) is only unique *within* a single owner's group of weak entities (e.g., `PaymentNo = 1` exists for many different `LoanNo`s).
- **(C) TRUE**: Weak entity sets can be chained (e.g., `Building` $\to$ `Floor` $\to$ `Room`), where `Floor` is weak w.r.t. `Building` and owner of `Room`.
- **(D) FALSE**: The identifying relationship is absorbed into the weak entity's table.
- **Correct Answers: (A), (C)**.

### Q4. [ORIGINAL PRACTICE — MCQ]
Suppose `Employee(EmpID, Name)` and `ParkingSpot(SpotID, Location)` have a 1:1 relationship `Assigned` where `Employee` has partial participation and `ParkingSpot` has partial participation. If `NULL` values in foreign keys are **strictly disallowed**, what is the minimum number of relational tables required?
- (A) 1
- (B) 2
- (C) 3
- (D) 4

**Solution**:
Since both sides have *partial* participation, merging `Assigned` into `Employee` would leave `SpotID` as `NULL` for employees without a spot, and merging into `ParkingSpot` would leave `EmpID` as `NULL` for unassigned spots. To strictly avoid `NULL`s, we must create a separate 3rd table `Assigned(EmpID, SpotID)`.
- **Correct Answer: (C)**.
- *Why distractors are wrong*: (B) 2 tables is the minimum *only when `NULL`s are allowed*.

### Q5. [ORIGINAL PRACTICE — NAT]
An ER diagram has 3 strong entities $E_1, E_2, E_3$. $E_1$ has 1 multivalued attribute. $E_2$ has 1 composite attribute (with 3 sub-attributes) and 1 derived attribute. $E_1$ and $E_2$ have a 1:N relationship. $E_2$ and $E_3$ have an M:N relationship. $E_1$ and $E_3$ have a 1:1 relationship with partial participation on both sides (`NULL`s allowed). What is the minimum number of tables needed?

**Solution**:
- $E_1$: 1 table
- Multivalued attribute of $E_1$: +1 table
- $E_2$: 1 table (composite attribute is flattened into $E_2$; derived attribute is not stored)
- $E_3$: 1 table
- 1:N between $E_1, E_2$: merged into N-side (+0 tables)
- M:N between $E_2, E_3$: +1 table
- 1:1 between $E_1, E_3$ (`NULL`s allowed): merged into either side (+0 tables)
Total $= 1 + 1 + 1 + 1 + 0 + 1 + 0 = \mathbf{5}$.
**Answer: 5**.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q16` | DA 2025 | MCQ (1M) | Dependency-Preserving Decomposition & Joins | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q17` | DA 2025 | MCQ (1M) | Relational Algebra / SQL Query Formulation | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q33` | DA 2025 | NAT (1M) | SQL Aggregation & Filtering on Loan Table | `3 to 3` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q56` | DA 2025 | MSQ (2M) | Relational Schema & Foreign Key Queries | `B;C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q62` | DA 2025 | NAT (2M) | SQL / Relational Algebra Join on Loan & Borrower | `1 to 1` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q26` | DA 2026 | MSQ (1M) | Referential Integrity & Foreign Key Operations | `A;B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q42` | DA 2026 | MCQ (2M) | Relational Algebra Natural Join | `D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q51` | DA 2026 | MSQ (2M) | SQL Query on Employee-Team Table | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q59` | DA 2026 | NAT (2M) | Tuple Relational Calculus Query Evaluation | `2 to 3` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q60` | DA 2026 | NAT (2M) | Correlated Subquery in SQL | `3 to 3` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q61` | DA 2026 | NAT (2M) | ER Model with Multi-Valued Attribute Mapping | `4 to 4` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
1. **ER-to-Relational Table Count**:
   - Strong Entity $\to 1$ table (flatten composite, drop derived).
   - Weak Entity $\to 1$ table (Owner PK + Discriminator = PK; identifying relationship absorbed).
   - Multivalued Attribute $\to 1$ extra table `(Owner_PK, Attr)`.
   - Binary 1:1 $\to$ Merge into total-participation side (or either side if `NULL`s allowed; 3rd table if both partial and no `NULL`s).
   - Binary 1:N $\to$ Merge into **N-side**.
   - Binary M:N $\to$ 1 extra table `(PK1, PK2, desc_attrs)`.
   - Ternary $R(E_1, E_2, E_3)$ $\to$ 1 extra table; if arrow to $E_3$, PK is $(PK_1, PK_2)$.
2. **Superkeys**:
   - Single CK of size $k$ in $n$ attributes: $2^{n-k}$.
   - Multiple CKs: Inclusion-Exclusion $\sum 2^{n-|K_i|} - \sum 2^{n-|K_i \cup K_j|} + \dots$
   - Max CKs in $n$ attributes (Sperner's Theorem): $\binom{n}{\lfloor n/2 \rfloor}$.
3. **Integrity Constraints**:
   - **Entity Integrity**: Primary key cannot be `NULL`.
   - **Referential Integrity**: Foreign key must match a tuple's key in referenced table OR be `NULL`.

### Quick Recall Questions
1. *Can a Foreign Key be `NULL`?* **Yes**, unless it is part of the Primary Key or constrained with `NOT NULL` (e.g., total participation).
2. *In an N:1 relationship, which table gets the Foreign Key?* **The N-side table** receives the PK of the 1-side as an FK.
3. *Why can't a weak entity's discriminator alone be its Primary Key?* Because two weak entities belonging to *different* owners can have the same discriminator value.

---

## J. Mastery Test
**Instructions**: 5 questions | 12 minutes | Total Marks: 8 (Q1–Q2: 1 mark each, $-1/3$ for wrong MCQ; Q3–Q5: 2 marks each, $-2/3$ for wrong MCQ, 0 for MSQ/NAT). Target: $\ge 80\%$ ($\ge 6.4/8$) without notes.

1. **[1 Mark — MCQ]** Which of the following is NOT a valid reason for a Foreign Key in table $T_1$ referencing $T_2$ to be `NULL`?
   - (A) $T_1$ has partial participation in a 1:N relationship with $T_2$.
   - (B) $T_1$ has partial participation in a 1:1 relationship with $T_2$.
   - (C) The Foreign Key in $T_1$ is part of $T_1$'s Primary Key.
   - (D) An optional attribute-like reference where the referenced $T_2$ entity is unknown.

2. **[1 Mark — NAT]** What is the maximum number of candidate keys possible in a relation with 6 attributes?

3. **[2 Marks — NAT]** A relation $R(A, B, C, D, E, F)$ has candidate keys $\{A, B\}$ and $\{B, C, E\}$. How many superkeys does $R$ have?

4. **[2 Marks — MCQ]** Consider an ER model with strong entities `Author(AID, Name)`, `Book(ISBN, Title)`, and `Publisher(PID, PName)`.
   - `Writes(Author, Book)` is M:N.
   - `Publishes(Publisher, Book)` is 1:N (1 Publisher, N Books; partial on Book).
   - `Book` has a multivalued attribute `Genre`.
   - `Author` has a weak entity `Award(Year, AwardName)` with identifying relationship `Won`.
   Assuming `NULL`s are allowed, what is the minimum number of relational tables?
   - (A) 5
   - (B) 6
   - (C) 7
   - (D) 8

5. **[2 Marks — MSQ]** Which of the following statements about the Relational Model are TRUE?
   - (A) Every candidate key is a superkey, and every superkey contains at least one candidate key.
   - (B) A relation can have more than one Primary Key.
   - (C) In a 1:1 relationship between $E_1$ and $E_2$ where both have total participation, the minimum number of tables required to represent the entire schema is 1.
   - (D) Removing an attribute from a superkey always yields a non-superkey.

### Answer Key & Solutions
1. **(C)** — By Entity Integrity, no attribute of a Primary Key can be `NULL`.
2. **20** — By Sperner's Theorem, $\binom{6}{3} = \frac{6 \times 5 \times 4}{6} = 20$.
3. **20** — $n = 6$. $|K_1| = 2$, $|K_2| = 3$, $|K_1 \cup K_2| = |\{A,B,C,E\}| = 4$. Superkeys $= 2^{6-2} + 2^{6-3} - 2^{6-4} = 16 + 8 - 4 = 20$.
4. **(B) 6** — `Author` (1) + `Book` (with `PID` FK from `Publishes`) (1) + `Publisher` (1) + `Writes` (M:N) (1) + `Book_Genre` (multivalued) (1) + `Award` (weak entity, absorbs `Won`) (1) = 6 tables.
5. **(A), (C)** — (B) is false (only one PK per relation; others are alternate keys). (D) is false (removing a redundant attribute from a non-minimal superkey still leaves a superkey).
