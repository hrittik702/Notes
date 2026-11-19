# 1. Problem Description

The college library currently records book issues and returns in a paper register. This causes lost records, no way to find overdue books, and fines that are calculated by hand and often wrongly.

You must build a small web-based Library Management System that lets a librarian manage books and members, issue and return books, and calculate fines automatically. All data must be stored in a MySQL database.

| Layer         | Tool                                      |
| ------------- | ----------------------------------------- |
| Front end     | HTML5 + CSS3 (one separate style.css)     |
| Server script | ~~PHP (via XAMPP)~~ , NodeJS & Express JS |
| Database      | ==🟡MySQL== / MariaDB (phpMyAdmin)        |

> A browser can't talk to MySQL directly, so PHP acts as the bridge. Basic PHP is enough: connect, run a query, display the result. A working connection file and one sample page will be shown in class.

> [Rule: all queries that use user input must use prepared statements.]

# 3. Database (6 tables)

| Table    | Columns                                                                                                             |
| -------- | ------------------------------------------------------------------------------------------------------------------- |
| category | category_id (PK), category_name (UNIQUE)                                                                            |
| book     | book_id (PK), isbn (UNIQUE), title, author, publisher, pub_year, category_id (FK), total_copies, available_copies   |
| member   | member_id (PK), name, email (UNIQUE), phone, member_type (Student/Faculty), join_date, status (Active/Suspended)    |
| staff    | staff_id (PK), name, username (UNIQUE), password_hash                                                               |
| issue    | issue_id (PK), book_id (FK), member_id (FK), staff_id (FK), issue_date, due_date, return_date (NULL until returned) |
| fine     | fine_id (PK), issue_id (FK), amount, paid_status (Paid/Unpaid), paid_date                                           |

### 1. Category Table

| category_id (PK) | category_name (UNIQUE) |
|------------------|------------------------|
| 1                | Fiction                |
| 2                | Novel                  |
| 3                | Science                |
| 4                | Technology             |
| 5                | History                |
| 6                | Biography              |

