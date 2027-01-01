---
type: unit
course: Database Management System
course_code: BCS501
unit: 2
priority: Very high
status: active
tags:
  - dbms
  - bcs501
  - unit-2
aliases:
  - Unit II
  - DBMS - Structured Query Language
  - Structured Query Language
  - DBMS - SQL Joins
  - SQL Joins
  - Database Indexing
  - DBMS - Database Indexing
  - Oracle PL/SQL
  - DBMS - Oracle Database and PL-SQL
---

# Unit II — Relational Model and SQL

**Preparation priority: Very high (25% suggested study share).** This unit bridges formal relational theory (**Relational Model, Integrity, Relational Algebra, TRC/DRC**) with practical executable **SQL (MySQL 8.4 verified)**, **ShelfWise integration**, **Indexing**, and **Oracle PL/SQL (manually reviewed)**.

> [!info] Syllabus scope (AKTU BCS501, printed p. 4, 3-1-0)
> **Relational Data Model and Language:** Relational Data Model Concepts, Integrity Constraints, Entity Integrity, Referential Integrity, Keys Constraints, Domain Constraints, Relational Algebra, Relational Calculus (Tuple and Domain). **SQL:** Characteristics, Advantages, Data Types & Literals, Types of SQL Commands, SQL Operators & Procedures, Tables, Views & Indexes, Queries & Subqueries, Aggregate Functions, Insert/Update/Delete, Joins, Unions, Intersection, Minus, Cursors, Triggers, Procedures in SQL/PL SQL.

---

## 1. Relational model and integrity constraints

### 1.1 Mathematical relation vs. SQL table

| Term | Formal Relational Model Meaning | University Example (`Enrollment`) |
| --- | --- | --- |
| **Relation schema** | Table name + attributes + domains | `Enrollment(student_id: INT, course_id: INT, score: INT)` |
| **Relation instance / state** | Current set of tuples conforming to the schema | `{(1,10,84), (1,20,76), (2,10,NULL)}` |
| **Tuple** | One row (record) | `(1, 10, 84)` |
| **Attribute** | One named column | `score` |
| **Domain** | Set of permitted atomic values | `INT` constrained to `[0, 100]` |
| **Degree (arity)** | Number of attributes (columns) | `3` |
| **Cardinality (of a relation)** | Number of tuples (rows) | `3` *(do NOT confuse with ER relationship cardinality like `1:N`!)* |
| **NULL** | Missing, unknown, or not-applicable marker — **NOT zero or empty string** | Dev's ungraded score `NULL` |

**Three critical differences between classical relational theory and SQL:**
1. **Set vs. Bag semantics:** Mathematical relations are **sets** (zero duplicate tuples). SQL tables/queries use **bag (multiset)** semantics by default — use `SELECT DISTINCT` to eliminate duplicates.
2. **Tuple order:** Neither a mathematical relation nor a SQL table guarantees row order. **SQL result ordering is never guaranteed without `ORDER BY`.**
3. **Attribute order:** Named attributes are accessed by name, though positional `INSERT INTO t VALUES (...)` depends on column order.

### 1.2 Integrity constraints & referential actions

Integrity constraints prevent invalid data from entering the database — acting as an unbypassable safety net across every application.

| Constraint | Rule | DDL Mechanism | Invalid Insert Example |
| --- | --- | --- | --- |
| **Domain integrity** | Every value belongs to the declared type/range | Type, `CHECK`, `NOT NULL`, `DEFAULT` | `score = 120` rejected by `CHECK (score BETWEEN 0 AND 100)` |
| **Key constraint** | No two tuples share the same key value | `PRIMARY KEY`, `UNIQUE` | Duplicate `student_id = 1` rejected |
| **Entity integrity** | **No attribute of a Primary Key may be `NULL`** | `PRIMARY KEY` (implies `NOT NULL`) | `(NULL, 'Riya')` rejected |
| **Referential integrity** | Every non-NULL foreign key must match an existing referenced key | `FOREIGN KEY ... REFERENCES` | `enrollment(99, 10, 80)` fails (`ERROR 1452` in MySQL 8.4 — no student 99!) |

**Additional constraint subtleties:**
- **Composite FK:** References an ordered list of columns; if any component is `NULL` under default SQL `MATCH SIMPLE`, the check is skipped — mark required FK columns `NOT NULL`.
- **`CHECK` + `NULL`:** A `CHECK` constraint passes when the expression evaluates to `TRUE` **or `UNKNOWN`**. Pair `CHECK` with `NOT NULL` if missing values must be rejected.
- **`ON DELETE` / `ON UPDATE` referential actions:**
  - **`CASCADE`:** Automatically delete/update referencing child rows when parent changes.
  - **`SET NULL`:** Set child FK to `NULL` (requires nullable FK column).
  - **`RESTRICT` / `NO ACTION`:** Reject the parent delete/update if children still reference it. *(In MySQL InnoDB, `RESTRICT` and `NO ACTION` both reject immediately; in PostgreSQL/Oracle, `NO ACTION` can be deferred to end-of-transaction.)*

**Verified PYQs:** `[Verified PYQ: 2025–26 BCS501, Q1(d) — 2m & Q4(b) — 7m]` (*Domain, Key, Entity, Referential integrity*); `[Verified PYQ: 2023–24 KCS501, Q1(c–d) — 2m]`.

---

## 2. Relational algebra

**Relational algebra (RA)** is a **procedural** formal query language: you specify *which* operators to apply and *in what order*. Because every operator takes relation(s) and outputs a **relation** (**closure property**), expressions can be nested arbitrarily. Classical RA uses **set semantics** (automatic duplicate elimination).

### Consistent University Dataset (used throughout §§2–3)

- `Student(SID, Name)`: `{(1, 'Asha'), (2, 'Dev'), (3, 'Mira')}`
- `Course(CID, Title)`: `{(10, 'DBMS'), (20, 'OS')}`
- `Enrollment(SID, CID, Score)`: `{(1, 10, 84), (1, 20, 76), (2, 10, NULL)}`

