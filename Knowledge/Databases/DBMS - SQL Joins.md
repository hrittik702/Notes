---
type: reference
course: DBMS
unit: 2
aliases:
  - SQL Joins
tags:
  - dbms
  - dbms/sql
---

# SQL Joins

## Definition / Purpose

A SQL JOIN clause combines rows from two or more tables based on a related column between them, reconstructing relational entities across normalized schemas.

## Core Concepts

- **INNER JOIN**: Returns rows where matching values exist in both tables.
- **LEFT (OUTER) JOIN**: Returns all rows from left table and matched rows from right table (filling with `NULL` if no match).
- **RIGHT (OUTER) JOIN**: Returns all rows from right table and matched rows from left table.
- **FULL (OUTER) JOIN**: Returns rows when there is a match in either left or right table.
- **CROSS JOIN**: Produces Cartesian product of both tables.

## Examples

```sql
SELECT
    u.id AS user_id,
    u.name,
    COUNT(b.id) AS total_bookings
FROM users u
LEFT JOIN bookings b ON u.id = b.user_id
WHERE u.status = active
GROUP BY u.id, u.name;
```

## Practical Use

Aggregating customer reports, querying relational entities, and reporting dashboards.

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS - Structured Query Language#7. Joins|Structured Query Language (Comprehensive Joins Guide)]]
- [[DBMS U02 - Relational Model and SQL#6.1. Basic Relational Algebra Operators|Relational Algebra Joins]]
- [[DBMS - Relational Normalization|Relational Normalization]]
- [[DBMS - Database Indexing|Database Indexing]]
