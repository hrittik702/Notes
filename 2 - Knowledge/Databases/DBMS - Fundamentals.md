---
type: concept
course: DBMS
unit: 1
aliases:
  - DBMS Fundamentals
  - Database Fundamentals
tags:
  - dbms
  - dbms/unit-01
---

# DBMS Fundamentals

## Definition / Purpose

A Database Management System (DBMS) is system software for creating, managing, querying, and administering structured physical databases while ensuring durability and concurrent consistency.

## Core Concepts

- **ACID Properties**:
  - **Atomicity**: All operations succeed or all roll back completely.
  - **Consistency**: Data transitions strictly between valid schema states.
  - **Isolation**: Concurrent transactions execute without mutual interference.
  - **Durability**: Committed data survives system crashes via write-ahead logging (WAL).
- **Concurrency Control**: Two-Phase Locking (2PL), Multi-Version Concurrency Control (MVCC), and isolation levels (Read Uncommitted, Read Committed, Repeatable Read, Serializable).

## Practical Use

Foundational architecture for enterprise banking systems, data warehouses, and e-commerce platforms.

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS U01 - Foundations and ER Modeling|DBMS Unit 1 - Foundations & ER Modeling]]
- [[DBMS U02 - Relational Model and SQL|DBMS Unit 2 - Relational Data Model & Languages]]
- [[DBMS - Transaction Processing Concepts|Transaction Processing Concepts & ACID]]
- [[DBMS U05 - Concurrency Control|DBMS Unit V - Concurrency Control]]
- [[DBMS - Database Indexing|Database Indexing]]
- [[DBMS - Relational Normalization|Relational Normalization]]
