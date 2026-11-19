# Comprehensive Security, Correctness, and Runtime Audit: ShelfWise LMS

**Audit Location:** `/home/mocha/Desktop/Shelfwise`  
**Database:** `libManagSystem` (MySQL on port 4001)  
**Entry Point:** `index.js`  
**Review Type:** Security, Runtime Correctness & Architectural Audit (Strict Read-Only Mode)

---

## 1. Executive Summary & Verdict

### Severity Breakdown
| Severity | Count | Description |
| :--- | :---: | :--- |
| **Critical** | **6** | Root crashes, data corruption, auth deadlocks, and database seeding failures. |
| **High** | **7** | Broken routes (404s), CSRF state mutations, crash on dynamic input, and package CVEs. |
| **Medium** | **5** | Schema discrepancies, stale aggregation data, dead code, and broken UI links. |
| **Low** | **3** | Missing client static assets, console pollutions, and isolated env imports. |
| **Total Findings** | **21** | |

### Verdict: Is the Application Ready to Demo?
> [!CAUTION]
> **VERDICT: The application CANNOT safely run in a live demo and must NOT be deployed to production.**
>
> While basic database connectivity, bcrypt password hashing, and parameterized queries are implemented correctly, the application suffers from critical runtime defects:
> 1. The homepage (`/`) is inadvertently blocked behind the authentication middleware, locking out unauthenticated users.
> 2. The navbar logic is inverted (displaying "Log Out" when unauthenticated and "Log In" when logged in), with the mobile menu broken on authenticated screens.
> 3. Updating any book silently corrupts stock records by overwriting `available_copies` with `total_copies`.
> 4. Updating any member redirects to `/members/${member_type}`, crashing the server with an uncaught `TypeError`.
> 5. Circulation (`/circulation/issue`) immediately crashes with a MySQL `ER_BAD_FIELD_ERROR` due to referencing a non-existent column `active_loans`.
> 6. Seeding the database from `data.sql` halts on line 1 due to a syntax error (`= START TRANSACTION;`).
> 7. Crucial circulation operations (`POST /circulation/issue`, `/circulation/return`, `/fines`, `/issues/*`) do not exist, throwing 404s for 4 out of 5 primary dashboard actions.

---

## 2. Findings Register

