---
type: reference
course: DBMS
unit: 2
aliases:
  - Structured Query Language
  - SQL
  - SQL Reference
tags:
  - dbms
  - dbms/sql
---

# 1. What is SQL?

**SQL (Structured Query Language)** is used to define relational database structures, retrieve and modify data, and manage permissions and transactions.

A common workflow is:

```text
Define tables and constraints
          ↓
Insert data
          ↓
Query data
          ↓
Modify data
          ↓
Delete data when appropriate
          ↓
Create views and indexes; manage transactions
```

## 1.1 Characteristics of SQL

1. **Declarative:** You describe what result you want, not the exact algorithm the database must use to find it.

   ```sql
   SELECT title
   FROM books
   WHERE available_copies > 0;
   ```

2. **Set-oriented:** One statement can work on many rows.

   ```sql
   UPDATE members
   SET status = 'suspended'
   WHERE member_id = 12;
   ```

3. **Supports schema definition and data manipulation:** SQL can create tables, insert rows, change rows, and retrieve data.

4. **Supports integrity constraints:** Primary keys, foreign keys, unique constraints, `NOT NULL`, and `CHECK` constraints help keep stored data valid.

5. **Supports concurrent users and applications:** A database system can coordinate multiple clients and transactions.

6. **Supports views, indexes, triggers, and stored procedures:** These provide reusable queries, faster lookups, and database-side behavior.

## 1.2 SQL is not the same as a programming language like JavaScript

In ShelfWise, Express decides which operation the user requested and executes parameterized SQL through `mysql2`. MySQL processes the SQL and returns results. EJS renders those results into HTML.

```text
Browser form → Express route → Joi validation (if used)
                         ↓
                 Business-rule checks
                         ↓
                    MySQL query
                         ↓
                 EJS renders result
```

---

# 2. SQL Command Categories

The academic classification can vary slightly between textbooks. For DBMS exams, use the conventional categories below.

| Category | Purpose | Common commands |
|---|---|---|
| **DDL** | Define or change database structure | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` |
| **DML** | Insert, change, or delete table data | `INSERT`, `UPDATE`, `DELETE` |
| **DQL** | Retrieve data | `SELECT` |
| **DCL** | Manage privileges | `GRANT`, `REVOKE` |
| **TCL** | Manage transactions | `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

Some sources classify `SELECT` as part of DML rather than using a separate DQL category. For an exam, follow your instructor's classification.

```sql
-- DDL
CREATE TABLE demo (
    demo_id INT PRIMARY KEY,
    label VARCHAR(30) NOT NULL
);

-- DML
INSERT INTO demo (demo_id, label) VALUES (1, 'Example');
UPDATE demo SET label = 'Updated' WHERE demo_id = 1;
DELETE FROM demo WHERE demo_id = 1;

-- DQL
SELECT * FROM demo;

-- TCL
START TRANSACTION;
UPDATE demo SET label = 'Temporary' WHERE demo_id = 1;
ROLLBACK;
```

---

# 3. MySQL Data Types

A data type determines the kind of values a column can store. Choose a type based on the meaning of the data, not just the value's appearance.

| Type | Purpose | Example / note |
|---|---|---|
| `TINYINT`, `SMALLINT`, `INT`, `BIGINT` | Whole numbers | IDs and counts; `BIGINT` has a wider range than `INT` |
| `DECIMAL(p,s)` | Exact decimal values | `DECIMAL(10,2)` for currency-like values |
| `FLOAT`, `DOUBLE` | Approximate numeric values | Scientific or measured values where approximation is acceptable |
| `CHAR(n)` | Fixed-length character field | A fixed-width code; values may be space-padded |
| `VARCHAR(n)` | Variable-length text with a maximum length | Titles, names, emails |
| `TEXT` | Longer text | Descriptions; it still has size limits |
| `BINARY(n)`, `VARBINARY(n)` | Binary data | Fixed/variable binary values |
| `BLOB` | Binary large object | Binary content; often better to store files separately and keep a path/reference in the database |
| `DATE` | Calendar date | `2026-10-22` |
| `TIME` | Time of day or time value | `14:30:00` |
| `DATETIME` | Date and time | Stores the stated wall-clock date/time without automatic session-time-zone conversion |
| `TIMESTAMP` | Date and time with MySQL time-zone conversion behavior | MySQL converts between session time zone and UTC on storage/retrieval |
| `YEAR` | Year value | Useful for publication year when the permitted year range is suitable |
| `ENUM` | One value from a predefined list | `ENUM('student','faculty')` |
| `JSON` | JSON data | Structured document values when appropriate |

## 3.1 `CHAR` vs `VARCHAR`

- Use `CHAR(n)` when values are consistently fixed-width.
- Use `VARCHAR(n)` when length varies.
- ISBN is an **identifier**, not a quantity. Do not calculate with it. A 13-digit ISBN can be stored as `CHAR(13)` if the application accepts only 13 numeric digits. If ISBN-10 or printed hyphens must be supported, choose a suitable `VARCHAR` length and validation policy.
- Phone numbers are identifiers too. Store them as text so leading zeros and `+` signs can be preserved.

## 3.2 `INT` vs `BIGINT` vs text identifiers

A signed MySQL `INT` cannot store every 13-digit value. `BIGINT` can store much larger integer values, but use a string type for identifiers such as ISBNs, barcodes, and phone numbers because they are not used for arithmetic and can require leading zeros or symbols.

## 3.3 `NULL` is not zero, empty text, or false

```text
NULL ≠ 0
NULL ≠ ''
NULL ≠ FALSE
```

Use `IS NULL` and `IS NOT NULL` to test for nulls:

