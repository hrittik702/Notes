---
type: unit
course: Database Management System
course_code: BCS501
unit: 1
priority: High
status: active
tags:
  - dbms
  - bcs501
  - unit-1
aliases:
  - Unit I
  - DBMS Fundamentals
  - DBMS - Fundamentals
  - Database Fundamentals
  - DBMS Unit 1 - Foundations & ER Modeling
  - Foundations and ER Modeling
  - ER Modeling
---

# Unit I — Foundations and ER Modeling

**Preparation priority: High (15% suggested study share).** Exam date: **8 January 2027**. Recommended revision order across the five units: **Unit III → Unit IV → Unit II → Unit V → Unit I** (study this unit early whenever you need architecture diagrams, key definitions, or ER-to-table mapping rules).

> [!info] Syllabus scope (AKTU BCS501, printed p. 4, 3-1-0)
> **Introduction:** Overview, Database System vs. File System, Database System Concept and Architecture, Data Model, Schema and Instances, Data Independence, Database Languages and Interfaces, Data Definition Language (DDL), DML, Overall Database Structure. **Data Modeling Using the Entity Relationship Model:** ER Model Concepts, Notation for ER Diagram, Mapping Constraints, Keys (Super Key, Candidate Key, Primary Key), Generalization, Aggregation, Reduction of ER Diagrams to Tables, Extended ER Model, Relationship of Higher Degree.

---

## 1. Database systems and file processing

### 1.1 Core terminology — from raw data to a database system

Before storing anything on disk, separate five frequently confused terms using a **college / ShelfWise library** context:

| Term | Precise Meaning | Concrete Example |
| --- | --- | --- |
| **Data** | Raw, unorganized facts lacking context | `'Asha'`, `101`, `'2026-10-15'`, `84` |
| **Information** | Processed data with context that supports decisions | *"Student Asha (Roll 101) scored 84 in DBMS and has 1 overdue book due 2026-10-15."* |
| **Database** | Organized, logically related collection of persistent data | The university's collection of student, course, faculty, and enrollment records |
| **Metadata** | *Data about data* — table names, column types, constraints, indexes, privileges | *"Column `score` is `INT`, `NOT NULL`, `CHECK (0..100)`."* |
| **System catalog (data dictionary)** | Internal database structure where the DBMS stores metadata and statistics | `INFORMATION_SCHEMA` in MySQL, `pg_catalog` in PostgreSQL, data dictionary in Oracle |
| **DBMS** | Software system to define, populate, query, update, protect, and recover a database | MySQL, PostgreSQL, Oracle Database, SQL Server, SQLite |
| **Database system** | Complete ecosystem: database + DBMS + applications + users + DBA + hardware/OS | ShelfWise web app + Express API + MySQL 8.4 + librarians + DBA |

**Database users & DBA:**
- **Database Administrator (DBA):** Designs physical storage, grants/revokes access privileges, configures backups/recovery, monitors query performance, and enforces security policies.
- **Database Designers:** Gather requirements and produce conceptual (ER) and logical (normalized relational) schemas.
- **Application Programmers / Backend Engineers:** Write APIs and SQL queries interacting with the DBMS via drivers.
- **End Users:** Casual users (ad-hoc queries), naive/parametric users (librarians clicking "Issue Book" forms), and sophisticated analysts.

### 1.2 The problem before DBMS: traditional file-based processing

Imagine a college stores data in separate flat CSV/text files managed independently by different departmental programs:

- **`accounts_students.csv`:** `(101, Asha, CS, 12-MG-Rd, FeePaid)`
- **`library_members.csv`:** `(101, Asha, CS, 12-MG-Rd, 1BookIssued)`
- **`exam_records.csv`:** `(101, Asha, CS, 99-Park-Rd, DBMS=84)` ← **conflict!**

When Asha moves from `12-MG-Rd` to `99-Park-Rd`, the exam office updates its file, while accounts and library still hold the old address. Look at all nine failures of file processing:

1. **Data redundancy:** The same student name, department, and address are copied across multiple files (wasting space and multiplying update work).
2. **Data inconsistency:** Partial updates leave contradictory values for the same fact (`12-MG-Rd` vs. `99-Park-Rd`).
3. **Data isolation:** Data is scattered in incompatible formats (CSV, binary, JSON); answering *"list students with unpaid fees AND overdue books"* requires custom ad-hoc merge scripts.
4. **Difficulty in accessing data:** Every new report demands writing, compiling, and maintaining a new program.
5. **Integrity problems:** Rules like `0 <= score <= 100` or `available_copies >= 0` must be duplicated inside every application script — miss one script and corrupt data enters silently.
6. **Concurrent-access anomalies:** Two clerks simultaneously updating the last library copy in a flat file can overwrite each other's update (**lost update**).
7. **Security problems:** Hard to give a clerk read-only access to names without exposing fee balances or salaries in the same file.
8. **Atomicity problems:** A power failure halfway through debiting one file and crediting another leaves a half-completed bank transfer.
9. **Recovery problems:** No built-in transaction log to undo partial writes or replay committed changes after a crash.

```mermaid
flowchart TB
    accTitle: File-based system versus centralized DBMS
    accDescr: In file processing, separate programs maintain duplicated files with inconsistent copies. In a DBMS, multiple applications share one managed database engine that coordinates schemas, constraints, concurrency, and recovery.
    subgraph FS["Traditional File-Based System"]
        P1["Accounts App"] --> F1["accounts.csv<br/>(Copy 1 of Student)"]
        P2["Library App"] --> F2["library.csv<br/>(Copy 2 of Student)"]
        P3["Exam App"] --> F3["exams.csv<br/>(Copy 3 — drifts!)"]
    end
    subgraph DB["DBMS-Based System"]
        A1["Accounts App"] --> ENG["DBMS Engine<br/>(Query, Constraints,<br/>Concurrency, Recovery)"]
        A2["Library App"] --> ENG
        A3["Exam App"] --> ENG
        ENG --> STORE[("Shared Database<br/>+ System Catalog")]
    end
```

### 1.3 File system vs. DBMS comparison