### 2.1 Complete operator reference

| Operator | Notation | Meaning | Worked Example & Result |
| --- | --- | --- | --- |
| **Selection** | $\sigma_p(R)$ | Keep **rows** satisfying predicate $p$ | $\sigma_{\text{CID}=10}(\text{Enrollment}) = \{(1,10,84),(2,10,\text{NULL})\}$ |
| **Projection** | $\pi_A(R)$ | Keep **columns** $A$ (drops duplicates!) | $\pi_{\text{SID}}(\text{Enrollment}) = \{(1),(2)\}$ *(only one `1`, unlike SQL `SELECT`!)* |
| **Rename** | $\rho_{S(a_1,\dots)}(R)$ | Rename relation and/or attributes (vital for self-joins) | $\rho_{E1}(\text{Employee})$ |
| **Union** | $R \cup S$ | Tuples in $R$ OR $S$ *(union-compatible!)* | `{1, 2} ∪ {2, 3} = {1, 2, 3}` |
| **Difference** | $R - S$ | Tuples in $R$ NOT in $S$ *(union-compatible!)* | $\pi_{\text{SID}}(\text{Student}) - \pi_{\text{SID}}(\text{Enrollment}) = \{(3)\}$ *(Mira: enrolled in NO course!)* |
| **Intersection** | $R \cap S$ | Tuples in BOTH $R$ and $S$ *(derived: $R - (R-S)$)* | `{1, 2} ∩ {2, 3} = {2}` |
| **Cartesian Product** | $R \times S$ | Every tuple of $R$ paired with every tuple of $S$ | `|Student × Course| = 3 × 2 = 6` tuples |
| **Theta Join** | $R \bowtie_\theta S$ | $\sigma_\theta(R \times S)$ — any condition $\theta$ | `Student ⋈_{Student.SID = Enrollment.SID} Enrollment` |
| **Equijoin** | $R \bowtie_{A=B} S$ | Theta join using only `=` (keeps both join columns) | Keeps both `Student.SID` and `Enrollment.SID` |
| **Natural Join** | $R \bowtie S$ | Equality on **ALL** shared column names (keeps 1 copy) | **Hazard:** If two tables share an unrelated column like `updated_at` or `name`, Natural Join erroneously joins on it too! |
| **Outer Joins** *(extended)* | `⟕`, `⟖`, `⟗` | Left / Right / Full — keeps unmatched rows padded with `NULL` | `Student ⟕ Enrollment` keeps `(3, 'Mira', NULL, NULL)` |
| **Semi-join** | $R \ltimes_\theta S$ | Keep tuples of $R$ that have **≥ 1 match** in $S$ *(returns $R$'s columns only)* | $\pi_R(R \bowtie_\theta S)$ |
| **Division** | $R \div S$ | **"For ALL"** quantifier query | See worked trace below |

*(Extended RA also adds **generalized projection** $\pi_{x, y+1}(R)$ and **grouping/aggregation** ${}_{G}\mathcal{G}_{\text{agg}(A)}(R)$ — e.g., ${}_{\text{CID}}\mathcal{G}_{\text{COUNT}(\text{SID})}(\text{Enrollment})$.)*

### 2.2 Multi-operation RA example & expression tree

*Query:* Find the names of students enrolled in course `10`.

$$\pi_{\text{Name}}\!\left(\text{Student} \bowtie_{\text{Student.SID}=\text{Enrollment.SID}} \sigma_{\text{CID}=10}(\text{Enrollment})\right)$$

```mermaid
flowchart LR
    accTitle: Relational algebra expression tree for course 10 students
    accDescr: Filter Enrollment to CID 10 first, join matching rows with Student on SID, and project distinct Name values producing Asha and Dev.
    E["Enrollment (3 rows)"] --> SEL["σ CID = 10<br/>{(1,10,84), (2,10,NULL)}"]
    SEL --> J["⋈ SID = SID"]
    S["Student (3 rows)"] --> J
    J --> P["π Name<br/>{Asha, Dev}"]
```

### 2.3 Relational division step by step ("for EVERY" query)

*Question:* Find students enrolled in **ALL** courses.
Let $E = \pi_{\text{SID, CID}}(\text{Enrollment}) = \{(1,10), (1,20), (2,10)\}$ and $C = \pi_{\text{CID}}(\text{Course}) = \{10, 20\}$.

1. **Candidate students:** $K = \pi_{\text{SID}}(E) = \{1, 2\}$.
2. **All required pairs:** $K \times C = \{(1,10), (1,20), (2,10), (2,20)\}$.
3. **Missing pairs:** $(K \times C) - E = \{(2,20)\}$ *(student 2 is missing course 20!)*.
4. **Disqualified candidates:** $\pi_{\text{SID}}\big((K \times C) - E\big) = \{2\}$.
5. **Final answer:** $E \div C = K - \{2\} = \mathbf{\{1\}}$ (**Asha**).

$$\boxed{R \div S = \pi_{X}(R) - \pi_{X}\!\big((\pi_{X}(R) \times S) - R\big)}$$

*(Edge case: if $C$ is empty, SQL double `NOT EXISTS` returns ALL students in `Student`, whereas classical division over $E$ draws candidates only from $\pi_{\text{SID}}(E)$!)*

### 2.4 Verified PYQ — 2024–25 BCS501, Q4(b) (7 marks): `S`, `P`, `SP`

Schemas: `S(S#, SNAME, SCITY, TURNOVER)`, `P(P#, WEIGHT, COLOR, COST, SELLING_PRICE)`, `SP(S#, P#, QTY)`.

| # | Query Requirement | Relational Algebra Expression |
| --- | --- | --- |
| i | All details of suppliers from `CALCUTTA` with `TURNOVER = 80` | $\sigma_{\text{SCITY}='CALCUTTA' \land \text{TURNOVER}=80}(S)$ |
| ii | Part numbers weighing between 25 and 55 | $\pi_{P\#}\big(\sigma_{\text{WEIGHT} \ge 25 \land \text{WEIGHT} \le 55}(P)\big)$ |
| iii | Part numbers where cost > selling price | $\pi_{P\#}\big(\sigma_{\text{COST} > \text{SELLING\_PRICE}}(P)\big)$ |
| iv | Part numbers whose color is `'red'` or `'black'` | $\pi_{P\#}\big(\sigma_{\text{COLOR}='red' \lor \text{COLOR}='black'}(P)\big)$ |
| v | `SNAME` where `S#` is `101` | $\pi_{\text{SNAME}}\big(\sigma_{S\#=101}(S)\big)$ |

**Verified PYQs:** `[Verified PYQ: 2025–26 BCS501, Q1(c) — 2m]` (*Define Relational Algebra*); `[Verified PYQ: 2024–25 BCS501, Q4(b) — 7m]`.

---

## 3. Relational calculus (TRC and DRC)

While Relational Algebra is **procedural** (*how*), **Relational Calculus** is **declarative** (*what* properties output tuples must satisfy). It uses first-order predicate logic: **$\exists$** (*there exists*), **$\forall$** (*for all*), **free variables** (appear in the output), and **bound variables** (quantified by $\exists$ or $\forall$).

### 3.1 Tuple Relational Calculus (TRC) — variables range over **rows**
- General form: $\{ t \mid P(t) \}$.
- *Query 1 (students in course 10):*
  $$\{ s.\text{Name} \mid \text{Student}(s) \land \exists e\big(\text{Enrollment}(e) \land e.\text{SID} = s.\text{SID} \land e.\text{CID} = 10\big) \}$$
- *Query 2 (students enrolled in **ALL** courses — universal quantifier $\forall$):*
  $$\{ s.\text{Name} \mid \text{Student}(s) \land \forall c\big(\text{Course}(c) \to \exists e(\text{Enrollment}(e) \land e.\text{SID} = s.\text{SID} \land e.\text{CID} = c.\text{CID})\big) \}$$

### 3.2 Domain Relational Calculus (DRC) — variables range over **attribute values**
- General form: $\{ \langle x_1, \dots, x_k \rangle \mid P(x_1, \dots, x_k) \}$.
- *Query 1 (students in course 10):*
  $$\{ \langle n \rangle \mid \exists s\,\exists g\big(\text{Student}(s, n) \land \text{Enrollment}(s, 10, g)\big) \}$$
- *Query 2 (students enrolled in **ALL** courses):*
  $$\{ \langle n \rangle \mid \exists s\big(\text{Student}(s, n) \land \forall c\,\forall t(\text{Course}(c, t) \to \exists g\,\text{Enrollment}(s, c, g))\big) \}$$

### 3.3 Safe expressions & expressive equivalence

> [!warning] Unsafe calculus expressions!
> Consider $\{ t \mid \neg \text{Student}(t) \}$. This requests *every conceivable tuple in the universe that is NOT a student* — an **infinite** result! A calculus expression is **safe (domain-independent)** only if every output value is restricted to the active domain (values appearing in the database tables or explicitly named constants).

**Codd's Theorem:** Classical Relational Algebra, Safe TRC, and Safe DRC all have **identical expressive power**.

| Paradigm | Type | Variables | Example Focus |
| --- | --- | --- | --- |
| **Relational Algebra** | Procedural | Relations | Step-by-step operator tree |
| **TRC** | Declarative | Tuples (rows) | Predicate over rows (`s.Name`) |
| **DRC** | Declarative | Atomic values | Predicate over columns (`⟨n⟩`) |
| **SQL** | Mostly declarative | Table aliases | Practical bag-semantics language + aggregation |

---

## 4. SQL foundations, commands, operators and three-valued logic

### 4.1 Characteristics, data types & dialects

**Characteristics/Advantages:** Declarative, standardized (ISO SQL), portable core, English-like syntax, integrates DDL/DML/DCL/TCL, allows optimizer-driven execution, supports views/constraints/transactions.

| Type | Exact / Approx? | Purpose & Dialect Notes |
| --- | --- | --- |
| `INT` / `INTEGER` | Exact | Whole numbers |
| `DECIMAL(p, s)` / `NUMERIC` | **Exact** | Money & salaries (Oracle uses `NUMBER(p,s)`) |
| `FLOAT` / `DOUBLE` | **Approximate** | Scientific measurements — never use for exact currency |
| `CHAR(n)` / `VARCHAR(n)` | Text | Fixed vs. variable length (Oracle uses `VARCHAR2(n)`); **always single-quote strings** `'ABC'` |
| `DATE` / `TIMESTAMP` | Temporal | ISO literal `DATE '2027-01-08'` |
| `BOOLEAN` | Logic | Native in PostgreSQL; MySQL aliases `TINYINT(1)` |

**Key dialect differences to keep separate:**
- Row limiting: MySQL/PostgreSQL `LIMIT n` vs. Standard/Oracle `FETCH FIRST n ROWS ONLY`.
- Difference set op: Standard/PostgreSQL/MySQL (8.0.31+) `EXCEPT` vs. Oracle `MINUS`.
- Auto keys: MySQL `AUTO_INCREMENT` vs. Standard/PostgreSQL/Oracle `GENERATED AS IDENTITY` (or Oracle `SEQUENCE`).

### 4.2 Command categories & DDL transactional behavior

| Category | Commands | DDL Transactional Nuance |
| --- | --- | --- |
| **DDL** | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` | **MySQL & Oracle:** most DDL causes an **implicit commit** (cannot roll back!). **PostgreSQL:** most DDL *is* transactional and rollback-safe. |
| **DML** | `INSERT`, `UPDATE`, `DELETE`, `SELECT` | Rollback-safe inside transactions |
| **DCL** | `GRANT`, `REVOKE` | Manage user privileges |
| **TCL** | `COMMIT`, `ROLLBACK`, `SAVEPOINT` | Define atomicity boundaries |

**`DELETE` vs. `TRUNCATE` vs. `DROP` (`[Verified PYQ: 2024–25 BCS501, Q1(b) — 2m]`):**

| Aspect | `DELETE` | `TRUNCATE` | `DROP` |
| --- | --- | --- | --- |
| Category | DML | DDL | DDL |
| Row filtering | Supports `WHERE` | Removes **ALL** rows (no `WHERE`) | Removes rows **AND table definition** |
| Rollback? | Yes (within transaction) | MySQL/Oracle: implicit commit (no); PostgreSQL: yes | Same DDL rule |
| Triggers fire? | Yes (row triggers) | Usually no | No |
| Table structure | Kept | Kept (resets auto-increment in MySQL) | **Destroyed** |

### 4.3 Operators & SQL Three-Valued Logic (`TRUE`, `FALSE`, `UNKNOWN`)

Every SQL predicate involving `NULL` produces **`UNKNOWN`**:

| $p$ | $q$ | $p \text{ AND } q$ | $p \text{ OR } q$ | $\text{NOT } p$ |
| --- | --- | --- | --- | --- |
| `TRUE` | `UNKNOWN` | `UNKNOWN` | `TRUE` | `FALSE` |
| `FALSE` | `UNKNOWN` | `FALSE` | `UNKNOWN` | `TRUE` |
| `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` |

- `WHERE` keeps **only `TRUE`** rows (discards both `FALSE` and `UNKNOWN`).
- `column = NULL` always returns `UNKNOWN` → **always use `IS NULL` or `IS NOT NULL`!**
- **The `NOT IN` + `NULL` trap (live verified in MySQL 8.4.13!):**
  Given `student_id ∈ {1, 2, 3}` and `t_null(x) = {1, NULL}`:
  - `SELECT COUNT(*) FROM student WHERE student_id NOT IN (SELECT x FROM t_null);` → **`0`**! *(Because `2 ≠ 1 AND 2 ≠ NULL` = `TRUE AND UNKNOWN` = `UNKNOWN`!)*
  - `SELECT COUNT(*) FROM student s WHERE NOT EXISTS (SELECT 1 FROM t_null t WHERE t.x = s.student_id);` → **`2`** (Dev & Mira — safe!).

### 4.4 University sample fixture (MySQL 8.4 / PostgreSQL compatible)

```sql
CREATE TABLE student (
    student_id INT PRIMARY KEY,
    name       VARCHAR(30) NOT NULL
);
CREATE TABLE course (
    course_id INT PRIMARY KEY,
    title     VARCHAR(30) NOT NULL
);
CREATE TABLE enrollment (
    student_id INT NOT NULL,
    course_id  INT NOT NULL,
    score      INT CHECK (score BETWEEN 0 AND 100),
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id),
    FOREIGN KEY (course_id) REFERENCES course(course_id)
);
INSERT INTO student VALUES (1, 'Asha'), (2, 'Dev'), (3, 'Mira');
INSERT INTO course VALUES (10, 'DBMS'), (20, 'OS');
INSERT INTO enrollment VALUES (1, 10, 84), (1, 20, 76), (2, 10, NULL);
```

*(Caution: `UPDATE`/`DELETE` without a `WHERE` clause modifies/deletes **every single row** in the table!)*

---

## 5. Joins, grouping and subqueries

### 5.1 Logical SQL query processing order

The **logical order** dictates alias visibility and what each clause sees — *not* the physical plan the optimizer chooses!

```mermaid
flowchart LR
    accTitle: Logical execution order of a SQL SELECT query
    accDescr: FROM and JOIN ON build joined rows, WHERE filters individual rows, GROUP BY forms groups, HAVING filters groups, SELECT computes output expressions, DISTINCT removes duplicates, ORDER BY sorts, and LIMIT restricts row count.
    F["1. FROM / JOIN ON"] --> W["2. WHERE"] --> G["3. GROUP BY"] --> H["4. HAVING"] --> S["5. SELECT"] --> D["6. DISTINCT"] --> O["7. ORDER BY"] --> L["8. LIMIT / FETCH"]
```

- **Why `WHERE` cannot use `SELECT` aliases:** `WHERE` runs at step 2, before `SELECT` creates aliases at step 5!
- **`WHERE` vs. `HAVING`:** `WHERE` filters *individual rows before grouping* (cannot use `COUNT/SUM/AVG`); `HAVING` filters *groups after `GROUP BY`*.

### 5.2 Visual join row-matching (beyond Venn diagrams!)

*(Venn diagrams fail to show **1:N row multiplication**, duplicate rows, or `NULL`-padding — always reason with row pairs!)*

**Table `A`:** `(1, 'a1'), (2, 'a2')` · **Table `B`:** `(2, 'b2'), (3, 'b3')`.

| A.id | A.val | B.id | B.val | Appears In |
| ---: | --- | ---: | --- | --- |
| 1 | `a1` | `NULL` | `NULL` | `LEFT JOIN`, `FULL OUTER JOIN` |
| 2 | `a2` | 2 | `b2` | `INNER`, `LEFT`, `RIGHT`, `FULL` |
| `NULL` | `NULL` | 3 | `b3` | `RIGHT JOIN`, `FULL OUTER JOIN` |

- **`CROSS JOIN`:** Every pair (`2 × 2 = 4` rows): `(1,2), (1,3), (2,2), (2,3)`.
- **`SELF JOIN`:** Joins a table to itself using two aliases (e.g., `Employee e JOIN Employee mgr ON mgr.person_name = m.manager_name`).
- **`NATURAL JOIN`:** Auto-matches all same-named columns — here both `id` AND `val`, returning **0 rows**! Always prefer explicit `ON`.
- **Non-equijoin:** Join condition uses `<, >, BETWEEN` (e.g., matching a salary into a `salary_grade(min_sal, max_sal)` band).
- **`FULL OUTER JOIN` in MySQL 8.4** *(native in PostgreSQL & Oracle, emulated via `UNION ALL` in MySQL)*:
  ```sql
  SELECT a.id AS a_id, a.val AS a_val, b.id AS b_id, b.val AS b_val
  FROM A a LEFT JOIN B b ON a.id = b.id
  UNION ALL
  SELECT NULL, NULL, b.id, b.val
  FROM B b LEFT JOIN A a ON a.id = b.id
  WHERE a.id IS NULL;
  ```

### 5.3 Aggregates, `COUNT(*)` vs. `COUNT(col)` & `ON` vs. `WHERE` trap

Verified live on **MySQL 8.4.13**:

```sql
SELECT s.name,
       COUNT(*) AS rows_cnt,
       COUNT(e.course_id) AS enroll_cnt,
       COUNT(e.score) AS graded_cnt,
       AVG(e.score) AS avg_score
FROM student s
LEFT JOIN enrollment e ON e.student_id = s.student_id
GROUP BY s.student_id, s.name
ORDER BY s.student_id;
```

| name | rows_cnt (`COUNT(*)`) | enroll_cnt (`COUNT(e.course_id)`) | graded_cnt (`COUNT(e.score)`) | avg_score (`AVG(e.score)`) |
| --- | ---: | ---: | ---: | ---: |
| Asha | 2 | 2 | 2 | `80.0000` |
| Dev | 1 | 1 | **0** | `NULL` |
| Mira | **1** *(NULL-padded!)* | **0** | **0** | `NULL` |

*(All aggregates except `COUNT(*)` ignore `NULL`. `COUNT(DISTINCT col)` counts unique non-NULL values.)*

**`ON` vs. `WHERE` in outer joins (live verified!):**
- Filter in **`ON`** (`... LEFT JOIN enrollment e ON e.student_id = s.student_id AND e.score >= 80`): keeps ALL 3 students → **`Asha: 1, Dev: 0, Mira: 0`**.
- Filter in **`WHERE`** (`... WHERE e.score >= 80`): drops `NULL`-padded rows → returns **`Asha: 1` only** *(silently converts `LEFT JOIN` into `INNER JOIN`!)*.

### 5.4 Subqueries (6 mandatory patterns)

- **Uncorrelated subquery:** Inner query runs conceptually once independently of outer row.
- **Correlated subquery:** Inner query references an outer column (runs conceptually once per outer row; optimizers may rewrite it into a join/semi-join).

| # | Pattern | SQL Solution (Standard / MySQL 8.4) | Edge Case Note |
| --- | --- | --- | --- |
| 1 | Above average salary | `SELECT person_name FROM Works WHERE salary > (SELECT AVG(salary) FROM Works);` | Scalar subquery must return ≤ 1 row |
| 2 | **2nd-highest distinct salary** | `SELECT person_name, salary FROM Works WHERE salary = (SELECT MAX(salary) FROM Works WHERE salary < (SELECT MAX(salary) FROM Works));` | Handles **ties** properly (unlike `OFFSET 1 LIMIT 1`!) |
| 3 | Highest salary per dept | `SELECT e.* FROM Emp e WHERE e.salary = (SELECT MAX(e2.salary) FROM Emp e2 WHERE e2.dept_id = e.dept_id);` | Returns ties within same dept |
| 4 | Departments with zero employees | `SELECT d.name FROM Dept d WHERE NOT EXISTS (SELECT 1 FROM Emp e WHERE e.dept_id = d.dept_id);` | Safe even if `Emp.dept_id` has `NULL` |
| 5 | Customers with no orders | Same `NOT EXISTS` pattern against `Orders` | Never use `NOT IN` if FK nullable! |
| 6 | **Students in ALL courses (division)** | `SELECT s.name FROM student s WHERE NOT EXISTS (SELECT 1 FROM course c WHERE NOT EXISTS (SELECT 1 FROM enrollment e WHERE e.student_id = s.student_id AND e.course_id = c.course_id));` | Returns `Asha` (live verified!) |

### 5.5 Verified PYQ SQL solutions — `2024–25 Q4(a)` & `2025–26 Q4(a)`

Schema (`Employee(person_name PK, street, city)`, `Company(company_name PK, city)`, `Works(person_name PK/FK, company_name FK, salary)`, `Manages(person_name PK/FK, manager_name FK)`). All core queries executed on **MySQL 8.4.13**:

```sql
-- [2025-26 Q4a(a)] Employees working for 'ABC'
SELECT person_name FROM Works WHERE company_name = 'ABC';

-- [2024-25 Q4a(ii) / 2025-26 Q4a(g)] Same city as their company
SELECT e.person_name FROM Employee e
JOIN Works w ON w.person_name = e.person_name
JOIN Company c ON c.company_name = w.company_name
WHERE e.city = c.city;

-- [2025-26 Q4a(b)] Same city AND street as their manager (SELF JOIN!)
SELECT e.person_name FROM Employee e
JOIN Manages m ON m.person_name = e.person_name
JOIN Employee mgr ON mgr.person_name = m.manager_name
WHERE e.city = mgr.city AND e.street = mgr.street;

-- [2025-26 Q4a(c)] Name, street, city working for 'ABC' earning > 7000
SELECT e.person_name, e.street, e.city FROM Employee e
JOIN Works w ON w.person_name = e.person_name
WHERE w.company_name = 'ABC' AND w.salary > 7000;

-- [2025-26 Q4a(d)] Earn more than EVERY employee of 'XYZ'
SELECT w.person_name FROM Works w
WHERE w.salary > ALL (SELECT salary FROM Works WHERE company_name = 'XYZ');

-- [2024-25 Q4a(iv)] Do NOT work in 'TCS'
SELECT person_name FROM Works WHERE company_name <> 'TCS';

-- [2024-25 Q4a(v)] Second letter is 'a'/'A'
SELECT person_name FROM Employee WHERE person_name LIKE '_a%';

-- [2025-26 Q4a(e)] Give all 'ABC' employees a 7% raise
UPDATE Works SET salary = salary * 1.07 WHERE company_name = 'ABC';

-- [2025-26 Q4a(f)] Delete all 'ABC' rows from Works
DELETE FROM Works WHERE company_name = 'ABC';
```

*(Verified test output on `Ravi(ABC,65k), Maya(ABC,80k), Sam(TCS,55k), Karan(XYZ,50k), Lata(ABC,55k)`: same-city returns `Maya, Ravi, Sam, Karan`; `LIKE '_a%'` returns `Karan, Lata, Maya, Ravi, Sam`; 2nd-highest salary returns **`Ravi (65000.00)`**; same city+street as manager returns **`Ravi`**; `> ALL(XYZ)` returns `Lata, Maya, Ravi, Sam`; after 7% raise ABC salaries are `Lata: 58850.00, Maya: 85600.00, Ravi: 69550.00`.)*

### 5.6 Set operations

Require **union compatibility**: same number of columns and compatible corresponding types.
- `UNION` (distinct) vs. `UNION ALL` (keeps duplicates — faster!).
- `INTERSECT` (common rows).
- `EXCEPT` (Standard/PostgreSQL/MySQL 8.0.31+) vs. **`MINUS`** (Oracle).

**Verified PYQs:** `[Verified PYQ: 2024–25 BCS501, Q2(b) — 7m]`, `[Verified PYQ: 2025–26 BCS501, Q2(b) — 7m]`, `[Verified PYQ: 2023–24 KCS501, Q4(b) — 10m]` (*Joins*); `[Verified PYQ: 2024–25 Q4(a) & 2025–26 Q4(a) — 7m]` (*SQL*).

---

## 6. ShelfWise practical integration

Your active ShelfWise practice checklist (**35 checkboxes**, including completed `Q1 ✅ 2026-10-22`) lives untouched in **[[ShelfWise - SQL Practice]]** so there is zero checkbox duplication. Below is the verified **MySQL 8.4.13** core schema snapshot connecting academic Unit II concepts to ShelfWise:

- **Tables:** `category(category_id PK, category_name UNIQUE)`, `books(book_id PK, title, author, category_id FK NULL ON DELETE SET NULL, total_copies, available_copies, pub_year, CHECK(0 <= available_copies <= total_copies))`, `members(member_id PK, name, status)`, `staff(staff_id PK, name)`, `issue(issue_id PK, book_id FK, member_id FK, staff_id FK, issue_date, due_date, return_date NULL)`, `fine(fine_id PK, issue_id FK UNIQUE, amount CHECK >= 0, paid_status, paid_date NULL)`.
- **Live verified outputs (synthetic fixture):**
  - *Categories with empty-category preservation (`LEFT JOIN` + `COUNT(b.book_id)`):* `Algorithms: 1, Databases: 2, EmptyCat: 0`.
  - *Active loans per member (filter `return_date IS NULL` in `ON`!):* `Asha: 1, Dev: 1, Mira: 0`.
  - *Books never issued (`NOT EXISTS`):* `103 CLRS Intro`, `104 Uncategorized Note`.
  - *Late return fine (`₹2/day` via `GREATEST(DATEDIFF(return_date, due_date), 0) * 2`):* `issue 2 → 5 days late → ₹10`.
  - *Expected CHECK rejection:* inserting `total_copies=2, available_copies=5` raises **`ERROR 3819: Check constraint 'books_chk_1' is violated`**.

---

## 7. Tables, views and indexing

- **Base table:** Physically stores rows and enforces constraints.
- **Ordinary `VIEW`:** Named stored **query** — stores *no* independent data copy; simplifies complex joins and restricts column/row exposure for security. *(Updating through a view is restricted: views with `GROUP BY`, `DISTINCT`, aggregates, or multi-table joins are generally non-updatable.)*
- **Materialized view *(supporting)*:** Physically stores the computed query result; must be refreshed on schedule/commit (faster reads, extra storage & staleness trade-off).

```sql
CREATE VIEW graded_enrollment AS
SELECT student_id, course_id, score
FROM enrollment
WHERE score IS NOT NULL;
```

### Indexing

An **index** is an auxiliary access structure avoiding expensive full sequential table scans. **Trade-off:** speeds up selective reads, **costs disk space and slows down `INSERT`/`UPDATE`/`DELETE`** (every write must update relevant indexes too!).

| Index Concept | Meaning & Behavior |
| --- | --- |
| **B+ tree** | Balanced multi-way tree; internal nodes hold separator keys only, **linked leaf nodes** hold sorted data entries → fast equality **AND range scans** |
| **Hash index** | Maps keys to buckets via hash function → $O(1)$ expected equality lookup, **no range scan support** |
| **Dense vs. Sparse** | Dense: entry for *every* search-key value. Sparse: entry for *some* keys (e.g., 1 per ordered data block — smaller, requires sorted data file) |
| **Clustered vs. Nonclustered (Secondary)** | Clustered defines the table's primary physical/logical leaf ordering (InnoDB stores full rows inside the PK B+ tree!). Secondary indexes store lookup keys/pointers |
| **Composite index** | Ordered tuple `(course_id, score)` — **leftmost-prefix rule**: accelerates `course_id = 10` and `course_id = 10 AND score >= 80`, less effective for `score >= 80` alone |
| **Covering index** | Contains all columns needed by a query → MySQL `EXPLAIN` shows **`Using where; Using index`** *(live verified!)* |

```mermaid
flowchart TB
    accTitle: B plus tree index range scan for keys 18 to 24
    accDescr: Root separator 20 routes search for 18 to the left leaf containing 10, 12, 18. Following the linked leaf pointer reads 20 and 24 without climbing back up the tree.
    R["Internal Root · Separator [20]"] -->|"< 20"| L1["Leaf · [10, 12, 18]"]
    R -->|">= 20"| L2["Leaf · [20, 24, 30]"]
    L1 -->|"next leaf pointer (range scan)"| L2
```

---

## 8. SQL and PL/SQL

**Oracle PL/SQL** *(manually reviewed against Oracle Database 23ai documentation — **NOT locally executed**, as no Oracle instance is installed)* extends declarative SQL with procedural variables, loops, conditionals, cursors, and exception handling. **Do NOT mix MySQL stored-program syntax (`DELIMITER //`) with Oracle PL/SQL!**

### 8.1 PL/SQL block structure

```sql
-- Oracle PL/SQL (manually reviewed)
DECLARE
    v_score NUMBER(3) := 82;
    v_grade VARCHAR2(10);
BEGIN
    IF v_score >= 75 THEN
        v_grade := 'Distinction';
    ELSE
        v_grade := 'Pass';
    END IF;
    DBMS_OUTPUT.PUT_LINE('Grade: ' || v_grade);
EXCEPTION
    WHEN OTHERS THEN
        DBMS_OUTPUT.PUT_LINE('Error: ' || SQLERRM);
END;
/
```

### 8.2 Cursors (implicit vs. explicit)

A **cursor** points to the private SQL context area holding a query's result set for **row-by-row** processing.
- **Implicit cursor:** Automatically created for every DML / single-row `SELECT INTO` (attributes: `SQL%FOUND`, `SQL%NOTFOUND`, `SQL%ROWCOUNT`).
- **Explicit cursor:** Declared by the programmer for multi-row queries. Manual lifecycle: **`DECLARE → OPEN → FETCH → EXIT WHEN %NOTFOUND → CLOSE`** (or use a cleaner `FOR rec IN cur LOOP`).

```sql
-- Oracle PL/SQL explicit cursor (manually reviewed)
DECLARE
    CURSOR c_grades IS
        SELECT student_id, score FROM grade_demo ORDER BY student_id;
    v_id    grade_demo.student_id%TYPE;
    v_score grade_demo.score%TYPE;
BEGIN
    OPEN c_grades;
    LOOP
        FETCH c_grades INTO v_id, v_score;
        EXIT WHEN c_grades%NOTFOUND;
        DBMS_OUTPUT.PUT_LINE(v_id || ': ' || v_score);
    END LOOP;
    CLOSE c_grades;
END;
/
```

*(Set-based SQL is almost always faster than cursor row-by-row loops — use cursors only when procedural row logic cannot be expressed in SQL.)*

### 8.3 Triggers (`BEFORE`, `AFTER`, `INSTEAD OF`; row vs. statement)

A **trigger** fires automatically when a specified DML event (`INSERT`, `UPDATE`, `DELETE`) occurs — inside the **same transaction** (if the statement rolls back, trigger changes roll back too!).
- **Row-level (`FOR EACH ROW`):** Runs once per affected row; accesses `:OLD.col` and `:NEW.col`.
- **Statement-level (default):** Runs once per SQL statement, even if 0 or 1,000 rows change.
- **`INSTEAD OF`:** Used on views (Oracle/PostgreSQL) to make complex views updatable.

```sql
-- Oracle PL/SQL AFTER UPDATE row trigger (manually reviewed)
CREATE OR REPLACE TRIGGER log_grade_demo
AFTER UPDATE OF score ON grade_demo
FOR EACH ROW
BEGIN
    IF :OLD.score <> :NEW.score THEN
        INSERT INTO grade_audit_demo (student_id, old_score, new_score)
        VALUES (:NEW.student_id, :OLD.score, :NEW.score);
    END IF;
END;
/
```

### 8.4 Stored procedures (`IN`, `OUT`, `IN OUT`) & comparisons

```sql
-- Oracle PL/SQL procedure (manually reviewed)
CREATE OR REPLACE PROCEDURE adjust_score (
    p_id      IN     grade_demo.student_id%TYPE,
    p_delta   IN     NUMBER,
    p_updated OUT    NUMBER
) AS
BEGIN
    UPDATE grade_demo SET score = score + p_delta WHERE student_id = p_id;
    IF SQL%ROWCOUNT = 0 THEN
        RAISE_APPLICATION_ERROR(-20001, 'Student not found');
    END IF;
    SELECT score INTO p_updated FROM grade_demo WHERE student_id = p_id;
END;
/
```

| Feature | Stored Procedure | Function | Trigger | Cursor |
| --- | --- | --- | --- | --- |
| Invocation | Explicit (`CALL` / `EXEC`) | Called in expressions / `SELECT` | **Automatic** on DML event | Inside PL/SQL block (`OPEN/FETCH`) |
| Return value | Optional via `OUT`/`IN OUT` params | **Mandatory** single return value | None | Fetches rows one at a time |
| Primary use | Reusable multi-step business logic | Pure computation | Auditing, complex invariant checks | Row-by-row processing of query result |

**Verified PYQs:** `[Verified PYQ: 2024–25 BCS501, Q1(c) — 2m]` (*Triggers & types*); `[Verified PYQ: 2023–24 KCS501, Q2(c) — 10m]` (*Trigger*).

---

## End-of-Unit Revision & Exam Preparation

### Quick revision
- Classical RA uses **set semantics** (no dupes); SQL uses **bag semantics** + unordered output without `ORDER BY`.
- Division $R \div S = \pi_X(R) - \pi_X((\pi_X(R) \times S) - R)$; SQL uses double `NOT EXISTS`.
- **Safe TRC/DRC** = same expressive power as classical RA.
- SQL 3VL: `= NULL` is `UNKNOWN`; use `IS NULL` and prefer **`NOT EXISTS`** over `NOT IN` when `NULL` can occur.
- Logical order: `FROM/JOIN ON → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`.
- Outer join filter in `ON` preserves unmatched rows; filter in `WHERE` kills them.
- **Oracle PL/SQL:** Procedure (called), Trigger (auto on event), Cursor (row-by-row fetch).

### Important rules & syntax table
- **Division formula:** $\pi_X(R) - \pi_X((\pi_X(R) \times S) - R)$
- **Logical `SELECT`:** `ON` before `WHERE`; `WHERE` before `GROUP BY`; `HAVING` after `GROUP BY`.
- **2nd highest distinct:** `MAX(sal) WHERE sal < (SELECT MAX(sal) FROM ...)`
- **Oracle explicit cursor:** `DECLARE → OPEN → FETCH → EXIT WHEN %NOTFOUND → CLOSE`

### Key Unit II comparisons
- RA vs. Relational Calculus *(§3.3)* · TRC vs. DRC *(§3.3)* · Set vs. Bag *(§1.1)* · `DELETE` vs. `TRUNCATE` vs. `DROP` *(§4.2)* · `WHERE` vs. `HAVING` *(§5.1)* · `ON` vs. `WHERE` *(§5.3)* · Joins *(§5.2)* · `IN` vs. `EXISTS` *(§4.3)* · `UNION` vs. `UNION ALL` *(§5.6)* · View vs. Table vs. Materialized View *(§7)* · B+ tree vs. Hash & Clustered vs. Secondary Index *(§7)* · Procedure vs. Function vs. Trigger vs. Cursor *(§8.4)*.

### Two-mark questions
1. **[Verified PYQ: 2024–25, Q1(b)]** Differentiate `TRUNCATE` and `DELETE`.
2. **[Verified PYQ: 2024–25, Q1(c)]** Define triggers and their types.
3. **[Verified PYQ: 2025–26, Q1(c)]** Define Relational Algebra.
4. **[Verified PYQ: 2025–26, Q1(d)]** Define constraints and their types in DBMS.
5. **[Verified PYQ: 2023–24 KCS501, Q1(c–d)]** Explain entity integrity and referential integrity.

### Seven-mark questions
1. **[Verified PYQ: 2024–25, Q2(b) / 2025–26, Q2(b) / 2023–24, Q4(b)]** Compare Cross, Natural, Left Outer, Right Outer, and Full Outer Joins with input/output tables.
2. **[Verified PYQ: 2025–26, Q4(b)]** Explain Domain, Key, Entity, and Referential integrity with SQL DDL examples.
3. **[Verified PYQ: 2024–25, Q4(a) / 2025–26, Q4(a)]** Write SQL queries on the `Employee/Works/Company/Manages` schema.
4. **[Verified PYQ: 2024–25, Q4(b)]** Write Relational Algebra expressions on `S/P/SP`.
5. **[Practice]** Explain B+ tree vs. hash indexing, clustered vs. secondary indexes, and write trade-offs.

### Independent practice (Levels 1–3)
- **Level 1:** Using `A={(1,'a1'),(2,'a2')}` and `B={(2,'b2'),(3,'b3')}`, write the exact output of `A CROSS JOIN B` and `A LEFT JOIN B`.
- **Level 2:** Write TRC and SQL for *"Find titles of courses with no enrolled students"* using `Course(CID, Title)` and `Enrollment(SID, CID, Score)`.
- **Level 3:** Given `Works(name, dept, sal)` = `{(A, CS, 50), (B, CS, 50), (C, CS, 40), (D, EC, 60)}`, explain why `SELECT name FROM Works ORDER BY sal DESC LIMIT 1 OFFSET 1;` fails to give the 2nd-highest *distinct* salary, and write the correct SQL.

> [!tip]- Check your answers
> - **Level 1:** `CROSS` has 4 rows: `(1,'a1',2,'b2'),(1,'a1',3,'b3'),(2,'a2',2,'b2'),(2,'a2',3,'b3')`. `LEFT` has 2 rows: `(1,'a1',NULL,NULL),(2,'a2',2,'b2')`.
> - **Level 2:** TRC: $\{ c.\text{Title} \mid \text{Course}(c) \land \neg\exists e(\text{Enrollment}(e) \land e.\text{CID} = c.\text{CID}) \}$. SQL: `SELECT title FROM course c WHERE NOT EXISTS (SELECT 1 FROM enrollment e WHERE e.course_id = c.course_id);`.
> - **Level 3:** `OFFSET 1 LIMIT 1` returns `50` (a tie for highest!), NOT `40`. Correct SQL uses `WHERE sal = (SELECT MAX(sal) FROM Works WHERE sal < (SELECT MAX(sal) FROM Works))` (returns **`A` and `B`**, wait — highest is `60` (D), 2nd-highest distinct is `50` (**A and B**)! `OFFSET 1` would arbitrarily return only *one* of A or B!).

### Common misconceptions
- *"`WHERE col = NULL` finds NULL rows."* → False; always use `IS NULL`.
- *"`NOT IN (subquery)` behaves like `NOT EXISTS`."* → False when the subquery returns any `NULL`!
- *"`COUNT(*)` and `COUNT(col)` always match."* → False when `col` has `NULL` (including `LEFT JOIN` padding!).
- *"Every index speeds up every query."* → False; indexes slow writes and add space, and unused indexes waste memory.
- *"Natural Join is always safe."* → False if tables share unintended column names like `created_at` or `name`.

### Active recall prompts
1. Write the exact relational division identity using $\pi$, $\times$, and $-$.
2. Explain the `ON` vs. `WHERE` difference on `LEFT JOIN` with a 3-row example.
3. Sketch a 2-level B+ tree and trace a range scan `18..24`.
4. Contrast Oracle PL/SQL `PROCEDURE`, `TRIGGER`, and explicit `CURSOR`.

### Self-assessment checklist
- [ ] I can apply all RA operators including division and translate queries to TRC/DRC.
- [ ] I can predict SQL 3-valued logic (`NULL` / `NOT IN`) and exact join/aggregate outputs.
- [ ] I can solve the 6 core subquery patterns and `2024–25`/`2025–26 Q4(a)` independently.
- [ ] I can explain B+ trees, clustered vs. secondary indexes, views, and composite index order.
- [ ] I can write Oracle PL/SQL blocks, explicit cursors, row triggers, and procedures cleanly.