```sql
SELECT member_id, name
FROM members
WHERE phone IS NULL;
```

Do not write `phone = NULL`. Comparisons involving `NULL` normally evaluate to unknown rather than true or false.

---
# 4. Tables, Keys, and Constraints

A table stores records in rows and attributes in columns.

## 4.1 Primary key

Uniquely identifies each row and cannot be `NULL`.

```sql
CREATE TABLE example (
    example_id INT AUTO_INCREMENT PRIMARY KEY,
    label VARCHAR(50) NOT NULL
);
```

## 4.2 Foreign key

Connects a column or set of columns to a key in another table, enforcing referential integrity.

```sql
CREATE TABLE category (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(50) NOT NULL,
    category_id INT NOT NULL,
    CONSTRAINT fk_books_category
        FOREIGN KEY (category_id)
        REFERENCES category(category_id)
);
```

Create the referenced table first, then the table that references it.

## 4.3 Common constraints

| Constraint | Purpose |
|---|---|
| `PRIMARY KEY` | Identifies rows uniquely; cannot be `NULL` |
| `FOREIGN KEY` | Requires referenced rows to exist, subject to nullability and constraint rules |
| `UNIQUE` | Prevents duplicate non-null key values; exact NULL behavior is database-specific |
| `NOT NULL` | Requires a value |
| `CHECK` | Requires a condition to be true for a row |
| `DEFAULT` | Supplies a value when an insert omits that column, subject to statement details |

Example using ShelfWise-style inventory:

```sql
CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    isbn CHAR(13) NOT NULL UNIQUE,
    title VARCHAR(50) NOT NULL,
    author VARCHAR(30) NOT NULL,
    publisher VARCHAR(30),
    pub_year YEAR NOT NULL,
    category_id INT NOT NULL,
    total_copies INT NOT NULL DEFAULT 0,
    available_copies INT NOT NULL DEFAULT 0,

    CONSTRAINT fk_books_category
        FOREIGN KEY (category_id)
        REFERENCES category(category_id),

    CONSTRAINT chk_total_copies
        CHECK (total_copies >= 0),

    CONSTRAINT chk_available_copies
        CHECK (
            available_copies >= 0
            AND available_copies <= total_copies
        )
);
```

## 4.4 `CHECK` vs generated column

A `CHECK` constraint **validates** a value; it does not calculate or update the value.

For ShelfWise:

```text
0 <= available_copies <= total_copies
```

Use a `CHECK` constraint to reject invalid values, but the issue/return workflow must update `available_copies` correctly. Do not make `available_copies` a generated column if the application must adjust it as loans are created and returned.

## 4.5 `ENUM` and `CHECK`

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

## 4.6 `schema.sql` vs Joi schema

These are different tools:

- `schema.sql` defines the database's tables, keys, relationships, and persistent constraints.
- Joi validates the shape and format of data arriving at Express.
- Business logic checks database-dependent rules, such as whether a member is suspended or has reached their loan limit.
- Transactions keep related database updates consistent when an operation has several steps.

---

# 5. Basic Queries and Filtering

## 5.1 `SELECT`

```sql
SELECT * FROM books;

SELECT title, author, available_copies
FROM books;
```

Prefer listing the needed columns over `SELECT *` in application queries. It avoids returning unnecessary columns and makes the output contract clearer.

## 5.2 `WHERE`

Filters individual rows.

```sql
SELECT title, author
FROM books
WHERE available_copies > 0;
```

## 5.3 `DISTINCT`

Removes duplicate result rows.

```sql
SELECT DISTINCT category_id
FROM books;
```

## 5.4 `ORDER BY`

```sql
SELECT title, pub_year
FROM books
ORDER BY title ASC;

SELECT title, pub_year
FROM books
ORDER BY pub_year DESC, title ASC;
```

`ASC` is ascending and `DESC` is descending. If you need a deterministic order when values tie, add a secondary column such as the primary key.

## 5.5 `LIMIT` and pagination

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

## 5.6 Comparison and logical operators

| Operator | Meaning |
|---|---|
| `=` | Equal |
| `<>` or `!=` | Not equal |
| `>` / `<` | Greater / less than |
| `>=` / `<=` | Greater/less than or equal |
| `AND` | Both conditions must be true |
| `OR` | At least one condition must be true |
| `NOT` | Negates a condition |

```sql
SELECT *
FROM books
WHERE pub_year >= 2015
  AND available_copies > 0;
```

## 5.7 `BETWEEN`

`BETWEEN` includes both ends of the range.

```sql
SELECT title, pub_year
FROM books
WHERE pub_year BETWEEN 2015 AND 2022;
```

Equivalent to `pub_year >= 2015 AND pub_year <= 2022`.

## 5.8 `IN`

```sql
SELECT title, category_id
FROM books
WHERE category_id IN (1, 3, 5);
```

Equivalent conceptually to matching any of the listed values.

## 5.9 `LIKE`

```sql
SELECT title
FROM books
WHERE title LIKE 'Data%';
```

- `%` matches any sequence of characters, including an empty sequence.
- `_` matches exactly one character.

Examples:

```sql
WHERE title LIKE '%SQL%'; -- contains SQL
WHERE title LIKE 'A%';    -- starts with A
WHERE title LIKE '_++%';  -- begins with one character then ++
```

Case sensitivity can depend on the column collation.

## 5.10 `IS NULL` / `IS NOT NULL`

```sql
SELECT member_id, name
FROM members
WHERE phone IS NULL;

SELECT member_id, name
FROM members
WHERE phone IS NOT NULL;
```

## 5.11 `COALESCE`

Returns the first non-`NULL` expression.