| Dimension | Traditional File System | DBMS |
| --- | --- | --- |
| **Data organization** | Separate program-specific files; format tied to code | Shared schema managed centrally; apps query logically |
| **Redundancy** | Uncontrolled duplication across files | **Controlled/reduced** *(not completely zero — foreign keys and intentional denormalization/replicas exist)* |
| **Consistency** | Prone to update anomalies & stale copies | Enforced through normalization, keys, and integrity constraints |
| **Data isolation** | Hard to combine data across formats | Easy via declarative SQL joins & views |
| **Concurrency** | Manual OS file locks; error-prone | Built-in transactions, locking, MVCC, isolation levels |
| **Atomicity & Recovery** | Application must code rollback & logs | WAL, undo/redo logs, checkpoints, crash recovery |
| **Security** | Coarse OS file permissions | Fine-grained SQL privileges (`GRANT`/`REVOKE`), views, row security |
| **Overhead & cost** | Minimal — great for single-user logs/exports | Higher memory, licensing, admin, and setup overhead |

> [!warning] Accuracy check
> Never write *"a DBMS eliminates all redundancy."* Foreign keys repeat key values to link tables, backups/replicas copy data for durability and availability, and controlled denormalization may cache derived totals. A DBMS **controls and minimizes unnecessary redundancy**.

**Advantages of DBMS:** Controlled redundancy, improved consistency, data sharing, integrity enforcement, concurrent access control, crash recovery, fine-grained security, data independence, reduced application development time.
**Limitations of DBMS:** Software/hardware/licensing cost, complexity, DBA staffing needs, higher overhead for tiny single-user tasks, and centralized failure impact if not replicated.

**Verified PYQs:** `[Verified PYQ: 2025–26 BCS501, Q1(b) — 2m]` (*Write Advantages of Database*); `[Verified PYQ: 2023–24 KCS501, Q3(b) — 10m]` (*Role of DBA & DB architecture*).

---

## 2. Database architecture, data independence and deployment tiers

### 2.1 ANSI/SPARC three-schema (three-level) abstraction architecture

Different people need to see the same database at completely different levels of detail. A student only needs their own grade transcript; a developer needs normalized tables; a storage engineer cares about B+ trees and disk pages. The **ANSI/SPARC three-schema architecture** separates these concerns into three abstraction levels linked by **two mappings**:

```mermaid
flowchart TB
    accTitle: ANSI SPARC three-schema architecture
    accDescr: Multiple external views map to one conceptual global logical schema through external-conceptual mappings, which maps to one internal physical schema through the conceptual-internal mapping.
    subgraph EXT["External Level (View Level)"]
        V1["Student View<br/>(own courses & grades)"]
        V2["Faculty View<br/>(assigned rosters & marks)"]
        V3["Accounts View<br/>(fee balances only)"]
    end
    V1 -->|"External–Conceptual Mapping"| C
    V2 -->|"External–Conceptual Mapping"| C
    V3 -->|"External–Conceptual Mapping"| C
    C["Conceptual Level (Logical Level)<br/>Global entities, relationships, attributes,<br/>constraints & security — hides storage"]
    C -->|"Conceptual–Internal Mapping"| I["Internal Level (Physical Level)<br/>File organization, B+ tree indexes,<br/>record layout, compression, disk pages"]
    I --> D[("Physical Disk Storage")]
```

1. **External level (View level):** Customized subsets of the database tailored to specific users or applications (e.g., via SQL `VIEW`s). Hides irrelevant or confidential columns (salary, passwords).
2. **Conceptual level (Logical level):** Describes the **entire** database logically — entities, data types, relationships, keys, and integrity constraints — **without** specifying how bytes are laid out on disk.
3. **Internal level (Physical level):** Describes **how** data is actually stored — heap vs. clustered files, B+ tree / hash indexes, page size, pointer structures, compression, and encryption.

### 2.2 Data independence

**Data independence** is the ability to modify a schema at one level **without** having to modify the schema (and dependent application code) at the next higher level. It is achieved directly through the two mappings above.

| Aspect | Physical Data Independence | Logical Data Independence |
| --- | --- | --- |
| **Definition** | Change the **internal** schema without modifying the **conceptual** schema or external views/apps | Change the **conceptual** schema without modifying existing **external** views or applications |
| **Mapping updated** | Conceptual–internal mapping | External–conceptual mapping |
| **Typical examples** | Adding/dropping a B+ tree index; switching from heap file to hash file; changing disk partition, compression, or page size | Splitting `Student(ID, Name, Phone, Addr)` into two tables; adding a new column; merging tables while exposing old view via `JOIN` |
| **Difficulty** | **Easier** — modern RDBMSs support this routinely | **Harder** — applications depend tightly on logical column names, keys, and semantics; deleting a column used by an app breaks it |

> [!tip] Why is logical data independence harder than physical?
> Changing physical storage leaves *what* facts exist unchanged (same tables, same columns), so SQL queries keep returning identical rows — only speed changes. Changing the conceptual schema alters the *meaning and shape* of relations, so preserving old external views (especially **updatable** views) requires non-trivial view-rewriting rules and sometimes cannot hide destructive changes like dropping a required attribute.

**Verified PYQs:** `[Verified PYQ: 2024–25 BCS501, Q3(a) — 7m]` (*Illustrate data independence and its types with example. Why is it required?*); `[Verified PYQ: 2025–26 BCS501, Q1(a) — 2m]` (*Explain Logical data independence*); `[Verified PYQ: 2025–26 BCS501, Q2(a) — 7m]` & `[Verified PYQ: 2023–24 KCS501, Q2(a) — 10m]` (*Three-level schema architecture*).

### 2.3 Deployment architectures (1-tier, 2-tier, 3-tier) *(supporting context)*

Do **not** confuse the **three-schema abstraction architecture** (data modeling layers inside a DBMS) with **1/2/3-tier deployment architectures** (where software processes physically run across machines).

```mermaid
flowchart LR
    accTitle: One-tier, two-tier, and three-tier deployment architectures
    accDescr: One-tier puts user, app, and DBMS on one machine. Two-tier separates client UI/app from database server. Three-tier inserts a backend application server between client browsers/apps and the database server.
    subgraph T1["1-Tier"]
        M1["UI + Logic + DBMS<br/>(Single machine, e.g., local SQLite)"]
    end
    subgraph T2["2-Tier (Client–Server)"]
        C2["Client App<br/>(UI + Logic)"] <-->|"SQL over JDBC/ODBC"| DB2[("DB Server")]
    end
    subgraph T3["3-Tier (Web / Enterprise)"]
        C3["Client<br/>(Browser / Mobile)"] <-->|"HTTPS / REST API"| APP3["App Server<br/>(Business Logic + Auth)"]
        APP3 <-->|"Parameterized SQL"| DB3[("DB Server")]
    end
```

