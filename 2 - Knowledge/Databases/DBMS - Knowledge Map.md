---
type: moc
course: DBMS
aliases:
  - DBMS Knowledge Map
  - Knowledge Map
tags:
  - dbms
  - dbms/moc
---

# DBMS — Central Knowledge Map

> [!abstract] Academic Syllabus & Knowledge Architecture  
> Welcome to the central navigation index for the **Database Management Systems (DBMS)** academic knowledge base. This map organizes the foundational theory, relational mathematical models, system architectures, transaction processing algorithms, and recovery mechanisms into a 3-layer interconnected knowledge graph.

---

## 1. High-Level Architectural Flow

The diagram below illustrates how each academic unit connects from high-level conceptual data modeling down to physical storage and crash resilience:

```mermaid
flowchart TD
    subgraph ConceptualDesign["Phase 1: Conceptual & Logical Design"]
        U1["Unit I: Architecture & ER Modeling<br/>[[DBMS U01 - Foundations and ER Modeling]]"]
        U2["Unit II: Relational Model & Algebra<br/>[[DBMS U02 - Relational Model and SQL]]"]
        SQL["Practical SQL Implementation<br/>[[DBMS - Structured Query Language]]"]
        U3["Unit III: Design & Normalization<br/>[[DBMS U03 - Normalization]]"]
        U1 -->|ER to Relational Mapping| U2
        U2 -->|Implementation| SQL
        U2 -->|Schema Decomposition| U3
    end

    subgraph RuntimeEngine["Phase 2: Execution Engine & Optimization"]
        IDX["Physical Storage & Indexing<br/>[[DBMS - Database Indexing]]"]
        U3 -->|Physical Access Paths| IDX
    end

    subgraph TransactionSubsystem["Phase 3: Transactions & Concurrency"]
        U4A["Unit IV: Transaction Management & ACID<br/>[[DBMS - Transaction Processing Concepts]]"]
        U4B["Unit IV: Serializability Theory<br/>[[DBMS U04 - Serializability]]"]
        U5["Unit V: Concurrency Control Protocols<br/>[[DBMS U05 - Concurrency Control]]"]
        U4A -->|Correctness Criterion| U4B
        U4B -->|Protocol Enforcement| U5
    end

    subgraph FaultTolerance["Phase 4: Fault Tolerance & Recovery"]
        U4C["Unit IV: Recovery Subsystems (WAL / Checkpoints)<br/>[[DBMS U04 - Recovery Techniques]]"]
        U4A -->|Atomicity & Durability| U4C
        U5 -->|Recovery with Concurrent Transactions| U4C
    end
```

---

## 2. Topic Navigation Directory

### I. DBMS Fundamentals & Conceptual Modeling

Foundational architecture, schema layers, data independence, and conceptual Entity-Relationship (ER) modeling.

- **Authoritative Notes:**
  - [[DBMS - Fundamentals|DBMS Fundamentals (Overview Card)]]
  - [[DBMS U01 - Foundations and ER Modeling|DBMS U01 — Foundations & ER Modeling (Comprehensive Guide)]]