```sql
SELECT
    name,
    COALESCE(phone, 'Phone unavailable') AS phone_display
FROM members;
```

It changes the displayed result, not the stored phone value.

## 5.12 Operator precedence

A simplified exam-oriented order is:

1. Arithmetic operators
2. Comparison operators/conditions
3. `NOT`
4. `AND`
5. `OR`

Example:

```sql
WHERE status = 'active' OR member_type = 'faculty' AND join_date >= '2025-01-01'
```

is interpreted conceptually as:

```sql
WHERE status = 'active'
   OR (member_type = 'faculty' AND join_date >= '2025-01-01');
```

Use parentheses whenever the intended grouping might be unclear:

```sql
WHERE (status = 'active' OR member_type = 'faculty')
  AND join_date >= '2025-01-01';
```

---

# 6. `INSERT`, `UPDATE`, and `DELETE`

## 6.1 `INSERT`

Specify the column names instead of relying on table column order.

```sql
INSERT INTO category (category_name)
VALUES ('Data Science');
```

Insert multiple rows:

```sql
INSERT INTO category (category_name)
VALUES
    ('Literature'),
    ('Cybersecurity'),
    ('Mathematics');
```

## 6.2 `UPDATE`

```sql
UPDATE books
SET publisher = 'Pearson'
WHERE book_id = 5;
```

Without a `WHERE` clause, an `UPDATE` affects every row. That is valid syntax, not a typo the database will save you from.

## 6.3 `DELETE`

```sql
DELETE FROM books
WHERE book_id = 30;
```

Foreign keys may prevent deleting a book with issue history. For a library system, retaining historical records is generally more important than physically deleting a referenced book. Consider deactivation if required by the project scope.

## 6.4 `DELETE` vs `TRUNCATE` vs `DROP`

| Command | Effect | Structure remains? |
|---|---|---|
| `DELETE FROM table WHERE ...` | Deletes selected rows | Yes |
| `TRUNCATE TABLE table` | Removes all rows | Yes |
| `DROP TABLE table` | Removes the table itself | No |

`TRUNCATE` and `DROP` are DDL operations in MySQL and can have different transaction/foreign-key behavior from `DELETE`. Never run them casually against a database you need to keep.

---

# 7. Joins

A join combines related rows across tables. A foreign key explains the relationship, but SQL still requires an explicit `JOIN ... ON` condition.

## 7.1 `INNER JOIN`

Returns matching rows from both sides.

```sql
SELECT
    b.title,
    b.author,
    c.category_name
FROM books AS b
INNER JOIN category AS c
    ON b.category_id = c.category_id;
```

## 7.2 Join three or more tables

The `issue` table connects books, members, and staff.

```sql
SELECT
    i.issue_id,
    b.title,
    m.name AS member_name,
    s.name AS staff_name,
    i.issue_date,
    i.due_date,
    i.return_date
FROM issue AS i
INNER JOIN books AS b
    ON i.book_id = b.book_id
INNER JOIN members AS m
    ON i.member_id = m.member_id
INNER JOIN staff AS s
    ON i.staff_id = s.staff_id;
```

## 7.3 `LEFT JOIN`

Returns every row from the left table and matching rows from the right. When there is no match, right-side columns are `NULL`.

Find books that have never been issued:

```sql
SELECT b.book_id, b.title
FROM books AS b
LEFT JOIN issue AS i
    ON i.book_id = b.book_id
WHERE i.issue_id IS NULL;
```

## 7.4 `RIGHT JOIN`

Returns every row from the right table and matching rows from the left. It is valid SQL, but many developers prefer rewriting it as a `LEFT JOIN` by swapping the table order for readability.

## 7.5 `CROSS JOIN`

Returns the Cartesian product of the two inputs. If one table has 4 rows and another has 3, the result has 12 combinations.

```sql
SELECT b.title, c.category_name
FROM books AS b
CROSS JOIN category AS c;
```

This generally is not the join you want for matching books to their actual categories.

## 7.6 Self join

A table can join to itself when rows reference other rows in the same table, such as employees and managers. ShelfWise does not currently have a self-referencing relationship in its listed schema, but the pattern is:

```sql
SELECT e.name, manager.name AS manager_name
FROM employee AS e
LEFT JOIN employee AS manager
    ON e.manager_id = manager.employee_id;
```

## 7.7 `FULL OUTER JOIN` in MySQL

MySQL does **not** provide a direct `FULL OUTER JOIN` keyword. A common emulation combines a left join with the unmatched rows from the right side:

```sql
SELECT a.id, a.value, b.value AS other_value
FROM table_a AS a
LEFT JOIN table_b AS b ON b.id = a.id

UNION ALL

SELECT b.id, NULL AS value, b.value AS other_value
FROM table_b AS b
LEFT JOIN table_a AS a ON a.id = b.id
WHERE a.id IS NULL;
```

Adapt the column names and types to the actual tables. This is one reason the PostgreSQL join examples in the supplied practice file cannot be copied directly into MySQL.

## 7.8 Common join mistake: filtering a `LEFT JOIN`

This query removes rows with no matching fine because the `WHERE` clause rejects the `NULL` fine status:

```sql
SELECT m.name, f.amount
FROM members AS m
LEFT JOIN issue AS i ON i.member_id = m.member_id
LEFT JOIN fine AS f ON f.issue_id = i.issue_id
WHERE f.paid_status = 'unpaid';
```

That may be correct if you only want members with unpaid fines, but it no longer preserves all members. Think carefully about whether a condition belongs in the `ON` clause or `WHERE` clause.

---

# 8. Aggregate Functions, `GROUP BY`, and `HAVING`

Aggregate functions calculate one value from a group of rows.

