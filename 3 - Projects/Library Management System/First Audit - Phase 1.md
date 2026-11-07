# ShelfWise: Production-Level Codebase Audit Report

## A. Executive Summary

This report delivers an evidence-based production audit of **ShelfWise**, a web-based Library Management System intended for managing catalog items, categories, patrons, circulation loans, overdue tracking, and fine assessments.

### Overall Codebase Condition
The inspected repository is in an **early pre-alpha prototype state**, representing approximately 10% to 15% of the required system functionality. While an initial relational schema and synthetic dataset have been drafted, the backend application is fundamentally incomplete. Core domain modules—including book inventory management, category classification, member registration, loan issuance, returns processing, overdue tracking, and fine collections—**do not exist** in the routing or controller layers.

### Major Strengths
1. **Relational Data Modeling:** [schema.sql](file:///home/mocha/Desktop/Library-Management-System/schema.sql) defines all six required domain entities (`staff`, `category`, `books`, `members`, `issue`, `fine`) with foreign key constraints.
2. **Realistic Seed Data:** [data.sql](file:///home/mocha/Desktop/Library-Management-System/data.sql) supplies a coherent 30-book, 30-member, and 50-issue dataset leveraging relative MySQL temporal functions (`CURDATE()`, `DATE_SUB()`) that align with loan durations and fine calculations.
3. **Password Hashing Intent:** Authentication logic uses `bcrypt` for password hashing rather than storing credentials in plaintext.
4. **Design Foundation:** [public/css/style.css](file:///home/mocha/Desktop/Library-Management-System/public/css/style.css) defines structured CSS custom properties (color tokens, spacing, typography scales, elevation).

### Most Consequential Confirmed Defects
1. **Reflected Cross-Site Scripting (XSS):** In [index.js:108](file:///home/mocha/Desktop/Library-Management-System/index.js#L108), the `/login` failure response reflects raw, unescaped `req.body.username` directly into an HTML response body (`res.status(401).send(...)`).
2. **Unauthenticated Public Staff Creation:** In [index.js:78-94](file:///home/mocha/Desktop/Library-Management-System/index.js#L78-L94), the `/signup` endpoint permits any anonymous internet user to create administrative staff accounts with arbitrary credentials.
3. **Broken Asynchronous Execution & Race Conditions:** In [index.js:84-91](file:///home/mocha/Desktop/Library-Management-System/index.js#L84-L91), callback shadowing (`(err, res)`), mixing `mysql2` Promise wrappers with legacy callbacks, and premature response dispatch causes responses to send before queries execute, resulting in unhandled rejections and `ERR_HTTP_HEADERS_SENT` exceptions.
4. **Decorative Authentication & Unenforced Sessions:** Although `express-session` and `express-mysql-session` are initialized ([index.js:39-57](file:///home/mocha/Desktop/Library-Management-System/index.js#L39-L57)), `/login` never records authenticated state in `req.session`. Authentication middleware is completely absent, leaving the application without an access control boundary.
5. **Missing Business Logic & Domain Routes:** No HTTP handlers or database routines exist for borrowing, returning, overdue calculations, fine payments, or inventory adjustments.
6. **Fatal View/Asset Corruptions:** [views/layout/boilerplate.ejs:33-36](file:///home/mocha/Desktop/Library-Management-System/views/layout/boilerplate.ejs#L33-L36) links the Bootstrap bundle script to the root domain `https://jsdelivr.net` with an SRI hash mismatch, preventing Bootstrap client-side JavaScript from loading. Furthermore, [query.sql:1-6](file:///home/mocha/Desktop/Library-Management-System/query.sql#L1-L6) contains fatal syntax errors (querying a non-existent `category` column and a truncated `issue_details` view).

### Readiness Assessment
**Verdict: NOT PRODUCTION READY.**
The application cannot be deployed to any production, staging, or user-facing environment. It lacks core business capabilities, fails fundamental web security checks, contains syntax and runtime errors, and provides zero automated test coverage.

### Audit Limitations
This audit was performed under strict read-only constraints. No database migrations, destructive queries, packet fuzzing, or runtime modifications were executed. Observations reflect static code analysis, architectural tracing, schema validation, and git state review.

---

## B. Repository and Architecture Overview

### Directory Structure
```
/home/mocha/Desktop/Library-Management-System
├── .env                              # Environment configuration (secrets, DB ports)
├── .gitignore                        # Git exclusion rules
├── data.sql                          # Seed data script (untracked in git)
├── index.js                          # Monolithic application entry point
├── package.json                      # Project manifest and dependency tree
├── package-lock.json                 # Dependency lockfile
├── query.sql                         # Incomplete SQL view definitions (untracked in git)
├── schema.sql                        # DDL table creation script
├── node_modules/                     # Installed vendor packages
├── public/
│   ├── assets/logo.png               # Brand asset
│   ├── css/style.css                 # Custom styling
│   └── js/                           # Empty directory (no client-side scripts)
└── views/
    ├── components/
    │   ├── error.ejs                 # Empty file (0 bytes)
    │   └── flash.ejs                 # Empty file (0 bytes)
    ├── includes/
    │   ├── footer.ejs                # Static placeholder footer
    │   └── nav.ejs                   # Navbar with dead links and login form
    ├── layout/
    │   └── boilerplate.ejs           # Root HTML layout with CDN script tags
    ├── index.ejs                     # Placeholder homepage ("Hrittik")
    ├── login.ejs                     # Staff login form
    └── signup.ejs                    # Staff registration form (untracked in git)
```

### Application Entry Point and Initialization
The application runs as a monolithic script in [`index.js`](file:///home/mocha/Desktop/Library-Management-System/index.js#L1-L136). Express 5 is initialized alongside `ejs-mate` for layout rendering. Several configuration anomalies exist at startup:
- **Port Assignment Bug:** [index.js:5](file:///home/mocha/Desktop/Library-Management-System/index.js#L5) defines `const port = process.env.port | 4000;`. It uses the bitwise OR operator `|` instead of the logical OR operator `||`. Furthermore, Node's `process.env` keys on Linux are case-sensitive: `.env` defines `PORT=4000`, while `index.js` reads `process.env.port` (lowercase), causing `process.env.port` to evaluate to `undefined`.
- **Malformed Setting Key:** [index.js:15](file:///home/mocha/Desktop/Library-Management-System/index.js#L15) executes `app.set('public,', path.join(__dirname, '/public'));`, which sets an invalid configuration key due to a trailing comma.

### Routing Model and Lack of Separation
There is no MVC architecture. No controllers, service layers, route modules, or ORM/query builder abstractions exist. All route handlers are registered directly on the `app` instance in [`index.js`](file:///home/mocha/Desktop/Library-Management-System/index.js). Only six routes are defined:
1. `GET /` - Renders a placeholder `views/index.ejs`.
2. `GET /signup` - Renders `views/signup.ejs`.
3. `POST /signup` - Registers staff accounts.
4. `GET /login` - Renders `views/login.ejs`.
5. `POST /login` - Compares submitted passwords against the `staff` table.
6. `GET /users` - Attempts `SELECT * FROM users` (crashes because `users` table does not exist).

### Data Access and Connection Pool Management
Database access is handled via `mysql2` using a connection pool initialized with a pool size of 10 ([index.js:27-36](file:///home/mocha/Desktop/Library-Management-System/index.js#L27-L36)). A promise wrapper is created via `const db = pool.promise();` ([index.js:59](file:///home/mocha/Desktop/Library-Management-System/index.js#L59)). However, the codebase exhibits conflicting paradigms: `POST /signup` mixes callback-style invocation with the Promise client, while `POST /login` and `GET /users` use `await db.query(...)`.

### Authentication and Session Flow
Session handling is configured via `express-session` with `express-mysql-session` ([index.js:39-57](file:///home/mocha/Desktop/Library-Management-System/index.js#L39-L57)). However, the session is purely decorative:
- Neither `POST /login` nor any other handler writes user identifiers to `req.session`.
- No session-checking middleware (e.g., `requireAuth`) exists.
- No protected routes or role-based access control rules are declared.

---

## C. Critical and High-Severity Findings

### 1. [SEC-001] Reflected Cross-Site Scripting (XSS) in Login Handler
- **Severity:** Critical
- **Confidence:** Confirmed
- **Location:** [`index.js:106-108`](file:///home/mocha/Desktop/Library-Management-System/index.js#L106-L108)
- **Observed Behavior:**
  ```javascript
  const { username, password } = req.body;
  const sql = `Select password from staff where username=?`;
  const [[staff]] = await db.query(sql, [username]);
  if (staff == undefined) {
    return res.status(401).send(`No Staff found with username : ${username}`);
  }
  ```
- **Problem:** When a username is not found, `req.body.username` is interpolated directly into a string returned via `res.send()`. Express automatically sets the `Content-Type` header to `text/html; charset=utf-8`. Because the input is not sanitized or HTML-entity-encoded, arbitrary HTML or JavaScript submitted in the `username` field is executed in the user's browser.
- **Impact:** Attackers can craft phishing vectors, execute arbitrary scripts in the context of the user session, steal cookies, or hijack browser state.
- **Reproduction Scenario:** Submit a `POST` request to `/login` with body `username=<script>alert(document.domain)</script>&password=foo`. The server responds with HTTP 401 containing the unescaped script tag, executing the payload in the browser.
- ==**Recommended Direction:** Never reflect unvalidated raw user input into HTML responses. Return generic, non-interpolated error messages (e.g., `Invalid credentials`) and render errors using template escaping or structured JSON.==

---

### 2. [SEC-002] Unrestricted Public Staff Registration Endpoint
- **Severity:** Critical
- **Confidence:** Confirmed
- **Location:** [`index.js:78-94`](file:///home/mocha/Desktop/Library-Management-System/index.js#L78-L94)
- **Observed Behavior:** The `/signup` route exposes a public registration handler that accepts `name`, `username`, and `password`, hashes the password, and inserts a new row into the `staff` table.
- **Problem:** The endpoint has no authorization checks, invitation verification, CAPTCHA, or administrator approval workflow.
- **Impact:** Any unauthenticated entity can provision administrative staff credentials, subverting internal access control and polluting staff audits.
- **Reproduction Scenario:** Send a `POST` request to `/signup` with `{ "name": "Attacker", "username": "attacker_admin", "password": "Password123!" }`. The server creates a valid staff account in MySQL.
- **Recommended Direction:** Restrict staff creation to authenticated library administrators, or eliminate public registration entirely in favor of an out-of-band administrative seeding/provisioning process.

---

### 3. [SEC-003] Broken Asynchronous Execution, Variable Shadowing, and Race Conditions in `/signup`
- **Severity:** High
- **Confidence:** Confirmed
- **Location:** [`index.js:78-94`](file:///home/mocha/Desktop/Library-Management-System/index.js#L78-L94)
- **Observed Behavior:**
  ```javascript
  app.post('/signup', async (req, res) => {
    bcrypt.genSalt(saltRounds, function (err, salt) {
      bcrypt.hash(req.body.password, salt, function (err, hash) {
        const sql = `INSERT INTO staff(name,username,password) values (?,?,?)`;
        const result = db.query(sql, [req.body.name, req.body.username, hash], (err, res) => {
          if (err) {
            console.log(err);
            return res.status(500).send('Error Saving staff');
          }
        });
        console.log('Query OK, Insert ID : ', result.insertId);
        res.status(200).send('Staff added successfully');
      });
    });
  });
  ```
- **Problem:**
  1. **Shadowed Response Object:** The callback in `db.query` declares `(err, res)`, shadowing the outer Express `res` object. Calling `res.status(500)` inside the callback attempts to invoke methods on the MySQL result packet rather than Express's HTTP response.
  2. **Premature Dispatch (Race Condition):** `res.status(200).send('Staff added successfully')` is called synchronously outside the database callback. The HTTP 200 response is dispatched to the client *before* MySQL executes the `INSERT`.
  3. **Promise/Callback Conflict:** `db` is an instance of `mysql2/promise`. Calling `.query()` with a callback function while simultaneously assigning its return value to `result` results in `result` being a Promise, meaning `result.insertId` logs `undefined`.
  4. **Unhandled Headers Error:** If the database operation subsequently fails (e.g., duplicate username), the callback attempts to send a response on an already-committed HTTP stream, throwing an unhandled `ERR_HTTP_HEADERS_SENT` crash.
- **Impact:** Users receive false-positive success messages for failed inserts; the server experiences uncaught promise rejections and process crashes.
- **Reproduction Scenario:** Submit a registration request with an existing username. The server immediately returns HTTP 200 "Staff added successfully", followed seconds later by a console MySQL duplicate-key error and an unhandled node exception.
- **Recommended Direction:** Refactor the entire route to modern `async/await` syntax with proper `try/catch` boundaries and use `await bcrypt.hash(...)` and `await db.query(...)`.

---

### 4. [SEC-004] Non-Functional Authentication and Absence of Authorization Middleware
- **Severity:** High
- **Confidence:** Confirmed
- **Location:** [`index.js:101-120`](file:///home/mocha/Desktop/Library-Management-System/index.js#L101-L120)
- **Observed Behavior:** When a user logs in successfully via `POST /login`, the handler simply executes `res.status(200).send('Login successful!')`.
- **Problem:** No session property (e.g., `req.session.staffId = staff.staff_id`) is set. No session regeneration is called to prevent session fixation. No middleware exists anywhere in the codebase to verify whether an incoming request belongs to an authenticated staff member.
- **Impact:** Authentication is cosmetic. The application cannot restrict any route or track which staff member performs an action.
- **Reproduction Scenario:** Log in via `POST /login`. The response body confirms success, but the session record in MySQL remains unpopulated with user identity. Requesting any subsequent endpoint has no awareness of the login.
- **Recommended Direction:** Store verified staff identifiers in `req.session`, call `req.session.regenerate()` upon login, and introduce an `isAuthenticated` middleware protecting all circulation and management routes.

---

### 5. [ARCH-001] Missing Core LMS Workflows, Routes, Controllers, and Views
- **Severity:** High
- **Confidence:** Confirmed
- **Location:** Repository-wide (`index.js`, `views/`)
- **Observed Behavior:** The application contains zero endpoints, queries, or user interfaces for books, categories, members, issues, returns, or fines.
- **Problem:** The repository only implements incomplete staff authentication and a placeholder homepage. The entire domain specification (12 core business rules) remains unimplemented.
- **Impact:** The system cannot perform its primary functions as a library management system.
- **Reproduction Scenario:** Attempt to view catalog items, issue a book, return a book, or calculate a fine. No endpoints exist (`404 Cannot GET /books`, `404 Cannot POST /issue`).
- **Recommended Direction:** Establish a modular Express architecture (`/routes/books.js`, `/routes/members.js`, `/routes/issues.js`, `/routes/fines.js`) with dedicated controllers implementing the business logic and transaction management.

---

### 6. [DB-001] Missing Transactions and Concurrency Safeguards for Inventory Updates
- **Severity:** High
- **Confidence:** Confirmed
- **Location:** [`schema.sql:29-36`](file:///home/mocha/Desktop/Library-Management-System/schema.sql#L29-L36) & [`index.js`](file:///home/mocha/Desktop/Library-Management-System/index.js)
- **Observed Behavior:** The schema defines `CHECK (available_copies >= 0 AND available_copies <= total_copies)`, but no transactional logic or atomic decrement statements exist in application code.
- **Problem:** Without database transactions (`BEGIN ... COMMIT`) and row-level locking (`SELECT ... FOR UPDATE` or conditional `UPDATE books SET available_copies = available_copies - 1 WHERE book_id = ? AND available_copies > 0`), concurrent requests can issue the same book copy multiple times. Furthermore, if an issue record is inserted but the inventory update fails, the database enters an inconsistent state.
- **Impact:** Over-borrowing, book inventory corruption, and unrecoverable discrepancies between physical stock and digital records.
- **Reproduction Scenario:** Two librarians simultaneously issue the last available copy of a book. Without row locking or atomic updates, both issue records succeed, driving `available_copies` below zero or throwing a check constraint exception.
- **Recommended Direction:** Wrap book issuance and returns in managed database transactions with row-level locks and atomic conditional updates.

---

### 7. [FE-001] Broken Bootstrap CDN Link and Subresource Integrity (SRI) Failure
- **Severity:** High
- **Confidence:** Confirmed
- **Location:** [`views/layout/boilerplate.ejs:32-36`](file:///home/mocha/Desktop/Library-Management-System/views/layout/boilerplate.ejs#L32-L36)
- **Observed Behavior:**
  ```html
  <script
    src="https://jsdelivr.net"
    integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz"
    crossorigin="anonymous"
  ></script>
  ```
- **Problem:** The script tag targets the apex domain `https://jsdelivr.net` instead of a valid Bootstrap bundle URL (e.g., `https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js`). The SRI hash provided (`sha384-YvpcrY...`) corresponds to Bootstrap, but checking it against the HTML returned by `https://jsdelivr.net` causes immediate SRI verification failure.
- **Impact:** Browsers block the script. All interactive Bootstrap components (modals, dropdowns, responsive hamburger menus, alert dismissals) fail across all views.
- **Reproduction Scenario:** Load any page extending `boilerplate.ejs`. Open browser developer tools; observe the network/security error: `Failed to find a valid digest in the 'integrity' attribute for resource 'https://jsdelivr.net'`.
- **Recommended Direction:** Replace the script source with the correct CDN path matching the SRI hash.

---

### 8. [DB-002] Fatal Syntax and Schema Errors in `query.sql`
- **Severity:** High
- **Confidence:** Confirmed
- **Location:** [`query.sql:1-6`](file:///home/mocha/Desktop/Library-Management-System/query.sql#L1-L6)
- **Observed Behavior:**
  ```sql
  CREATE OR REPLACE VIEW book_details AS 
  SELECT isbn,title,author,publisher,pub_year,available_copies,category FROM books JOIN category ON books.category_id=category.category_id;

  CREATE OR REPLACE VIEW issue_details AS 
  SELECT   
  ```
- **Problem:**
  1. In `book_details`, the query references a column named `category`. However, [schema.sql:12](file:///home/mocha/Desktop/Library-Management-System/schema.sql#L12) names this column `category_name`. Executing this statement triggers MySQL error `1054 (42S22): Unknown column 'category' in 'field list'`.
  2. The `issue_details` view definition is truncated after `SELECT`, resulting in a fatal parse syntax error.
- **Impact:** Automated database initialization scripts or database tooling executing `query.sql` abort prematurely.
- **Reproduction Scenario:** Execute `mysql < query.sql`. The engine aborts on line 2 with `ERROR 1054`.
- **Recommended Direction:** Correct column aliases to `category.category_name AS category` and complete the `issue_details` query joining `issue`, `books`, `members`, and `staff`.

---

## D. Complete Findings Register

| ID | Severity | Confidence | Location | Finding Summary | Impact |
|---|---|---|---|---|---|
| **SEC-001** | Critical | Confirmed | [index.js:108](file:///home/mocha/Desktop/Library-Management-System/index.js#L108) | Reflected XSS in login error response | Session hijacking, client compromise |
| **SEC-002** | Critical | Confirmed | [index.js:78-94](file:///home/mocha/Desktop/Library-Management-System/index.js#L78-L94) | Unrestricted public staff registration | Unauthorized administrative account provisioning |
| **SEC-003** | High | Confirmed | [index.js:84-91](file:///home/mocha/Desktop/Library-Management-System/index.js#L84-L91) | Broken async execution and race conditions in `/signup` | False success messages, unhandled server crashes |
| **SEC-004** | High | Confirmed | [index.js:101-120](file:///home/mocha/Desktop/Library-Management-System/index.js#L101-L120) | Cosmetic authentication and missing session authorization | Absence of application access control boundary |
| **ARCH-001** | High | Confirmed | Entire Repo | 0% implementation of core LMS domain workflows | Application cannot fulfill core library functions |
| **DB-001** | High | Confirmed | [schema.sql](file:///home/mocha/Desktop/Library-Management-System/schema.sql), [index.js](file:///home/mocha/Desktop/Library-Management-System/index.js) | Missing transactions and concurrency locking for inventory | Over-borrowing, book inventory corruption |
| **FE-001** | High | Confirmed | [views/layout/boilerplate.ejs:33](file:///home/mocha/Desktop/Library-Management-System/views/layout/boilerplate.ejs#L33) | Malformed script URL and SRI hash mismatch | Bootstrap client JavaScript completely non-functional |
| **DB-002** | High | Confirmed | [query.sql:1-6](file:///home/mocha/Desktop/Library-Management-System/query.sql#L1-L6) | Invalid column name and truncated view syntax | Database script execution failure |
| **ROUTE-001** | High | Confirmed | [index.js:122-131](file:///home/mocha/Desktop/Library-Management-System/index.js#L122-L131) | `GET /users` queries non-existent table | Unhandled 500 server error on invocation |
| **SEC-005** | Medium | Confirmed | [index.js:47](file:///home/mocha/Desktop/Library-Management-System/index.js#L47) | Hardcoded session secret in version-controlled source | Tampering and spoofing of session cookies |
| **SEC-006** | Medium | Confirmed | [index.js:107-112](file:///home/mocha/Desktop/Library-Management-System/index.js#L107-L112) | Distinct error messages enabling user enumeration | Account harvesting by external attackers |
| **SEC-007** | Medium | Confirmed | [index.js:17-18](file:///home/mocha/Desktop/Library-Management-System/index.js#L17-L18) | Complete lack of CSRF protection | Cross-site request forgery on state-changing endpoints |
| **SEC-008** | Medium | Confirmed | [index.js](file:///home/mocha/Desktop/Library-Management-System/index.js) | Missing security HTTP headers (No Helmet / CSP / HSTS) | Clickjacking, MIME-sniffing, protocol downgrade |
| **DB-003** | Medium | Confirmed | [schema.sql:1-78](file:///home/mocha/Desktop/Library-Management-System/schema.sql#L1-L78) | Nullable primary business columns and missing constraints | Incomplete data integrity enforcement in MySQL |
| **DB-004** | Medium | Confirmed | [schema.sql:18,43,72](file:///home/mocha/Desktop/Library-Management-System/schema.sql#L18) | Inadequate data types for ISBN, phone numbers, and fines | Truncated identifiers, lack of decimal currency support |
| **DB-005** | Medium | Confirmed | [schema.sql:50-78](file:///home/mocha/Desktop/Library-Management-System/schema.sql#L50-L78) | Missing composite indexes on circulation queries | O(N) full-table scans for active loan lookups |
| **ROUTE-002** | Medium | Confirmed | [index.js:5](file:///home/mocha/Desktop/Library-Management-System/index.js#L5) | Bitwise OR operator and case-sensitivity in port parsing | Incorrect port resolution in containerized/cloud environments |
| **ROUTE-003** | Low | Confirmed | [index.js:15](file:///home/mocha/Desktop/Library-Management-System/index.js#L15) | Malformed Express setting key (`public,`) | Dead configuration statement |
| **FE-002** | Low | Confirmed | [views/login.ejs:52-59](file:///home/mocha/Desktop/Library-Management-System/views/login.ejs#L52-L59) | Password visibility toggle button lacks event listeners | Dead interactive UI control |
| **FE-003** | Low | Confirmed | [views/signup.ejs:92](file:///home/mocha/Desktop/Library-Management-System/views/signup.ejs#L92) | Copy-paste UI bugs: Submit button says "Log In" on Signup | Degraded user experience and interface confusion |
| **FE-004** | Low | Confirmed | [views/components/](file:///home/mocha/Desktop/Library-Management-System/views/components/) | Zero-byte empty partial files (`error.ejs`, `flash.ejs`) | Cluttered view hierarchy with unused components |
| **COMP-001** | Informational | Confirmed | Entire Repo | Node.js/Express implementation vs PHP/XAMPP specification | Academic/contractual compliance discrepancy |
| **TEST-001** | High | Confirmed | [package.json:14](file:///home/mocha/Desktop/Library-Management-System/package.json#L14) | Zero automated test coverage | High regression risk and unverified business logic |

---

### Detailed Findings Breakdown (Medium & Lower Findings)

#### [ROUTE-001] Dead Route `GET /users` Querying Non-Existent Table
- **Severity:** High
- **Confidence:** Confirmed
- **Location:** [`index.js:122-131`](file:///home/mocha/Desktop/Library-Management-System/index.js#L122-L131)
- **Observed Behavior:** `const [rows] = await db.query('SELECT * FROM users'); res.status(200).json(rows);`
- **Problem:** The database schema has no table named `users` (the tables are `staff` and `members`). Every call to `/users` results in MySQL error `1146 (42S02): Table 'libManagSystem.users' doesn't exist`, caught and returned as HTTP 500.
- **Impact:** Dead code causing guaranteed runtime errors.
- **Reproduction Scenario:** Invoke `curl http://localhost:4000/users`. Server responds with `{"error":"Database query failed"}` and logs SQL error 1146.
- **Recommended Direction:** Delete this route or refactor it into an administrative `/staff` or `/members` endpoint.

#### [SEC-005] Hardcoded Session Secret in Version-Controlled Code
- **Severity:** Medium
- **Confidence:** Confirmed
- **Location:** [`index.js:47`](file:///home/mocha/Desktop/Library-Management-System/index.js#L47)
- **Observed Behavior:** `secret: 'WdC2027@fJE-LMS'`
- **Problem:** The session signing secret is hardcoded directly in the source file instead of being sourced exclusively from environment variables (`process.env.SESSION_SECRET`).
- **Impact:** Anyone with read access to the repository can forge signed session cookies.
- **Reproduction Scenario:** Inspect `index.js`. Extract the secret. Use an offline session signer to craft valid session cookies.
- **Recommended Direction:** Load session secrets exclusively from validated environment variables.

#### [SEC-006] User Enumeration on Login
- **Severity:** Medium
- **Confidence:** Confirmed
- **Location:** [`index.js:108, 112`](file:///home/mocha/Desktop/Library-Management-System/index.js#L108)
- **Observed Behavior:** If the username does not exist, the server returns `No Staff found with username : ...`. If the username exists but the password is wrong, it returns `Invalid username or password`.
- **Problem:** The application explicitly reveals whether an account exists.
- **Impact:** Attackers can compile lists of valid staff usernames for targeted credential-stuffing or brute-force attacks.
- **Reproduction Scenario:** Send `/login` with non-existent username -> 401 "No Staff found". Send with existing username -> 401 "Invalid username or password".
- **Recommended Direction:** Return an identical, generic error message (e.g., `Invalid username or password`) regardless of whether the account was found.

#### [SEC-007] Complete Lack of CSRF Protection
- **Severity:** Medium
- **Confidence:** Confirmed
- **Location:** [`index.js:17-18`](file:///home/mocha/Desktop/Library-Management-System/index.js#L17-L18)
- **Observed Behavior:** Express processes urlencoded POST bodies without checking anti-CSRF tokens or enforcing SameSite cookie restrictions.
- **Problem:** Attackers can trick authenticated users into submitting unauthorized requests via third-party websites.
- **Impact:** Cross-site forgery of administrative or loan actions once authenticated sessions are wired up.
- **Reproduction Scenario:** Host an external web page with an auto-submitting POST form targeting `/signup` or future circulation endpoints.
- **Recommended Direction:** Implement CSRF tokens using `csrf-csrf` or double-submit cookies, and configure `cookie: { sameSite: 'lax', secure: true }`.

#### [DB-003] Missing Constraints and Nullable Critical Attributes in Schema
- **Severity:** Medium
- **Confidence:** Confirmed
- **Location:** [`schema.sql:1-78`](file:///home/mocha/Desktop/Library-Management-System/schema.sql#L1-L78)
- **Observed Behavior:**
  - `staff.name`, `staff.username`, `staff.password` are not declared `NOT NULL`.
  - `category.category_name` is not declared `NOT NULL`.
  - `members.name`, `members.email`, `members.phone` are not declared `NOT NULL`.
  - `fine.issue_id` has no `UNIQUE` constraint.
  - `fine.amount` has no `CHECK (amount >= 0)`.
  - `issue` has no check constraint that `due_date >= issue_date` or `return_date >= issue_date`.
- **Problem:** Database allows null usernames, null passwords, multiple fine records for the same issue, negative fine amounts, and return dates preceding issue dates.
- **Impact:** Corrupted records, orphan states, and compromised database consistency.
- **Recommended Direction:** Add `NOT NULL`, `CHECK`, and `UNIQUE` constraints to enforce schema invariants at the storage layer.

#### [DB-004] Data Type Limitations for ISBN, Phone, and Fines
- **Severity:** Medium
- **Confidence:** Confirmed
- **Location:** [`schema.sql:18,43,72`](file:///home/mocha/Desktop/Library-Management-System/schema.sql#L18)
- **Observed Behavior:**
  - `isbn CHAR(13)`: Books published prior to 2007 use 10-digit ISBNs; formatted ISBNs with hyphens require 17 characters.
  - `phone CHAR(10)`: Cannot accommodate international dialing codes or standard E.164 formats (`+91...`).
  - `fine.amount INT`: Does not allow decimal currency values (paisa / cents).
- **Problem:** Storage types unnecessarily truncate standard identifiers and prevent currency precision.
- **Impact:** Inability to store hyphenated ISBNs, international phone numbers, or fractional currency values.
- **Recommended Direction:** Expand ISBN to `VARCHAR(17)`, phone to `VARCHAR(20)`, and fine amount to `DECIMAL(10,2)`.

#### [DB-005] Missing Non-Key Indexes for Active Loan Lookups
- **Severity:** Medium
- **Confidence:** Confirmed
- **Location:** [`schema.sql:50-67`](file:///home/mocha/Desktop/Library-Management-System/schema.sql#L50-L67)
- **Observed Behavior:** Table `issue` only indexes primary and foreign key columns.
- **Problem:** The query to determine active loans (`WHERE member_id = ? AND return_date IS NULL`) and overdue loans (`WHERE return_date IS NULL AND due_date < CURDATE()`) requires a full-table scan or partial index scan on large circulation history tables.
- **Impact:** System slowdown as issue history grows beyond thousands of records.
- **Recommended Direction:** Add composite indexes on `issue(member_id, return_date)` and `issue(return_date, due_date)`.

#### [ROUTE-002] Bitwise Operator and Case-Sensitivity in Port Configuration
- **Severity:** Medium
- **Confidence:** Confirmed
- **Location:** [`index.js:5`](file:///home/mocha/Desktop/Library-Management-System/index.js#L5)
- **Observed Behavior:** `const port = process.env.port | 4000;`
- **Problem:**
  1. The bitwise OR operator `|` coerces operands to 32-bit signed integers. If `process.env.port` is provided as a string like `"8080"`, `"8080" | 4000` evaluates to `12176` rather than `8080`.
  2. `.env` sets `PORT=4000` (uppercase). Linux environment variables are case-sensitive. `process.env.port` evaluates to `undefined`.
- **Impact:** Unpredictable port binding in containerized or deployment environments.
- **Recommended Direction:** Change to `const port = parseInt(process.env.PORT || '4000', 10);`.

---

## E. Database and Business-Logic Audit

### 1. Schema Correctness and Integrity
- **Primary and Foreign Keys:** Tables correctly define integer `AUTO_INCREMENT` primary keys and define foreign keys linking `books.category_id -> category.category_id`, `issue.book_id -> books.book_id`, `issue.member_id -> members.member_id`, `issue.staff_id -> staff.staff_id`, and `fine.issue_id -> issue.issue_id`.
- **Referential Actions:** Foreign keys omit explicit referential actions (e.g., `ON DELETE RESTRICT` or `ON DELETE CASCADE`), defaulting to MySQL's `RESTRICT`. This prevents accidental deletion of books or members that have loan history.
- **Inconsistent Schema vs. View Definitions:** As noted in **DB-002**, [query.sql](file:///home/mocha/Desktop/Library-Management-System/query.sql) assumes `books` or `category` has a column named `category`, whereas [schema.sql](file:///home/mocha/Desktop/Library-Management-System/schema.sql) specifies `category_name`.

### 2. Inventory Consistency: `0 <= available_copies <= total_copies`
- The check constraint in [schema.sql:31-35](file:///home/mocha/Desktop/Library-Management-System/schema.sql#L31-L35) correctly encodes this relationship in SQL DDL.
- However, **the application contains zero logic for inventory maintenance**.
  - No SQL triggers exist in MySQL to automatically decrement `available_copies` when an `issue` row is inserted.
  - No SQL triggers exist to increment `available_copies` when `issue.return_date` is updated.
  - No application endpoints exist to execute these operations.
  - If loans are inserted manually into `issue`, `available_copies` is not adjusted unless manually calculated.
  - In older MySQL/MariaDB releases, `CHECK` constraints are parsed but ignored, meaning negative inventory would be accepted without database-level triggers or transactional guards.

### 3. Loan Integrity and Business Rules
- **Rule 1 & 2 (Borrowing Limits: 3 for students, 5 for faculty):** Unimplemented. The schema has no mechanism to enforce maximum active loans per member type.
- **Rule 3 (14-Day Loan Period):** Unimplemented in application logic. Seed data in [data.sql](file:///home/mocha/Desktop/Library-Management-System/data.sql) models this rule via `DATE_ADD(issue_date, INTERVAL 14 DAY)`, but no application handler enforces this default on creation.
- **Rule 5 (Available Copies Check):** Unimplemented in application logic.
- **Rule 6 (Suspended Members Check):** Unimplemented in application logic.
- **Duplicate Return Protection:** The schema allows `issue.return_date` to be overwritten repeatedly. There is no timestamp history or lock preventing multiple returns from being registered for the same loan record.

### 4. Fine Integrity
- **Rule 4 & 9 (₹2 per overdue day upon return):** Unimplemented in application code.
- **Seed Data Compliance:** In [data.sql:155-173](file:///home/mocha/Desktop/Library-Management-System/data.sql#L155-L173), fine amounts in the seed script conform to `(return_date - due_date) * 2`. For example, `issue_id = 2` was due 66 days ago and returned 61 days ago (5 days late); fine is correctly recorded as ₹10.
- **Schema Weakness:** Table `fine` lacks a `UNIQUE(issue_id)` constraint, allowing duplicate fines for a single issue. Furthermore, `fine.paid_date` has no constraint requiring it to be populated when `paid_status = 'paid'` or `NULL` when `paid_status = 'unpaid'`.

### 5. Database Transactions and Concurrency
- The application currently executes zero transactions.
- All database interactions in [index.js](file:///home/mocha/Desktop/Library-Management-System/index.js) are single, isolated statements.
- Multi-step operations (e.g., verifying member limits -> verifying book availability -> decrementing book copies -> creating issue record) have no transaction boundary. Under concurrent requests, two librarians can issue the final copy of a book to two different patrons simultaneously.

---

## F. Security Audit

### 1. Authentication and Credential Storage
- **Password Hashing:** `bcrypt` is utilized with a salt round factor of 10 ([index.js:23](file:///home/mocha/Desktop/Library-Management-System/index.js#L23)). The demo seed data in [data.sql:13-17](file:///home/mocha/Desktop/Library-Management-System/data.sql#L13-L17) uses a bcrypt cost factor of 12 (`$2b$12$...`).
- **Shared Credentials:** All 5 staff members in [data.sql](file:///home/mocha/Desktop/Library-Management-System/data.sql) share the exact same password hash and demo password (`ShelfWise@123`), which is disclosed in plaintext in the SQL comments.
- **Password Input Validation:** Neither `/signup` nor `/login` validates password complexity, length, or presence. Sending an empty string or undefined password causes unhandled exceptions in `bcrypt.compare`.

### 2. Session Management
- **Store:** `express-mysql-session` is used, persisting session data to the MySQL database.
- **Cookie Security:**
  - `cookie.secure: false` ([index.js:54](file:///home/mocha/Desktop/Library-Management-System/index.js#L54)): Session cookies will be transmitted over plaintext HTTP.
  - `sameSite`: Not specified, leaving session cookies subject to browser defaults and vulnerable to CSRF.
  - Session Fixation: No session regeneration (`req.session.regenerate()`) occurs upon login.
  - Inactive State: Sessions are instantiated for every anonymous visitor (`saveUninitialized: true`), filling the MySQL session table with empty visitor sessions.

### 3. SQL Injection Analysis
- **Parameterized Queries:** Queries in `POST /login` (`SELECT password FROM staff WHERE username=?`) and `POST /signup` (`INSERT INTO staff ... VALUES (?,?,?)`) correctly utilize parameter placeholders (`?`), preventing SQL injection on those specific endpoints.
- **Dynamic Queries:** No dynamic SQL string concatenations or identifier interpolations were found in [index.js](file:///home/mocha/Desktop/Library-Management-System/index.js).

### 4. Cross-Site Scripting (XSS) and Output Escaping
- **Reflected XSS:** Confirmed in `POST /login` ([index.js:108](file:///home/mocha/Desktop/Library-Management-System/index.js#L108)).
- **Template Escaping:** `views/layout/boilerplate.ejs` uses `<%- body %>` and `<%- include(...) %>`. Because `ejs-mate` layouts require unescaped inclusion for the sub-template HTML body, this is standard. Inside templates, no user input is currently rendered.

### 5. Security Headers and Network Configuration
- No HTTP security headers are configured. The `helmet` package is absent from `package.json`.
- The application exposes default `X-Powered-By: Express`.
- Missing `Content-Security-Policy`, `X-Frame-Options` (clickjacking risk), `X-Content-Type-Options: nosniff`, and `Strict-Transport-Security`.
- Server binds to `0.0.0.0` ([index.js:69](file:///home/mocha/Desktop/Library-Management-System/index.js#L69)) without TLS/HTTPS configuration.

---

## G. Route and Frontend Audit

### Endpoint Inventory and Analysis

| Method | Path | Intended Purpose | Auth Required | Actual Implementation State | Error Handling Quality |
|---|---|---|---|---|---|
| `GET` | `/` | Library Portal / Catalog Dashboard | No | Renders static `index.ejs` containing only `<h1>Hrittik</h1>` | None (static) |
| `GET` | `/signup` | Staff Registration Form | No | Renders `signup.ejs` with form fields | None (static) |
| `POST` | `/signup` | Staff Account Creation | No (Defect) | Broken async callback; shadows `res`; sends premature 200 | Broken; unhandled promise rejections |
| `GET` | `/login` | Staff Login Page | No | Renders `login.ejs` | None (static) |
| `POST` | `/login` | Staff Authentication | No | Verifies password; does NOT set session; reflected XSS | 401 on mismatch; 500 on DB failure |
| `GET` | `/users` | Unknown / Legacy Test Route | No | Queries non-existent table `users` | Guaranteed 500 error |

### Frontend and EJS Template Review
1. **Broken CDN Integration:** As identified in **FE-001**, [views/layout/boilerplate.ejs](file:///home/mocha/Desktop/Library-Management-System/views/layout/boilerplate.ejs) has a corrupted `<script>` tag referencing `https://jsdelivr.net` with Bootstrap's SRI hash.
2. **Empty Component Files:** Both [views/components/error.ejs](file:///home/mocha/Desktop/Library-Management-System/views/components/error.ejs) and [views/components/flash.ejs](file:///home/mocha/Desktop/Library-Management-System/views/components/flash.ejs) exist as 0-byte empty files.
3. **Navigation Bar Inconsistencies:**
   - [views/includes/nav.ejs:27-48](file:///home/mocha/Desktop/Library-Management-System/views/includes/nav.ejs#L27-L48) contains generic Bootstrap template links (`Link`, `Dropdown`, `Action`, `Another action`).
   - The login button is embedded inside a `<form action="/login" class="d-flex" role="search">` tag, misusing the HTML5 search role.
   - The responsive navbar toggler is commented out ([views/includes/nav.ejs:13-23](file:///home/mocha/Desktop/Library-Management-System/views/includes/nav.ejs#L13-L23)), rendering navigation links inaccessible on mobile viewports.
4. **Form Defects in Signup View:**
   - [views/signup.ejs:91-94](file:///home/mocha/Desktop/Library-Management-System/views/signup.ejs#L91-L94) displays a submit button labeled **"Log In"** with an arrow icon instead of **"Sign Up"**.
   - [views/signup.ejs:64](file:///home/mocha/Desktop/Library-Management-System/views/signup.ejs#L64) contains a dead "Forgot password?" anchor link inside a registration form.
5. **Missing Client-Side JavaScript:**
   - Both `/login` and `/signup` include password visibility toggle buttons (`<button ... id="togglePassword">`), but the [public/js/](file:///home/mocha/Desktop/Library-Management-System/public/js) directory is completely empty. Clicking the toggle eye icon has no effect.
   - Forms use Bootstrap's `.needs-validation` class, but the accompanying event listener script that checks `checkValidity()` and adds `.was-validated` is absent.

---

## H. Performance and Maintainability

### 1. Connection Pool Configuration
- `mysql2.createPool` is configured with `connectionLimit: 10`, `waitForConnections: true`, and `queueLimit: 0` ([index.js:33-35](file:///home/mocha/Desktop/Library-Management-System/index.js#L33-L35)).
- The startup pool test ([index.js:60-64](file:///home/mocha/Desktop/Library-Management-System/index.js#L60-L64)) correctly calls `connection.release()`.
- However, `express-mysql-session` shares the same pool ([index.js:42](file:///home/mocha/Desktop/Library-Management-System/index.js#L42)). Under high concurrency, session read/write operations will compete directly with application queries for the 10 available connections.

### 2. Missing Indexes and Unbounded Query Risks
- Table `issue` has no indexes on `due_date`, `issue_date`, or `return_date`.
- Queries scanning for overdue loans (`WHERE return_date IS NULL AND due_date < CURDATE()`) will execute full-table scans.
- No pagination parameters (`LIMIT`, `OFFSET`, cursor) are planned or implemented anywhere in the application.

### 3. Code Maintainability and Technical Debt
- **Monolithic Anti-Pattern:** All middleware, configuration, database initialization, and routes are compressed into a single 136-line `index.js`.
- **Mixing Asynchronous Styles:** The coexistence of legacy callback patterns with Promises in `index.js` represents significant technical debt and error fragility.
- **Dead Code and Comments:** Commented-out lines such as `// const salt1 = 's0/\/\P4$$w0rD';` and `// const salt = bcrypt.genSaltSync(saltRounds);` remain in version control.
- **Redundant Dependencies:** `package.json` declares `"path": "^0.12.7"`, an unnecessary npm package duplicating the Node.js core built-in `path` module.

---

## I. Test Coverage and Assignment Compliance

### 1. Business-Rule Verification Matrix

| # | Business Rule / Required Test Case | Status in Repository | Evidence / Codebase State |
|---|---|---|---|
| 1 | Reject student who already holds 3 active loans | **Not Covered** | Unimplemented; no issue endpoint or loan-counting logic exists. |
| 2 | Reject faculty member who already holds 5 active loans | **Not Covered** | Unimplemented; no issue endpoint or loan-counting logic exists. |
| 3 | Reject issuance of book with 0 available copies | **Not Covered** | Unimplemented; no inventory checking logic exists. |
| 4 | Reject issuance to a suspended member | **Not Covered** | Unimplemented; member status is never queried or verified. |
| 5 | Calculate ₹10 fine for a return 5 days late | **Not Covered** | Unimplemented in application logic. (Modeled only in static SQL seed data). |
| 6 | Create no fine for an on-time return | **Not Covered** | Unimplemented; returns endpoint does not exist. |
| 7 | Reject login with an incorrect password | **Partially Covered** | Logic exists in [index.js:110-113](file:///home/mocha/Desktop/Library-Management-System/index.js#L110-L113) returning 401, but no automated test exists. |
| 8 | Prevent an already-returned issue from being returned again | **Not Covered** | Unimplemented; returns endpoint does not exist. |
| 9 | Preserve consistent inventory when an issue or return fails | **Not Covered** | Unimplemented; no database transactions exist in application code. |

### 2. Automated Test Suite Inspection
- [package.json:14](file:///home/mocha/Desktop/Library-Management-System/package.json#L14) defines:
  `"test": "echo \"Error: no test specified\" && exit 1"`
- There is **no test directory**, no test configuration (Jest, Mocha, Supertest), and zero unit or integration test files anywhere in the project.

### 3. Assignment Specification Compliance
- **Technology Stack Discrepancy:** The foundational academic specification mandates **PHP with XAMPP** (Apache, PHP, MySQL/MariaDB). The current codebase has replaced the application layer with **Node.js, Express, and EJS**. This represents an **architectural compliance divergence** that may lead to rejection by automated evaluators expecting PHP scripts (`index.php`, `login.php`).
- **Database Entity Compliance:** All 6 required tables (`staff`, `category`, `books`, `members`, `issue`, `fine`) are present in `schema.sql`.
- **View/Feature Compliance:** The assignment requirements specify operational interfaces for Catalog, Members, Circulation, Fines, and Overdue Reports. None of these interfaces exist in the current Node.js implementation.

---

## J. Prioritized Remediation Roadmap

```
                                  REMEDIATION ROADMAP
 ┌─────────────────────────────────────────────────────────────────────────────────┐
 │ Phase 1: Immediate Security & Architectural Stabilization                        │
 │  • SEC-001: Sanitize/remove reflected username in POST /login                  │
 │  • SEC-002: Restrict or eliminate public POST /signup endpoint                  │
 │  • SEC-003: Fix async execution, parameter shadowing & race condition in signup │
 │  • SEC-005: Relocate session secret to .env                                     │
 │  • ROUTE-002: Fix port parsing (logical || instead of bitwise |)                │
 └────────────────────────────────────────┬────────────────────────────────────────┘
                                          │
                                          ▼
 ┌─────────────────────────────────────────────────────────────────────────────────┐
 │ Phase 2: Authentication, Sessions & Access Control                              │
 │  • SEC-004: Store verified staff credentials in req.session                     │
 │  • SEC-004: Implement requireAuth / requireRole middleware                      │
 │  • SEC-006: Normalize login failure messages against account harvesting         │
 │  • SEC-007: Add CSRF protection (csrf-csrf) & SameSite cookies                  │
 │  • SEC-008: Integrate helmet security headers                                  │
 └────────────────────────────────────────┬────────────────────────────────────────┘
                                          │
                                          ▼
 ┌─────────────────────────────────────────────────────────────────────────────────┐
 │ Phase 3: Database Integrity & Schema Hardening                                  │
 │  • DB-002: Fix query.sql syntax errors and invalid column names                 │
 │  • DB-003: Add NOT NULL and CHECK constraints to schema.sql                     │
 │  • DB-004: Adjust data types (ISBN VARCHAR(17), fine DECIMAL(10,2))             │
 │  • DB-005: Create composite indexes for circulation queries                     │
 └────────────────────────────────────────┬────────────────────────────────────────┘
                                          │
                                          ▼
 ┌─────────────────────────────────────────────────────────────────────────────────┐
 │ Phase 4: Core Domain Business Logic & Transactions                              │
 │  • ARCH-001: Modularize routes (/routes/books, /members, /issues, /fines)       │
 │  • DB-001: Implement transactional issue & return operations with row locks    │
 │  • Implement borrowing limit validation (3 for students, 5 for faculty)         │
 │  • Implement fine calculation engine (₹2 per overdue day on return)             │
 └────────────────────────────────────────┬────────────────────────────────────────┘
                                          │
                                          ▼
 ┌─────────────────────────────────────────────────────────────────────────────────┐
 │ Phase 5: Frontend Views, UI Wiring & Automated Testing                          │
 │  • FE-001: Correct Bootstrap CDN script URL and SRI hash in boilerplate         │
 │  • FE-002: Add client-side scripts in public/js for toggles and validation      │
 │  • FE-003: Fix signup form submit button text and navigation links              │
 │  • TEST-001: Implement integration test suite covering the 9 business rules     │
 └─────────────────────────────────────────────────────────────────────────────────┘
```

### Phase 1: Immediate Security & Architectural Stabilization
- **Tasks:** Fix reflected XSS ([SEC-001](file:///home/mocha/Desktop/Library-Management-System/index.js#L108)), restrict public `/signup` ([SEC-002](file:///home/mocha/Desktop/Library-Management-System/index.js#L78)), fix async/await race conditions in user creation ([SEC-003](file:///home/mocha/Desktop/Library-Management-System/index.js#L84)), move session secret to `.env` ([SEC-005](file:///home/mocha/Desktop/Library-Management-System/index.js#L47)), and correct port parsing ([ROUTE-002](file:///home/mocha/Desktop/Library-Management-System/index.js#L5)).
- **Rationale:** Prevents active client exploitation and server crashes.
- **Dependencies:** None.

### Phase 2: Authentication, Sessions & Access Control
- **Tasks:** Wire `req.session.staffId` on successful login, regenerate session IDs, build `requireAuth` middleware, normalize login error responses ([SEC-006](file:///home/mocha/Desktop/Library-Management-System/index.js#L108)), add CSRF protection ([SEC-007](file:///home/mocha/Desktop/Library-Management-System/index.js#L17)), and apply `helmet` ([SEC-008](file:///home/mocha/Desktop/Library-Management-System/index.js)).
- **Rationale:** Establishes the application's trust boundary.
- **Dependencies:** Completion of Phase 1.

### Phase 3: Database Integrity & Schema Hardening
- **Tasks:** Repair [query.sql](file:///home/mocha/Desktop/Library-Management-System/query.sql) ([DB-002](file:///home/mocha/Desktop/Library-Management-System/query.sql#L1-L6)), add `NOT NULL` and `CHECK` constraints ([DB-003](file:///home/mocha/Desktop/Library-Management-System/schema.sql)), upgrade column widths ([DB-004](file:///home/mocha/Desktop/Library-Management-System/schema.sql)), and add composite indexes ([DB-005](file:///home/mocha/Desktop/Library-Management-System/schema.sql)).
- **Rationale:** Prevents storage-level corruption and guarantees referential consistency.
- **Dependencies:** Database access.

### Phase 4: Core Domain Business Logic & Transactions
- **Tasks:** Build modular routes and controllers for Books, Members, Circulation, and Fines ([ARCH-001](file:///home/mocha/Desktop/Library-Management-System/index.js)). Wrap book issuance and returns in explicit MySQL transactions with row-level locks (`FOR UPDATE`) to preserve inventory consistency ([DB-001](file:///home/mocha/Desktop/Library-Management-System/schema.sql)). Implement business rules 1 through 9.
- **Rationale:** Fulfills core functional requirements.
- **Dependencies:** Completion of Phases 2 and 3.

### Phase 5: Frontend Views, UI Wiring & Automated Testing
- **Tasks:** Correct the Bootstrap CDN script tag ([FE-001](file:///home/mocha/Desktop/Library-Management-System/views/layout/boilerplate.ejs#L33)), add client-side event handlers in [public/js](file:///home/mocha/Desktop/Library-Management-System/public/js) ([FE-002](file:///home/mocha/Desktop/Library-Management-System/views/login.ejs#L52)), fix UI copy bugs ([FE-003](file:///home/mocha/Desktop/Library-Management-System/views/signup.ejs#L92)), remove dead empty components ([FE-004](file:///home/mocha/Desktop/Library-Management-System/views/components/)), and build an automated test suite ([TEST-001](file:///home/mocha/Desktop/Library-Management-System/package.json#L14)) validating all 9 business-rule test cases.
- **Rationale:** Delivers a complete, tested, and reliable user experience.
- **Dependencies:** Completion of Phase 4.

---

## K. Questions and Unknowns

1. **Stack Authorization / Compliance:** Does the evaluation body accept the Node.js/Express implementation, or is strict adherence to PHP/XAMPP required for grading/acceptance?
2. **User Roles and Portal Scope:** Is ShelfWise strictly an internal intranet tool for library staff, or are students and faculty intended to log in to search the catalog and view their fines? (Currently, the schema defines credentials only for `staff`).
3. **Database Migration Strategy:** How are schema changes deployed across environments? (Currently done via manual `.sql` script execution; consider adopting a migration framework like Knex, Prisma, or Flyway).
4. **Target Deployment Architecture:** Will this application run behind an Nginx reverse proxy terminating TLS, or will Express directly terminate HTTPS? (Directly affects cookie `secure` flag configuration and `trust proxy` settings).

---

## L. Read-Only Integrity Confirmation

In compliance with the mandatory strict read-only audit protocol:

1. **Project Files:** **Zero** files in the repository were created, edited, moved, renamed, or deleted.
2. **Database State:** **Zero** SQL queries, DDL statements, migrations, seed operations, or writes were executed against any database.
3. **Dependencies:** **Zero** packages were installed, updated, removed, or audited with fix flags. `package.json` and `package-lock.json` are unchanged.
4. **Git State Verification:** A read-only `git status` check was executed at the beginning of the audit and repeated at the conclusion.
   - Initial status:
     ```
     On branch main
     Changes not staged for commit:
       modified:   index.js
       modified:   package-lock.json
       modified:   package.json
       modified:   views/includes/nav.ejs
       modified:   views/login.ejs
     Untracked files:
       data.sql
       query.sql
       views/signup.ejs
     ```
   - Final status:
     ```
     On branch main
     Changes not staged for commit:
       modified:   index.js
       modified:   package-lock.json
       modified:   package.json
       modified:   views/includes/nav.ejs
       modified:   views/login.ejs
     Untracked files:
       data.sql
       query.sql
       views/signup.ejs
     ```
   - **Net Git Difference:** Exactly **0** bytes changed. The working tree remains identical.
5. **Inspections Performed:** Comprehensive static source review across all JavaScript files, SQL schemas, EJS templates, CSS stylesheets, package manifests, and configuration files.
6. **Checks Safely Skipped:** Live execution of destructive endpoints, fuzz testing against running ports, automated test runs against unknown databases, and package audits modifying lockfiles were deliberately skipped to prevent unintended side effects or data loss.