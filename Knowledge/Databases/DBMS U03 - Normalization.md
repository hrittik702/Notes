---
type: unit
course: Database Management System
course_code: BCS501
unit: 3
priority: Critical
status: active
tags:
  - dbms
  - bcs501
  - unit-3
aliases:
  - Unit III
  - Database Design and Normalization
  - Relational Normalization
  - DBMS - Relational Normalization
  - DBMS - Functional Dependency Verification
---

# Unit III — Database Design and Normalization

**Preparation priority: Critical (25% suggested study share — #1 revision unit!).** In both recent BCS501 papers, Unit III carries **heavy analytical weight**: candidate keys + decomposition (`Q5b`), multi-relation losslessness & dependency preservation (`Q2c`), highest normal form (`Q5a`), and MVD/JD/4NF/5NF. Every single closure, key, cover, chase tableau, and join check below was **independently verified by exhaustive Python enumeration**.

> [!info] Syllabus scope (AKTU BCS501, printed p. 4, 3-1-0)
> Functional dependencies, Normal forms (1NF, 2NF, 3NF, BCNF), Inclusion dependence, Lossless join decompositions, Normalization using FD, MVD, and JDs (4NF, 5NF), Alternative approaches to database design.

---

## 1. Design goals and functional dependencies

### 1.1 The problem before normalization: concrete anomalies

Look at this single poorly designed table **`EmployeeProject(EmpID, EmpName, DeptID, DeptName, ProjectID, ProjectName, Hours)`**:

| EmpID | EmpName | DeptID | DeptName | ProjectID | ProjectName | Hours |
| ----: | ------- | -----: | -------- | --------: | ----------- | ----: |
|   101 | Asha    |     D1 | CSE      |        P1 | ShelfWise   |    12 |
|   101 | Asha    |     D1 | CSE      |        P2 | Stayly      |     8 |
|   102 | Dev     |     D1 | CSE      |        P1 | ShelfWise   |    15 |

Notice three concrete **update anomalies** caused by mixing three separate facts (*Employee*, *Department*, *Project*, plus *Assignment*) into one table:
1. **Insertion anomaly:** You **cannot** insert a new project `(P3, 'ML-Lab')` until at least one employee is assigned to it (otherwise `EmpID`, part of the primary key, would be `NULL` — violating Entity Integrity!).
2. **Update anomaly:** Renaming `P1` from `'ShelfWise'` to `'ShelfWise v2'` requires updating **every** matching row. Update only row 1 and the database becomes inconsistent!
3. **Deletion anomaly:** If Dev leaves project `P2` (or Asha drops `P2`), deleting row 2 **permanently erases** the fact that project `P2` is named `'Stayly'`!

**Normalization** systematically decomposes poorly designed tables into smaller, well-structured relations that eliminate these anomalies **without losing information** (lossless join) and while keeping constraints locally checkable whenever possible (dependency preservation).

### 1.2 Functional dependencies (FDs)

A **functional dependency $X \to Y$** (*$X$ functionally determines $Y$*, where $X$ is the **determinant** and $Y$ the **dependent**) states:

> For **every legal instance** of relation $R$, whenever two tuples agree on all attributes of $X$, they **must** also agree on all attributes of $Y$.

> [!warning] Business rules, NOT lucky sample data!
> A snapshot can **disprove** an FD (find two rows with equal $X$ and unequal $Y$), but it can **never prove** an FD universally across all future rows. *(For practical SQL violation checks on live tables, see [[MySQL#Functional dependency checks on sample data|MySQL FD diagnostics]].)*

**Worked PYQ — `[Verified PYQ: 2024–25 BCS501, Q1(d) — 2m]`:**
Inspect the 4-row table `(X, Y, Z)`: `(1, 4, 2), (2, 5, 3), (1, 4, 2), (3, 2, 2)`.
- Does `X → Y` hold in this sample? Yes (`1→4`, `2→5`, `3→2`).
- Does `Y → X` hold? Yes (`4→1`, `5→2`, `2→3`).
- Does `X → Z` hold? Yes (`1→2`, `2→3`, `3→2`).
- Does `Y → Z` hold? Yes (`4→2`, `5→3`, `2→2`).
- Does `Z → X` or `Z → Y` hold? **NO!** Rows `(1,4,2)` and `(3,2,2)` share `Z = 2` yet have different `X` (`1 ≠ 3`) and `Y` (`4 ≠ 2`).

| FD Type                        | Formal Condition                                                    | Example on `EmployeeProject`                             |
| ------------------------------ | ------------------------------------------------------------------- | -------------------------------------------------------- |
| **Trivial**                    | $Y \subseteq X$                                                     | `EmpID, ProjectID → EmpID` (always holds!)               |
| **Non-trivial**                | $Y \not\subseteq X$                                                 | `EmpID → EmpName, DeptID`                                |
| **Completely non-trivial**     | $X \cap Y = \varnothing$                                            | `DeptID → DeptName`                                      |
| **Full functional dependency** | $X \to A$ and NO proper subset $X' \subset X$ determines $A$        | `EmpID, ProjectID → Hours`                               |
| **Partial dependency**         | Some proper subset $X' \subset X$ already determines $A$            | `EmpID → EmpName` is partial on key `{EmpID, ProjectID}` |
| **Transitive dependency**      | $X \to Y$ and $Y \to Z$ (where $Y$ is non-trivial / not a superkey) | `EmpID → DeptID` and `DeptID → DeptName`                 |

```mermaid
flowchart LR
    accTitle: Full, partial, and transitive functional dependencies
    accDescr: The pair EmpID and ProjectID fully determines Hours. EmpID alone determines EmpName (partial) and DeptID, which in turn determines DeptName (transitive).
    PAIR["EmpID + ProjectID"] -->|"full FD"| HRS["Hours"]
    EMP["EmpID (part of key)"] -->|"partial FD"| ENM["EmpName"]
    EMP --> DID["DeptID"]
    DID -->|"transitive chain"| DNM["DeptName"]
```

### 1.3 Armstrong's axioms & derived inference rules

Armstrong's three axioms are **sound** (every inferred FD truly holds) and **complete** (every logically implied FD in $F^+$ can be derived using them):

1. **Reflexivity:** If $Y \subseteq X$, then $X \to Y$.
2. **Augmentation:** If $X \to Y$, then $XZ \to YZ$ for any attribute set $Z$.
3. **Transitivity:** If $X \to Y$ and $Y \to Z$, then $X \to Z$.

**Three derived rules (with short proofs!):**
- **Union:** Given $X \to Y$ and $X \to Z$: augment $X \to Y$ with $X$ to get $X \to XY$; augment $X \to Z$ with $Y$ to get $XY \to YZ$; apply transitivity $\implies \mathbf{X \to YZ}$.
- **Decomposition:** Given $X \to YZ$: since $Y \subseteq YZ$, reflexivity gives $YZ \to Y$; transitivity gives $\mathbf{X \to Y}$ (and similarly $X \to Z$).
- **Pseudotransitivity:** Given $X \to Y$ and $WY \to Z$: augment $X \to Y$ with $W$ to get $WX \to WY$; transitivity with $WY \to Z$ gives $\mathbf{WX \to Z}$.

**Verified PYQs:** `[Verified PYQ: 2023–24 KCS501, Q1(e) — 2m]` (*FD inference rules*); `[Verified PYQ: 2023–24 KCS501, Q1(f) — 2m]` (*Why normalize?*).

---

## 2. Attribute closure and candidate keys

### 2.1 $X_F^+$ vs. $F^+$

- **$F^+$ (FD closure):** Set of *all functional dependencies* logically implied by $F$ (often exponentially huge!).
- **$X_F^+$ (attribute closure):** Set of *all attributes* functionally determined by attribute set $X$ under $F$ (computable in polynomial time!).

**Attribute closure algorithm:** Initialize $C = X$. Repeatedly scan every FD $L \to R \in F$; whenever $L \subseteq C$ and $R \not\subseteq C$, add $R$ to $C$. Stop when a full pass adds nothing.
- $X$ is a **superkey** $\iff X_F^+ = R$.
- $X$ is a **candidate key** $\iff X$ is a superkey AND no proper subset of $X$ is a superkey (**minimal**).
- **Prime attribute:** Appears in **at least one** candidate key. **Non-prime attribute:** Appears in *no* candidate key.

```mermaid
flowchart TD
    accTitle: Systematic attribute closure and candidate key test
    accDescr: Start with C equal to X, iteratively add RHS attributes whenever the LHS is in C, stop at a fixed point, test whether C equals R (superkey), then verify removing any single attribute breaks coverage (minimality).
    I["Init C = X"] --> L{"Any FD L→R with L ⊆ C<br/>and R ⊄ C?"}
    L -->|Yes| A["C = C ∪ R"] --> L
    L -->|No| SK{"Is C == R?"}
    SK -->|No| NK["Not a superkey"]
    SK -->|Yes| MIN{"For every a ∈ X,<br/>is (X - {a})+ ≠ R?"}
    MIN -->|Yes| CK["X is a CANDIDATE KEY"]
    MIN -->|No| NS["Superkey only (not minimal)"]
```

### 2.2 Systematic candidate-key discovery (L / R / Neither rule)

Partition every attribute of $R$ into four buckets:
- **Neither side (isolated):** **Must** be in *every* candidate key!
- **LHS only (never on any RHS):** **Must** be in *every* candidate key!
- **RHS only (never on any LHS):** **Never** needed inside any candidate key (always derivable once other keys are known).
- **Both LHS & RHS:** May or may not be needed — test systematically by growing from the mandatory seed (`LHS-only ∪ Neither`).

### 2.3 Complete 10-step walkthrough — Repeated PYQ `2024–25 Q5(b) / 2025–26 Q5(b)`

Schema: **$R(A, B, C, D, E, F, G, H, I, J)$** · **$F = \{AB \to C,\ A \to DE,\ B \to F,\ F \to GH,\ D \to IJ\}$**.

1. **Mandatory seed:** Attributes appearing on RHS: `{C, D, E, F, G, H, I, J}`. Attributes **never** on any RHS: **`{A, B}`**! So **every** candidate key must contain `AB`.
2. **Test single attributes:** $A^+ = \{A, D, E, I, J\} \neq R$; $B^+ = \{B, F, G, H\} \neq R$.
3. **Closure iteration table for `AB`:**

| Step     | FD Applied | Closure $C$ After Step                   |
| -------- | ---------- | ---------------------------------------- |
| 0 (Init) | —          | `{A, B}`                                 |
| 1        | `AB → C`   | `{A, B, C}`                              |
| 2        | `A → DE`   | `{A, B, C, D, E}`                        |
| 3        | `B → F`    | `{A, B, C, D, E, F}`                     |
| 4        | `F → GH`   | `{A, B, C, D, E, F, G, H}`               |
| 5        | `D → IJ`   | **`{A, B, C, D, E, F, G, H, I, J} = R`** |

4. **Minimality:** Neither $A^+$ nor $B^+$ equals $R$, so **`AB` is minimal**.
5. **Uniqueness:** Because every key must contain `AB`, any other key would strictly contain `AB` and fail minimality. Therefore **`AB` is the UNIQUE candidate key**.
6. **Prime / Non-prime:** Prime = **`{A, B}`**; Non-prime = **`{C, D, E, F, G, H, I, J}`**.
7. **Partial dependencies:** `A → DE` (and transitively `A → IJ`) and `B → F` (and transitively `B → GH`) determine non-prime attributes from proper subsets of `AB` → **violates 2NF!**
8. **Transitive dependencies:** Within `A`'s group, `A → D → IJ`; within `B`'s group, `B → F → GH` → **violates 3NF!**
9. **Highest normal form:** **1NF** (fails 2NF).
10. **Decomposition into 2NF (and onward to BCNF — continued in §4!):**
    - **2NF:** `R1(A, B, C)` *(PK: AB)*, `R2(A, D, E, I, J)` *(PK: A)*, `R3(B, F, G, H)` *(PK: B)*. *(Verified dependency-preserving & lossless!)*

### 2.4 More verified PYQ key problems

- **`[Verified PYQ: 2024–25 BCS501, Q1(e) — 2m]`:** `R(A,B,C,D,E)`, `F = {AB→C, B→E, C→D}`.
  - Never on RHS: `{A, B}`. `(AB)^+ = {A,B,C,E,D} = R`. Unique key = **`AB`**.
  - **Prime:** `{A, B}` · **Non-prime:** `{C, D, E}`.
- **`[Verified PYQ: 2024–25 BCS501, Q5(a) — 7m]`:** `Book(Title, Author, Catalog_no, Publisher, Year, Price)` & `Collection(Title, Author, Catalog_no)` with `F = { {Title,Author}→Catalog_no, Catalog_no→{Title,Author,Publisher,Year}, {Publisher,Title,Year}→Price }`.
  - Candidate keys of **`Book`**: **`{Catalog_no}`** and **`{Title, Author}`**!
  - Prime attributes: `{Catalog_no, Title, Author}`; Non-prime: `{Publisher, Year, Price}`.
  - Check **2NF** on `Book`: Neither `Title` nor `Author` alone determines anything non-prime (and `Catalog_no` is single-attribute!) → **passes 2NF!**
  - Check **3NF** on `Book`: `{Publisher, Title, Year} → Price` — is `{Publisher, Title, Year}` a superkey? **No!** (Does not determine `Author` or `Catalog_no`.) Is `Price` prime? **No!** → **fails 3NF!** Highest NF of **`Book` = 2NF**.
  - Check **`Collection(Title, Author, Catalog_no)`**: Keys are `{Catalog_no}` and `{Title, Author}`; every nontrivial projected FD has a superkey LHS → Highest NF of **`Collection` = BCNF**.
- **Multiple candidate keys example:** `R(A, B, C)`, `F = {AB → C, C → B}`.
  - `A` never on RHS → seed `A` (`A^+ = {A}`). Try `AB^+ = ABC` (key!), `AC^+ = ABC` (key!).
  - Candidate keys: **`AB` and `AC`**. Prime = `{A, B, C}`, Non-prime = `∅`!

---

## 3. FD equivalence, minimal cover and canonical cover

- **Equivalence ($F \equiv G$):** Two FD sets are equivalent iff $F^+ = G^+$. Practical check:
  1. Verify every FD $X \to Y \in F$ satisfies $Y \subseteq X_G^+$.
  2. Verify every FD $X \to Y \in G$ satisfies $Y \subseteq X_F^+$.
- **Minimal cover ($F_{\min}$, singleton RHS):** Equivalent to $F$, with (1) single attribute on every RHS, (2) no extraneous attribute on any LHS, and (3) no redundant FD. *(Some textbooks use **canonical cover $F_c$** for the grouped form merging identical determinants.)*

**Exact 4-step procedure (never skip Step 2→3 order!):**
1. **Decompose** RHS into singletons; drop trivial FDs and exact duplicates.
2. **Eliminate extraneous LHS attributes:** For $X \to A$, test each $b \in X$ by computing $(X - \{b\})^+$ using the *current* set. If $A$ is still present, replace $X \to A$ with $(X - \{b\}) \to A$.
3. **Eliminate redundant FDs:** **Temporarily delete** $X \to A$ first, then compute $X^+$ from the *remaining* FDs. Permanently delete only if $A \in X^+$.
4. **Optionally group** identical LHSs and verify both directions of equivalence ($F \equiv G$).

### Worked Example 1 — `F = {A → BC, B → C, A → B, AB → C}`

| Step | Check Performed | Resulting FD Set |
| --- | --- | --- |
| 1. Split RHS | Split `A → BC` into `A → B, A → C` | `{A→B, A→C, B→C, AB→C}` |
| 2. LHS extraneous | In `AB→C`, remove `B`: $A^+ = \{A,B,C\}$ contains `C`! Drop `B` → duplicate `A→C` removed | `{A→B, A→C, B→C}` |
| 3. Redundant FD | Remove `A→C`: remaining `{A→B, B→C}` gives $A^+ = \{A,B,C\} \ni C$ → **drop `A→C`!** | **`{A→B, B→C}`** |
| 4. Check remaining | Without `A→B`, $A^+=\{A\}$. Without `B→C`, $B^+=\{B\}$. Both required! | **Minimal cover = `{A→B, B→C}`** |

### Worked Example 2 — `F = {A → C, AC → D, E → AD, E → H}` *(KCS501 Q5a style)*

1. Split: `{A→C, AC→D, E→A, E→D, E→H}`.
2. Extraneous LHS on `AC→D`: without `C`, $A^+ = \{A, C, D\} \ni D$ → shorten to **`A→D`**. Set: `{A→C, A→D, E→A, E→D, E→H}`.
3. Redundant FD on `E→D`: without `E→D`, `{A→C, A→D, E→A, E→H}` gives $E^+ = \{E, A, C, D, H\} \ni D$ → **drop `E→D`!**
4. Final minimal cover: **`{A→C, A→D, E→A, E→H}`** (canonical grouped form: `{A→CD, E→AH}` — Python-verified equivalent in both directions!).

**Verified PYQ:** `[Verified PYQ: 2023–24 KCS501, Q5(a) — 10m]` (*Procedure of calculating canonical cover with example*).

---

## 4. Normal forms through BCNF

### 4.1 First Normal Form (1NF)

Requires every cell to hold a **single atomic value** from its declared domain — no repeating groups or comma-separated lists.

*Unnormalized:* `(101, 'Asha', 'SQL, Java')` → **1NF:** Two separate rows `(101, 'Asha', 'SQL')` and `(101, 'Asha', 'Java')`.
*(1NF eliminates nested/repeating cells but leaves huge partial/transitive redundancy.)*

### 4.2 Second Normal Form (2NF)

> A relation is in **2NF** iff it is in 1NF and **no non-prime attribute is partially dependent on ANY candidate key**.

*(Pitfall: checking only the chosen Primary Key misses violations against alternate composite candidate keys!)*
Continuing `R(A..J)` from §2.3: **`AB` is the unique key**, so `A→DE` and `B→F` violate 2NF. Splitting gives **`R1(A,B,C)`, `R2(A,D,E,I,J)`, `R3(B,F,G,H)`** — all in 2NF!

### 4.3 Third Normal Form (3NF)

> A relation is in **3NF** iff it is in 1NF and for every non-trivial FD $X \to A$ (implied by $F^+$), **at least one** holds:
> 1. **$X$ is a superkey**, OR
> 2. **$A$ is a prime attribute**.

*(Why "no transitive dependency" is an oversimplification: in `R(A,B,C)` with `AB→C, C→B`, keys are `AB` and `AC` — `C→B` has a non-superkey LHS, yet `B` is **prime**, so `R` **IS in 3NF**!)*

### 4.4 Boyce–Codd Normal Form (BCNF)

> A relation is in **BCNF** iff it is in 1NF and for **every** non-trivial FD $X \to Y$ (implied by $F^+$), **$X$ MUST be a superkey**.

- In `R(A,B,C)` `{AB→C, C→B}`: **3NF = YES** (`B` is prime), **BCNF = NO** (`C` is not a superkey!).
- Finishing `R(A..J)` from 2NF to BCNF:
  - Split `R2(A,D,E,I,J)` on `D→IJ` → `R2a(A,D,E)` *(PK: A)*, `R2b(D,I,J)` *(PK: D)*.
  - Split `R3(B,F,G,H)` on `F→GH` → `R3a(B,F)` *(PK: B)*, `R3b(F,G,H)` *(PK: F)*.
  - Final 5 schemas: **`ABC`, `ADE`, `DIJ`, `BF`, `FGH`** — all **BCNF**, lossless, AND dependency-preserving!

### 4.5 Normal form hierarchy & complete comparison

```mermaid
flowchart LR
    accTitle: Hierarchy of relational normal forms from 1NF to 5NF
    accDescr: Each higher normal form is strictly stronger under the corresponding dependency assumptions: 5NF implies 4NF, which implies BCNF, 3NF, 2NF, and 1NF.
    N1["1NF<br/>(Atomic values)"] --> N2["2NF<br/>(No partial on<br/>any CK)"]
    N2 --> N3["3NF<br/>(LHS superkey<br/>or RHS prime)"]
    N3 --> NB["BCNF<br/>(Every non-triv FD<br/>LHS is superkey)"]
    NB --> N4["4NF<br/>(Every non-triv MVD<br/>LHS is superkey)"]
    N4 --> N5["5NF / PJNF<br/>(Every non-triv JD<br/>implied by CKs)"]
```

| Normal Form | Dependency Addressed | Formal Condition | Typical Trade-off |
| --- | --- | --- | --- |
| **1NF** | Repeating groups | Atomic values per cell | Still has partial/transitive/MVD anomalies |
| **2NF** | Partial FD | No non-prime partially depends on any CK | Still has transitive FDs |
| **3NF** | Transitive FD (non-prime) | Non-trivial $X\to A$: $X$ superkey OR $A$ prime | **Always** achievable lossless + dep-preserving! |
| **BCNF** | All non-superkey FDs | Non-trivial $X\to Y$: $X$ superkey | Lossless always, **may lose dep. preservation** |
| **4NF** | Multivalued FD (MVD) | Non-trivial $X \twoheadrightarrow Y$: $X$ superkey | Removes independent Cartesian-pair bloat |
| **5NF** | Join Dependency (JD) | Every non-trivial JD implied by candidate keys | Rarely needed beyond ternary cyclic rules |

**Verified PYQs:** `[Verified PYQ: 2025–26 BCS501, Q1(e) — 2m]` (*Define 3NF*); `[Verified PYQ: 2024–25 Q5(a) — 7m]` (*Book & Collection highest NF*); `[Verified PYQ: 2025–26 Q5(b) — 7m]` (*R(A..J) 2NF decomposition*).

---

## 5. Lossless join, chase tableau, dependency preservation & synthesis

### 5.1 Lossless vs. lossy join (spurious tuples)

Splitting `R(A,B,C) = {(a1, x, c1), (a2, x, c2)}` into `AB = {(a1,x),(a2,x)}` and `BC = {(x,c1),(x,c2)}` and joining back produces **4 tuples** — the 2 originals **plus 2 spurious tuples `(a1,x,c2)` and `(a2,x,c1)`**! That decomposition is **lossy**.

**Binary lossless join criterion** *(valid ONLY for splitting into **2** relations $R_1, R_2$!)*:
Let $I = R_1 \cap R_2$. The split is **lossless** iff **$I^+ \supseteq R_1$ OR $I^+ \supseteq R_2$**. *(Never apply this binary rule blindly to 3+ relations — use the **Chase tableau**!)*

### 5.2 Multiway Chase (Tableau) algorithm

1. Build a table with 1 row per decomposed relation $R_i$ and 1 column per attribute $A_j$.
2. Place **distinguished symbol $a_j$** if $A_j \in R_i$, else unique non-distinguished **$b_{ij}$**.
3. Repeatedly pick any FD $X \to Y \in F$: if two+ rows share identical symbols across all columns of $X$, unify their symbols in every column of $Y$ (always prefer a distinguished $a_j$ if present; update matching $b$'s globally!).
4. **Result:** The decomposition is **lossless iff some row becomes ALL distinguished symbols (`a_1, a_2, ..., a_n`)**!

### 5.3 Verified PYQ Chase — `2024–25 BCS501, Q2(c)` (7 marks)

`R(P, Q, S, T, X, Y, Z, W)`, `F = { PQ → X, P → YX, Q → Y, Y → ZW }`.

- **`D1 = [(P,Q,S,T), (P,T,X), (Q,Y), (Y,Z,W)]`:**
  - Initial row 0 (`PQST`) has `a_P, a_Q, a_S, a_T, b_1(X), b_2(Y), b_3(Z), b_4(W)`.
  - `P → YX` matches rows 0 & 1 (`a_P`): row 0 gets **`a_X`** (and shares `Y` symbol with row 1).
  - `Q → Y` matches rows 0 & 2 (`a_Q`): row 0 gets **`a_Y`**.
  - `Y → ZW` matches rows 0 & 3 (`a_Y`): row 0 gets **`a_Z` and `a_W`**!
  - Row 0 is now **`[a_P, a_Q, a_S, a_T, a_X, a_Y, a_Z, a_W]`** → **`D1` is LOSSLESS!** *(Python-verified: dep-preserving? **False** — wait: `PQ→X` holds via `P→X`, `P→Y` is implied by `P→YX`, check projection in `D1`: `P→Y` is NOT inside `(PQST)` or `(PTX)` or `(QY)`! Python confirmed `pres=False`!)*

- **`D2 = [(P,Q,S), (T,X), (Q,Y), (Y,Z,W)]`:**
  - Apply `Q → Y` (rows 0, 2) and `Y → ZW` (rows 0, 2, 3): row 0 gains `a_Y, a_Z, a_W` → still missing `a_T, a_X`.
  - Neither `S` nor `T` ever appears on any RHS, and no single part contains both `S` and `T`! No row can ever hold all `a`'s → **`D2` is LOSSY!**

### 5.4 Verified PYQ Chase — `2025–26 BCS501, Q2(c)` (7 marks)

`R(A, B, C, D, E, F, G, H)`, `F = { AB→C, BC→D, E→F, G→F, H→A, FG→H }`.
Decomposition: **`R1(A,B,C,D), R2(A,B,C,E,F), R3(A,D,F,G,H)`**.

1. **Dependency preservation:** `AB→C` ∈ R1 (and R2); `BC→D` ∈ R1; `E→F` ∈ R2; `G→F, H→A, FG→H` ∈ R3. Every FD lies inside at least one part → **PRESERVING = YES!**
2. **Losslessness (Chase tableau):**
   - Only `BC → D` fires (rows 0 & 1 agree on `a_B, a_C`), upgrading row 1's `D` to `a_D`!
   - Initial states & final stable tableau:
     - Row 0 (`ABCD`): `a_A, a_B, a_C, a_D, b_1, b_2, b_3, b_4`
     - Row 1 (`ABCEF`): `a_A, a_B, a_C, a_D, a_E, a_F, b_6, b_7` *(missing `G, H`!)*
     - Row 2 (`ADFGH`): `a_A, b_8, b_9, a_D, b_10, a_F, a_G, a_H` *(missing `B, C, E`!)*
   - Neither `E` nor `G` appears on any RHS, and no part contains both → **NO full `a`-row → LOSSY!**

### 5.5 Losslessness vs. dependency preservation (all 3 combinations!)

| Decomposition Case | Example | Lossless? | Preserving? |
| --- | --- | :---: | :---: |
| **Both hold** | `R(A..J)` → `{ABC, ADE, DIJ, BF, FGH}` | Yes | Yes |
| **Lossless, NOT preserving** | `R(A,B,C,D)` `{AB→C, C→B, C→D}` → `{AC, BCD}` *(lost `AB→C`!)* | Yes (`C→BCD`) | **No** |
| **Preserving, NOT lossless** | `R(A,B,C,D)` `{A→B, C→D}` → `{AB, CD}` *(and `2025–26 Q2c`!)* | **No** | Yes |

### 5.6 Two classic algorithms: 3NF Synthesis vs. BCNF Decomposition

- **3NF Synthesis (guarantees Lossless + Dep-Preserving + 3NF):**
  1. Compute minimal/canonical cover $F_c$ (group identical LHSs).
  2. For each $X \to Y \in F_c$, create relation $R_i = X \cup Y$.
  3. If *no* $R_i$ contains a candidate key of $R$, add one relation containing any candidate key.
  4. Drop any schema completely contained inside another schema.
- **BCNF Decomposition (guarantees Lossless + BCNF; may lose dep-preservation!):**
  1. While some relation $R_i$ contains a non-trivial FD $X \to Y$ where $X$ is **not** a superkey of $R_i$:
     - Replace $R_i$ with $R_{i1} = X \cup Y$ and $R_{i2} = R_i - (Y - X)$.
  2. Repeat on new components using their projected FDs from $F^+$.

### 5.7 Inclusion dependencies (INDs)

An **inclusion dependency** $R[X] \subseteq S[Y]$ states that every value of attribute set $X$ appearing in $R$ must also appear among values of $Y$ in $S$. It captures **inter-relation** referential integrity (e.g., `Enrollment[student_id] ⊆ Student[student_id]`, including composite FKs) — distinct from FDs, which constrain rows *within one relation*.

---

## 6. Multivalued dependencies (4NF), join dependencies (5NF) and alternative design

### 6.1 Multivalued dependencies (MVDs) & Fourth Normal Form (4NF)

Suppose a student has **multiple independent hobbies AND multiple independent languages**. To store everything accurately in `StudentInfo(SID, Hobby, Language)`, every hobby must pair with every language (**Cartesian product**):

| SID | Hobby | Language |
| --- | --- | --- |
| 1 | Chess | Hindi |
| 1 | Chess | English |
| 1 | Music | Hindi |
| 1 | Music | English |

- **Formal MVD $X \twoheadrightarrow Y$:** For any two tuples agreeing on $X$, swapping their $Y$-values must yield two valid tuples already in the relation. *(Here `SID ↠ Hobby` and `SID ↠ Language`.)*
- **Trivial MVD:** $Y \subseteq X$ OR $X \cup Y = R$.
- **Why BCNF fails to catch it:** There are NO non-trivial FDs in `StudentInfo` — its only key is all 3 attributes `(SID, Hobby, Language)` — so it **IS in BCNF**, yet still has massive redundancy!
- **4NF condition:** For every non-trivial MVD $X \twoheadrightarrow Y$, **$X$ must be a superkey**.
- **4NF fix:** Split into **`StudentHobby(SID, Hobby)`** and **`StudentLanguage(SID, Language)`** → lossless join on `SID` recreates all 4 rows cleanly!

*(Guardrail: an attribute holding multiple values in a document is NOT automatically a formal MVD — the two attribute sets must be **semantically independent** given $X$.)*

### 6.2 Join dependencies (JDs) & Fifth Normal Form (5NF / PJNF)

A **join dependency** $*(R_1, R_2, \dots, R_k)$ holds on $R$ iff every legal instance $r$ equals the natural join of its projections:
$$r = \pi_{R_1}(r) \bowtie \pi_{R_2}(r) \bowtie \dots \bowtie \pi_{R_k}(r)$$
*(An MVD is just the special case $k = 2$.)* **5NF** requires every non-trivial JD to be implied by the candidate keys of $R$.

**Verified Supplier–Part–Project example** *(revisited from Unit I §5.5!)*:
- **Case A (JD holds as business rule: *"s supplies p to j iff s supplies p, s works with j, and p is used by j"*):**
  `R = {(s,p,j), (s,q,j), (t,p,j), (t,p,k)}`. Joining projections `SP ⋈ SJ ⋈ PJ` recovers **EXACTLY those 4 rows** (`(s,p,k)` rejected because `(s,k) ∉ SJ`). Splitting into `SP, SJ, PJ` is valid **5NF**!
- **Case B (JD does NOT hold — no rule links the 3 pairs):**
  `R = {(s,p,k), (s,q,j), (t,p,j)}`. Joining `SP ⋈ SJ ⋈ PJ` **invents spurious tuple `(s,p,j)`!** So splitting loses truth — keep the 3-column table!

**Verified PYQs:** `[Verified PYQ: 2024–25 BCS501, Q5(b) — 7m]` (*MVD with example*); `[Verified PYQ: 2025–26 BCS501, Q5(a) — 7m]` (*MVD/JD & normalization advantages*); `[Verified PYQ: 2023–24 KCS501, Q5(b) — 10m]` (*MVD, 4NF, 5NF*).

### 6.3 Alternative database design approaches

- **Top-down design:** Model business requirements as an ER/EER diagram → map to relations → verify/normalize with FDs.
- **Bottom-up design (Synthesis):** Gather all attributes & FDs → compute minimal cover → synthesize 3NF tables.
- **View integration:** Design separate departmental schemas first, then merge conflicting names/keys/constraints.
- **Controlled denormalization:** Start from a clean normalized schema; selectively re-introduce redundant/cached columns (e.g., `order_total` or `available_copies`) **only** when measured read latency justifies the write/consistency maintenance cost (triggers or transactions!).

---

## End-of-Unit Revision & Exam Preparation

### Quick revision
- **Anomalies** (Insert/Update/Delete) come from cramming multiple entities into one table.
- **Candidate key** = minimal superkey; start from `LHS-only ∪ Neither`.
- **Minimal cover:** split RHS → remove extraneous LHS → drop redundant FD (delete first, then test!) → optionally group & check both directions.
- **2NF:** check **every** candidate key. **3NF:** LHS superkey OR RHS prime. **BCNF:** LHS superkey only. **4NF:** MVD LHS superkey. **5NF:** JD implied by CKs.
- **3NF synthesis** = always lossless & dep-preserving. **BCNF decomp** = always lossless, may lose dep-preservation.
- **Binary lossless** uses intersection closure; **multiway lossless** uses the **Chase tableau**.

### Important rules & formulas
- Binary lossless: $(R_1 \cap R_2)^+ \supseteq R_1$ or $(R_1 \cap R_2)^+ \supseteq R_2$.
- Armstrong's axioms: Reflexivity, Augmentation, Transitivity (sound & complete).
- 3NF vs. BCNF test: $\forall \text{ non-trivial } X \to A$: 3NF allows $A$ prime; BCNF does not.

### Key Unit III comparisons
- Full vs. Partial vs. Transitive FD *(§1.2)* · Prime vs. Non-prime *(§2.1)* · 1NF–5NF *(§4.5)* · 3NF vs. BCNF *(§4.4–4.5)* · Lossless vs. Lossy *(§5.1)* · Lossless vs. Dep-Preserving *(§5.5)* · 3NF Synthesis vs. BCNF Decomp *(§5.6)* · FD vs. MVD vs. JD *(§6)* · Normalization vs. Denormalization *(§6.3)*.

### Two-mark questions
1. **[Verified PYQ: 2024–25, Q1(d)]** Find valid FDs in the 4-row `(X,Y,Z)` relation.
2. **[Verified PYQ: 2024–25, Q1(e)]** List prime and non-prime attributes for `R(A,B,C,D,E)`, `F={AB→C, B→E, C→D}`.
3. **[Verified PYQ: 2025–26, Q1(e)]** Define 3NF formally.
4. **[Verified PYQ: 2023–24 KCS501, Q1(e)]** State Armstrong's inference rules for FDs.

### Seven-mark questions
1. **[Verified PYQ: 2024–25 Q5(b) / 2025–26 Q5(b)]** Find candidate keys for `R(A..J)` with `{AB→C, A→DE, B→F, F→GH, D→IJ}` and decompose to 2NF / explain MVD.
2. **[Verified PYQ: 2024–25 Q2(c)]** Test `D1` and `D2` of `R(P,Q,S,T,X,Y,Z,W)` for lossless vs. lossy join.
3. **[Verified PYQ: 2025–26 Q2(c)]** Test `R(A..H)` split `(ABCD, ABCEF, ADFGH)` for losslessness and dependency preservation.
4. **[Verified PYQ: 2024–25 Q5(a)]** Find the highest normal form of `Book` and `Collection`.
5. **[Verified PYQ: 2023–24 KCS501, Q5(a) & Q5(b)]** Compute canonical cover; explain MVD, 4NF, and 5NF.

### Independent practice (Levels 1–3)
- **Level 1:** For `R(A, B, C, D)` with `F = {A→B, B→C}`, find all candidate keys, prime attributes, and highest normal form.
- **Level 2:** Compute a minimal cover of `F = {A→BC, CD→E, B→D, E→A}`.
- **Level 3:** `R(A, B, C, D)`, `F = {AB→C, C→D, D→A}`. Find ALL candidate keys, decide the highest normal form, and test whether split `(AB, BCD)` is lossless and dependency-preserving.

> [!tip]- Check your answers
> - **Level 1:** `A` and `D` never on RHS → seed `AD`. `(AD)^+ = {A,B,C,D}` → unique key **`AD`**. Prime `{A,D}`, non-prime `{B,C}`. `A→B` is a **partial dependency** on `AD` → **1NF** (fails 2NF).
> - **Level 2:** Split `{A→B, A→C, CD→E, B→D, E→A}`. No LHS extraneous (check `CD→E`: $C^+=\{C\}$, $D^+=\{D\}$), no FD redundant! Minimal cover = **`{A→B, A→C, CD→E, B→D, E→A}`**.
> - **Level 3:** `B` never on RHS. Test `AB^+ = ABCD`, `BC^+ = BCDA`, `BD^+ = BDAC` → **3 candidate keys: `AB`, `BC`, `BD`!** Every attribute is prime (`{A,B,C,D}`), so **3NF holds!** (`C→D` and `D→A` violate BCNF because `C, D` aren't superkeys.) Split `(AB, BCD)`: intersection is `B`, $B^+ = \{B\}$ → **LOSSY!**

### Common misconceptions
- *"2NF only needs to check the primary key."* → False; it must check **every candidate key**.
- *"A relation with no transitive dependencies is always in 3NF."* → False; use the formal superkey-or-prime test!
- *"Binary intersection test works for 3+ table decompositions."* → False; use the **Chase tableau**.
- *"BCNF always preserves every functional dependency."* → False; use **3NF synthesis** if preservation is mandatory.
- *"Any table with two multi-valued attributes satisfies a 4NF MVD."* → False; the two sets must be independent given $X$.

### Active recall prompts
1. Prove Union and Pseudotransitivity from Armstrong's three axioms.
2. Trace the `AB` closure and 2NF/BCNF splits for `R(A..J)` from memory.
3. Explain why `2025–26 Q2(c)` is dependency-preserving yet **lossy**.
4. State the exact spurious-tuple counterexample for a 3-way Supplier–Part–Project split.

### Self-assessment checklist
- [ ] I can compute attribute closures, ALL candidate keys, and prime/non-prime sets cleanly.
- [ ] I can derive a minimal/canonical cover and verify equivalence in both directions.
- [ ] I can test 1NF, 2NF, 3NF, BCNF, 4NF, and 5NF strictly using formal rules.
- [ ] I can run binary lossless checks, multiway Chase tableaux, and dependency-preservation checks.
- [ ] I can apply both 3NF Synthesis and BCNF Decomposition and explain their trade-off.