| Function | Purpose |
|---|---|
| `COUNT(*)` | Counts result rows |
| `COUNT(column)` | Counts non-`NULL` values in a column |
| `SUM(column)` | Sums values |
| `AVG(column)` | Average of non-`NULL` values |
| `MIN(column)` | Minimum value |
| `MAX(column)` | Maximum value |

## 8.1 Basic aggregates

```sql
SELECT COUNT(*) AS title_count
FROM books;

SELECT SUM(total_copies) AS physical_copy_count
FROM books;

SELECT AVG(pub_year) AS average_publication_year
FROM books;
```

`COUNT(*)` counts rows; `SUM(total_copies)` counts physical copies. Those are different measures.

## 8.2 `GROUP BY`

Count titles in each category:

```sql
SELECT
    c.category_id,
    c.category_name,
    COUNT(b.book_id) AS title_count
FROM category AS c
LEFT JOIN books AS b
    ON b.category_id = c.category_id
GROUP BY c.category_id, c.category_name
ORDER BY c.category_name;
```

Why `COUNT(b.book_id)` rather than `COUNT(*)`? With a left join, a category with no books still contributes one preserved result row; `COUNT(*)` would count it as 1. `COUNT(b.book_id)` correctly counts zero matching books.

## 8.3 `HAVING`

`WHERE` filters individual rows; `HAVING` filters groups after grouping.

Find members with at least two active loans:

```sql
SELECT
    m.member_id,
    m.name,
    COUNT(i.issue_id) AS active_loans
FROM members AS m
JOIN issue AS i
    ON i.member_id = m.member_id
WHERE i.return_date IS NULL
GROUP BY m.member_id, m.name
HAVING COUNT(i.issue_id) >= 2;
```

Use `WHERE` for a row-level condition such as `return_date IS NULL`, and `HAVING` for an aggregate condition such as `COUNT(...) >= 2`.

## 8.4 Conditional aggregates

```sql
SELECT
    SUM(CASE WHEN paid_status = 'paid' THEN amount ELSE 0 END) AS paid_amount,
    SUM(CASE WHEN paid_status = 'unpaid' THEN amount ELSE 0 END) AS unpaid_amount
FROM fine;
```

## 8.5 Conceptual processing order

A useful logical model for a `SELECT` query is:

```text
FROM / JOIN
    ↓
WHERE
    ↓
GROUP BY
    ↓
HAVING
    ↓
SELECT
    ↓
ORDER BY
    ↓
LIMIT / OFFSET
```

This is a learning model, not a guarantee that the DBMS physically executes each step in that exact order; the optimizer may choose a different execution plan.

---

# 9. Subqueries, `EXISTS`, `ANY`, and `ALL`

A **subquery** is a query nested inside another statement.

## 9.1 Scalar subquery

Find books whose publication year is after the average publication year:

```sql
SELECT title, pub_year
FROM books
WHERE pub_year > (SELECT AVG(pub_year) FROM books);
```

The inner query is expected to produce a single value.

## 9.2 Multi-row subquery with `IN`

Find members who have at least one returned issue:

```sql
SELECT m.member_id, m.name
FROM members AS m
WHERE m.member_id IN (
    SELECT i.member_id
    FROM issue AS i
    WHERE i.return_date IS NOT NULL
);
```

## 9.3 `EXISTS`

Find members who have at least one issue record:

```sql
SELECT m.member_id, m.name
FROM members AS m
WHERE EXISTS (
    SELECT 1
    FROM issue AS i
    WHERE i.member_id = m.member_id
);
```

The subquery is correlated because it refers to `m.member_id` from the outer query.

## 9.4 `NOT EXISTS`

Find books that have never been issued:

```sql
SELECT b.book_id, b.title
FROM books AS b
WHERE NOT EXISTS (
    SELECT 1
    FROM issue AS i
    WHERE i.book_id = b.book_id
);
```

`NOT EXISTS` is usually a clear way to express an anti-match. Be careful with `NOT IN` if the subquery might return `NULL`, because SQL's null logic can make the results surprising.

## 9.5 `ANY` and `ALL`

- `> ANY (subquery)` is true if the comparison succeeds against at least one returned value.
- `> ALL (subquery)` is true if the comparison succeeds against every returned value.

Example:

```sql
SELECT title, pub_year
FROM books
WHERE pub_year > ANY (
    SELECT pub_year
    FROM books
    WHERE category_id = 3
);
```

Read the comparison literally. `ANY` does not mean “compare to the average”; it means “succeeds for at least one value.”

---

# 10. Derived Tables and Common Table Expressions (CTEs)

## 10.1 Derived table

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

## 10.2 Common Table Expression (`WITH`)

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

# 11. Window Functions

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

---

# 12. Set Operations

Set operators combine rows from separate query results. Corresponding query blocks must return compatible columns.

## 12.1 `UNION` and `UNION ALL`

```sql
SELECT name AS display_name, 'staff' AS record_type FROM staff
UNION
SELECT name AS display_name, 'member' AS record_type FROM members;
```

- `UNION` removes duplicate result rows.
- `UNION ALL` preserves duplicates and often avoids the duplicate-elimination work.
- Both queries should return the same number of columns in compatible data types.

## 12.2 `INTERSECT` and `EXCEPT`

Modern MySQL releases support `INTERSECT` and `EXCEPT` (MySQL 8.0.31 and later). `MINUS` is Oracle syntax, not the MySQL spelling.

```sql
-- IDs present in both result sets
SELECT member_id FROM members WHERE status = 'active'
INTERSECT
SELECT member_id FROM issue;

-- Books never present in issue records
SELECT book_id FROM books
EXCEPT
SELECT book_id FROM issue;
```

