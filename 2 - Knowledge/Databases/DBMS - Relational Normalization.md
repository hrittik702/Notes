---
type: reference
course: DBMS
unit: 3
aliases:
  - Relational Normalization
  - Normalization Progression
tags:
  - dbms
  - dbms/unit-03
---

# Relational Normalization

## Definition / Purpose

Normalization is a formal database design technique that organizes tables to minimize data redundancy, avoid insertion, update, and deletion anomalies, and enforce functional dependencies.

## Normal Forms Progression

- **1NF (First Normal Form)**: All table attributes contain atomic, indivisible values; no repeating groups.
- **2NF (Second Normal Form)**: Must satisfy 1NF, and all non-prime attributes must be fully functionally dependent on the primary key (no partial key dependencies).
- **3NF (Third Normal Form)**: Must satisfy 2NF, and no non-prime attribute is transitively dependent on the primary key.
- **BCNF (Boyce-Codd Normal Form)**: For every functional dependency $X \rightarrow Y$, $X$ must be a superkey.

## Examples

Unnormalized:
`EmployeeProject(EmpID, EmpName, ProjectID, ProjectName, Hours)`

Normalized (3NF):
- `Employee(EmpID, EmpName)`
- `Project(ProjectID, ProjectName)`
- `Assignment(EmpID, ProjectID, Hours)`

## Practical Use

Relational database schema modeling, enterprise data warehouses, and university academic exams.

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS U03 - Normalization|DBMS Unit 3 - Normalization (Authoritative Academic Guide)]]
- [[DBMS - Functional Dependency Verification|Functional Dependency Verification via SQL]]
- [[DBMS - Fundamentals|DBMS Fundamentals]]
- [[DBMS - SQL Joins|SQL Joins]]