| Dimension | 3-Schema Architecture (ANSI/SPARC) | 3-Tier Deployment Architecture |
| --- | --- | --- |
| **Question answered** | *How is data abstraction separated?* | *Where do software components execute?* |
| **Layers** | External, Conceptual, Internal | Presentation (client), Application/API server, Database server |
| **Primary goal** | Data independence & security views | Scalability, network security boundaries, centralized business logic |

---

## 3. Data models, schemas, instances and languages

### 3.1 Data models

A **data model** is a collection of conceptual tools describing **data structure, relationships, semantics, and consistency constraints**.

| Model | Data Representation | Relationships | Pros | Cons |
| --- | --- | --- | --- | --- |
| **Hierarchical** *(e.g., IBM IMS)* | Tree of record types | Strict parent–child (`1:N` only) | Fast fixed tree traversal | Awkward `M:N` & DAGs; data duplication; rigid pointers |
| **Network** *(CODASYL)* | Graph of record types | Owner–member sets (supports `M:N`) | Handles complex links directly | Complex navigation code; poor physical independence |
| **Relational** *(Codd, 1970)* | Mathematical tables (relations) | Shared key values (foreign keys) | Simple, mathematical foundation, declarative SQL, strong independence | Multi-join overhead for deeply nested graphs |
| **Entity–Relationship (ER)** | Entities, attributes, relationships | Explicit cardinality & participation | Intuitive high-level design blueprint | Conceptual only — must be mapped to tables to execute |
| **Object-Oriented (OO)** | Objects with state & methods | Object references & inheritance | Matches OO code for CAD/multimedia | Complex ad-hoc querying; weaker standardization |
| **Object-Relational** *(PostgreSQL, Oracle)* | Tables extended with user types, arrays, JSON, inheritance | Foreign keys + nested types | Bridges relational rigor with rich data | Dialect-specific extensions |
| *Supporting:* **NoSQL** *(Document, Key-Value, Column, Graph)* | JSON docs (MongoDB), KV pairs, wide columns, property graphs | Embedded docs or explicit edges | Horizontal scale, flexible schema | Trade-offs on joins, cross-doc transactions, ad-hoc consistency |

```mermaid
flowchart LR
    accTitle: Visual contrast of hierarchical, network, and relational models
    accDescr: Hierarchical uses a strict tree where each child has one parent. Network allows multiple parents in a graph. Relational links flat tables using matching key columns.
    subgraph H["Hierarchical (Tree)"]
        H1["Dept"] --> H2["Course"]
        H2 --> H3["Student"]
    end
    subgraph N["Network (Graph)"]
        N1["Dept"] --> N3["Student"]
        N2["Club"] --> N3
    end
    subgraph R["Relational (Tables)"]
        R1["Student (SID PK)"] -.->|"FK link"| R2["Enrollment (SID, CID)"]
        R3["Course (CID PK)"] -.->|"FK link"| R2
    end
```

### 3.2 Schema (intension) vs. instance (extension)

- **Schema (intension):** The logical structure/blueprint of the database — table names, column names, types, keys, constraints. Changes **infrequently** (e.g., via `ALTER TABLE`).
- **Instance (extension):** The actual snapshot of rows stored at a specific moment in time. Changes **constantly** (via `INSERT`, `UPDATE`, `DELETE`).

**Evolving relation example — `STUDENT(StudentID, Name, Dept)`:**

- *Time $t_1$:* `{(1, 'Asha', 'CS'), (2, 'Dev', 'EC')}` (2 rows)
- *Execute `INSERT INTO STUDENT VALUES (3, 'Mira', 'CS');`* → **Instance changes**, schema unchanged!
- *Time $t_2$:* `{(1, 'Asha', 'CS'), (2, 'Dev', 'EC'), (3, 'Mira', 'CS')}` (3 rows)
- *Execute `ALTER TABLE STUDENT ADD Email VARCHAR(80);`* → **Schema changes** (now 4 columns)!

| Aspect | Database Schema (Intension) | Database Instance (Extension) |
| --- | --- | --- |
| Nature | Structure & constraints (metadata) | Actual data values (state) |
| Analogy | Variable declaration (`int x;`) | Variable's current value (`x = 42`) |
| Change frequency | Rarely (schema migrations) | Continuously (every DML write) |
| Modified by | DDL (`CREATE`, `ALTER`, `DROP`) | DML (`INSERT`, `UPDATE`, `DELETE`) |

### 3.3 Database languages and interfaces

| Language Category | Purpose | Representative Commands |
| --- | --- | --- |
| **DDL** *(Data Definition)* | Create, alter, or remove schema objects & constraints | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` |
| **DML** *(Data Manipulation)* | Insert, modify, delete, and retrieve rows | `INSERT`, `UPDATE`, `DELETE`, `SELECT` |
| **DQL** *(Query — textbook subset)* | Read-only querying (subset of DML in ISO SQL) | `SELECT` |
| **DCL** *(Data Control)* | Manage permissions and security access | `GRANT`, `REVOKE` |
| **TCL** *(Transaction Control)* | Control atomicity & transaction boundaries | `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

**Procedural vs. Declarative (nonprocedural) DML:**
- **Procedural DML** *(e.g., Relational Algebra, PL/SQL cursor loops)*: User specifies **what** data is needed **AND how** to step through operations to obtain it.
- **Declarative / Nonprocedural DML** *(e.g., SQL `SELECT`, Relational Calculus)*: User specifies **only what** result is desired; the **query optimizer** chooses the fastest execution plan.

**Database interfaces:** Command-line clients (`mysql`, `psql`, `sqlplus`), graphical tools (DBeaver, MySQL Workbench, pgAdmin), form-based/web interfaces, programming APIs/drivers (JDBC, ODBC, `mysql2`, `psycopg`), and embedded SQL inside host languages.

**Verified PYQ:** `[Verified PYQ: 2023–24 KCS501, Q3(a) — 10m]` (*Procedural vs. nonprocedural DML*).