For broad compatibility or to express relationships clearly, `EXISTS`, `NOT EXISTS`, and joins are often useful alternatives.

---

# 13. Date and Time Functions in MySQL

These functions are especially useful for ShelfWise's loan periods and fines.

| Function | Purpose | Example |
|---|---|---|
| `CURDATE()` | Current date | `SELECT CURDATE();` |
| `NOW()` | Current date and time | `SELECT NOW();` |
| `DATE(expr)` | Extract date part | `SELECT DATE(NOW());` |
| `YEAR(date)` | Year part | `SELECT YEAR(issue_date) FROM issue;` |
| `MONTH(date)` | Month number | `SELECT MONTH(issue_date) FROM issue;` |
| `DATEDIFF(date1,date2)` | Difference in days: date1 minus date2 | `DATEDIFF(CURDATE(), due_date)` |
| `DATE_ADD(date, INTERVAL n DAY)` | Add interval | `DATE_ADD(issue_date, INTERVAL 14 DAY)` |
| `DATE_SUB(date, INTERVAL n DAY)` | Subtract interval | `DATE_SUB(CURDATE(), INTERVAL 7 DAY)` |
| `TIMESTAMPDIFF(unit,a,b)` | Difference in requested unit | `TIMESTAMPDIFF(DAY, issue_date, due_date)` |
| `DATE_FORMAT(date, format)` | Format a date for display | `DATE_FORMAT(issue_date, '%d-%m-%Y')` |

## 13.1 Calculate due dates

A 14-day loan due date:

```sql
SELECT
    issue_date,
    DATE_ADD(issue_date, INTERVAL 14 DAY) AS calculated_due_date
FROM issue;
```

For new ShelfWise issue records, calculate due dates server-side or in the relevant transaction rather than trusting a due date supplied by the browser.

## 13.2 Calculate overdue days

For active issues only:

```sql
SELECT
    issue_id,
    due_date,
    GREATEST(DATEDIFF(CURDATE(), due_date), 0) AS days_overdue
FROM issue
WHERE return_date IS NULL
  AND due_date < CURDATE();
```

`DATEDIFF(CURDATE(), due_date)` means current date minus due date in days. `GREATEST(..., 0)` prevents negative days from appearing in a general lateness display.

## 13.3 Calculate a fine on return

Assignment rule: ₹2 per day after the due date.

```sql
SELECT
    issue_id,
    GREATEST(DATEDIFF(return_date, due_date), 0) AS days_late,
    GREATEST(DATEDIFF(return_date, due_date), 0) * 2 AS fine_amount
FROM issue
WHERE return_date IS NOT NULL;
```

Example: due date `2026-10-10`, return date `2026-10-15` → 5 days late → ₹10.

**Do not** create a fine for an on-time return. For a current active overdue loan, a UI can show an *estimated current fine*, but your assignment says the fine row is created on return.

---

# 14. Views

A view is a named query presented as a logical table. A normal view does not keep an independent copy of the source data; it reads from its underlying tables when queried.

## 14.1 Create a view

```sql
CREATE OR REPLACE VIEW v_issued_books AS
SELECT
    i.issue_id,
    b.title,
    m.name AS member_name,
    s.name AS staff_name,
    i.issue_date,
    i.due_date
FROM issue AS i
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
JOIN staff AS s ON s.staff_id = i.staff_id
WHERE i.return_date IS NULL;
```

## 14.2 Overdue-books view

```sql
CREATE OR REPLACE VIEW v_overdue_books AS
SELECT
    i.issue_id,
    b.title,
    m.name AS member_name,
    i.issue_date,
    i.due_date,
    DATEDIFF(CURDATE(), i.due_date) AS days_overdue
FROM issue AS i
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
WHERE i.return_date IS NULL
  AND i.due_date < CURDATE();
```

Check views:

```sql
SELECT * FROM v_issued_books;
SELECT * FROM v_overdue_books;
SHOW CREATE VIEW v_overdue_books;
```

MySQL supports `CREATE OR REPLACE VIEW` to create a view or replace its definition. Verify that column names match the current schema; a view referencing a column called `category` will fail if the real column is `category_name`.

---

# 15. Indexes

An index is a database structure that can speed up lookups and joins on selected columns. Indexes use extra storage and increase the work required for inserts, updates, and deletes. More indexes are not automatically better.

```sql
CREATE INDEX idx_issue_member_return
ON issue(member_id, return_date);
```

A composite index's column order matters. Choose indexes based on actual query patterns. For example, an active-loan lookup may filter on `member_id` and `return_date`.

Use `EXPLAIN` to inspect how MySQL plans a query:

```sql
EXPLAIN
SELECT issue_id, due_date
FROM issue
WHERE member_id = 1
  AND return_date IS NULL;
```

Do not add every conceivable index to a small student project. Start with primary/unique keys, foreign-key requirements, and measured or clearly important search patterns.

---

# 16. Transactions and Data Integrity

A transaction groups operations so they can be committed together or rolled back when one fails.

ACID means:

- **Atomicity:** all steps succeed together, or the transaction rolls back.
- **Consistency:** constraints and application invariants remain valid.
- **Isolation:** concurrent transactions are managed according to the isolation level.
- **Durability:** committed changes persist.

## 16.1 Generic transaction flow

```sql
START TRANSACTION;

-- related reads and writes

COMMIT;
-- or ROLLBACK; when an operation fails
```

Use a transactional storage engine such as InnoDB for tables involved in multi-step application operations.

## 16.2 ShelfWise issuance needs a transaction

Issuing a book requires more than one SQL statement:

1. Verify the member exists and is active.
2. Check the member's active loan limit.
3. Lock or otherwise safely validate the book's availability.
4. Decrement available copies.
5. Insert the issue row.
6. Commit all changes together.

