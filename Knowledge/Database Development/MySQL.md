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

| Feature | InnoDB (MySQL 8.4 default) | MyISAM (Legacy) |
| :--- | :--- | :--- |
| **Transactions** | Full ACID support via redo/undo logs | Non-transactional |
| **Locking Granularity** | Index-record and, where applicable, gap locks. MVCC supplies consistent nonlocking reads. | Table-level locking |
| **Foreign Keys** | Referential integrity enforced | Ignored / unsupported |
| **Crash Recovery** | Automatic recovery via Write-Ahead Logging | Nontransactional recovery. Damaged tables may need repair. |

## Transaction Isolation & MVCC

InnoDB provides Multi-Version Concurrency Control (MVCC) to decouple concurrent read and write transactions:
- **READ UNCOMMITTED**: Allows dirty reads; lowest isolation.
- **READ COMMITTED**: Each ordinary consistent read establishes a fresh snapshot. A transaction can also see its own writes.
- **REPEATABLE READ (Default)**: Ordinary consistent reads typically use the snapshot established by the first such read, plus the transaction’s own writes. Range locking reads and writes can take next-key locks. A unique-index point lookup can lock just the matching record.
- **SERIALIZABLE**: Similar to Repeatable Read. InnoDB turns plain SELECT into SELECT … FOR SHARE when autocommit is disabled. With autocommit enabled, a standalone read-only SELECT can be a consistent nonlocking read. Serializable describes equivalence to a serial order.

## Query Optimization & Indexing

- **Clustered Storage**: InnoDB stores the row in the clustered index, using the declared primary key if present, otherwise a suitable unique non-NULL index or an internally generated key. Secondary entries carry the clustered key.
- **Query Profiling**: Analyzing query plan costs using `EXPLAIN`:

  ```sql
  EXPLAIN SELECT u.username, o.total_amount 
  FROM users u 
  JOIN orders o ON u.id = o.user_id 
  WHERE o.status = 'COMPLETED';
  ```

[MySQL 8.4 InnoDB isolation levels](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html) · [InnoDB clustered and secondary indexes](https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html)

## Connections to Relational Foundations

- Relational Theory: [[DBMS U01 - Foundations and ER Modeling#1. Database systems and file processing|DBMS Fundamentals]]
- Schema Design: [[DBMS U03 - Normalization#4. Normal forms through BCNF|Relational normalization]]
- Performance: [[DBMS U02 - Relational Model and SQL#Indexing|Database indexing and B+ trees]]
- Query Syntax: [[DBMS U02 - Relational Model and SQL#5. Joins, grouping and subqueries|SQL joins]]

## Pagination

```sql
SELECT book_id, title
FROM books
ORDER BY book_id
LIMIT 10 OFFSET 20;
```

Formula:

```text
offset = (page - 1) * page_size
```

For page 3 with 10 rows per page, `OFFSET = (3 - 1) * 10 = 20`.

## ENUM and CHECK

For a column restricted to a small set of known values:

```sql
status ENUM('active', 'suspended') NOT NULL DEFAULT 'active'
```

Or use a character type plus a `CHECK` constraint:

```sql
status VARCHAR(20) NOT NULL DEFAULT 'active',
CONSTRAINT chk_member_status
    CHECK (status IN ('active', 'suspended'))
```

Pick one consistent approach for each column. Do not expect Joi to replace database constraints.

## Derived tables and common table expressions

### Derived table

A derived table is a subquery in the `FROM` clause and needs an alias.

```sql
SELECT stats.category_id, stats.title_count
FROM (
    SELECT category_id, COUNT(*) AS title_count
    FROM books
    GROUP BY category_id
) AS stats
WHERE stats.title_count >= 3;
```

### Common table expressions

A CTE gives a name to a query result for use by the following statement. It improves readability when a query needs a clearly named intermediate result.

```sql
WITH category_stats AS (
    SELECT
        category_id,
        COUNT(*) AS title_count,
        SUM(total_copies) AS physical_copies
    FROM books
    GROUP BY category_id
)
SELECT
    c.category_name,
    s.title_count,
    s.physical_copies
FROM category_stats AS s
JOIN category AS c ON c.category_id = s.category_id
ORDER BY s.title_count DESC;
```

CTE availability depends on the database version; MySQL supports CTEs in modern releases. Recursive CTEs can model hierarchical data, but ShelfWise's six-table assignment does not require one.

---

## Window functions

Window functions calculate a result across related rows **without collapsing the rows into one row per group**, unlike normal aggregation with `GROUP BY`.

Example: rank books by publication year within each category.

```sql
SELECT
    title,
    category_id,
    pub_year,
    ROW_NUMBER() OVER (
        PARTITION BY category_id
        ORDER BY pub_year DESC, book_id
    ) AS row_num,
    RANK() OVER (
        PARTITION BY category_id
        ORDER BY pub_year DESC
    ) AS year_rank,
    DENSE_RANK() OVER (
        PARTITION BY category_id
        ORDER BY pub_year DESC
    ) AS dense_year_rank
FROM books;
```

- `ROW_NUMBER()` assigns a unique sequence number within the window.
- `RANK()` gives equal values the same rank and leaves gaps after ties.
- `DENSE_RANK()` gives equal values the same rank without gaps.
- `PARTITION BY` divides rows into groups for the calculation.
- `ORDER BY` inside `OVER(...)` defines the window calculation order.

Window functions are useful extra practice, but the mandatory ShelfWise assignment queries can be completed without them.

[[ShelfWise - SQL Practice|ShelfWise schema and workflow examples]]

## Functional dependency checks on sample data

A snapshot can refute an asserted FD using a pair of rows that agree on the determinant and disagree on the dependent attributes. An empty result establishes consistency with the FD in the current data. The business rules establish whether it should hold across all legal instances. The formal definition lives in [[DBMS U03 - Normalization#1. Design goals and functional dependencies|the FD definition]].

### 1. Single-Attribute Determinant Verification

For non-NULL data in `EnrollmentSample(student_id, student_name, course_id, grade, section)`, test whether student_id determines student_name.

```sql
SELECT student_id
FROM enrollment_sample
GROUP BY student_id
HAVING COUNT(DISTINCT student_name) > 1;
```

If student 1 appears as both Asha and Dev, the query returns 1. Several rows for Asha in different courses remain compatible with the rule.

### 2. Composite Determinant Verification

To test whether `(student_id, course_id)` determines the dependent pair `(grade, section)`, first take distinct combinations of determinant and dependent columns. Then count the remaining dependent tuples per determinant.

```sql
SELECT student_id, course_id
FROM (
    SELECT DISTINCT student_id, course_id, grade, section
    FROM enrollment_sample
) AS observed_pairs
GROUP BY student_id, course_id
HAVING COUNT(*) > 1;
```

SQL DISTINCT and GROUP BY group NULLs together for this diagnostic. In this query, a NULL grade with a given section and a non-NULL grade with that section count as distinct observed pairs. Decide whether a missing value is unknown and whether it should be excluded before testing. In the single-column shortcut COUNT(DISTINCT column) ignores NULL. Collations can also change which strings compare as equal.

With sample rows `(1, 'Asha', 10, 84, 'A')`, `(1, 'Dev', 10, NULL, 'A')` and `(2, 'Mira', 10, 75, 'B')`, the first query returns student 1 and the second returns pair (1,10). This is a staging-data example with deliberate violations. Both queries were run on an isolated MySQL 8.4 database.

[MySQL aggregate functions and NULL](https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html)
