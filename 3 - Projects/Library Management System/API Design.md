Master, the most important design decision for ShelfWise is this: don't build a website that merely stores books. Build a system that helps library staff issue a book, accept a return, identify overdue loans, and collect fines with as few steps and mistakes as possible.

Since you've already built the Node.js + Express + EJS + MySQL connection and designed the schema, I'd design ShelfWise as a server-rendered library management application with clear routes, controllers, and a dedicated circulation workflow.

One practical warning: your assignment specifies PHP, but your current implementation uses Node.js. Confirm that your instructor accepts the alternative. The database design and workflow still apply, but the technology requirement may be graded separately.

## 1. Overall system architecture

Frontend: EJS + HTML + CSS

Pages, tables, forms, search, status indicators

Express routes + middleware

URL handling, authentication, validation, permissions

Controllers + business services

Issue rules, return processing, fine calculation, transactions

MySQL through mysql2

Books, members, staff, issues, fines, categories

The key separation is between handling a request and deciding whether an operation is allowed.

For example, the issue-book controller receives the form submission. The circulation service checks all borrowing rules and performs the database changes. That prevents the same business rules from getting duplicated across several routes.

Because you're using EJS, you do not need to create a separate REST API for every page. Express can render HTML directly, while POST routes handle form submissions. Add JSON APIs only when you actually need them, such as for asynchronous search or barcode-scanner interactions.

## 2. Design the website around the librarian's work

I would use a professional, cream-background interface with dark green navigation and restrained gold accents to match the ShelfWise identity.

## ShelfWise

Library Staff Workspace

TODAY AT A GLANCE

# 1,240

Physical copies

# 86

Active loans

# 12

Overdue loans

# ₹460

Unpaid fines

Illustrative figures only, not actual database values.

### Quick actions

Issue a book

Record a new loan

Return a book

Close an active loan

Find a book

Search the catalog

Overdue loans

Prioritize late returns

The dashboard should answer four questions immediately: How many books are available? What needs to be issued or returned? Which loans are overdue? How much money remains unpaid?

Every number should come from the database, not a hardcoded dashboard. Also, label counts carefully: book titles and physical copies are different metrics.

## 3. Express route design

Organize the routes by what the librarian does, rather than putting everything into one giant `app.js`. That file inevitably becomes a junk drawer if you let it.

Here is the route map I'd use for ShelfWise.

|Method|Route|Purpose|
|---|---|---|
|GET|`/login`|Show staff login|
|POST|`/login`|Authenticate staff|
|POST|`/logout`|End the session|
|GET|`/dashboard`|Show live summary and quick actions|
|GET|`/books`|List, filter, and search books|
|GET|`/books/new`|Show the add-book form|
|POST|`/books`|Create a book|
|GET|`/books/:bookId`|View book details and loan history|
|GET|`/books/:bookId/edit`|Show edit form|
|POST|`/books/:bookId/edit`|Save book changes|
|GET|`/members`|List and search members|
|GET|`/members/new`|Show member form|
|POST|`/members`|Create a member|
|GET|`/members/:memberId`|View member profile and active loans|
|GET|`/circulation/issue`|Show the issue-book screen|
|POST|`/circulation/issue`|Validate and issue a book|
|GET|`/circulation/return`|Find an active loan to return|
|POST|`/issues/:issueId/return`|Process a return and calculate the fine|
|GET|`/issues/current`|List currently issued books|
|GET|`/issues/overdue`|List overdue loans|
|GET|`/fines`|List fines and their payment status|
|POST|`/fines/:fineId/pay`|Mark a fine as paid|

Use authentication middleware for every route except login. Book and member deletion should use an appropriate HTTP DELETE operation or a POST form with method override, and you should normally prevent deleting records referenced by issue history.

### How routes should connect to your code

For example, issuing a book should follow this path:

`POST /circulation/issue` → authentication middleware → input validation → circulation controller → circulation service → MySQL transaction → redirect with a result message.

Your controller should not contain every SQL query and business rule. Let the service handle the actual loan transaction.

## 4. The most important flow: issuing a book