---

## 4. Overall DBMS internal structure

A DBMS is divided into three main subsystems: the **Query Processor**, the **Storage Manager**, and **Physical Disk Storage**.

```mermaid
flowchart TB
    accTitle: Overall internal architecture of a DBMS
    accDescr: Users and apps submit DDL/DML to the Query Processor (parser, validator, optimizer, execution engine). The Storage Manager coordinates file, buffer, authorization/integrity, and transaction/recovery managers to read and write data files, index files, catalog, statistics, and redo/undo logs on disk.
    U["Users, Apps, DBA"] -->|"DDL / DML Queries"| QP
    subgraph QP["Query Processor"]
        DDL["DDL Interpreter"]
        PARSE["SQL Parser & Semantic Validator"]
        OPT["Query Translator & Optimizer"]
        EXEC["Query Evaluation / Execution Engine"]
        PARSE --> OPT --> EXEC
    end
    QP -->|"Read / Write Pages & Catalog"| SM
    subgraph SM["Storage Manager"]
        AUTH["Authorization & Integrity Manager"]
        TXM["Transaction & Recovery Manager"]
        BUF["Buffer Manager (RAM pool)"]
        FILE["File Manager (Disk space)"]
        TXM --> BUF
        BUF --> FILE
    end
    subgraph DISK["Physical Disk Storage"]
        DATA[("Data Files<br/>(table pages)")]
        IDX[("Index Files<br/>(B+ trees / hash)")]
        CAT[("Data Dictionary /<br/>Catalog & Statistics")]
        LOG[("Transaction Log<br/>(WAL / Undo / Redo)")]
    end
    DDL --> CAT
    OPT -.->|"uses schema & stats"| CAT
    FILE --> DATA
    FILE --> IDX
    TXM --> LOG
```

### Trace of a single `SELECT` query through the DBMS

Suppose a user runs: `SELECT name FROM student WHERE student_id = 101;`

1. **Parsing & syntax check:** The parser tokenizes the SQL string and builds a parse tree; invalid keywords fail immediately.
2. **Semantic validation & authorization:** Using the **system catalog**, the DBMS verifies `student` and `student_id` exist, checks types, and asks the **authorization manager** whether this user holds `SELECT` privilege.
3. **Translation & query optimization:** The statement converts to a relational-algebra tree. Using **catalog statistics** (row counts, histograms, available indexes), the **optimizer** compares plans (e.g., full table scan vs. B+ tree index seek on `student_id`) and picks the lowest-estimated-cost plan.
4. **Execution & buffer pool access:** The **execution engine** asks the **buffer manager** for the index root/leaf pages and target data page.
   - *Buffer hit:* Page is already in RAM → read immediately!
   - *Buffer miss:* **File manager** reads the fixed-size disk page (e.g., 8 KB or 16 KB) into a RAM buffer frame (possibly evicting a clean/dirty victim page according to LRU/clock + WAL rules).
5. **Result delivery:** The matching tuple's `name` column is extracted, formatted, and streamed back to the client.

**Verified PYQ:** `[Verified PYQ: 2024–25 BCS501, Q2(a) — 7m]` (*Explain the architecture of DBMS in terms of its components with a proper diagram.*).

---

## 5. Entity–Relationship (ER) model, keys, degree and constraints

### 5.1 Core ER concepts

- **Entity:** A single distinguishable real-world object (e.g., *Student Asha, Roll 101*). *(Note: in the conceptual ER model an entity is the object itself; after relational mapping it is represented as a **row/tuple** in a table.)*
- **Entity type:** Blueprint defining shared attributes for a category of entities (`STUDENT`).
- **Entity set:** The collection of all current entities of that type.
- **Relationship type:** Named association among entity types (`Enrolls` between `STUDENT` and `COURSE`).
- **Relationship set:** Current set of relationship instances (e.g., `(Asha, DBMS)`).
- **Relationship attribute:** Property belonging to the *association itself*, not either entity alone (e.g., `Grade` or `DateEnrolled` belongs to `Enrolls`, NOT to `Student` or `Course`).

### 5.2 Chen notation quick reference

| Chen Symbol | Represents | Example |
| --- | --- | --- |
| Single rectangle | Strong entity type | `STUDENT` |
| Double rectangle | Weak entity type | `DEPENDENT` |
| Diamond | Relationship type | `Enrolls` |
| Double diamond | Identifying relationship (weak entity) | `Has_Dependent` |
| Single oval | Simple / composite attribute | `Email`, `Name` |
| Double oval | Multivalued attribute | `PhoneNumber` |
| Dashed oval | Derived attribute | `Age` (from `DOB`) |
| Solid underline | Key attribute (PK) | <u>`StudentID`</u> |
| Dashed underline | Partial key (discriminator) of weak entity | `DependentName` |
| Single line | Partial participation (optional) | Department in `Works_For` |
| Double line | Total participation (mandatory) | Employee in `Works_For` |

### 5.3 All eight attribute types

| Type | Meaning | Example | Relational Mapping |
| --- | --- | --- | --- |
| **Simple (atomic)** | Cannot be meaningfully subdivided | `RollNo`, `Salary` | Single column |
| **Composite** | Subdivides into component attributes | `Name → (FirstName, LastName)` | Separate component columns (flatten) |
| **Single-valued** | One value per entity | `DOB`, `Email` | Single column |
| **Multivalued** | Multiple values for the same entity | `PhoneNumbers` | **Separate child table** `(OwnerID, Phone)` |
| **Stored** | Physically stored in database | `DOB` | Stored column |
| **Derived** | Computed from other stored attributes | `Age` from `DOB` | Usually computed in query/view (not stored) |
| **Key** | Uniquely identifies each entity | `StudentID` | `PRIMARY KEY` or `UNIQUE NOT NULL` |
| **Optional (nullable)** | May be absent for some entities | `MiddleName`, `ReturnDate` | Nullable column |

```mermaid
flowchart LR
    accTitle: Chen-style attribute types for Student and Enrollment
    accDescr: Student has key StudentID, composite Name split into First and Last, multivalued Phone, and derived Age. Enrollment relationship carries Grade.
    S["Student"] --- SID(["StudentID (key)"])
    S --- NM(["Name (composite)"])
    NM --- FN(["FirstName"])
    NM --- LN(["LastName"])
    S --- PH((("Phone (multivalued)")))
    S -.-> AGE(["Age (derived)"])
    S --- E{"Enrolls"} --- C["Course"]
    E --- GR(["Grade (rel. attribute)"])
```

