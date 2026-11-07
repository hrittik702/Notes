---
type: practice
course: DBMS
unit: 3
aliases:
  - Normalization & Functional Dependencies
  - Functional Dependency Verification via SQL
tags:
  - dbms
  - dbms/unit-03
---

# Functional Dependency Verification via SQL

> [!abstract] Core Concept  
> In relational database design, a **Functional Dependency** $X \rightarrow Y$ asserts that each distinct value of attribute set $X$ uniquely determines a single value of attribute set $Y$.
> 
> In SQL, a functional dependency violation exists if any single value of $X$ is associated with more than one distinct value of $Y$.

## 1. Single-Attribute Determinant Verification

For any functional dependency:

$$
X \rightarrow Y
$$

Verify validity against a populated table using:

```sql
SELECT X
FROM table_name
GROUP BY X
HAVING COUNT(DISTINCT Y) > 1;
```

- **Interpretation:** If this query returns **zero rows**, the functional dependency $X \rightarrow Y$ holds across all current records. If it returns **any rows**, the dependency is violated.

## 2. Composite Determinant Verification

When the determinant $X$ consists of multiple attributes $\{X_1, X_2\}$:

```sql
SELECT X1, X2
FROM table_name
GROUP BY X1, X2
HAVING COUNT(DISTINCT Y) > 1;
```

- **Interpretation:** Groups records by the composite candidate $(X_1, X_2)$ and flags combinations that map to multiple distinct $Y$ values.

---

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS U03 - Normalization|DBMS Unit 3 - Normalization (Authoritative Guide)]]
- [[DBMS U03 - Normalization#2. Functional Dependency|Functional Dependencies in DBMS]]
- [[DBMS - Structured Query Language|Structured Query Language (SQL)]]
- [[DBMS - Relational Normalization|Relational Normalization]]