If the insert fails after decrementing inventory, roll back the decrement too. Concurrent requests must not both issue the last available copy. Use appropriate row locks and/or a conditional update inside a transaction.

A safe conditional update pattern is:

```sql
UPDATE books
SET available_copies = available_copies - 1
WHERE book_id = ?
  AND available_copies > 0;
```

The application must inspect the affected-row count. Zero affected rows means no copy was decremented. This conditional update alone does not enforce the member's borrowing limit; that requires additional transactional logic.

## 16.3 Return workflow needs a transaction too

1. Lock the issue row and confirm it has not already been returned.
2. Record the return date.
3. Increment available copies.
4. If late, insert exactly one unpaid fine.
5. Commit.

Reject duplicate returns, otherwise available copies could be incremented twice.

---

# 17. Prepared Statements in ShelfWise (`mysql2`)

Queries that contain user input must use parameterized statements.

## 17.1 Correct

```js
const [rows] = await db.query(
  'SELECT * FROM books WHERE book_id = ?',
  [bookId]
);
```

## 17.2 Incorrect

```js
// Do not construct SQL by concatenating raw input.
const sql = `SELECT * FROM books WHERE book_id = ${req.params.book_id}`;
```

Placeholders are for data values, not arbitrary SQL identifiers such as column names or sort directions. For dynamic sorting, choose from a hardcoded allowlist.

## 17.3 Separate request validation from database rules

- Joi can confirm an input has the right shape (e.g. ISBN contains 13 digits).
- A database lookup can confirm the submitted category exists.
- A unique constraint prevents duplicate ISBN values even if two requests race.
- A transaction protects multi-step issue/return operations.

Each layer solves a different problem.

---

# 18. Stored Procedures, Triggers, and Cursors in MySQL

Your original notes contain Oracle PL/SQL examples. The concepts are similar, but the syntax is not interchangeable. MySQL stored routines use different syntax and delimiter handling.

## 18.1 Stored procedure

A procedure is explicitly called.

```sql
DELIMITER //

CREATE PROCEDURE get_overdue_books()
BEGIN
    SELECT
        i.issue_id,
        b.title,
        m.name AS member_name,
        DATEDIFF(CURDATE(), i.due_date) AS days_overdue
    FROM issue AS i
    JOIN books AS b ON b.book_id = i.book_id
    JOIN members AS m ON m.member_id = i.member_id
    WHERE i.return_date IS NULL
      AND i.due_date < CURDATE();
END//

DELIMITER ;
```

Call it:

```sql
CALL get_overdue_books();
```

The `DELIMITER` command is a client instruction that lets you define a routine containing semicolons. It is not part of SQL sent as an ordinary application query. Run the routine definition in the MySQL client or a tool that handles delimiters.

## 18.2 Trigger

A trigger runs automatically when a specified table event occurs, such as `INSERT`, `UPDATE`, or `DELETE`.

Conceptual difference:

```text
Procedure → explicitly called
Trigger   → automatically fired by an event
```

A trigger example for an audit table:

```sql
CREATE TABLE book_audit (
    audit_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    book_id INT NOT NULL,
    action_type VARCHAR(20) NOT NULL,
    action_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

```sql
DELIMITER //

CREATE TRIGGER trg_books_after_insert
AFTER INSERT ON books
FOR EACH ROW
BEGIN
    INSERT INTO book_audit (book_id, action_type)
    VALUES (NEW.book_id, 'INSERT');
END//

DELIMITER ;
```

`NEW.column_name` references a new row in row-level triggers; `OLD.column_name` references the previous row where available.

**ShelfWise caution:** Do not add inventory-changing triggers if your application service already adjusts the copy count. Having both can decrement or increment stock twice. The responsibility must be unambiguous.

## 18.3 Cursor

A cursor is used inside a stored program to fetch query result rows one at a time. Cursors are more procedural than normal set-based SQL and are often unnecessary for routine queries.

Conceptual lifecycle:

```text
DECLARE → OPEN → FETCH repeatedly → CLOSE
```

MySQL cursors are declared within stored-program blocks, and declaration order matters: local variables and conditions are declared before cursors, and handlers after cursors. A MySQL cursor is not the same thing as an Oracle PL/SQL cursor example; use MySQL's stored-program syntax if your course requires a practical cursor demonstration.

---
# 20. ShelfWise Practice Queries

Run these against the ShelfWise database after importing the schema and sample data. They assume the current names `books`, `category`, `members`, `staff`, `issue`, and `fine` and columns discussed in the project.

## Practice prompts

Try writing the query before opening the solutions.

- [x] **Q1:** List all book titles, authors, and available copies. ✅ 2026-10-22
- [ ] **Q2:** Find books with zero available copies.
- [ ] **Q3:** Display every book with its category name.
- [ ] **Q4:** List active loans with book title and member name.
- [ ] **Q5:** List active overdue loans and calculate days overdue.
- [ ] **Q6:** Count book titles in each category, including categories with zero books.
- [ ] **Q7:** Find members who currently have two or more active loans.
- [ ] **Q8:** Find books that have never been issued.
- [ ] **Q9:** Show each member's number of active loans, including members with zero active loans.
- [ ] **Q10:** Calculate the total amount of paid fines.
- [ ] **Q11:** Calculate the unpaid fine amount.
- [ ] **Q12:** Show fine details with the book and member associated with each fine.
- [ ] **Q13:** List issue history with staff name, member name, and book title.
- [ ] **Q14:** Find active members who have never borrowed a book.
- [ ] **Q15:** Show returned late loans and calculate the correct fine at ₹2 per late day.
- [ ] **Q16:** Find categories with at least three book titles.
- [ ] **Q17:** Find the most recently published book(s).
- [ ] **Q18:** Search for books whose title contains `SQL`.
- [ ] **Q19:** Show the number of active loans per staff member.
- [ ] **Q20:** List active loans due in the next seven days.
- [ ] **Q21:** Show categories with their total number of physical copies.
- [ ] **Q22:** Find members with an unpaid fine.
- [ ] **Q23:** Find books where total copies are greater than currently available copies.
- [ ] **Q24:** Produce a grouped summary of Paid vs Unpaid fine records.
- [ ] **Q25:** Create a CTE that calculates the total title count per category and list categories from most titles to fewest.

## Solutions

### Q1. List books

```sql
SELECT title, author, available_copies
FROM books
ORDER BY title;
```

### Q2. No available copies

```sql
SELECT book_id, title, total_copies, available_copies
FROM books
WHERE available_copies = 0;
```

### Q3. Books with category names

```sql
SELECT b.book_id, b.title, b.author, c.category_name
FROM books AS b
JOIN category AS c ON c.category_id = b.category_id;
```

### Q4. Active loans with member and book

```sql
SELECT i.issue_id, b.title, m.name AS member_name,
       i.issue_date, i.due_date