### 5.4 Complete taxonomy of keys

| Key Type | Definition | Example (`STUDENT(SID, Email, DeptID, First, Last)`) |
| --- | --- | --- |
| **Super key** | Any attribute set that **uniquely** identifies rows (may include extra attributes) | `{SID}`, `{SID, First}`, `{Email, DeptID}`, `{SID, Email}` |
| **Candidate key** | A **minimal** super key — removing *any* attribute breaks uniqueness | `{SID}` and `{Email}` *(assuming business rule: Email is unique & mandatory)* |
| **Primary key** | The single candidate key chosen as the main row identifier (`NOT NULL`, unique) | `SID` |
| **Alternate key** | Any candidate key **not** chosen as the primary key | `Email` |
| **Composite key** | A key composed of **two or more** attributes | `(StudentID, CourseID)` in `ENROLLMENT` |
| **Foreign key** | Column(s) referencing a primary/unique key in another (or same) table | `DeptID` in `STUDENT` referencing `DEPARTMENT(DeptID)` |
| **Natural key** | Real-world domain attribute used as identifier | `ISBN`, `PAN`, `Email` |
| **Surrogate key** | System-generated artificial ID with no business meaning | Auto-increment `student_id`, UUID |
| **Partial key (discriminator)** | Distinguishes weak entities **only within the same owner entity** | `DependentName` within one `EmpID` |

> [!warning] Business rule vs. lucky sample data
> Observing that all 5 rows in a test table happen to have different `FirstName` values does **not** make `FirstName` a candidate key! Two students can share the name `'Asha'`. A key exists **only** when enforced by a domain/business rule across **all** legal instances.

**Verified PYQs:** `[Verified PYQ: 2024–25 BCS501, Q1(a) — 2m]` (*Candidate key vs. super key with example*); `[Verified PYQ: 2023–24 KCS501, Q1(a) — 2m]` (*Concept of keys*).

### 5.5 Relationship degree & why ternary ≠ three binaries

- **Unary (recursive, degree 1):** Entity relates to itself — needs **role names**. Example: `EMPLOYEE` *Supervises* `EMPLOYEE` (`Supervisor` role and `Subordinate` role).
- **Binary (degree 2):** Two entity types — most common (`STUDENT` *Enrolls* `COURSE`).
- **Ternary (degree 3):** Three entity types participating together (`SUPPLIER`, `PART`, `PROJECT` via `Supplies`).

**Counterexample proving a ternary relationship CANNOT always be replaced by three binary relationships:**

Suppose the true business fact set is:
- `Supplies = { (S1, P1, J1), (S1, P2, J2) }` *(S1 supplies P1 ONLY to J1, and P2 ONLY to J2 — e.g., NOT P1 to J2!)*
- Now project into three binary tables:
  - `SP = { (S1, P1), (S1, P2) }`
  - `SJ = { (S1, J1), (S1, J2) }`
  - `PJ = { (P1, J1), (P2, J2) }`
- Wait — in that case joining recovers `{ (S1, P1, J1), (S1, P2, J2) }`. Now add `(S2, P1, J2)` to the true set!
  - True `Supplies = { (S1, P1, J2), (S1, P2, J1), (S2, P1, J1) }` *(notice **`(S1, P1, J1)` is NOT allowed!**)*
  - `SP = { (S1, P1), (S1, P2), (S2, P1) }`
  - `SJ = { (S1, J2), (S1, J1), (S2, J1) }`
  - `PJ = { (P1, J2), (P2, J1), (P1, J1) }`
  - Join `SP ⋈ SJ ⋈ PJ` **spurious tuple!** `(S1, P1)` ∈ SP, `(S1, J1)` ∈ SJ, `(P1, J1)` ∈ PJ $\implies$ produces **`(S1, P1, J1)`**, which was **FALSE** in the original ternary fact! *(This exact counterexample reappears in Unit III Join Dependencies / 5NF.)*

```mermaid
flowchart LR
    accTitle: Recursive unary and ternary ER relationships
    accDescr: Left shows Employee supervising Employee with explicit role labels. Right shows Supplier, Part, and Project connected through a single ternary Supplies diamond carrying Quantity.
    subgraph U["Unary (Recursive)"]
        EMP["Employee"] ---|"supervisor (0..N)"| SUP{"Supervises"}
        SUP ---|"subordinate (0..1)"| EMP
    end
    subgraph T["Ternary (Degree 3)"]
        S["Supplier"] --- SU{"Supplies"}
        P["Part"] --- SU
        J["Project"] --- SU
        SU --- Q(["Quantity"])
    end
```

### 5.6 Mapping constraints: cardinality vs. participation

- **Cardinality ratio** (maximum count): `1:1`, `1:N`, `N:1`, or `M:N`.
- **Participation constraint** (minimum count):
  - **Total participation (mandatory, min = 1):** Every entity *must* participate (e.g., every `DEPENDENT` must belong to an `EMPLOYEE`). Double line in Chen; solid bar `|` in Crow's Foot.
  - **Partial participation (optional, min = 0):** An entity *may* exist without participating (e.g., a newly formed `DEPARTMENT` may have zero employees). Single line in Chen; circle `o` in Crow's Foot.

| Comparison | Cardinality | Participation |
| --- | --- | --- |
| Question | *"At **most** how many related entities?"* | *"At **least** 1, or is 0 allowed?"* |
| Values | `1` or `N` (`1:1, 1:N, N:1, M:N`) | Total (mandatory, min ≥ 1) vs. Partial (optional, min = 0) |
| SQL impact | Decides FK placement vs. junction table | Decides `NOT NULL` vs. nullable FK |

### 5.7 Strong vs. weak entities

| Aspect | Strong Entity | Weak Entity |
| --- | --- | --- |
| Existence | Exists independently | Existence depends on its **owner** entity |
| Key | Has its own complete Primary Key | Has only a **partial key** (discriminator); full PK = `(OwnerPK, PartialKey)` |
| Participation | Partial or total | **Always total** in its identifying relationship |
| Chen notation | Single rectangle, single diamond | Double rectangle, double diamond, dashed underline |
| Example | `EMPLOYEE(EmpID, Name)` | `DEPENDENT(EmpID FK, DependentName, Relation)` |

