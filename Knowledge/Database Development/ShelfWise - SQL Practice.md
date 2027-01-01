---
type: practice
domain: databases
tags:
  - databases
  - sql
---

# ShelfWise SQL practice

Start with [[#ShelfWise Practice Queries|the 25 query exercises]] and [[#Extra Practice: Think Before You Query|the 10 follow-up checks]]. Use [[DBMS U02 - Relational Model and SQL|the academic SQL reference]] for fundamentals or [[MySQL|the MySQL reference]] for platform-specific query patterns.

## ShelfWise Practice Queries

Run these against the ShelfWise database after importing the schema and sample data. They assume the current names `books`, `category`, `members`, `staff`, `issue`, and `fine` and columns discussed in the project. The solutions were checked on a disposable MySQL 8.4 fixture with synthetic ShelfWise rows.

### Practice prompts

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

### Solutions

#### Q1. List books

```sql
SELECT title, author, available_copies
FROM books
ORDER BY title;
```

#### Q2. No available copies

```sql
SELECT book_id, title, total_copies, available_copies
FROM books
WHERE available_copies = 0;
```

#### Q3. Books with category names

```sql
SELECT b.book_id, b.title, b.author, c.category_name
FROM books AS b
LEFT JOIN category AS c ON c.category_id = b.category_id;
```

#### Q4. Active loans with member and book

```sql
SELECT i.issue_id, b.title, m.name AS member_name,
       i.issue_date, i.due_date
FROM issue AS i
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
WHERE i.return_date IS NULL;
```

#### Q5. Active overdue loans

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

#### Q6. Count titles per category, including empty categories

```sql
SELECT c.category_id, c.category_name,
       COUNT(b.book_id) AS title_count
FROM category AS c
LEFT JOIN books AS b ON b.category_id = c.category_id
GROUP BY c.category_id, c.category_name
ORDER BY c.category_name;
```

#### Q7. Members holding at least two active loans

```sql
SELECT m.member_id, m.name, COUNT(i.issue_id) AS active_loans
FROM members AS m
JOIN issue AS i ON i.member_id = m.member_id
WHERE i.return_date IS NULL
GROUP BY m.member_id, m.name
HAVING COUNT(i.issue_id) >= 2;
```

#### Q8. Books never issued

```sql
SELECT b.book_id, b.title
FROM books AS b
WHERE NOT EXISTS (
    SELECT 1
    FROM issue AS i
    WHERE i.book_id = b.book_id
);
```

#### Q9. Every member and their active-loan count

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

#### Q10. Total paid fines

```sql
SELECT COALESCE(SUM(amount), 0) AS total_paid_fines
FROM fine
WHERE paid_status = 'paid';
```

#### Q11. Total unpaid fines

```sql
SELECT COALESCE(SUM(amount), 0) AS total_unpaid_fines
FROM fine
WHERE paid_status = 'unpaid';
```

#### Q12. Fine details with associated book and member

```sql
SELECT f.fine_id, f.amount, f.paid_status, f.paid_date,
       b.title, m.name AS member_name
FROM fine AS f
JOIN issue AS i ON i.issue_id = f.issue_id
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
ORDER BY f.fine_id;
```

#### Q13. Issue history with staff, member, and book

```sql
SELECT i.issue_id, b.title, m.name AS member_name,
       s.name AS staff_name, i.issue_date, i.due_date, i.return_date
FROM issue AS i
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
JOIN staff AS s ON s.staff_id = i.staff_id
ORDER BY i.issue_date DESC;
```

#### Q14. Active members who have never borrowed a book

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

#### Q15. Late returned loans and calculated fine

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

#### Q16. Categories with at least three titles

```sql
SELECT c.category_name, COUNT(b.book_id) AS title_count
FROM category AS c
JOIN books AS b ON b.category_id = c.category_id
GROUP BY c.category_id, c.category_name
HAVING COUNT(b.book_id) >= 3;
```

#### Q17. Most recently published book(s)

```sql
SELECT book_id, title, author, pub_year
FROM books
WHERE pub_year = (SELECT MAX(pub_year) FROM books);
```

#### Q18. Titles containing `SQL`

```sql
SELECT book_id, title
FROM books
WHERE title LIKE '%SQL%';
```

#### Q19. Active-loan count per staff member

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

#### Q20. Active loans due in the next seven days

```sql
SELECT i.issue_id, b.title, m.name AS member_name, i.due_date
FROM issue AS i
JOIN books AS b ON b.book_id = i.book_id
JOIN members AS m ON m.member_id = i.member_id
WHERE i.return_date IS NULL
  AND i.due_date > CURDATE()
  AND i.due_date <= DATE_ADD(CURDATE(), INTERVAL 7 DAY)
ORDER BY i.due_date;
```

#### Q21. Total physical copies by category

```sql
SELECT c.category_name,
       COALESCE(SUM(b.total_copies), 0) AS total_copies,
       COALESCE(SUM(b.available_copies), 0) AS available_copies
FROM category AS c
LEFT JOIN books AS b ON b.category_id = c.category_id
GROUP BY c.category_id, c.category_name
ORDER BY c.category_name;
```

#### Q22. Members with an unpaid fine

```sql
SELECT DISTINCT m.member_id, m.name
FROM members AS m
JOIN issue AS i ON i.member_id = m.member_id
JOIN fine AS f ON f.issue_id = i.issue_id
WHERE f.paid_status = 'unpaid';
```

#### Q23. Books with copies currently on loan

```sql
SELECT book_id, title, total_copies, available_copies,
       total_copies - available_copies AS unavailable_copies
FROM books
WHERE total_copies > available_copies;
```

This assumes the stored inventory counts are consistent with the issue/return workflow. It shows the difference between total copies and available copies; that difference should be reconciled against active issue records during testing.

#### Q24. Fine totals grouped by payment status

```sql
SELECT paid_status,
       COUNT(*) AS fine_count,
       SUM(amount) AS fine_amount
FROM fine
GROUP BY paid_status;
```

#### Q25. CTE summary of title count per category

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

## Extra Practice: Think Before You Query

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

## ShelfWise inventory invariant

A `CHECK` constraint **validates** a value; it does not calculate or update the value.

For ShelfWise:

```text
0 <= available_copies <= total_copies
```

Use a `CHECK` constraint to reject invalid values, but the issue/return workflow must update `available_copies` correctly. Do not make `available_copies` a generated column if the application must adjust it as loans are created and returned.

## Issue and return workflows

### Issue a book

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

### Return a book

1. Lock the issue row and confirm it has not already been returned.
2. Record the return date.
3. Increment available copies.
4. If late, insert exactly one unpaid fine.
5. Commit.

Reject duplicate returns, otherwise available copies could be incremented twice.

## Date and time calculations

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

### Calculate due dates

A 14-day loan due date:

```sql
SELECT
    issue_date,
    DATE_ADD(issue_date, INTERVAL 14 DAY) AS calculated_due_date
FROM issue;
```

For new ShelfWise issue records, calculate due dates server-side or in the relevant transaction rather than trusting a due date supplied by the browser.

### Calculate overdue days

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

### Calculate a fine on return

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

## Prepared statements in mysql2

Queries that contain user input must use parameterized statements.

### Bind a book identifier

```js
const [rows] = await db.query(
  'SELECT * FROM books WHERE book_id = ?',
  [bookId]
);
```

Bind user-supplied values as parameters. For identifiers such as a sort column, choose from predefined values in the application.

### Application and database validation

- Joi can confirm an input has the right shape (e.g. ISBN contains 13 digits).
- A database lookup can confirm the submitted category exists.
- A unique constraint prevents duplicate ISBN values even if two requests race.
- A transaction protects multi-step issue/return operations.

Each layer solves a different problem.

## ShelfWise views

The [[DBMS U02 - Relational Model and SQL#7. Tables, views and indexing|course SQL reference]] covers view definitions and a university example.

### Active loans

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

### Overdue loans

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

## Stored Procedures, Triggers, and Cursors in MySQL

These examples use MySQL stored-program syntax. For the Oracle syllabus version, see [[DBMS U02 - Relational Model and SQL#8. SQL and PL/SQL|SQL and PL/SQL]].

### Stored procedure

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

### Trigger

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

`NEW.column_name` references the new row in row-level INSERT and UPDATE triggers. `OLD.column_name` is available in UPDATE and DELETE triggers.

**ShelfWise caution:** Do not add inventory-changing triggers if your application service already adjusts the copy count. Having both can decrement or increment stock twice. The responsibility must be unambiguous.

### Cursor

A cursor is used inside a stored program to fetch query result rows one at a time. Cursors are more procedural than normal set-based SQL and are often unnecessary for routine queries.

Conceptual lifecycle:

```text
DECLARE → OPEN → FETCH repeatedly → CLOSE
```

MySQL cursors are declared within stored-program blocks, and declaration order matters: local variables and conditions are declared before cursors, and handlers after cursors. A MySQL cursor is not the same thing as an Oracle PL/SQL cursor example; use MySQL's stored-program syntax if your course requires a practical cursor demonstration.