This is the heart of ShelfWise. Make it fast, understandable, and difficult to misuse.

1. Select the member

Search by member ID, name, or email

2. Check eligibility

Active status, current loans, borrowing limit

3. Select the book

Search by title, author, ISBN, or book ID

4. Confirm loan

Show issue date and automatically calculated due date

5. Complete the transaction

Save issue record, reduce available copies, show confirmation

### What the librarian should see

The issue page should have two clear sections: Member Details and Book Details.

## Issue a Book

Illustrative interface, with example data.

Find member

STU-1024 · Ananya Sharma

Member status

Active

Books currently held

2 of 3

One more book may be borrowed, subject to availability.

Find book

The C++ Programming Language

### The C++ Programming Language

Bjarne Stroustrup · ISBN: 9780000000000

Available copies

3 available

Issue date

14 Oct 2026

Due date

28 Oct 2026

Confirm Issue

This is the sort of workflow that helps staff. It shows whether a loan is permitted before they submit it, rather than waiting for a vague SQL error to ruin their afternoon.

The mock-up's ISBN is illustrative. Replace it with real seed data, and calculate the actual dates on the server.

### The server must enforce every rule

When the form is submitted, your application must recheck all of these:

- The member exists and is Active.
    
- The number of active loans is below the member's limit: three for students and five for faculty.
    
- The book exists and has at least one available copy.
    
- The loan period is exactly 14 days.
    
- The staff member is authenticated.
    

Do not rely on disabled buttons or frontend validation to enforce business rules. Someone can bypass those with a direct request.

Database safety matters, too. Use a MySQL transaction for the issue operation. Lock the relevant rows where appropriate, check the borrowing limit again, and decrement inventory using a conditional update:

```
UPDATE book
SET available_copies = available_copies - 1
WHERE book_id = ?
  AND available_copies > 0;
```

If the update affects zero rows, the book is unavailable. Roll back the transaction and display a clear error. Otherwise, create the issue record and commit the transaction. This protects inventory when two staff actions happen nearly simultaneously.

## 5. The return-book and fine workflow

A librarian shouldn't have to find a date difference, open a calculator, and manually enter a fine. That is the exact problem this application is meant to solve.

Find the active loan

Search by issue ID, member, title, or ISBN

Calculate lateness

Compare the return date with the due date

Preview the fine

₹2 × overdue days, or ₹0 if returned on time

Confirm return

Set return date, restore inventory, create fine if needed

For the required test case:

|Due date|Return date|Days late|Fine|
|---|---|---|---|
|10 Oct 2026|10 Oct 2026|0|₹0|
|10 Oct 2026|15 Oct 2026|5|₹10|
|10 Oct 2026|20 Oct 2026|10|₹20|

You can calculate overdue days in MySQL with `DATEDIFF()`:

```
SELECT
    GREATEST(DATEDIFF(CURRENT_DATE, due_date), 0) AS days_late
FROM issue
WHERE issue_id = ?
  AND return_date IS NULL;
```

This expression gives the current lateness for an active loan. On the actual return operation, calculate using the actual return date, not a future date or a user-submitted fine amount.

In one transaction, your return service should:

1. Lock the issue record and reject the request if it has already been returned.
    
2. Record the return date.
    
3. Increase the book's available copies by one.
    
4. Insert an unpaid fine record only when the loan is late.
    
5. Commit the transaction.
    

For a fine of ₹10, the `fine` row should record the amount as `10`, `paid_status` as `Unpaid`, and `paid_date` as `NULL`. Returning on time should not create a fine row.

## 6. How each page should help library staff

|Page|Useful functionality|
|---|---|
|Dashboard|Live counts and shortcuts to routine work|
|Books|Search by title, author, ISBN, and category; show availability|
|Book details|Total copies, available copies, and issue history|
|Members|Search, status, member type, and current loans|
|Member details|Borrowing limit, active books, overdue books, and fines|
|Issue book|Eligibility checks and automatic due-date calculation|
|Return book|Clear late-day and fine preview before confirmation|
|Current issues|Borrower, book, issue date, due date, and loan status|
|Overdue books|Days late, estimated fine, and sorting by most overdue|
|Fines|Amount due, payment status, and recorded payment date|