- **Key Concepts & Headings:**
  - **Overview & File Systems vs DBMS:** [[DBMS U01 - Foundations and ER Modeling#2 Database System vs File System|Database System vs File System]]
  - **Architecture:** [[DBMS U01 - Foundations and ER Modeling#6 Three-Schema Architecture|Three-Schema Architecture (Physical, Logical, External)]]
  - **Data Independence:** [[DBMS U01 - Foundations and ER Modeling#7 Data Independence|Logical vs Physical Data Independence]]
  - **ER Model:** [[DBMS U01 - Foundations and ER Modeling#17 Data Modeling Using the Entity-Relationship Model|ER Modeling Principles]]
  - **Entities & Attributes:** [[DBMS U01 - Foundations and ER Modeling#20 Entity|Entities]], [[DBMS U01 - Foundations and ER Modeling#25 Types of Attributes|Attribute Types (Simple, Composite, Multivalued, Derived)]]
  - **Relationships & Constraints:** [[DBMS U01 - Foundations and ER Modeling#34 Cardinality Ratio|Cardinality Ratios]], [[DBMS U01 - Foundations and ER Modeling#36 Participation Constraints|Participation Constraints (Total vs Partial)]]
  - **Keys:** [[DBMS U01 - Foundations and ER Modeling#41 Keys in ER Model|Super Key, Candidate Key, Primary Key]]
  - **Entities:** [[DBMS U01 - Foundations and ER Modeling#47 Strong Entity|Strong Entities]], [[DBMS U01 - Foundations and ER Modeling#48 Weak Entity|Weak Entities & Identifying Relationships]]
  - **Advanced ER / EER:** [[DBMS U01 - Foundations and ER Modeling#50 Generalization|Generalization]], [[DBMS U01 - Foundations and ER Modeling#52 Specialization|Specialization]], [[DBMS U01 - Foundations and ER Modeling#58 Aggregation|Aggregation]], [[DBMS U01 - Foundations and ER Modeling#74 Extended Entity-Relationship Model|EER Modeling]]
  - **Relational Mapping:** [[DBMS U01 - Foundations and ER Modeling#61 Reduction of ER Diagram to Tables|Reduction of ER Diagram to Relational Tables]]

---

### II. Relational Data Model, Formal Languages & SQL

Mathematical relational algebra foundations, tuple/domain calculus, and declarative structured querying.

- **Authoritative Notes:**
  - [[DBMS U02 - Relational Model and SQL|DBMS U02 — Relational Data Model, Languages & Theory]]
  - [[DBMS - Structured Query Language|DBMS — Structured Query Language (SQL Practice Guide)]]
  - [[DBMS - SQL Joins|DBMS — SQL Joins (Quick Reference Card)]]
- **Key Concepts & Headings:**
  - **Relational Model Concepts:** [[DBMS U02 - Relational Model and SQL#1. Relational Data Model|Relations, Tuples, Attributes & Domains]]
  - **Schemas & Constraints:** [[DBMS U02 - Relational Model and SQL#2. Relation Schema vs Relation Instance|Schema vs Instance]], [[DBMS U02 - Relational Model and SQL#5. Integrity Constraints|Entity & Referential Integrity]]
  - **Formal Relational Algebra:** [[DBMS U02 - Relational Model and SQL#6. Relational Algebra|Relational Algebra Operators (Selection, Projection, Cartesian Product, Joins, Division)]]
  - **Relational Calculus:** [[DBMS U02 - Relational Model and SQL#7. Relational Calculus|Tuple Relational Calculus (TRC) vs Domain Relational Calculus (DRC)]]
  - **Practical SQL:** [[DBMS - Structured Query Language#2. SQL Command Categories|SQL Command Categories (DDL, DML, DCL, TCL)]]
  - **SQL Joins:** [[DBMS - Structured Query Language#7. Joins|Inner, Left, Right, Cross & Self Joins]], [[DBMS - SQL Joins#Core Concepts|Visual Join Matrix]]
  - **Advanced SQL:** [[DBMS - Structured Query Language#8. Aggregate Functions, `GROUP BY`, and `HAVING`|Aggregates & Grouping]], [[DBMS - Structured Query Language#9. Subqueries, `EXISTS`, `ANY`, and `ALL`|Subqueries]], [[DBMS - Structured Query Language#10. Derived Tables and Common Table Expressions (CTEs)|CTEs & Window Functions]]
  - **Programmable SQL:** [[DBMS - Structured Query Language#18. Stored Procedures, Triggers, and Cursors in MySQL|Stored Procedures, Triggers & Cursors]]

---

### III. Database Design, Normalization & Physical Indexing

Schema quality evaluation, redundancy reduction, functional dependency analysis, canonical covers, normal forms, and physical indexing access paths.

- **Authoritative Notes:**
  - [[DBMS U03 - Normalization|DBMS U03 — Database Design & Normalization (Authoritative Guide)]]
  - [[DBMS - Relational Normalization|DBMS — Relational Normalization (Progression Summary)]]
  - [[DBMS - Functional Dependency Verification|DBMS — Functional Dependency Verification via SQL]]
  - [[DBMS - Database Indexing|DBMS — Database Indexing (B+ Trees & Clustered Indexes)]]
- **Key Concepts & Headings:**
  - **Design Anomalies:** [[DBMS U03 - Normalization#1. Why Do We Need Database Design?|Insertion, Deletion, and Update Anomalies]]
  - **Functional Dependencies:** [[DBMS U03 - Normalization#2. Functional Dependency|Functional Dependency Definition ($X \rightarrow Y$)]], [[DBMS U03 - Normalization#5. Types of Functional Dependencies|Full, Partial & Transitive Dependencies]]
  - **Inference & Closures:** [[DBMS U03 - Normalization#10. Attribute Closure|Attribute Closure Algorithm]], [[DBMS U03 - Normalization#11. Armstrong's Axioms|Armstrong's Axioms]]
  - **Canonical Cover:** [[DBMS U03 - Normalization#11.4 Canonical Cover (Minimal Cover)|Canonical Cover Algorithm & Worked Example]]
  - **Normal Forms:** 
    - [[DBMS U03 - Normalization#13. First Normal Form (1NF)|First Normal Form (1NF)]] — Atomic values, no repeating groups
    - [[DBMS U03 - Normalization#15. Second Normal Form (2NF)|Second Normal Form (2NF)]] — 1NF + No partial dependencies on candidate keys
    - [[DBMS U03 - Normalization#20. Third Normal Form (3NF)|Third Normal Form (3NF)]] — 2NF + No transitive dependencies ($X$ is superkey or $Y$ is prime)
    - [[DBMS U03 - Normalization#25. Boyce-Codd Normal Form (BCNF)|Boyce-Codd Normal Form (BCNF)]] — For every $X \rightarrow Y$, $X$ must be a superkey
  - **Decomposition Properties:** [[DBMS U03 - Normalization#37. Lossless-Join Decomposition|Lossless-Join Decomposition Test]], [[DBMS U03 - Normalization#44. Normalization + Lossless Join|Dependency Preservation]]
  - **SQL Dependency Testing:** [[DBMS - Functional Dependency Verification#1. Single-Attribute Determinant Verification|Verifying FDs using GROUP BY & HAVING]]
  - **Physical Indexing:** [[DBMS - Database Indexing#Core Concepts|B+ Tree Architecture]], [[DBMS - Database Indexing#Core Concepts|Clustered vs Secondary Indexes]], [[DBMS - Structured Query Language#15. Indexes|SQL Index Creation & Optimization]]

---

### IV. Transaction Management & Serializability

Logical units of work, ACID properties, execution states, concurrent schedules, and formal mathematical serializability.

- **Authoritative Notes:**
  - [[DBMS - Transaction Processing Concepts|DBMS — Transaction Processing Concepts (Transactions, ACID, States & Schedules)]]
  - [[DBMS U04 - Serializability|DBMS U04 — Serializability in DBMS (Authoritative Guide)]]
- **Key Concepts & Headings:**
  - **Transactions:** [[DBMS - Transaction Processing Concepts#1. Transaction|Transaction Definition & Commands (COMMIT, ROLLBACK, SAVEPOINT)]]
  - **ACID Guarantees:** [[DBMS - Transaction Processing Concepts#2. ACID Properties|Atomicity, Consistency, Isolation, Durability]]
  - **State Machine:** [[DBMS - Transaction Processing Concepts#3. Transaction States|Active, Partially Committed, Committed, Failed, Aborted, Terminated]]
  - **Schedules:** [[DBMS - Transaction Processing Concepts#4. Transaction Schedules|Serial vs Non-Serial Schedules]]
  - **Serializability Overview:** [[DBMS - Transaction Processing Concepts#5. Serializability as a Correctness Criterion|Correctness Criterion for Interleaved Schedules]]
  - **Conflict Serializability:** [[DBMS U04 - Serializability#4. Conflict Serializability|Conflict Operations & Conflict Equivalence]]
  - **Serialization Graphs:** [[DBMS U04 - Serializability#5. Precedence Graph|Precedence Graph Construction & Cycle Detection]], [[DBMS U04 - Serializability#8. Topological Sorting|Topological Sorting for Equivalent Serial Order]]
  - **View Serializability:** [[DBMS U04 - Serializability#9. View Serializability|View Equivalence (Initial Read, Read-From, Final Write)]], [[DBMS U04 - Serializability#10. Blind Write|Blind Writes]]
  - **Theory Comparison:** [[DBMS U04 - Serializability#13. Conflict Serializability vs View Serializability|Conflict vs View Serializability Comparison]], [[DBMS U04 - Serializability#15. Serializability vs Recoverability|Serializability vs Recoverability (Cascadeless & Strict Schedules)]]

---

### V. Concurrency Control Protocols

Algorithmic mechanisms used by the DBMS engine to guarantee serializable schedules dynamically.

- **Authoritative Notes:**
  - [[DBMS U05 - Concurrency Control|DBMS U05 — Concurrency Control Overview & Anomalies]]
  - [[DBMS U05 - Locking Techniques|DBMS U05 — Locking Techniques & Two-Phase Locking]]
  - [[DBMS U05 - Multiple Granularity Locking|DBMS U05 — Multiple Granularity Locking & Intention Locks]]
  - [[DBMS U05 - Timestamp Ordering Protocol|DBMS U05 — Timestamp-Based Ordering Protocol]]
  - [[DBMS U05 - Validation-Based Protocol|DBMS U05 — Validation-Based Protocol (OCC)]]
  - [[DBMS U05 - Multiversion Concurrency Control|DBMS U05 — Multiversion Concurrency Control (MVCC)]]
- **Key Concepts & Headings:**
  - **Concurrency Anomalies:** [[DBMS U05 - Concurrency Control#4. Common Problems of Concurrent Execution|Lost Update, Dirty Read, Unrepeatable Read, Phantom Read]]
  - **Locking Protocols:** [[DBMS U05 - Locking Techniques#2. Types of Locks|Shared (S) vs Exclusive (X) Locks]], [[DBMS U05 - Locking Techniques#3. Lock Compatibility Matrix|Compatibility Matrix]]
  - **Two-Phase Locking (2PL):** [[DBMS U05 - Locking Techniques#6. Two-Phase Locking Protocol (2PL)|Growing & Shrinking Phases]], [[DBMS U05 - Locking Techniques#7. Variants of Two-Phase Locking|Basic 2PL, Strict 2PL, Rigorous 2PL, Conservative 2PL]]
  - **Deadlock Management:** [[DBMS U05 - Locking Techniques#8. Deadlock in Locking Protocols|Wait-For Graph]], [[DBMS U05 - Locking Techniques#9. Deadlock Handling Techniques|Wait-Die vs Wound-Wait Schemes]]
  - **Multiple Granularity:** [[DBMS U05 - Multiple Granularity Locking#1. What is Lock Granularity?|Lock Hierarchy (Database $\rightarrow$ Table $\rightarrow$ Page $\rightarrow$ Row)]], [[DBMS U05 - Multiple Granularity Locking#4. Intention Locks|Intention Locks (IS, IX, SIX)]], [[DBMS U05 - Multiple Granularity Locking#6. Multiple Granularity Locking Protocol|MGL Protocol Rules]], [[DBMS U05 - Multiple Granularity Locking#10. Lock Escalation|Lock Escalation]]
  - **Timestamp Ordering:** [[DBMS U05 - Timestamp Ordering Protocol#4. Basic Timestamp Ordering Protocol|Basic TO Read/Write Algorithm ($R\_TS$, $W\_TS$)]], [[DBMS U05 - Timestamp Ordering Protocol#8. Thomas's Write Rule|Thomas's Write Rule (Ignoring Obsolete Writes)]], [[DBMS U05 - Timestamp Ordering Protocol#9. Strict Timestamp Ordering Protocol|Strict TO]]
  - **Validation Protocol:** [[DBMS U05 - Validation-Based Protocol#2. Three Phases of Validation-Based Protocol|Read Phase, Validation Phase, Write Phase]], [[DBMS U05 - Validation-Based Protocol#5. Validation Test for Transaction Tj|Two-Condition vs Three-Condition Validation Rules]]
  - **Multiversion Schemes:** [[DBMS U05 - Multiversion Concurrency Control#1. Introduction to MVCC|MVCC Core Architecture]], [[DBMS U05 - Multiversion Concurrency Control#5. Rules of Multiversion Timestamp Ordering|MVTO Read/Write Rules]], [[DBMS U05 - Multiversion Concurrency Control#12. MVCC in Real Database Systems|PostgreSQL, Oracle, and MySQL InnoDB MVCC]]
  - **Recovery with Concurrent Transactions:** [[DBMS U05 - Concurrency Control#8. Recovery with Concurrent Transactions|Unit V Concurrent Recovery Overview]], [[DBMS U04 - Recovery Techniques#12. Recovery with Concurrent Transactions|Active/Committed Log Analysis]]

---

### VI. Database Recovery Techniques

Crash recovery, stable storage abstractions, write-ahead logging, and restoration of Atomicity and Durability after failures.

- **Authoritative Notes:**
  - [[DBMS U04 - Recovery Techniques|DBMS U04 — Database Recovery Techniques (Authoritative Guide)]]
- **Key Concepts & Headings:**
  - **Failure Classification:** [[DBMS U04 - Recovery Techniques#2. Types of Database Failures|Transaction Failures, System Crashes & Media Failures]]
  - **Core Recovery Concepts:** [[DBMS U04 - Recovery Techniques#3. Recovery Concepts|Volatile, Non-Volatile & Stable Storage]], [[DBMS U04 - Recovery Techniques#3. Recovery Concepts|Steal vs No-Steal, Force vs No-Force Buffer Policies]]
  - **Write-Ahead Logging:** [[DBMS U04 - Recovery Techniques#4. Write-Ahead Logging (WAL)|WAL Rules (Log flushed before database block)]]
  - **Log-Based Recovery Operations:** [[DBMS U04 - Recovery Techniques#5. Log-Based Recovery|Log Records ($<T_i, start>$, $<T_i, X, V_1, V_2>$, $<T_i, commit>$)]], [[DBMS U04 - Recovery Techniques#5. Log-Based Recovery|UNDO and REDO Operations (Idempotency)]]
  - **Modification Strategies:** [[DBMS U04 - Recovery Techniques#6. Deferred Database Modification|Deferred Database Modification (No-Undo/Redo)]], [[DBMS U04 - Recovery Techniques#7. Immediate Database Modification|Immediate Database Modification (Undo/Redo)]], [[DBMS U04 - Recovery Techniques#8. Deferred vs Immediate Database Modification|Comparative Analysis]]
  - **Checkpointing:** [[DBMS U04 - Recovery Techniques#9. Checkpointing|Checkpointing Mechanism, Fuzzy Checkpoints, Recovery Algorithm]]
  - **Alternative Techniques:** [[DBMS U04 - Recovery Techniques#10. Shadow Paging|Shadow Paging (Current Page Table vs Shadow Page Table)]]
  - **Concurrent Recovery & Cascading Rollbacks:** [[DBMS U04 - Recovery Techniques#12. Recovery with Concurrent Transactions|Active Transaction List Recovery]], [[DBMS U04 - Recovery Techniques#13. Cascading Rollback|Cascading Rollback Avoidance]]

---

## 3. Quick Reference Matrix: Single Source of Truth (SSOT)

| Academic Syllabus Area                     | Authoritative SSOT Document                                                  | Layer & Role                                |
| :----------------------------------------- | :--------------------------------------------------------------------------- | :------------------------------------------ |
| **Unit I: Architecture & ER Modeling**     | [[DBMS U01 - Foundations and ER Modeling]]                                   | Layer B/C (Unit & Conceptual Core)          |
| **Unit I: Architecture Fundamentals**      | [[DBMS - Fundamentals]]                                                      | Layer C (Architectural Concept Card)        |
| **Unit II: Relational Model & Algebra**    | [[DBMS U02 - Relational Model and SQL]]                                      | Layer B/C (Formal Model & Calculus)         |
| **Unit II: Practical SQL Reference**       | [[DBMS - Structured Query Language]]                                         | Layer C (Comprehensive Practical SQL)       |
| **Unit II: SQL Join Visuals**              | [[DBMS - SQL Joins]]                                                         | Layer C (Visual Reference Card)             |
| **Unit III: Normalization & FDs**          | [[DBMS U03 - Normalization]]                                                 | Layer B/C (Complete Theory & Algorithm)     |
| **Unit III: Normal Forms Summary**         | [[DBMS - Relational Normalization]]                                          | Layer C (Progression Reference Card)        |
| **Unit III: SQL FD Verification**          | [[DBMS - Functional Dependency Verification]]                                | Layer C (Practical SQL Practice Note)       |
| **Unit III: Physical Storage Indexing**    | [[DBMS - Database Indexing]]                                                 | Layer C (Physical Optimization Core)        |
| **Unit IV: Transaction Management & ACID** | [[DBMS - Transaction Processing Concepts]]                                   | Layer C (Transaction Core & States)         |
| **Unit IV: Serializability Theory**        | [[DBMS U04 - Serializability]]                                               | Layer C (Mathematical Equivalence & Graphs) |
| **Unit IV: Database Recovery Techniques**  | [[DBMS U04 - Recovery Techniques]]                                           | Layer C (WAL, Checkpoints, Crash Recovery)  |
| **Unit V: Concurrency Control Overview**   | [[DBMS U05 - Concurrency Control]]                                           | Layer B (Syllabus Guide & Anomalies)        |
| **Unit V: Locking Techniques & 2PL**       | [[DBMS U05 - Locking Techniques]]                                            | Layer C (Locks, Compatibility, Deadlocks)   |
| **Unit V: Multiple Granularity**           | [[DBMS U05 - Multiple Granularity Locking]]                                  | Layer C (Hierarchical & Intention Locks)    |
| **Unit V: Timestamp Ordering Protocol**    | [[DBMS U05 - Timestamp Ordering Protocol]]                                   | Layer C (Timestamp Rules & Thomas Rule)     |
| **Unit V: Validation-Based Protocol**      | [[DBMS U05 - Validation-Based Protocol]]                                     | Layer C (Optimistic Concurrency Protocol)   |
| **Unit V: Multiversion Concurrency**       | [[DBMS U05 - Multiversion Concurrency Control]]                              | Layer C (MVCC & MVTO Algorithms)            |
| **Unit V: Concurrent Recovery**            | [[DBMS U04 - Recovery Techniques#12. Recovery with Concurrent Transactions]] | Layer C (Cross-Unit Recovery Algorithm)     |
| **Master Syllabus Map**                    | [[DBMS - Knowledge Map]]                                                     | Layer A (Central Knowledge Hub)             |