**Why `DependentName` alone fails:** Both Employee `E1` and Employee `E2` can have a dependent named `'Riya'`. Only `(E1, 'Riya')` vs. `(E2, 'Riya')` is unique.

**Verified PYQ:** `[Verified PYQ: 2023–24 KCS501, Q1(b) — 2m]` (*Strong & weak entity set*).

---

## 6. Extended ER (EER) model

Classical ER struggles with subtype hierarchies and relationships-about-relationships. **EER** adds:

1. **Specialization (top-down):** Start with a broad supertype (`ACCOUNT`) and break it into specialized subtypes (`SAVINGS_ACCOUNT`, `CURRENT_ACCOUNT`) carrying extra attributes (`InterestRate`, `OverdraftLimit`).
2. **Generalization (bottom-up):** Notice common attributes across `CAR` and `TRUCK` (`VIN, Price, Engine`) and factor them upward into a shared supertype `VEHICLE`.
3. **Attribute & relationship inheritance:** Subtypes automatically inherit the supertype's primary key, attributes, and relationships.
4. **Specialization constraints (two independent axes!):**
   - **Disjointness:** **Disjoint (`d`)** — an entity belongs to *at most one* subtype (e.g., an Account is either Savings or Current). **Overlapping (`o`)** — an entity may belong to *multiple* subtypes simultaneously (e.g., a Person can be both Student and Teaching Assistant).
   - **Completeness:** **Total (double line)** — every supertype instance *must* belong to some subtype. **Partial (single line)** — some supertype instances belong to no subtype.
5. **Aggregation:** Treats an *entire relationship plus its participating entities* as one higher-level abstract entity so it can participate in another relationship (e.g., a `MANAGER` monitors a specific `(EMPLOYEE, PROJECT)` `Works_On` assignment — **not** SQL aggregate functions like `SUM()` or `COUNT()`!).
6. **Category / Union type *(supporting concept)*:** A subtype drawn from the **union of distinct supertypes** (e.g., `ACCOUNT_HOLDER` may be either a `PERSON`, a `COMPANY`, or a `TRUST`).

```mermaid
flowchart TB
    accTitle: Bank EER specialization and aggregation
    accDescr: Account specializes disjointly and totally into Savings Account and Current Account. Employee working on Project forms an aggregate assignment that a Manager monitors.
    subgraph SPEC["Specialization / Generalization (disjoint, total)"]
        ACC["Account · AccountNo PK, Balance"] --- ISA(("d / total"))
        ISA --- SAV["Savings · InterestRate"]
        ISA --- CUR["Current · OverdraftLimit"]
    end
    subgraph AGG["Aggregation"]
        subgraph BOX["Assignment (aggregate object)"]
            E["Employee"] --- WO{"Works_On"} --- P["Project"]
        end
        M["Manager"] --- MON{"Monitors"} --- BOX
    end
```

| Feature | Generalization | Specialization | Aggregation |
| --- | --- | --- | --- |
| Direction | Bottom-up (subtypes → supertype) | Top-down (supertype → subtypes) | Abstraction (relationship → higher object) |
| Primary goal | Eliminate duplicate shared attributes | Highlight unique attributes/rules of subgroups | Express a relationship *about* another relationship |
| Inheritance | Subtypes inherit from supertype | Subtypes inherit from supertype | No IS-A inheritance — structural grouping |
| Example | `{Car, Truck} → Vehicle` | `Account → {Savings, Current}` | `Manager` *monitors* `(Employee–WorksOn–Project)` |

**Verified PYQ:** `[Verified PYQ: 2025–26 BCS501, Q3(a) — 7m]` (*Compare Generalization, Specialization and Aggregation with suitable examples.*).

---

## 7. ER-to-relational schema mapping

### 7.1 The 12 mapping rules