| ID | Severity | Category | File:Line | Status | Problem Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SEC-01** | **Critical** | Access Control / Routing | [index.js:82, 96-98](file:///home/mocha/Desktop/Shelfwise/index.js#L82-L98) | Confirmed | Public homepage (`/`) mounted below `app.use(requireAuth)`, bouncing unauthenticated visitors to login. |
| **DATA-01** | **Critical** | Data Corruption | [routes/books.js:111](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L111) & [update.ejs:191-198](file:///home/mocha/Desktop/Shelfwise/views/books/update.ejs#L191-L198) | Confirmed | Book update forces `available_copies = total_copies`, resetting borrowed books count to 0. |
| **BUG-01** | **Critical** | Runtime Crash | [routes/circulation.js:9, 13](file:///home/mocha/Desktop/Shelfwise/routes/circulation.js#L9-L13) | Confirmed | Queries non-existent column `active_loans`, passes object instead of array to view, and lacks POST handler. |
| **BUG-02** | **Critical** | Runtime Crash | [routes/members.js:59](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L59) | Confirmed | Member update redirects to `/members/${member_type}` (`/members/student`), causing unhandled `TypeError` in view. |
| **UI-01** | **Critical** | Auth Logic / UI | [views/includes/nav.ejs:29-60](file:///home/mocha/Desktop/Shelfwise/views/includes/nav.ejs#L29-L60) | Confirmed | Inverted `if (!locals.currUser)` shows "Log Out" when unauthenticated, "Log In" when logged in, and breaks mobile menu. |
| **SQL-01** | **Critical** | Database Seeding | [data.sql:1](file:///home/mocha/Desktop/Shelfwise/data.sql#L1) | Confirmed | Stray `= START TRANSACTION;` on line 1 triggers MySQL syntax error `ERROR 1064`, aborting database import. |
| **ROUTE-01**| **High** | Broken Route | [routes/books.js:79](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L79) | Confirmed | Missing leading slash in `:book_id/delete` causes route to fail to match in Express 5, returning 404. |
| **ROUTE-02**| **High** | Broken Route | [views/members/view.ejs:139](file:///home/mocha/Desktop/Shelfwise/views/members/view.ejs#L139) | Confirmed | Member delete button sends `POST /members/:member_id/delete`, but route file only defines `GET`, returning 404. |
| **SEC-02** | **High** | CSRF / HTTP Methods | [routes/books.js:78](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L78) & [routes/members.js:63](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L63) | Confirmed | Destructive deletion endpoints exposed via `GET` without CSRF token protection or state-change guards. |
| **BUG-03** | **High** | SQL Type Error | [views/books/new.ejs:131](file:///home/mocha/Desktop/Shelfwise/views/books/new.ejs#L131) & [routes/books.js:125](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L125) | Confirmed | Selecting "Other" category submits string `"other"`, crashing MySQL insert on integer foreign key. |
| **SEC-03** | **High** | Auth Deadlock | [routes/staff.js:52, 58](file:///home/mocha/Desktop/Shelfwise/routes/staff.js#L52-L58) | Confirmed | Login page directs unauthenticated users to `/staff/signup`, which is guarded by `requireAuth`, creating circular lock. |
| **ERR-01** | **High** | Error Handling | [index.js:105-116](file:///home/mocha/Desktop/Shelfwise/index.js#L105-L116) | Confirmed | Error middleware suppresses HTTP status codes (returns 200 OK for errors) and has conflicting second handler. |
| **VULN-01**| **High** | Vulnerabilities | [package.json:22](file:///home/mocha/Desktop/Shelfwise/package.json#L22) | Confirmed | `npm audit` reports 6 High and 11 Moderate vulnerabilities (ReDoS in `cross-spawn`, DoS in `body-parser`). |
| **DATA-02** | **Medium** | Schema Drift | [query.sql:16-25](file:///home/mocha/Desktop/Shelfwise/query.sql#L16-L25) | Confirmed | View `issue_details` in `query.sql` defines 6 columns; live DB schema requires 16 columns (lacks dates/fines). |
| **DATA-03** | **Medium** | Stale Aggregation | [routes/members.js:9, 36](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L9-L36) | Confirmed | Member controllers do not aggregate `active_loans`, `total_issues`, or `unpaid_fines`; UI displays static `0 / 3`. |
| **SEC-04** | **Medium** | Security | [routes/staff.js:15-49](file:///home/mocha/Desktop/Shelfwise/routes/staff.js#L15-L49) | Confirmed | No rate limiting on `POST /staff/login`, permitting unlimited password brute-force attempts. |
| **CODE-01** | **Medium** | Dead Code | [config/passport.js:31](file:///home/mocha/Desktop/Shelfwise/config/passport.js#L31) | Confirmed | Passport config is never imported in `index.js`, and queries a non-existent `users` table instead of `staff`. |
| **UI-02** | **Medium** | Broken Links | [views/index.ejs:62, 79, 96, 210](file:///home/mocha/Desktop/Shelfwise/views/index.ejs#L62-L210) | Confirmed | Homepage quick action cards point to non-existent endpoints (`/circulation/return`, `/issues/current`, `/fines`). |
| **ASSET-01**| **Low** | Missing Asset | [views/layout/boilerplate.ejs:38](file:///home/mocha/Desktop/Shelfwise/views/layout/boilerplate.ejs#L38) | Confirmed | Layout imports `<script src="/js/script.js"></script>`, but `public/js/` does not exist, throwing 404 in console. |
| **CODE-02** | **Low** | Debug Leak | [views/includes/nav.ejs:29](file:///home/mocha/Desktop/Shelfwise/views/includes/nav.ejs#L29) | Confirmed | Leaked `console.log(locals)` floods Node process stdout on every unauthenticated HTTP request. |
| **DB-01** | **Low** | Configuration | [config/db.js:1](file:///home/mocha/Desktop/Shelfwise/config/db.js#L1) | Confirmed | `dotenv.config()` commented out in `db.js`. Standalone test/utility scripts fail unless dotenv is loaded externally. |

---

## 3. Detailed Write-Ups for Critical & High Findings

### [SEC-01] Critical: Public Homepage Blocked Behind Authentication Guard - Fixed Intentional
- **Explanation:** In [index.js](file:///home/mocha/Desktop/Shelfwise/index.js), `app.use(requireAuth);` is mounted on line 82. The route `app.get('/', (req, res) => res.render('index.ejs'));` is declared on line 96. Because middleware executes sequentially, visiting `http://localhost:4000/` as an unauthenticated user triggers `requireAuth` ([routes/auth.js:1-5](file:///home/mocha/Desktop/Shelfwise/routes/auth.js#L1-L5)), redirecting the visitor to `/staff/login` with flash error *"Please log in first."*
- **Reproduction Steps:**
  1. Open a new Incognito browser session.
  2. Navigate to `http://localhost:4000/`.
  3. Observe that instead of the homepage, the browser redirects to `http://localhost:4000/staff/login`.
- **Minimal Fix Snippet:**
  Move the homepage route handler above `app.use(requireAuth)` in [index.js](file:///home/mocha/Desktop/Shelfwise/index.js):
  ```javascript
  // index.js
  app.use('/staff', staffRouter);
  app.get('/', (req, res) => res.render('index.ejs'));

  // ---------- everything below requires login ----------
  app.use(requireAuth);
  ```

---
- [x] Done ✅ 2026-10-24
### [DATA-01] Critical: Book Update Forcibly Overwrites `available_copies` 
- **Explanation:** In [views/books/update.ejs:191-198](file:///home/mocha/Desktop/Shelfwise/views/books/update.ejs#L191-L198), `available_copies` is displayed inside a styled `<div class="form-control bg-light">`. There is no `<input name="available_copies">` in the form. In [routes/books.js:111](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L111), the query executes:
  `available_copies < total_copies ? available_copies : total_copies`
  Since `req.body.available_copies` is `undefined`, the comparison `undefined < total_copies` evaluates to `false`. The ternary operator resolves to `total_copies`. Any metadata edit (author, publisher, title) silently resets `available_copies` to `total_copies`, completely erasing the record of copies currently checked out.
- **Reproduction Steps:**
  1. Have a book with `total_copies = 5` and `available_copies = 2` (3 copies on loan).
  2. Navigate to `/books/1/update` and submit an edit (e.g. modify publisher).
  3. Inspect the record in MySQL (`SELECT total_copies, available_copies FROM books WHERE book_id = 1;`).
  4. Notice `available_copies` is now `5` instead of `2`.
- **Minimal Fix Snippet:**
  Calculate `available_copies` based on currently active issues, or preserve existing availability in [routes/books.js](file:///home/mocha/Desktop/Shelfwise/routes/books.js):
  ```javascript
  // routes/books.js
  const [issuedRows] = await db.query(
    'SELECT COUNT(*) AS active FROM issue WHERE book_id = ? AND return_date IS NULL',
    [book_id]
  );
  const activeLoans = issuedRows[0].active;
  const newAvailable = Math.max(0, Number(total_copies) - activeLoans);
  await db.query(
    `UPDATE books SET isbn = ?, title = ?, author = ?, publisher = ?, pub_year = ?, category_id = ?, total_copies = ?, available_copies = ? WHERE book_id = ?`,
    [isbn, title, author, publisher, pub_year, category_id, total_copies, newAvailable, book_id]
  );
  ```

---

### [BUG-01] Critical: `GET /circulation/issue` Runtime Crash & Missing POST Route
- **Explanation:** 
  1. [routes/circulation.js:9](file:///home/mocha/Desktop/Shelfwise/routes/circulation.js#L9) queries `select member_id, name, member_type, status, active_loans from members`. Column `active_loans` does not exist in the `members` table schema ([schema.sql:32-40](file:///home/mocha/Desktop/Shelfwise/schema.sql#L32-L40)), causing MySQL error `ER_BAD_FIELD_ERROR`.
  2. Line 13 passes `{ members: rows1[0], books: rows2[0] }` to `circulation/view.ejs`. [views/circulation/view.ejs:60](file:///home/mocha/Desktop/Shelfwise/views/circulation/view.ejs#L60) executes `members.forEach(...)`. Because `rows1[0]` is a single object (not an array), EJS throws `TypeError: members.forEach is not a function`.
  3. The view's form posts to `/circulation/issue`, but [routes/circulation.js](file:///home/mocha/Desktop/Shelfwise/routes/circulation.js) defines no `router.post('/issue', ...)`, so submission fails with 404.
- **Reproduction Steps:**
  1. Log in as a staff member.
  2. Navigate to `http://localhost:4000/circulation/issue`.
  3. Observe server 500 error: `Unknown column 'active_loans' in 'field list'`.
- **Minimal Fix Snippet:**
  Update [routes/circulation.js](file:///home/mocha/Desktop/Shelfwise/routes/circulation.js) to aggregate active loans, pass the arrays directly, and add the POST handler:
  ```javascript
  // routes/circulation.js
  router.get('/issue', wrapAsync(async (req, res) => {
    const [members] = await db.query(`
      SELECT m.member_id, m.name, m.member_type, m.status,
             (SELECT COUNT(*) FROM issue i WHERE i.member_id = m.member_id AND i.return_date IS NULL) AS active_loans
      FROM members m
    `);
    const [books] = await db.query(`SELECT book_id, title, isbn, available_copies, total_copies FROM books`);
    res.render('circulation/view.ejs', { members, books });
  }));

  router.post('/issue', wrapAsync(async (req, res) => {
    const { member_id, book_id } = req.body;
    const staff_id = req.session.staffId;
    await db.query(`
      INSERT INTO issue (book_id, member_id, staff_id, issue_date, due_date)
      VALUES (?, ?, ?, CURDATE(), DATE_ADD(CURDATE(), INTERVAL 14 DAY))
    `, [book_id, member_id, staff_id]);
    await db.query(`UPDATE books SET available_copies = available_copies - 1 WHERE book_id = ?`, [book_id]);
    req.flash('success', 'Book issued successfully.');
    res.redirect('/circulation/issue');
  }));
  ```

---

### [BUG-02] Critical: Member Update Redirects to Invalid Path Causing View Crash
- **Explanation:** In [routes/members.js:59](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L59), after updating a member, the controller executes:
  `res.redirect(`/members/${member_type}`);`
  If `member_type` is `"student"`, it redirects to `/members/student`. This matches `router.get('/:member_id')` on line 33, executing `SELECT * FROM members WHERE member_id = 'student'`. MySQL returns 0 rows (`rows[0]` is `undefined`). Line 38 passes `{ member: undefined }` to `views/members/view.ejs`, which immediately crashes on line 35 when executing `<%= member.name.charAt(0) %>` (`TypeError: Cannot read properties of undefined`).
- **Reproduction Steps:**
  1. Navigate to `/members/1/update`.
  2. Change a field and click "Update Member".
  3. The browser is redirected to `/members/student`.
  4. The page crashes with `TypeError: Cannot read properties of undefined (reading 'name')`.
- **Minimal Fix Snippet:**
  In [routes/members.js:59](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L59), redirect to the member ID or member index:
  ```javascript
  // routes/members.js line 59
  res.redirect(`/members/${member_id}`);
  ```

---

### [UI-01] Critical: Navbar Inverts Authentication State & Breaks Mobile Menu
- **Explanation:** In [views/includes/nav.ejs:29-60](file:///home/mocha/Desktop/Shelfwise/views/includes/nav.ejs#L29-L60), the template checks:
  `<% if(!locals.currUser) { console.log(locals); %>`
  Inside this unauthenticated block, it renders a "Log Out" button (`/staff/logout`) and the collapsing wrapper `<div class="collapse navbar-collapse" id="shelfwiseNavbar">`.
  In the `else` (authenticated) block, it renders a "Log In" button (`/staff/login`) and omits the collapsible navbar div entirely. As a result:
  - Logged-out users see "Log Out".
  - Logged-in users see "Log In".
  - Logged-in users on mobile have a broken hamburger menu because the target `#shelfwiseNavbar` does not exist in the DOM.
- **Reproduction Steps:**
  1. Open the site in an unauthenticated window.
  2. Inspect the top right button in the navbar: it says "Log Out".
  3. Log in as a staff member.
  4. Inspect the top right button: it says "Log In".
- **Minimal Fix Snippet:**
  Invert the conditional check in [views/includes/nav.ejs](file:///home/mocha/Desktop/Shelfwise/views/includes/nav.ejs):
  ```ejs
  <!-- views/includes/nav.ejs -->
  <div class="collapse navbar-collapse" id="shelfwiseNavbar">
    <ul class="navbar-nav mx-auto text-center my-2 my-lg-0">
      <li class="nav-item"><a class="nav-link px-3" href="/">Home</a></li>
      <li class="nav-item"><a class="nav-link px-3" href="/books">Books</a></li>
      <li class="nav-item"><a class="nav-link px-3" href="/members">Members</a></li>
      <% if (locals.currUser) { %>
        <li class="nav-item"><a class="nav-link px-3" href="/staff/signup">Add Staff</a></li>
      <% } %>
    </ul>
    <div class="navbar-nav-action text-center text-lg-end my-2 my-lg-0">
      <% if (locals.currUser) { %>
        <a href="/staff/logout" class="btn btn-brand px-4 py-2 fw-semibold rounded-pill text-decoration-none">Log Out</a>
      <% } else { %>
        <a href="/staff/login" class="btn btn-brand px-4 py-2 fw-semibold rounded-pill text-decoration-none">Log In</a>
      <% } %>
    </div>
  </div>
  ```

---

### [SQL-01] Critical: Stray Syntax Error in `data.sql` Prevents Database Seeding
- **Explanation:** Line 1 of [data.sql](file:///home/mocha/Desktop/Shelfwise/data.sql#L1) starts with `= START TRANSACTION;`. The leading equals sign (`=`) is invalid SQL syntax. Executing `source data.sql` or `mysql -u ... < data.sql` fails immediately on line 1 with `ERROR 1064 (42000): You have an error in your SQL syntax near '= START TRANSACTION' at line 1`.
- **Reproduction Steps:**
  1. Run `mysql -u root -p libManagSystem < data.sql`.
  2. Observe immediate syntax error and termination of import.
- **Minimal Fix Snippet:**
  Remove the stray `=` on line 1 of [data.sql](file:///home/mocha/Desktop/Shelfwise/data.sql#L1):
  ```sql
  -- data.sql line 1
  START TRANSACTION;
  ```

---

### [ROUTE-01] High: Book Deletion Route Missing Leading Slash Causes 404
- **Explanation:** In [routes/books.js:79](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L79), the route is defined as:
  `router.get(':book_id/delete', ...)` (missing the leading `/`).
  In Express 5 with router mounting (`app.use('/books', booksRouter)`), paths missing the leading slash produce an invalid regex layer (`[ undefined ]`), preventing `/books/1/delete` from matching. The request falls through to the 404 handler.
- **Reproduction Steps:**
  1. Navigate to `/books/1`.
  2. Click the "Delete" button (`/books/1/delete`).
  3. Observe 404 Page Not Found error.
- **Minimal Fix Snippet:**
  Add the leading slash in [routes/books.js:79](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L79):
  ```javascript
  router.get('/:book_id/delete', wrapAsync(async (req, res) => {
  ```

---

### [ROUTE-02] High: Member Deletion Form Posts to Non-Existent POST Route
- **Explanation:** In [views/members/view.ejs:139](file:///home/mocha/Desktop/Shelfwise/views/members/view.ejs#L139), the delete button is rendered inside:
  `<form action="/members/<%= member.member_id %>/delete" method="POST">`
  However, [routes/members.js:63-71](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L63-L71) only defines `router.get('/:member_id/delete', ...)`. Submitting the form issues a `POST` request, which returns 404.
- **Reproduction Steps:**
  1. Navigate to `/members/1`.
  2. Click the "Delete Member" button and confirm the modal prompt.
  3. Observe 404 Page Not Found error.
- **Minimal Fix Snippet:**
  Change the handler in [routes/members.js:63](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L63) to `router.post`:
  ```javascript
  router.post('/:member_id/delete', wrapAsync(async (req, res) => {
  ```

---

### [SEC-02] High: Destructive Deletions Accessible via GET Without CSRF Protection
- **Explanation:** Both books ([routes/books.js:78](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L78)) and members ([routes/members.js:63](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L63)) define deletion on `GET` requests. State-changing `GET` requests violate RFC 7231 (HTTP idempotency) and are vulnerable to Cross-Site Request Forgery (CSRF). A malicious web page embedding `<img src="http://localhost:4000/members/2/delete">` or browser prefetching can permanently delete database rows without user consent.
- **Reproduction Steps:**
  1. Log in as staff.
  2. Enter `http://localhost:4000/members/5/delete` directly into the browser URL bar.
  3. Observe member 5 is deleted immediately with no confirmation or POST body required.
- **Minimal Fix Snippet:**
  Ensure deletion routes exclusively use `POST` (or `DELETE` via `method-override`):
  ```javascript
  // In routes/books.js and routes/members.js:
  router.post('/:id/delete', wrapAsync(async (req, res) => { ... }));
  ```

---

### [BUG-03] High: Adding Book with "Other" Category Crashes with SQL Type Error
- **Explanation:** In [views/books/new.ejs:131, 143](file:///home/mocha/Desktop/Shelfwise/views/books/new.ejs#L131-L143), the dropdown includes `<option value="other">Other (Add new category)</option>` with an input field named `new_category_name`. When selected, the form submits `category_id: "other"`. In [routes/books.js:125](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L125), `req.body.category_id` is passed directly into `INSERT INTO books (..., category_id, ...) VALUES (..., ?, ...)`. MySQL throws `ER_TRUNCATED_WRONG_VALUE_FOR_FIELD: Incorrect integer value: 'other'` because `category_id` is an `INT` column.
- **Reproduction Steps:**
  1. Navigate to `/books/new`.
  2. Select "Other (Add new category)" in the Category dropdown and enter "Robotics".
  3. Submit the form.
  4. Server throws a 500 error (`Incorrect integer value: 'other' for column 'category_id'`).
- **Minimal Fix Snippet:**
  In [routes/books.js:120-136](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L120-L136), handle category creation:
  ```javascript
  let resolvedCategoryId = req.body.category_id;
  if (resolvedCategoryId === 'other' && req.body.new_category_name) {
    const [catResult] = await db.query(
      'INSERT INTO category (category_name) VALUES (?)',
      [req.body.new_category_name.trim()]
    );
    resolvedCategoryId = catResult.insertId;
  }
  ```

---

### [SEC-03] High: Staff Registration Guarded by Login (Deadlock)
- **Explanation:** On [views/staff/login.ejs:82](file:///home/mocha/Desktop/Shelfwise/views/staff/login.ejs#L82), unauthenticated users are told *"Need a staff account? Sign Up"*, linking to `/staff/signup`. However, in [routes/staff.js:52, 58](file:///home/mocha/Desktop/Shelfwise/routes/staff.js#L52-L58), both `GET /staff/signup` and `POST /staff/signup` are guarded by `requireAuth`. Unauthenticated visitors clicking "Sign Up" are redirected straight back to `/staff/login` with flash error *"Please log in first."* On a fresh deployment with an empty database, no administrator or staff member can ever log in to create the initial account.
- **Reproduction Steps:**
  1. Open an unauthenticated session and visit `/staff/login`.
  2. Click the "Sign Up" link.
  3. Observe redirection back to `/staff/login` with "Please log in first."
- **Minimal Fix Snippet:**
  Either allow signup if no staff accounts exist in the database (bootstrap mode), or remove the public "Sign Up" link from the login screen and place it strictly within the authenticated staff portal:
  ```html
  <!-- Remove from views/staff/login.ejs:80-87 -->
  <!-- Move staff invitation / creation exclusively inside the authenticated navbar -->
  ```

---

### [ERR-01] High: Global Error Handler Suppresses Status Codes & Has Duplicate Handler
- **Explanation:** In [index.js:105-109](file:///home/mocha/Desktop/Shelfwise/index.js#L105-L109):
  ```javascript
  app.use((err, req, res, next) => {
    let { status = 500, message = 'Something went wrong' } = err;
    res.render('error.ejs', { err });
    // res.status(status).send(message);
  });
  ```
  The call `res.status(status)` was commented out. Every error (including 404 Page Not Found and 500 Database Failures) returns HTTP `200 OK` to the browser and API clients.
  Furthermore, lines 112-116 define a redundant second error handler that attempts `res.status(500).send('Page Not Found')`, which triggers `ERR_HTTP_HEADERS_SENT` if headers were already sent, and confusingly prints `"Page Not Found"` for status 500.
- **Reproduction Steps:**
  1. Request `curl -I http://localhost:4000/nonexistent-page-xyz`.
  2. Inspect the HTTP status line: `HTTP/1.1 200 OK` (expected `404 Not Found`).
- **Minimal Fix Snippet:**
  Replace both handlers in [index.js:105-116](file:///home/mocha/Desktop/Shelfwise/index.js#L105-L116) with a single robust error handler:
  ```javascript
  // index.js
  app.use((err, req, res, next) => {
    if (res.headersSent) return next(err);
    const status = Number(err.status) || 500;
    res.status(status).render('error.ejs', { err });
  });
  ```

---

### [VULN-01] High: High-Severity Dependencies in `package.json`
- **Explanation:** Running `npm audit` reveals 17 vulnerabilities (6 High, 11 Moderate). High-severity advisories include:
  - `body-parser` (GHSA-27r3-jxmh-p828): Denial of Service via trailing bytes after a compressed request body.
  - `cross-spawn` (GHSA-3xgq-45jj-v275): Regular Expression Denial of Service (ReDoS).
- **Reproduction Steps:**
  1. Run `npm audit` in the repository root.
  2. Inspect report listing 6 High severity CVEs.
- **Minimal Fix Snippet:**
  Update Express and top-level dependencies to audited patch releases via package overrides or `npm audit fix`.

---

## 4. Complete Application Route Table

| HTTP Method | Route Path                   | Auth Required? | Controller Handler                                                                       | View Template Rendered                                                                        | Status & Notes                                              |
| :---------- | :--------------------------- | :------------: | :--------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------- | :---------------------------------------------------------- |
| `GET`       | `/favicon.ico`               |       No       | [index.js:30](file:///home/mocha/Desktop/Shelfwise/index.js#L30)                         | None (204 No Content)                                                                         | **Working**                                                 |
| `GET`       | `/`                          | **Yes (Bug)**  | [index.js:96](file:///home/mocha/Desktop/Shelfwise/index.js#L96)                         | [views/index.ejs](file:///home/mocha/Desktop/Shelfwise/views/index.ejs)                       | **Broken:** Inadvertently placed below `requireAuth`.       |
| `GET`       | `/flash-test`                |      Yes       | [index.js:84](file:///home/mocha/Desktop/Shelfwise/index.js#L84)                         | None (Redirects to `/`)                                                                       | **Working** (Test route)                                    |
| `GET`       | `/staff/login`               |       No       | [routes/staff.js:10](file:///home/mocha/Desktop/Shelfwise/routes/staff.js#L10)           | [views/staff/login.ejs](file:///home/mocha/Desktop/Shelfwise/views/staff/login.ejs)           | **Working**                                                 |
| `POST`      | `/staff/login`               |       No       | [routes/staff.js:15](file:///home/mocha/Desktop/Shelfwise/routes/staff.js#L15)           | None (Redirects to `/`)                                                                       | **Working** (Bcrypt + session regeneration)                 |
| `GET`       | `/staff/signup`              |      Yes       | [routes/staff.js:52](file:///home/mocha/Desktop/Shelfwise/routes/staff.js#L52)           | [views/staff/signup.ejs](file:///home/mocha/Desktop/Shelfwise/views/staff/signup.ejs)         | **Working** (Staff-guarded)                                 |
| `POST`      | `/staff/signup`              |      Yes       | [routes/staff.js:58](file:///home/mocha/Desktop/Shelfwise/routes/staff.js#L58)           | None (Redirects to `/`)                                                                       | **Working**                                                 |
| `GET`       | `/staff/logout`              |       No       | [routes/staff.js:89](file:///home/mocha/Desktop/Shelfwise/routes/staff.js#L89)           | None (Redirects to `/staff/login`)                                                            | **Working** (Changed to GET)                                |
| `GET`       | `/books`                     |      Yes       | [routes/books.js:7](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L7)             | [views/books/books.ejs](file:///home/mocha/Desktop/Shelfwise/views/books/books.ejs)           | **Working**                                                 |
| `GET`       | `/books/new`                 |      Yes       | [routes/books.js:16](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L16)           | [views/books/new.ejs](file:///home/mocha/Desktop/Shelfwise/views/books/new.ejs)               | **Working**                                                 |
| `POST`      | `/books`                     |      Yes       | [routes/books.js:118](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L118)         | None (Redirects to `/books`)                                                                  | **Defective:** Crashes if category is "other".              |
| `GET`       | `/books/:book_id`            |      Yes       | [routes/books.js:28](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L28)           | [views/books/view.ejs](file:///home/mocha/Desktop/Shelfwise/views/books/view.ejs)             | **Working**                                                 |
| `GET`       | `/books/:book_id/update`     |      Yes       | [routes/books.js:41](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L41)           | [views/books/update.ejs](file:///home/mocha/Desktop/Shelfwise/views/books/update.ejs)         | **Working**                                                 |
| `POST`      | `/books/:book_id/update`     |      Yes       | [routes/books.js:88](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L88)           | None (Redirects to `/books/:book_id`)                                                         | **Corruptive:** Overwrites `available_copies`.              |
| `GET`       | `/books:book_id/delete`      |      Yes       | [routes/books.js:78](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L78)           | None (Redirects to `/books`)                                                                  | **Broken:** Missing slash in path prevents matching.        |
| `GET`       | `/members`                   |      Yes       | [routes/members.js:6](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L6)         | [views/members/members.ejs](file:///home/mocha/Desktop/Shelfwise/views/members/members.ejs)   | **Defective:** Shows 0 active loans for all members.        |
| `GET`       | `/members/new`               |      Yes       | [routes/members.js:15](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L15)       | [views/members/new.ejs](file:///home/mocha/Desktop/Shelfwise/views/members/new.ejs)           | **Working**                                                 |
| `POST`      | `/members`                   |      Yes       | [routes/members.js:22](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L22)       | None (Redirects to `/members`)                                                                | **Working**                                                 |
| `GET`       | `/members/:member_id`        |      Yes       | [routes/members.js:32](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L32)       | [views/members/view.ejs](file:///home/mocha/Desktop/Shelfwise/views/members/view.ejs)         | **Defective:** Missing active loans/fines aggregation.      |
| `GET`       | `/members/:member_id/update` |      Yes       | [routes/members.js:42](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L42)       | [views/members/update.ejs](file:///home/mocha/Desktop/Shelfwise/views/members/update.ejs)     | **Working**                                                 |
| `POST`      | `/members/:member_id/update` |      Yes       | [routes/members.js:52](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L52)       | None                                                                                          | **Broken:** Redirects to `/members/${member_type}` (crash). |
| `GET`       | `/members/:member_id/delete` |      Yes       | [routes/members.js:63](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L63)       | None (Redirects to `/members`)                                                                | **Insecure:** GET request performs deletion.                |
| `POST`      | `/members/:member_id/delete` |      Yes       | **Missing**                                                                              | None                                                                                          | **Broken:** Form in `view.ejs` posts here (404).            |
| `GET`       | `/circulation/issue`         |      Yes       | [routes/circulation.js:6](file:///home/mocha/Desktop/Shelfwise/routes/circulation.js#L6) | [views/circulation/view.ejs](file:///home/mocha/Desktop/Shelfwise/views/circulation/view.ejs) | **Broken:** Throws SQL error `ER_BAD_FIELD_ERROR`.          |
| `POST`      | `/circulation/issue`         |      Yes       | **Missing**                                                                              | None                                                                                          | **Broken:** Form in `view.ejs` posts here (404).            |
| `GET`       | `/circulation/return`        |      Yes       | **Missing**                                                                              | None                                                                                          | **Missing:** Linked on homepage card (404).                 |
| `GET`       | `/issues/current`            |      Yes       | **Missing**                                                                              | None                                                                                          | **Missing:** Linked on homepage card (404).                 |
| `GET`       | `/issues/overdue`            |      Yes       | **Missing**                                                                              | None                                                                                          | **Missing:** Linked on homepage card (404).                 |
| `GET`       | `/fines`                     |      Yes       | **Missing**                                                                              | None                                                                                          | **Missing:** Linked on homepage card (404).                 |
| `ALL`       | `/{*splat}`                  |      Any       | [index.js:101](file:///home/mocha/Desktop/Shelfwise/index.js#L101)                       | [views/error.ejs](file:///home/mocha/Desktop/Shelfwise/views/error.ejs)                       | **Working** (Wildcard catch-all)                            |

---

## 5. Verified "Working Correctly" Mechanisms

1. **SQL Injection Resistance:**
   All executed queries in [routes/staff.js](file:///home/mocha/Desktop/Shelfwise/routes/staff.js), [routes/books.js](file:///home/mocha/Desktop/Shelfwise/routes/books.js), and [routes/members.js](file:///home/mocha/Desktop/Shelfwise/routes/members.js) utilize parameterized placeholders (`?`). No string concatenation was found in SQL statements.
2. **Staff Credential Hashing & Verification:**
   Staff passwords in [routes/staff.js:69](file:///home/mocha/Desktop/Shelfwise/routes/staff.js#L69) are hashed using `bcrypt` with `SALT_ROUNDS = 10`. Password comparison in login uses `await bcrypt.compare(password, staff.password)`.
3. **Session Fixation Prevention:**
   [routes/staff.js:37-39](file:///home/mocha/Desktop/Shelfwise/routes/staff.js#L37-L39) properly invokes `req.session.regenerate()` immediately upon successful credential validation before assigning `staffId` and `staffName`.
4. **Session Persistence & Storage:**
   Sessions are stored in MySQL using `express-mysql-session` ([index.js:46-48](file:///home/mocha/Desktop/Shelfwise/index.js#L46-L48)), ensuring session persistence across server restarts.
5. **Mandatory Environment Guards:**
   [index.js:3-5](file:///home/mocha/Desktop/Shelfwise/index.js#L3-L5) throws an explicit startup error if `process.env.SESSION_SECRET` is missing.
6. **XSS Output Sanitization:**
   EJS templates systematically use HTML-escaped output tags (`<%= %>`) rather than unescaped tags (`<%- %>`) for all user-provided data (e.g. titles, authors, names, emails).
7. **Flash Notification System:**
   `connect-flash` is cleanly wired in [index.js:66-76](file:///home/mocha/Desktop/Shelfwise/index.js#L66-L76) and rendered via [views/components/flash.ejs](file:///home/mocha/Desktop/Shelfwise/views/components/flash.ejs) with auto-dismiss timers and accessible roles.

---

## 6. Prioritized Top 10 Fix Order

1. **Fix `data.sql` Syntax Error (`SQL-01`):** Remove the leading `=` on line 1 so that the database can be initialized and seeded cleanly.
2. **Restore Public Homepage Access (`SEC-01`):** Move `app.get('/', ...)` above `app.use(requireAuth)` in [index.js](file:///home/mocha/Desktop/Shelfwise/index.js) so visitors can view the landing page.
3. **Correct Inverted Navbar Authentication Logic (`UI-01`):** Fix `views/includes/nav.ejs` so "Log In" displays when logged out, "Log Out" displays when logged in, and the mobile collapsible container wraps navigation properly.
4. **Fix Member Update Redirect Crash (`BUG-02`):** In [routes/members.js:59](file:///home/mocha/Desktop/Shelfwise/routes/members.js#L59), redirect to `/members/${member_id}` instead of `/members/${member_type}` to prevent uncaught view exceptions.
5. **Fix Book Update Inventory Corruption (`DATA-01`):** Update [routes/books.js:111](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L111) to compute availability from actual active loans instead of overwriting `available_copies` with `total_copies`.
6. **Repair Circulation Issue Controller & Query (`BUG-01`):** In [routes/circulation.js](file:///home/mocha/Desktop/Shelfwise/routes/circulation.js), subquery active loans, pass arrays to the view, and implement the missing `POST /circulation/issue` handler.
7. **Fix Book Delete Route Path (`ROUTE-01`):** Change `router.get(':book_id/delete')` to `router.post('/:book_id/delete')` in [routes/books.js:79](file:///home/mocha/Desktop/Shelfwise/routes/books.js#L79).
8. **Fix Member Delete Route Method (`ROUTE-02` & `SEC-02`):** Add `router.post('/:member_id/delete')` to [routes/members.js](file:///home/mocha/Desktop/Shelfwise/routes/members.js) to match the view's form submission.
9. **Fix Category Creation in Book Form (`BUG-03`):** In `POST /books`, check if `category_id === 'other'` and insert into `category` first before inserting the book record.
10. **Fix Global Error Handler Status Codes (`ERR-01`):** Uncomment and set `res.status(status)` in [index.js:105-109](file:///home/mocha/Desktop/Shelfwise/index.js#L105-L109), and delete the conflicting second error handler.