![[Schema Design#Category Table]]

### 2. book Table

| book_id (PK) | isbn (UNIQUE) | title                   | author               | publisher          | pub_year | category_id (FK) | total_copies | available_copies |
| ------------ | ------------- | ----------------------- | -------------------- | ------------------ | -------- | ---------------- | ------------ | ---------------- |
| 101          | 9780000000001 | The Silent Patient      | Alex Michaelides     | Celadon Books      | 2019     | 9                | 5            | 4                |
| 102          | 9780000000002 | The Alchemist           | Paulo Coelho         | HarperOne          | 1988     | 2                | 4            | 3                |
| 103          | 9780000000003 | A Brief History of Time | Stephen Hawking      | Bantam Books       | 1988     | 3                | 3            | 3                |
| 104          | 9780000000004 | Clean Code              | Robert C. Martin     | Prentice Hall      | 2008     | 4                | 5            | 4                |
| 105          | 9780000000005 | India After Gandhi      | Ramachandra Guha     | Picador India      | 2007     | 5                | 2            | 2                |
| 106          | 9780000000006 | Wings of Fire           | A. P. J. Abdul Kalam | Universities Press | 1999     | 6                | 4            | 4                |
|              |               |                         |                      |                    |          |                  |              |                  |

![[Schema Design#Books table]]

### 3. Member Table 

| member_id (PK) | name         | email (UNIQUE)    | phone      | member_type | join_date  | status    |
| -------------- | ------------ | ----------------- | ---------- | ----------- | ---------- | --------- |
| 201            | Rahul Sharma | rahul@example.com | 9876500001 | Student     | 2026-01-10 | Active    |
| 202            | Priya Singh  | priya@example.com | 9876500002 | Student     | 2026-01-12 | Active    |
| 203            | Amit Verma   | amit@example.com  | 9876500003 | Faculty     | 2026-01-15 | Active    |
| 204            | Neha Gupta   | neha@example.com  | 9876500004 | Student     | 2026-02-01 | Suspended |
| 205            | Arjun Kumar  | arjun@example.com | 9876500005 | Faculty     | 2026-02-05 | Active    |
| 206            | Sneha Mishra | sneha@example.com | 9876500006 | Student     | 2026-02-10 | Active    |
![[Schema Design#Members Table]]


### 4. Staff Table

| staff_id (PK) | name         | username (UNIQUE) | password_hash |
| ------------- | ------------ | ----------------- | ------------- |
| 301           | Anil Kumar   | anil_lib          | hash_demo_001 |
| 302           | Sunita Verma | sunita_lib        | hash_demo_002 |
| 303           | Rajesh Singh | rajesh_lib        | hash_demo_003 |

![[Schema Design#Staff Table]]
### 5. Issue Table

| issue_id (PK) | book_id (FK) | member_id (FK) | staff_id (FK) | issue_date | due_date   | return_date |
|---------------|--------------|----------------|---------------|------------|------------|-------------|
| 401           | 101          | 201            | 301           | 2026-09-01 | 2026-09-15 | NULL        |
| 402           | 102          | 202            | 301           | 2026-09-03 | 2026-09-17 | 2026-09-12  |
| 403           | 103          | 203            | 302           | 2026-09-05 | 2026-09-19 | NULL        |
| 404           | 104          | 204            | 302           | 2026-09-08 | 2026-09-22 | NULL        |
| 405           | 105          | 205            | 303           | 2026-09-10 | 2026-09-24 | 2026-09-20  |
| 406           | 106          | 206            | 303           | 2026-09-12 | 2026-09-26 | NULL        |

![[Schema Design#Issue Table]]

### 6. Fine Table

| fine_id (PK) | issue_id (FK) | amount | paid_status | paid_date  |
|--------------|---------------|--------|-------------|------------|
| 501          | 401           | 100.00 | Unpaid      | NULL       |
| 502          | 402           | 0.00   | Paid        | 2026-09-12 |
| 503          | 403           | 50.00  | Unpaid      | NULL       |
| 504          | 404           | 75.00  | Unpaid      | NULL       |
| 505          | 405           | 0.00   | Paid        | 2026-09-20 |
| 506          | 406           | 25.00  | Unpaid      | NULL       |

![[Schema Design#Fine Table]]

==To keep the scope manageable, author is stored as a plain column in book. Students must mention in the report why a separate author table with a many-to-many link would be better in a larger system.
Constraints required: primary keys, foreign keys, UNIQUE, NOT NULL, CHECK (copies >= 0) and a sensible DEFAULT or ENUM where it applies.==

## 4. Business Rules

1. A student can hold at most 3 books at a time, and faculty at most 5.
2. The loan period is 14 days for everyone.
3. The fine is ₹2 per day after the due date.
4. A book with available_copies = 0 cannot be issued.
5. A Suspended member cannot borrow.
6. Issuing a book reduces available_copies by 1, and returning increases it by 1.
7. On return, if the book is late, a row must be created in fine.

## 5. Required Web Pages

Must have:
1. Login / Logout for staff (password stored hashed, using PHP password_hash)
2. Add Book and View/Search Books (search by title, author or category)
3. Add Member and View Members
4. Issue Book (choose member + book, due date calculated automatically, rules checked)
5. Return Book (shows days late and fine amount)
6. Currently Issued Books list
7. Overdue Books list

Good to have:
- Edit and delete for books and members
- Fine payment page (mark a fine as paid)
- Dashboard with counts: total books, issued books, overdue books, unpaid fines
- Basic form validation (HTML5 attributes and a little PHP)

## 6. SQL Requirements (to be shown in the report)

- Seed data: at least 20 books, 10 members, 15 issue records (a few overdue, a few returned)
- 8 queries, with output screenshots, covering:
- JOIN of 2 or 3 tables (e.g., books currently issued with member names)
- GROUP BY / HAVING (e.g., number of books per category, members with 2 or more issued books)
- Aggregates (e.g., total fine collected)
- A subquery (e.g., books never issued)
- Date functions (e.g., overdue days using DATEDIFF)
- 2 views, e.g. v_overdue_books and v_issued_books
## 7. Design Documents

1. ER diagram showing entities, attributes, relationships and cardinalities
2. Relational schema with a short justification that it is in 3NF
3. Short list of assumptions you made
## 8. Deliverables

1. schema.sql and data.sql that import without errors
2. Project folder with PHP, HTML and CSS files
3. Report (6 to 10 pages): ER diagram, schema, queries with output, screenshots of every page, limitations
4. Demo and viva in the final session

## 9. Two-Week Plan

| Day        | Task                                                      |
| ---------- | --------------------------------------------------------- |
| Days 1-2   | Understand the problem, set up XAMPP, draw the ER diagram |
| Days 3-4   | Normalize, write schema.sql, insert sample data           |
| Days 5-6   | Write the 8 queries and 2 views                           |
| Days 7-9   | Build login, book pages and member pages                  |
| Days 10-11 | Build issue, return, fine calculation and overdue list    |
| Day 12     | Trigger or procedure, validation, testing with edge cases |
| Days 13-14 | Report, screenshots, demo rehearsal                       |

## 10. Test Cases You Must Demonstrate

- Issue a book to a student who already holds 3 books (it must be rejected)
- Issue a book with 0 copies available (it must be rejected)
- Issue to a suspended member (it must be rejected)
- Return a book 5 days late (the fine must show ₹10)
- Return a book on time (no fine is created)
- Log in with a wrong password (it must fail)