| # | ER Construct | Relational Mapping Rule | Key / Constraint |
| --- | --- | --- | --- |
| 1 | Strong entity | One table per entity with simple attributes | Entity key → `PRIMARY KEY` |
| 2 | Composite attribute | Flatten into separate simple component columns | Drop the parent composite wrapper |
| 3 | Multivalued attribute | New table `(OwnerPK, AttrValue)` | Composite PK `(OwnerPK, AttrValue)`; FK → owner |
| 4 | Derived attribute | Usually omit from stored table; compute in query/view | Avoids stale stored values |
| 5 | Weak entity | One table with owner's PK + partial key + own attrs | Composite PK `(OwnerPK, PartialKey)`; FK → owner (`ON DELETE CASCADE` common) |
| 6 | **1:1** binary | Place `UNIQUE FK` on one side (prefer total-participation side; or merge tables if both total) | `UNIQUE` ensures at-most-one; `NOT NULL` if total |
| 7 | **1:N** binary | Place **1-side PK as FK on the N-side table** | `NOT NULL` if N-side participation is total |
| 8 | **M:N** binary | New **junction (bridge) table** with both PKs + relationship attrs | Composite PK `(PK_A, PK_B)` (unless surrogate ID allows repeats) |
| 9 | Recursive (unary) | Same as 1:1 / 1:N / M:N using **role-named self-FK** (e.g., `supervisor_id`) | FK references same table's PK |
| 10 | Ternary (higher-degree) | New table with all 3 participating PKs + relationship attrs | PK derived from cardinality rule (often all 3 FKs) |
| 11 | Relationship attributes | Move to the FK-holding table (1:1/1:N) or the junction table (M:N/ternary) | Belongs strictly with the association |
| 12 | Supertype / subtype (EER) | *Option A (standard):* Supertype table + one table per subtype sharing PK/FK. *Option B (disjoint total only):* Subtype tables duplicating supertype cols. *Option C:* Single wide table with nullable cols + type flag | Enforce disjointness/totality via `CHECK`, triggers, or app logic (plain FK alone doesn't enforce `d`) |

### 7.2 Complete end-to-end worked example — University Department & Project System

**Requirements:**
- Each **Department** has a unique `DeptID` and `DeptName`. It may exist with zero employees `(0, N)`.
- Each **Employee** has `EmpID`, composite `Name(FirstName, LastName)`, `DOB` (derived `Age`), multiple `Phone` numbers, and works in **exactly one** Department `(1, 1)`. An employee may optionally have one **Supervisor** (another employee).
- Employees work on **Projects** (`ProjectID`, `Title`) in an M:N relationship storing weekly `Hours`.
- Each **Dependent** belongs to one Employee `(1, 1)` and has a `DependentName` unique only within that employee's family.

**Step 1 — Entities, Keys, Participation & Diagram:**

```mermaid
flowchart LR
    accTitle: University Employee Department Project and Dependent ER model
    accDescr: Department 1:N Employee (total on Employee), Employee recursive Supervises, Employee M:N Project with Hours attribute, Employee 1:N weak Dependent with Identifying relationship, and multivalued Phone on Employee.
    D["Department<br/>DeptID PK"] ---|"0..N"| B{"Belongs_To"}
    E["Employee<br/>EmpID PK"] ===|"1..1"| B
    E --- PH((("Phone")))
    E ---|"0..1"| SUP{"Supervises"} ---|"0..N"| E
    E ---|"0..N"| W{"Works_On"} ---|"0..N"| P["Project<br/>ProjectID PK"]
    W --- H(["Hours"])
    E ---|"0..N"| ID{{"Has_Dep"}} ===|"1..1"| DE["Dependent<br/>DepName (partial)"]
```

**Step 2 — Relational schemas (applying Rules 1–12):**
1. `Department(`<u>`DeptID`</u>`, DeptName NOT NULL UNIQUE)`
2. `Employee(`<u>`EmpID`</u>`, FirstName, LastName, DOB, DeptID FK NOT NULL, SupervisorID FK NULL)` *(composite Name flattened, derived Age omitted, 1:N FK `DeptID` on N-side with `NOT NULL`, recursive role FK `SupervisorID` nullable)*
3. `EmployeePhone(`<u>`EmpID FK, Phone`</u>`)` *(multivalued attribute)*
4. `Project(`<u>`ProjectID`</u>`, Title NOT NULL)`
5. `WorksOn(`<u>`EmpID FK, ProjectID FK`</u>`, Hours CHECK (Hours > 0))` *(M:N bridge + relationship attribute)*
6. `Dependent(`<u>`EmpID FK, DependentName`</u>`, Relationship)` *(weak entity = owner PK + partial key)*

**Step 3 — Executable MySQL 8.4 DDL & sample rows:**

```sql
-- Standard / MySQL 8.4 DDL
CREATE TABLE Department (
    dept_id   INT PRIMARY KEY,
    dept_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE Employee (
    emp_id        INT PRIMARY KEY,
    first_name    VARCHAR(40) NOT NULL,
    last_name     VARCHAR(40) NOT NULL,
    dob           DATE NOT NULL,
    dept_id       INT NOT NULL,
    supervisor_id INT NULL,
    FOREIGN KEY (dept_id) REFERENCES Department(dept_id),
    FOREIGN KEY (supervisor_id) REFERENCES Employee(emp_id)
);

CREATE TABLE EmployeePhone (
    emp_id INT NOT NULL,
    phone  VARCHAR(20) NOT NULL,
    PRIMARY KEY (emp_id, phone),
    FOREIGN KEY (emp_id) REFERENCES Employee(emp_id) ON DELETE CASCADE
);

CREATE TABLE Project (
    project_id INT PRIMARY KEY,
    title      VARCHAR(80) NOT NULL
);

CREATE TABLE WorksOn (
    emp_id     INT NOT NULL,
    project_id INT NOT NULL,
    hours      DECIMAL(5,2) NOT NULL CHECK (hours > 0),
    PRIMARY KEY (emp_id, project_id),
    FOREIGN KEY (emp_id) REFERENCES Employee(emp_id),
    FOREIGN KEY (project_id) REFERENCES Project(project_id)
);

CREATE TABLE Dependent (
    emp_id         INT NOT NULL,
    dependent_name VARCHAR(50) NOT NULL,
    relationship   VARCHAR(20) NOT NULL,
    PRIMARY KEY (emp_id, dependent_name),
    FOREIGN KEY (emp_id) REFERENCES Employee(emp_id) ON DELETE CASCADE
);
```

**Constraint verification:** Inserting an employee with `dept_id = NULL` fails (`NOT NULL`); inserting an employee with non-existent `dept_id = 99` fails (`FOREIGN KEY`); two employees can both have dependent `'Riya'` because `(1, 'Riya') ≠ (2, 'Riya')`; deleting employee 1 cascades away their phone numbers and dependents automatically.

### 7.3 Verified PYQ solutions

1. **`[Verified PYQ: 2024–25 BCS501, Q3(b) — 7m]`** — `Student(StudentID PK, Name, Email)`, `Course(CourseID PK, CourseName, Credits)`, `Enrollment(EnrollmentID PK, StudentID FK NOT NULL, CourseID FK NOT NULL, DateEnrolled)`.
   - *Subtle key point:* Because the question explicitly supplies **`EnrollmentID` as PK**, keep it as the PK! Add `UNIQUE(StudentID, CourseID)` **only if** the business rule forbids enrolling in the same course twice (otherwise allow re-enrollments on different dates).
2. **`[Verified PYQ: 2025–26 BCS501, Q3(b) — 7m]`** — **Bank EER** with Specialization, Generalization, and Aggregation → tables + DDL:
   - *Specialization/Generalization:* `Account(AccountNo PK, BranchID FK, Balance, AccountType)` specialized disjointly into `SavingsAccount(AccountNo PK/FK, InterestRate)` and `CurrentAccount(AccountNo PK/FK, OverdraftLimit)`.
   - *Aggregation:* `Customer` *Holds* `Account` forms aggregate `AccountHolding`; `RelationshipManager` *Monitors* `AccountHolding` → `AccountHolding(CustomerID FK, AccountNo FK, OpenDate, PK(CustomerID, AccountNo))` + `Monitoring(ManagerID FK, CustomerID FK, AccountNo FK, ReviewDate, PK(ManagerID, CustomerID, AccountNo), FK(CustomerID, AccountNo) REFERENCES AccountHolding)`.
   - Notice how the composite foreign key `(CustomerID, AccountNo)` cleanly ensures a manager can monitor **only an existing holding**, not a fictitious `(Customer, Account)` pair!

---

## End-of-Unit Revision & Exam Preparation

### Quick revision
- **DBMS > Files** for shared data, controlled redundancy, integrity, concurrency, recovery, and security.
- **3-Schema Architecture** (External → Conceptual → Internal) delivers **Physical** (easier) and **Logical** (harder) data independence.
- **3-Schema (abstraction) ≠ 3-Tier (deployment)**.
- **Candidate key** = minimal super key; **Weak entity** = owner PK + partial key + total participation.
- **EER:** Generalization (bottom-up), Specialization (top-down), Aggregation (relationship treated as an entity).
- **Mapping:** 1:N puts FK on N-side; M:N makes a bridge table; multivalued attribute makes a child table; composite gets flattened; derived is omitted.

### Important rules & notation summary
- **Superkey vs. Candidate key:** $K$ is a candidate key iff $K$ uniquely identifies rows **and** no proper subset $K' \subset K$ does.
- **Participation → Nullability:** Total on the FK-holding side $\implies$ `NOT NULL`; partial $\implies$ nullable.
- **Ternary losslessness:** Cannot replace ternary with 3 binary tables unless the join dependency holds.

### Key Unit I comparisons
- File System vs. DBMS *(§1.3)* · Physical vs. Logical Independence *(§2.2)* · 3-Schema vs. 3-Tier *(§2.3)* · Data Models *(§3.1)* · Schema vs. Instance *(§3.2)* · Super vs. Candidate Key *(§5.4)* · Cardinality vs. Participation *(§5.6)* · Strong vs. Weak Entity *(§5.7)* · Generalization vs. Specialization vs. Aggregation *(§6)*.

### Two-mark questions
1. **[Verified PYQ: 2024–25, Q1(a)]** Define candidate key and super key with an example.
2. **[Verified PYQ: 2025–26, Q1(a)]** Explain logical data independence.
3. **[Verified PYQ: 2025–26, Q1(b)]** State four advantages of a DBMS over a file system.
4. **[Verified PYQ: 2023–24 KCS501, Q1(b)]** Distinguish strong and weak entity sets.
5. **[Practice]** Why is a derived attribute usually excluded from the physical table?

### Seven-mark questions
1. **[Verified PYQ: 2024–25, Q2(a)]** Explain DBMS component architecture with a neat diagram.
2. **[Verified PYQ: 2024–25, Q3(a)]** Illustrate data independence and its types with examples. Why is it required?
3. **[Verified PYQ: 2025–26, Q2(a)]** Discuss the three-level schema architecture of DBMS with mappings.
4. **[Verified PYQ: 2025–26, Q3(a)]** Compare Generalization, Specialization, and Aggregation with examples.
5. **[Verified PYQ: 2024–25, Q3(b) / 2025–26, Q3(b)]** Draw an ER/EER diagram and convert it into relational tables with PK/FK and SQL DDL.

### Independent practice (Levels 1–3)
- **Level 1:** For `BOOK(ISBN, Title, Author, Edition)`, identify valid super keys, candidate keys, and whether `{ISBN, Title}` is a candidate key.
- **Level 2:** A Hospital has `Doctor(DocID, Name)`, `Patient(PatID, Name)`, and `Ward(WardID, Floor)`. A doctor may treat many patients; a patient may be treated by many doctors with `TreatmentDate` and `Diagnosis`. Every `Bed` belongs to exactly one `Ward` and has a `BedNo` unique only inside that ward. Map to relational schemas with PKs and FKs.
- **Level 3:** A `Professor` belongs to **exactly one** `Department` `(1,1)` and chairs **at most one** `Department` `(0,1)`. Each `Department` has **exactly one** chair `(1,1)` and zero or more professors `(0,N)`. Place the FKs, `UNIQUE`, and `NOT NULL` constraints cleanly.

> [!tip]- Check your answers
> - **Level 1:** Assuming each distinct edition has its own unique `ISBN`, `{ISBN}` is the candidate key. `{ISBN, Title}` is a **super key**, NOT a candidate key (removing `Title` keeps uniqueness).
> - **Level 2:** `Doctor(DocID PK, Name)`, `Patient(PatID PK, Name)`, `Treatment(DocID FK, PatID FK, TreatmentDate, Diagnosis, PK(DocID, PatID, TreatmentDate))` *(if a doctor can treat a patient on multiple dates)*, `Ward(WardID PK, Floor)`, `Bed(WardID FK, BedNo, PK(WardID, BedNo))` *(weak entity)*.
> - **Level 3:** `Professor(ProfID PK, DeptID FK NOT NULL)` *(1:N Belongs_To)*; `Department(DeptID PK, ChairProfID FK NOT NULL UNIQUE)` *(1:1 Chairs — `UNIQUE` enforces at most one dept per chair, `NOT NULL` enforces every dept has a chair!)*.

### Common misconceptions
- *"DBMS eliminates all redundancy."* → False; it minimizes unnecessary redundancy while keeping controlled keys/replicas.
- *"3-tier architecture = 3-schema architecture."* → False; deployment tiers ≠ data abstraction levels.
- *"Aggregation in EER = SQL `SUM`/`COUNT`."* → False; EER aggregation treats a relationship as a higher-level entity object.
- *"A ternary relationship can always be decomposed into 3 binary relationships."* → False; see the `Supplies` counterexample in §5.5!

### Active recall prompts
1. Sketch the ANSI/SPARC 3-schema architecture + 2 mappings from memory.
2. Trace `SELECT name FROM student WHERE student_id = 101;` through Query Processor → Buffer Manager → Disk.
3. State all 12 ER-to-relational rules without peeking.
4. Explain why `UNIQUE` + `NOT NULL` are distinct constraints in `1:1` mapping.

### Self-assessment checklist
- [ ] I can compare file systems vs. DBMS with a concrete inconsistency example.
- [ ] I can draw both the 3-schema architecture and overall DBMS internal architecture.
- [ ] I can distinguish Physical vs. Logical data independence and explain why Logical is harder.
- [ ] I can model strong/weak entities, recursive/ternary relationships, and EER hierarchies accurately.
- [ ] I can convert any ER/EER diagram into normalized relational tables and valid SQL `CREATE TABLE` DDL.