A useful improvement is a shared member details page. If the librarian opens a member's profile, they should immediately see that person's active loans, which books are overdue, and whether the account is suspended. This removes the need to jump between several pages to understand one person's situation.

## 7. Suggested Express project structure

Since you already have the server running, keep your implementation organized as it grows.

```
shelfwise/
├── src/
│   ├── app.js
│   ├── config/
│   │   └── db.js
│   ├── routes/
│   │   ├── auth.routes.js
│   │   ├── books.routes.js
│   │   ├── members.routes.js
│   │   ├── circulation.routes.js
│   │   ├── issues.routes.js
│   │   └── fines.routes.js
│   ├── controllers/
│   │   ├── auth.controller.js
│   │   ├── books.controller.js
│   │   ├── members.controller.js
│   │   └── circulation.controller.js
│   ├── services/
│   │   └── circulation.service.js
│   ├── models/
│   └── middleware/
│       ├── requireAuth.js
│       └── validateRequest.js
├── views/
│   ├── layouts/
│   ├── partials/
│   ├── auth/
│   ├── dashboard.ejs
│   ├── books/
│   ├── members/
│   ├── circulation/
│   ├── issues/
│   └── fines/
├── public/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   └── images/
├── schema.sql
├── data.sql
├── .env
└── package.json
```

Keep your MySQL connection pool in `config/db.js`. The circulation service should own the transactions for issue and return operations. Use `mysql2/promise` so these operations can be written with `async/await`.

For authentication, use a password hash such as bcrypt or Argon2 in your Node.js implementation, along with server-side sessions. The assignment's `password_hash` column can still store the hash. Never store plaintext passwords or construct SQL by concatenating user input. In EJS, use escaped output such as `<%= value %>` for user-provided content.

## 8. Small details that make ShelfWise reliable

These are not flashy features, but they distinguish a working system from a demo that collapses when someone clicks twice.

Inventory integrity. Enforce `0 <= available_copies <= total_copies`. Also prevent editing a book's total copies below the number already on loan.

Correct status rules. A suspended member cannot borrow, but staff may still need to return their outstanding books and settle fines.

No duplicate returns. An issue record with a non-NULL `return_date` must never be returned a second time, or inventory could increase twice.

Good feedback. Display specific messages such as “This member already holds 3 books” and “No copies are currently available,” instead of generic “Operation failed” messages.

Useful search. Preserve search terms and filters after users open and return from a book record. Add pagination if the catalog grows.

Safe payment tracking. Mark a fine Paid through a validated server-side operation and record `paid_date`. Do not permit arbitrary changes to an amount or payment status from a form without checking the stored record.

Correct defaults and constraints. Use foreign keys, unique ISBNs and member emails, valid member statuses, appropriate `NOT NULL` constraints, and sensible defaults. Index columns used frequently in issue-history, active-loan, and overdue searches.

## 9. The build order I'd recommend

You have two weeks, so build the actual circulation workflow before spending hours polishing icons and transitions.

1. Finish authentication and the shared layout. Implement login/logout, session protection, navigation, and the green-and-cream visual theme.
    
2. Complete books and members. Add forms, listing pages, search, validation, and availability information.
    
3. Build issue-book. Implement eligibility rules and the atomic inventory/issue transaction.
    
4. Build return-book and fines. Handle on-time returns, overdue returns, payment status, and duplicate-submission protection.
    
5. Add operational views. Create current-issues, overdue, dashboard, and fine-payment pages using the real database results.
    
6. Test every edge case. Verify the six required demonstrations, foreign-key behavior, empty search results, concurrent issue attempts, and rollback behavior.
    
7. Finish the SQL report and documentation. Include seed data, eight queries, two views, ER diagram, 3NF justification, screenshots, assumptions, and limitations.
    

My recommendation is to make the Issue Book and Return Book flows the strongest parts of ShelfWise. The catalog and dashboard make the project look complete; reliable circulation logic makes it actually useful.