FROM issue AS i
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
WHERE i.return_date IS NULL;
```

### Q5. Active overdue loans

```sql
SELECT i.issue_id, b.title, m.name AS member_name,
       i.due_date, DATEDIFF(CURDATE(), i.due_date) AS days_overdue
FROM issue AS i
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
WHERE i.return_date IS NULL
  AND i.due_date < CURDATE()
ORDER BY days_overdue DESC;
```

### Q6. Count titles per category, including empty categories

```sql
SELECT c.category_id, c.category_name,
       COUNT(b.book_id) AS title_count
FROM category AS c
LEFT JOIN books AS b ON b.category_id = c.category_id
GROUP BY c.category_id, c.category_name
ORDER BY c.category_name;
```

### Q7. Members holding at least two active loans

```sql
SELECT m.member_id, m.name, COUNT(i.issue_id) AS active_loans
FROM members AS m
JOIN issue AS i ON i.member_id = m.member_id
WHERE i.return_date IS NULL
GROUP BY m.member_id, m.name
HAVING COUNT(i.issue_id) >= 2;
```

### Q8. Books never issued

```sql
SELECT b.book_id, b.title
FROM books AS b
WHERE NOT EXISTS (
    SELECT 1
    FROM issue AS i
    WHERE i.book_id = b.book_id
);
```

### Q9. Every member and their active-loan count

```sql
SELECT m.member_id, m.name,
       COUNT(i.issue_id) AS active_loans
FROM members AS m
LEFT JOIN issue AS i
    ON i.member_id = m.member_id
   AND i.return_date IS NULL
GROUP BY m.member_id, m.name
ORDER BY m.name;
```

The active-loan condition is in the `ON` clause to preserve members with no active loans.

### Q10. Total paid fines

```sql
SELECT COALESCE(SUM(amount), 0) AS total_paid_fines
FROM fine
WHERE paid_status = 'paid';
```

### Q11. Total unpaid fines

```sql
SELECT COALESCE(SUM(amount), 0) AS total_unpaid_fines
FROM fine
WHERE paid_status = 'unpaid';
```

### Q12. Fine details with associated book and member

```sql
SELECT f.fine_id, f.amount, f.paid_status, f.paid_date,
       b.title, m.name AS member_name
FROM fine AS f
JOIN issue AS i ON i.issue_id = f.issue_id
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
ORDER BY f.fine_id;
```

### Q13. Issue history with staff, member, and book

```sql
SELECT i.issue_id, b.title, m.name AS member_name,
       s.name AS staff_name, i.issue_date, i.due_date, i.return_date
FROM issue AS i
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
JOIN staff AS s ON s.staff_id = i.staff_id
ORDER BY i.issue_date DESC;
```

### Q14. Active members who have never borrowed a book

```sql
SELECT m.member_id, m.name
FROM members AS m
WHERE m.status = 'active'
  AND NOT EXISTS (
      SELECT 1
      FROM issue AS i
      WHERE i.member_id = m.member_id
  );
```

### Q15. Late returned loans and calculated fine

```sql
SELECT i.issue_id, b.title, m.name AS member_name,
       i.due_date, i.return_date,
       GREATEST(DATEDIFF(i.return_date, i.due_date), 0) AS days_late,
       GREATEST(DATEDIFF(i.return_date, i.due_date), 0) * 2 AS calculated_fine
FROM issue AS i
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
WHERE i.return_date IS NOT NULL
  AND i.return_date > i.due_date;
```

### Q16. Categories with at least three titles

```sql
SELECT c.category_name, COUNT(b.book_id) AS title_count
FROM category AS c
JOIN books AS b ON b.category_id = c.category_id
GROUP BY c.category_id, c.category_name
HAVING COUNT(b.book_id) >= 3;
```

### Q17. Most recently published book(s)

```sql
SELECT book_id, title, author, pub_year
FROM books
WHERE pub_year = (SELECT MAX(pub_year) FROM books);
```

### Q18. Titles containing `SQL`

```sql
SELECT book_id, title
FROM books
WHERE title LIKE '%SQL%';
```

### Q19. Active-loan count per staff member

```sql
SELECT s.staff_id, s.name,
       COUNT(i.issue_id) AS active_loans
FROM staff AS s
LEFT JOIN issue AS i
    ON i.staff_id = s.staff_id
   AND i.return_date IS NULL
