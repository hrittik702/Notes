---
type: knowledge
domain: databases
status: active
tags:
  - knowledge
  - databases
  - sql
---

# MySQL

## Definition & Architecture

MySQL is an open-source relational database management system (RDBMS) based on Structured Query Language (SQL). It implements a multi-threaded, client-server architecture featuring pluggable storage engines.

## Storage Engines: InnoDB vs. MyISAM

| Feature | InnoDB (Default since MySQL 5.5) | MyISAM (Legacy) |
| :--- | :--- | :--- |
| **Transactions** | Full ACID support via redo/undo logs | Non-transactional |
| **Locking Granularity** | Row-level locking (MVCC) | Table-level locking |
| **Foreign Keys** | Referential integrity enforced | Ignored / unsupported |
| **Crash Recovery** | Automatic recovery via Write-Ahead Logging | Manual repair required (`REPAIR TABLE`) |

## Transaction Isolation & MVCC

InnoDB provides Multi-Version Concurrency Control (MVCC) to decouple concurrent read and write transactions:
- **READ UNCOMMITTED**: Allows dirty reads; lowest isolation.
- **READ COMMITTED**: Transactions observe only committed data snapshots; prevents dirty reads.
- **REPEATABLE READ (Default)**: Consistent snapshot reads across an entire transaction lifecycle; utilizes Next-Key Locking to prevent phantom reads.
- **SERIALIZABLE**: Strict serial execution; read operations acquire shared locks.

## Query Optimization & Indexing

- **Clustered Storage**: InnoDB tables are physically clustered around the Primary Key B+ Tree. Secondary indexes store key values pointing to the clustered primary key rather than raw disk offsets.
- **Query Profiling**: Analyzing query plan costs using `EXPLAIN`:
- 
  ```sql
  EXPLAIN SELECT u.username, o.total_amount 
  FROM users u 
  JOIN orders o ON u.id = o.user_id 
  WHERE o.status = 'COMPLETED';
  ```

## Connections to Relational Foundations

- Relational Theory: [[DBMS Fundamentals|DBMS Fundamentals]]
- Schema Design: [[Relational Normalization|Relational Normalization (1NF–BCNF)]]
- Performance: [[Database Indexing|Database Indexing & B+ Trees]]
- Query Syntax: [[SQL Joins|SQL Joins & Relational Algebra]]
