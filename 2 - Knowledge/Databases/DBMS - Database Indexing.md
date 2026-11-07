---
type: concept
course: DBMS
unit: 3
aliases:
  - Database Indexing
  - Indexing
  - B+ Tree Indexes
tags:
  - dbms
  - dbms/indexing
---

# Database Indexing

## Definition / Purpose

A database index is an auxiliary data structure that improves the speed of data retrieval operations on a table at the cost of additional storage and slower write operations.

## Core Concepts

- **B+ Tree Indexes**: Balanced search trees storing sorted search keys in internal routing nodes and actual data pointers/records exclusively in doubly linked leaf nodes, providing $O(\log N)$ search, insertion, and deletion, along with efficient range scans.
- **Clustered vs Non-Clustered (Secondary) Indexes**:
  - *Clustered Index*: Dictates the physical storage order of rows on disk (maximum 1 per table, usually built on the Primary Key).
  - *Non-Clustered Index*: Auxiliary index structure storing key values alongside row locators / pointers back to the base data rows.
- **Dense vs Sparse Indexes**:
  - *Dense Index*: Contains an index record for every search-key value in the data file.
  - *Sparse Index*: Contains index records only for select data blocks (requires data file to be sorted).
- **Covering Index**: An index containing all columns requested by a query projection and predicate, allowing the storage engine to satisfy the query entirely from the index without accessing the physical data table.

## Practical Use

Accelerating queries on foreign keys, optimizing range filter predicates in production backends, and enforcing unique constraints (see [[DBMS - Structured Query Language#15. Indexes|SQL Index Implementation]]).

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS - Structured Query Language#15. Indexes|SQL Index Creation & Management]]
- [[DBMS - Fundamentals|DBMS Fundamentals]]
- [[Trees & BST|Trees & BST]]
- [[DBMS - SQL Joins|SQL Joins]]