GROUP BY s.staff_id, s.name
ORDER BY active_loans DESC, s.name;
```

### Q20. Active loans due in the next seven days

```sql
SELECT i.issue_id, b.title, m.name AS member_name, i.due_date
FROM issue AS i
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
WHERE i.return_date IS NULL
  AND i.due_date BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL 7 DAY)
ORDER BY i.due_date;
```

### Q21. Total physical copies by category

```sql
SELECT c.category_name,
       COALESCE(SUM(b.total_copies), 0) AS total_copies,
       COALESCE(SUM(b.available_copies), 0) AS available_copies
FROM category AS c
LEFT JOIN books AS b ON b.category_id = c.category_id
GROUP BY c.category_id, c.category_name
ORDER BY c.category_name;
```

### Q22. Members with an unpaid fine

```sql
SELECT DISTINCT m.member_id, m.name
FROM members AS m
JOIN issue AS i ON i.member_id = m.member_id
JOIN fine AS f ON f.issue_id = i.issue_id
WHERE f.paid_status = 'unpaid';
```

### Q23. Books with copies currently on loan

```sql
SELECT book_id, title, total_copies, available_copies,
       total_copies - available_copies AS unavailable_copies
FROM books
WHERE total_copies > available_copies;
```

This assumes the stored inventory counts are consistent with the issue/return workflow. It shows the difference between total copies and available copies; that difference should be reconciled against active issue records during testing.

### Q24. Fine totals grouped by payment status

```sql
SELECT paid_status,
       COUNT(*) AS fine_count,
       SUM(amount) AS fine_amount
FROM fine
GROUP BY paid_status;
```

### Q25. CTE summary of title count per category

```sql
WITH category_stats AS (
    SELECT category_id, COUNT(*) AS title_count
    FROM books
    GROUP BY category_id
)
SELECT c.category_name, COALESCE(cs.title_count, 0) AS title_count
FROM category AS c
LEFT JOIN category_stats AS cs ON cs.category_id = c.category_id
ORDER BY title_count DESC, c.category_name;
```

---

# 21. Extra Practice: Think Before You Query

For each problem, identify the tables, keys, filters, joins, and aggregate level before writing SQL.

- [ ] Explain why `COUNT(i.issue_id)` is safer than `COUNT(*)` for a left join that needs to include members with zero loans.
- [ ] Explain why `HAVING COUNT(*) >= 2` cannot simply replace `WHERE i.return_date IS NULL` in the active-loan query.
- [ ] Explain why `NOT EXISTS` is a clear option for finding books never issued.
- [ ] Explain why `available_copies` must not be accepted directly from the browser during an issue request.
- [ ] Explain how two simultaneous requests might try to issue the final copy and how a transaction plus conditional update/locking helps.
- [ ] Explain why returning a book twice must be prevented.
- [ ] Explain why the fine for an active overdue loan is an estimate while the fine row is created on return, according to the assignment.
- [ ] Explain what makes an index useful and why a composite index's column order matters.
- [ ] Explain the difference between a view and a table.
- [ ] Explain the difference between a SQL schema and a Joi validation schema.

---

# 22. Quick Revision Sheet

## `WHERE` vs `HAVING`

- `WHERE`: filters rows before grouping.
- `HAVING`: filters groups after `GROUP BY`.

## `INNER JOIN` vs `LEFT JOIN`

- `INNER JOIN`: only matching rows.
- `LEFT JOIN`: every left row, with right-side `NULL`s for unmatched rows.

## `UNION` vs `JOIN`

- `UNION`: stacks compatible result rows vertically.
- `JOIN`: combines related columns across tables.

## `COUNT(*)` vs `COUNT(column)`

- `COUNT(*)`: counts rows.
- `COUNT(column)`: counts rows where that column is not `NULL`.

## `DELETE` vs `TRUNCATE` vs `DROP`

- `DELETE`: removes rows, optionally selected using `WHERE`.
- `TRUNCATE`: removes all rows but preserves the table structure.
- `DROP`: removes the table object.

## View vs index

- **View:** a named query exposed like a logical table.
- **Index:** a lookup structure that may speed up queries and adds storage/write overhead.

## Procedure vs trigger vs cursor

- **Procedure:** explicitly called stored program.
- **Trigger:** automatically fired by a configured event.
- **Cursor:** fetches a result set row by row inside a stored program.

## ShelfWise invariant

```text
0 <= available_copies <= total_copies
```

Every successful issue decreases available copies by one; every successful return increases it by one. The relevant issue/return record and inventory update must be committed or rolled back together.

---

# 23. Official Reference Links

Use your class notes first for exam-specific terminology, and consult the database manual for exact MySQL syntax.

- [MySQL 9.7 Reference Manual](https://dev.mysql.com/doc/refman/9.7/en/)
- [MySQL Date and Time Types](https://dev.mysql.com/doc/refman/9.7/en/date-and-time-types.html)
- [MySQL Set Operations: UNION, INTERSECT, EXCEPT](https://dev.mysql.com/doc/refman/9.7/en/set-operations.html)
- [MySQL Views](https://dev.mysql.com/doc/refman/9.7/en/views.html)
- [MySQL Transactions](https://dev.mysql.com/doc/refman/9.7/en/commit.html)

---

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS U02 - Relational Model and SQL|DBMS Unit 2 - Relational Data Model, Relational Languages & SQL]]
- [[DBMS - SQL Joins|SQL Joins (Quick Reference)]]
- [[DBMS - Database Indexing|Database Indexing]]
- [[DBMS - Transaction Processing Concepts|Transaction Processing Concepts (ACID & Transactions)]]
- [[DBMS U03 - Normalization|DBMS Unit 3 - Normalization]]
