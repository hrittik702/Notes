---
type: unit
course: Web Technology
course_code: BCS502
unit: 4
priority: Very high
status: active
tags:
  - web-technology
  - bcs502
  - unit-4
aliases:
  - WT Unit IV
  - BCS502 Unit IV
---

# Unit IV — EJB, Node.js and MongoDB

**Preparation priority: Very high (25% emphasis).** Part A teaches **JavaBeans and Enterprise JavaBeans (EJB)** in depth, including historical entity beans. Part B covers **Node.js, npm, Express and REST** (correcting common threading and PATCH misconceptions). Part C covers **MongoDB shell operations and Node.js integration** with consistent `students` and `departments` collections.

> [!info] Environment & namespace note
> Java examples target **JDK 17+** and **Jakarta Enterprise Beans 4.0** (`jakarta.ejb.*`). Older textbooks and some AKTU papers write `javax.ejb.*` (Java EE 8 and earlier) — the architecture and concepts are identical; only the package namespace moved from `javax.*` to `jakarta.*` in Jakarta EE 9+. Never mix both namespaces in one deployment.

---

## Part A — JavaBeans and Enterprise JavaBeans

### 1. Ordinary JavaBeans

A **JavaBean** is a reusable plain Java component that follows **naming and design conventions** so tools, IDEs, frameworks and JSP actions (`<jsp:useBean>`) can inspect (**introspect**) and access its properties automatically without custom glue code.

**Conventional JavaBean characteristics** *(these are component conventions, not unconditional Java compiler rules)*:
1. **Private fields** encapsulating internal state.
2. **Public getter and setter methods** following naming patterns: `getProperty()` / `setProperty(type)` (or `isProperty()` for a primitive `boolean` getter). A property can be **read-only** (getter only) or **write-only** (setter only).
3. **Public no-argument constructor** so frameworks/JSP can instantiate it dynamically.
4. **Optional `Serializable`** implementation (`java.io.Serializable`) when the bean's state must be saved to disk, replicated or transferred over a network.

**Introspection:** Frameworks like `java.beans.Introspector` examine method signatures — finding `getName()` and `setName(String)` exposes a read/write property named `name`.

```mermaid
flowchart LR
    accTitle: JavaBean property access
    accDescr: A caller constructs StudentBean using its no-argument constructor, writes fields through setters, and reads them through getters.
    A["new StudentBean()"] --> B["setRoll(101) / setName('Asha')"]
    B --> C["Private fields<br/>roll = 101, name = 'Asha'"]
    C --> D["getRoll() -> 101<br/>getName() -> 'Asha'"]
```

**Verified JavaBean (`StudentBean.java`):**

```java
// File: StudentBean.java
import java.io.Serializable;

public class StudentBean implements Serializable {
    private static final long serialVersionUID = 1L;
    private int roll;
    private String name;

    public StudentBean() {}

    public int getRoll() { return roll; }
    public void setRoll(int roll) { this.roll = roll; }

    public String getName() { return name; }
    public void setName(String name) { this.name = name; }

    public static void main(String[] args) {
        StudentBean student = new StudentBean();
        student.setRoll(101);
        student.setName("Asha");
        System.out.println(student.getRoll() + " " + student.getName());
    }
}
```

- **Run:** `javac StudentBean.java && java StudentBean` → prints `101 Asha`.
- A plain JavaBean runs anywhere on the JVM and has **no container-managed transactions, security or lifecycle**.

**PYQ:** 2024–25, Q1(f) — 2 marks (what is a JavaBean?). [Oracle JavaBeans Properties](https://docs.oracle.com/javase/tutorial/javabeans/writing/properties.html)

### 2. Enterprise JavaBeans (EJB) overview and architecture

An **Enterprise JavaBean (EJB)** is a **server-side, container-managed business component** that runs inside an **EJB container** (part of a full Jakarta EE application server such as WildFly or GlassFish — **not** a bare Servlet container like Apache Tomcat).

**Why EJB exists:** Enterprise applications need transactions, role-based security, concurrency control, pooling and remote access. Writing that plumbing inside every business class causes bugs and duplication. Instead, the **EJB container wraps each bean behind a proxy/reference** and applies those services automatically around business method calls.

```mermaid
flowchart LR
    accTitle: EJB architecture and container responsibilities
    accDescr: A client invokes a proxy inside the application server. The EJB container applies transactions, security, lifecycle, pooling and DI before calling the bean, which accesses the database.
    C["Client<br/>(Servlet / remote app)"] --> P["EJB Proxy / Reference<br/>(@EJB injection or JNDI lookup)"]
    subgraph AS["Jakarta EE Application Server"]
        subgraph EC["EJB Container"]
            S["Managed Services:<br/>Transactions, Security,<br/>Pooling, Lifecycle, DI"]
            B["Enterprise Bean<br/>(business logic)"]
            S --> B
        end
    end
    B --> D[("Database /<br/>Resource")]
```

**Core container-managed services:**
- **Transaction management:** Declarative commit/rollback around business methods.
- **Security:** Container verifies caller roles before entering methods.
- **Lifecycle & instance pooling:** Creates, initializes (`@PostConstruct`), pools, passivates/activates and destroys (`@PreDestroy`) bean instances.
- **Dependency injection (DI):** Injects other EJBs (`@EJB`), data sources or resources (`@Resource`) automatically.

> [!warning] Do not confuse JavaBeans with EJBs
> A **JavaBean** is a plain JVM object following getter/setter naming rules (often used as a data holder or UI/JSP helper). An **Enterprise JavaBean** is a managed server-side component executing inside an EJB container with automatic transaction, security and lifecycle services.

### 3. Types of Enterprise Beans

| Bean type | Conversational state & pooling | Primary use case |
| --- | --- | --- |
| **Stateful Session Bean (`@Stateful`)** | Dedicated instance retains client-specific state across calls; container may passivate/activate it | Shopping cart, multi-step exam registration |
| **Stateless Session Bean (`@Stateless`)** | No client-specific state between calls; container pools and reuses instances across clients | Fee calculation, tax/currency service |
| **Singleton Session Bean (`@Singleton`)** *(context)* | One shared instance per application JVM with container-managed concurrency | Shared config cache, counters |
| **Message-Driven Bean (`@MessageDriven`)** *(context)* | Invoked asynchronously when a JMS message arrives | Background email/enrollment jobs |
| **Historical Entity Bean** *(syllabus)* | Legacy EJB component representing a persistent DB row with primary-key identity | Legacy Java EE persistence (CMP/BMP) |
| **Jakarta Persistence `@Entity`** *(modern contrast)* | Plain annotated domain class managed via `EntityManager` (separate specification) | Modern relational persistence |

#### A. Stateful Session Bean (`@Stateful`)

A **stateful session bean** maintains **conversational state** for **one specific client reference** across multiple method calls (like a shopping cart remembering items added so far). *Note: its conversation is tied to the injected/looked-up EJB reference — not automatically to the browser's `HttpSession` unless stored there.*

- **Advantages:** Natural model for multi-step workflows.
- **Limitations:** Consumes server memory per active client, harder to scale horizontally, and may require **passivation** (serializing idle bean state to secondary storage) and **activation** (restoring it on the next call).

```mermaid
sequenceDiagram
    accTitle: Stateful session bean interaction
    accDescr: Multiple calls on Client A's cart reference hit the same stateful instance preserving quantity until checkout removes the conversation.
    participant CA as Client A
    participant EC as EJB Container
    participant SB as Stateful CartBean #1
    CA->>EC: cart.add()
    EC->>SB: quantity = 1
    CA->>EC: cart.add()
    EC->>SB: quantity = 2
    CA->>EC: cart.checkout() (@Remove)
    EC->>SB: returns 2, ends conversation
    EC-->>CA: 2 (instance removed)
```

```java
// File: CartBean.java (compiles against Jakarta Enterprise Beans 4.0)
import jakarta.ejb.Remove;
import jakarta.ejb.Stateful;

@Stateful
public class CartBean {
    private int quantity;

    public void add() { quantity++; }

    @Remove
    public int checkout() { return quantity; }
}
```

#### B. Stateless Session Bean (`@Stateless`)

A **stateless session bean** holds **no client-specific conversational state between method invocations**. Every call carries all inputs it needs as parameters (though it may still use injected resources or query a database). Because any pooled instance can serve any caller, stateless beans scale efficiently.

- **Important misconception:** A stateless bean **can** have instance fields (e.g., injected `@EJB` references, `DataSource`, or immutable configuration constants). What it must **not** store in fields is data belonging to a particular client between calls.

```mermaid
sequenceDiagram
    accTitle: Stateless session bean pooled interaction
    accDescr: Separate calls from Client A and Client B can be routed by the container to any available pooled FeeBean instance.
    participant CA as Client A
    participant CB as Client B
    participant EC as EJB Container
    participant P1 as FeeBean Pool #1
    participant P2 as FeeBean Pool #2
    CA->>EC: fee.total(2)
    EC->>P1: Invoke on available instance
    P1-->>EC: 200
    EC-->>CA: 200
    CB->>EC: fee.total(3)
    EC->>P2: Any free instance handles request
    P2-->>EC: 300
    EC-->>CB: 300
```

```java
// File: FeeBean.java (compiles against Jakarta Enterprise Beans 4.0)
import jakarta.ejb.Stateless;

@Stateless
public class FeeBean {
    private static final int UNIT_FEE = 100;

    public int total(int quantity) { return UNIT_FEE * quantity; }
}
```

**Note on verification:** `CartBean.java` and `FeeBean.java` compile cleanly against `jakarta.ejb-api-4.0.1.jar`. Calling `new CartBean()` directly in a plain JVM bypasses the container — transactions, pooling, `@Remove` and passivation require deployment in a Jakarta EE application server.

**Lifecycle of Session Beans:**

```mermaid
stateDiagram-v2
    accTitle: Session bean lifecycle
    accDescr: Stateful beans move through PostConstruct, Ready, optional Passivated state, and PreDestroy on Remove or timeout. Stateless beans stay pooled and never passivate.
    [*] --> Created: Container instantiates & injects DI
    Created --> Ready: "@PostConstruct"
    Ready --> Ready: Business method calls
    Ready --> Passivated: "@PrePassivate (stateful only)"
    Passivated --> Ready: "@PostActivate (stateful only)"
    Ready --> Destroyed: "@Remove (stateful) or timeout -> @PreDestroy"
    Destroyed --> [*]
```

*(Stateless beans skip passivation/activation and `@Remove`; instances live in a shared container pool between creation and destruction.)*

#### C. Historical Entity Beans (CMP vs BMP)

**Entity beans** are explicitly listed in the BCS502 syllabus. Historically (EJB 1.x–2.x), an entity bean was a managed EJB component representing **persistent data** (typically one row in a database table) with a primary-key identity shared across clients.

- **CMP (Container-Managed Persistence):** The developer declared mappings in deployment descriptors; the **EJB container generated** the SQL (`INSERT`/`SELECT`/`UPDATE`/`DELETE`) and managed transactions automatically.
- **BMP (Bean-Managed Persistence):** The **developer wrote JDBC SQL code** directly inside the bean's lifecycle callbacks (`ejbLoad()`, `ejbStore()`, `ejbFindByPrimaryKey()`), while the container still coordinated transactions.

```mermaid
flowchart TB
    accTitle: Entity bean persistence architecture and modern JPA contrast
    accDescr: Historical EJB entity beans used CMP or BMP inside the EJB container, whereas modern Jakarta Persistence uses standalone @Entity classes with EntityManager.
    subgraph LEG["Historical EJB Entity Beans (Legacy EJB 1.x-2.x)"]
        CMP["CMP: Container generates SQL<br/>from mappings"] --> DB1[("Relational DB")]
        BMP["BMP: Developer writes JDBC<br/>inside bean callbacks"] --> DB1
    end
    subgraph MOD["Modern Replacement (Jakarta Persistence / JPA)"]
        ENT["@Entity POJO<br/>(NOT an EJB Entity Bean)"] --> EM["EntityManager &<br/>Persistence Context"] --> DB2[("Relational DB")]
    end
```

**Historical status:** Legacy EJB entity beans became **optional in Enterprise Beans 3.2** and were **removed from Jakarta EE 10 platform requirements**. Modern Java uses **Jakarta Persistence (JPA)** `@Entity` classes — never label a `@Entity` JPA class as a traditional EJB entity bean.

**PYQ:** 2024–25, Q2(d) — 7 marks (Stateful vs Stateless session beans). **PYQ:** 2025–26, Q1(f) — 2 marks (define Stateless session bean). [Jakarta Enterprise Beans 4.0](https://jakarta.ee/specifications/enterprise-beans/4.0/) · [Jakarta EE 10 Platform](https://jakarta.ee/specifications/platform/10/jakarta-platform-spec-10.0)

### 4. Required EJB & container comparison tables

**Table 1 — JavaBeans vs Enterprise JavaBeans**

| Feature | Ordinary JavaBean | Enterprise JavaBean (EJB) |
| --- | --- | --- |
| Purpose | Reusable general component / property holder | Distributed/server-side business component |
| Runtime | Any JVM (no special server required) | EJB container inside Jakarta EE application server |
| Services | None built in | Transactions, security, pooling, DI, lifecycle callbacks |
| Instantiation | `new StudentBean()` or `<jsp:useBean>` | Container-managed (`@EJB` injection / JNDI lookup) |

**Table 2 — Stateful vs Stateless Session Beans**

| Aspect | Stateful (`@Stateful`) | Stateless (`@Stateless`) |
| --- | --- | --- |
| Conversational state | Maintains per-client state across calls | No client-specific state between calls |
| Pooling | Bound 1:1 to a client reference | Shared instance pool serves many clients |
| Passivation/activation | Supported (`@PrePassivate` / `@PostActivate`) | Not applicable |
| Scalability & memory | Higher memory per active client | High scalability, low memory footprint |
| End of conversation | `@Remove` method or timeout | Container manages pool lifetime |
| Example | Shopping cart, multi-step registration | Fee calculator, tax/discount lookup |

**Table 3 — Session Beans vs Historical Entity Beans**

| Aspect | Session Beans | Historical Entity Beans |
| --- | --- | --- |
| Represents | Business process / workflow (verb) | Persistent data record (noun) |
| Lifetime | Conversation or single call | Survives server restarts (backed by DB) |
| Shared across clients? | Stateful: no; Stateless: pooled, no shared client state | Yes, identified by primary key |
| Current status | Active in Jakarta Enterprise Beans 4.0 | Legacy (optional in 3.2; removed from EE 10 platform) |

**Table 4 — Servlet Container vs Full Enterprise Application Server**

| Feature | Servlet Container (e.g., Apache Tomcat) | Application Server (e.g., WildFly, GlassFish) |
| --- | --- | --- |
| Supports | Servlets, JSP, WebSockets, EL | Everything in a web container **plus** EJB, JTA, JMS, full Jakarta EE |
| Footprint | Lightweight, fast startup | Heavier, enterprise-grade services |
| Can deploy `@Stateful`/`@Stateless` EJB? | **No** (unless extra frameworks/containers added) | **Yes**, natively |

---

## Part B — Node.js and Express

### 5. Node.js runtime architecture, setup, REPL and npm

**Node.js** is a cross-platform JavaScript runtime built on Google Chrome's **V8 engine** (compiles JS to native machine code) and **libuv** (C library providing the event loop and cross-platform async I/O).

> [!warning] Correction to a common oversimplification
> Node.js is **not** a runtime where "everything runs on one thread."
> - **JavaScript code & callbacks** execute on the main **event-loop thread**.
> - **Network I/O** (TCP/HTTP sockets) uses **OS kernel asynchronous primitives** (`epoll` on Linux, `kqueue` on macOS, `IOCP` on Windows).
> - **Asynchronous filesystem calls** (e.g., `fs.readFile`), DNS lookups (`dns.lookup`), `crypto` and `zlib` commonly run on **libuv's worker thread pool** (default 4 threads).
> - **CPU-intensive JS** can use **Worker Threads** (`node:worker_threads`).
> - **Synchronous calls** (e.g., `fs.readFileSync`) and long JS loops **block the calling event-loop thread**, stalling all other requests!

```mermaid
flowchart LR
    accTitle: Node.js runtime architecture and event loop
    accDescr: JavaScript executes on the V8 event-loop thread, offloading network I/O to the OS and async filesystem/crypto work to the libuv worker pool; completions queue callbacks back onto the event loop.
    JS["V8: JS Execution on<br/>Main Event-Loop Thread"] --> OS["OS Async Network I/O<br/>(epoll / kqueue / IOCP)"]
    JS --> WP["libuv Worker Pool<br/>(async fs, crypto, zlib)"]
    OS --> Q["Event Queue /<br/>Ready Completions"]
    WP --> Q
    Q --> EL["Event Loop<br/>invokes JS callback"]
    EL --> JS
```

**Environment setup & REPL:**
- Verify installation (examples use Node 20+): `node -v && npm -v`.
- **REPL (Read–Eval–Print Loop):** Launch interactively by running `node`:
  ```text
  $ node
  > 2 + 3
  5
  > .help
  > .exit
  ```

**NPM (Node Package Manager) & packaging:**
- Initialize a project: `npm init -y` creates **`package.json`** (metadata, scripts, declared dependency ranges).
- Install packages: `npm install lodash@4` installs into local `./node_modules/` and records exact resolved versions in **`package-lock.json`**.
- **Local vs global packages:** Local packages (default) live inside the project's `node_modules/` so different projects can pin different versions. Global packages (`npm install -g <pkg>`) are meant for CLI tools invoked directly from the shell.
- Useful commands: `npm run <script>` (executes script in `package.json`), `npm ci` (reproducible install from lockfile), `npm pack` (creates a `.tgz` tarball to inspect packaging before publishing; entry point set by `exports` or `main`).

| Module system | Import syntax | Export syntax | Note |
| --- | --- | --- | --- |
| **CommonJS (CJS)** *(used below)* | `const x = require("pkg");` | `module.exports = x;` | Default for `.js` without `"type": "module"` |
| **ES Modules (ESM)** | `import x from "pkg";` | `export default x;` | Standard JS; requires `"type": "module"` or `.mjs` |

**Example — Using an installed npm package (`package-demo.js`):**

```js
// File: package-demo.js
const { chunk } = require("lodash");
console.log(JSON.stringify(chunk([1, 2, 3], 2))); // [[1,2],[3]]
```

**Callbacks and EventEmitter.** A **callback** is a function passed to an API to be invoked later when an operation finishes:

```mermaid
flowchart LR
    accTitle: Callback execution flow
    accDescr: Main script registers an async read callback and returns immediately; once the libuv worker pool finishes reading, the event loop runs the callback.
    A["Call fs.readFile(path, cb)"] --> B["Main JS thread continues<br/>(non-blocking)"]
    B --> C["libuv worker pool reads file"]
    C --> D["Event loop invokes cb(err, data)"]
```

```js
// File: callback-demo.js
const fs = require("node:fs");
fs.readFile(__filename, "utf8", (err, content) => {
  if (err) { console.error(err.message); return; }
  console.log("Bytes read:", content.length);
});
console.log("Read initiated (runs first)");
```

An **`EventEmitter`** implements the observer pattern inside Node.js: register listeners with `on()`/`once()`, and trigger them with `emit()`. Note that `emit()` runs registered listeners **synchronously in registration order**.

```mermaid
flowchart LR
    accTitle: EventEmitter working
    accDescr: Code registers a listener with on('enrolled', fn) and calls emit('enrolled', 101), which synchronously invokes the listener before continuing.
    R["events.on('enrolled', fn)"] --> E["events.emit('enrolled', 101)"]
    E --> L["Listener runs synchronously:<br/>prints 'Enrolled 101'"]
    L --> N["Next line runs:<br/>prints 'Done'"]
```

```js
// File: events-demo.js
const { EventEmitter } = require("node:events");
const events = new EventEmitter();
events.on("enrolled", roll => console.log("Enrolled " + roll));
events.emit("enrolled", 101);
console.log("Done");
// Output:
// Enrolled 101
// Done
```

**Example — Basic Node.js HTTP server (`node-demo.js`):**

```js
// File: node-demo.js
const http = require("node:http");
http.createServer((request, response) => {
  response.writeHead(200, { "Content-Type": "text/plain; charset=utf-8" });
  response.end("Hello from Node");
}).listen(3001, "127.0.0.1");
```

Run `node node-demo.js` and visit `http://127.0.0.1:3001/` → status `200`, body `Hello from Node`.

**PYQ:** 2024–25, Q6(a) — 7 marks (Node.js architecture & environment setup); Q6(b) — 7 marks (NPM and its functionalities). [Node.js Event Loop](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop) · [npm package.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-json)

### 6. Express framework and RESTful APIs

**Express** is a minimal web framework for Node.js that structures HTTP routing and **middleware** — functions `(req, res, next)` executed in registration order that can inspect/transform `req`/`res`, send a response, or pass control via `next()`. A 4-argument function `(err, req, res, next)` handles errors (in Express 5, rejected promises from `async` handlers automatically reach error middleware).

```mermaid
flowchart LR
    accTitle: Express middleware pipeline
    accDescr: Incoming HTTP request passes through express.json() and custom logger middleware to the route handler; parse or runtime errors branch to error middleware.
    R["Incoming HTTP request"] --> P["express.json()"]
    P -->|"next()"| L["Custom middleware"]
    L -->|"next()"| H["Route handler"]
    H --> RES["HTTP response"]
    P -->|"Parse error"| E["Error middleware<br/>(err, req, res, next)"]
    H -->|"Thrown / rejected"| E
```

**Minimal Express route + middleware (`express-demo.js`):**

```js
// File: express-demo.js (npm install express@5)
const express = require("express");
const app = express();

app.use((req, res, next) => {
  req.seenAt = Date.now();
  next();
});

app.get("/health", (req, res) => {
  res.json({ ok: true, seenAt: req.seenAt });
});

app.listen(3002, "127.0.0.1", () => console.log("Express demo on 3002"));
```

**REST (Representational State Transfer)** is an **architectural style** — *not merely "any API that returns JSON."* Its core principles include:
- **Resource-oriented URLs** (nouns like `/students/101`, not `/getStudentById`).
- **Representations** (JSON, XML, HTML) transferred over a **uniform interface** (standard HTTP methods, headers, media types).
- **Stateless requests** (every request carries enough context to be understood independently).
- **Cacheability**, layered system architecture, and (in full REST) hypermedia links (HATEOAS).

| HTTP Method | Intent | Typical status codes | Safe / Idempotent? |
| --- | --- | --- | --- |
| `GET` | Retrieve a resource | `200 OK`, `404 Not Found` | Safe & idempotent |
| `POST` | Create subordinate resource / submit | `201 Created` + `Location`, `400 Bad Request` | Not safe, not idempotent |
| `PUT` | Replace (or create) addressed resource | `200`/`204`, `201` | Idempotent intent |
| `PATCH` | Apply partial modification | `200`/`204`, `400`/`404` | Not required to be idempotent *(depends on patch semantics — e.g. `$set` to a fixed value is idempotent, incrementing is not)* |
| `DELETE` | Remove addressed resource | `204 No Content`, `404` | Idempotent intended effect |

**Status code families:** `2xx` Success (`200`, `201`, `204`), `3xx` Redirection (`301`, `302`, `303`), `4xx` Client error (`400`, `401`, `403`, `404`, `409`), `5xx` Server error (`500`).

```mermaid
sequenceDiagram
    accTitle: REST request-response cycle
    accDescr: Client posts a new student resource, gets 201 Created with Location header, then retrieves it with GET.
    participant C as Client
    participant E as Express REST API
    C->>E: POST /students {"roll":101,"name":"Asha"}
    E-->>C: 201 Created, Location: /students/101
    C->>E: GET /students/101
    E-->>C: 200 OK {"roll":101,"name":"Asha"}
```

**PYQ:** 2025–26, Q6(a) — 7 marks (creating a RESTful API using Node.js with sample example). [Express Middleware](https://expressjs.com/en/guide/using-middleware.html) · [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)

---

## Part C — Node.js with MongoDB

### 7. MongoDB concepts, shell CRUD, sorting and `$lookup` join

**MongoDB** is a **document-oriented NoSQL database**. Data is stored as **BSON** (Binary JSON) documents — supporting richer types than plain JSON such as `ObjectId`, `Date` and 32/64-bit integers. MongoDB automatically assigns a unique `_id` field if omitted on insert.

```mermaid
flowchart TD
    accTitle: MongoDB database, collection and document hierarchy
    accDescr: Database bcs502 contains students and departments collections holding BSON documents linked logically by deptCode and code.
    D["Database: bcs502"] --> S["Collection: students"]
    D --> P["Collection: departments"]
    S --> R1["Document: { roll: 101, name: 'Asha', deptCode: 'CSE', score: 78 }"]
    P --> C1["Document: { code: 'CSE', name: 'Computing' }"]
    R1 -.->|"deptCode matches code (logical)"| C1
```

**Three interfaces — do not mix incompatible syntax:**

| Tool / Library | What it is | Typical use |
| --- | --- | --- |
| **`mongosh`** | Interactive JavaScript shell for MongoDB | Ad-hoc queries, admin, `use bcs502` |
| **Native MongoDB Node.js Driver (`mongodb`)** | Official Node library (`MongoClient`, `collection.insertOne`) | Direct CRUD/aggregation from Node/Express |
| **Mongoose ODM** | Third-party schema/model layer built *on top of* the native driver | App-level schemas, validation hooks, `populate()` |

**Complete `mongosh` walkthrough (all 14 syllabus operations on `bcs502`):**

```javascript
use bcs502
db.createCollection("students")
db.createCollection("departments")
db.students.createIndex({ roll: 1 }, { unique: true })
db.students.insertOne({ roll: 101, name: "Asha", deptCode: "CSE", score: 78 })
db.students.insertMany([
  { roll: 102, name: "Dev", deptCode: "ECE", score: 85 },
  { roll: 103, name: "Meera", deptCode: "CSE", score: 62 }
])
db.departments.insertMany([
  { code: "CSE", name: "Computing" },
  { code: "ECE", name: "Electronics" }
])
db.students.findOne({ roll: 101 }, { _id: 0 })
db.students.find({ score: { $gte: 75 } }, { _id: 0, roll: 1, score: 1 })
db.students.find({}, { _id: 0, roll: 1, score: 1 }).sort({ score: -1, roll: 1 })
db.students.aggregate([
  { $match: { roll: 101 } },
  { $lookup: {
    from: "departments", localField: "deptCode", foreignField: "code", as: "dept"
  } },
  { $project: { _id: 0, roll: 1, name: 1, "dept.name": 1 } }
])
db.students.updateOne({ roll: 101 }, { $set: { score: 90 } })
db.students.updateMany({ deptCode: "CSE" }, { $set: { active: true } })
db.students.deleteOne({ roll: 102 })
db.students.deleteMany({ score: { $lt: 70 } })
```

**Important caveats & expected results:**
- **`use bcs502`** switches the shell handle lazily — MongoDB does **not** persist the new database on disk until a collection or document is actually created.
- `findOne({ roll: 101 })` → `{ roll: 101, name: "Asha", deptCode: "CSE", score: 78 }`.
- `find({ score: { $gte: 75 } })` → rolls `101` (`78`) and `102` (`85`).
- `.sort({ score: -1, roll: 1 })` → descending by score, ascending roll tie-breaker: `[102 (85), 101 (78), 103 (62)]`.
- **`$lookup` join:** Performs a **left-outer join-like aggregation** and does **not** enforce relational foreign-key constraints. Matched records always appear in an **array** (`dept: [{ name: "Computing" }]`); unmatched codes yield `dept: []`. Use `$unwind` if you want flattened rows.
- `updateOne` sets Asha's score to `90`; `updateMany` adds `active: true` to both `CSE` docs (`101`, `103`).
- `deleteOne` removes Dev (`102`); `deleteMany` removes Meera (`103`, score `62`), leaving only Asha (`101`).

```mermaid
flowchart LR
    accTitle: MongoDB $lookup join with example documents
    accDescr: The students document roll 101 matches department code CSE, producing an output document with dept as an array containing Computing.
    S["students:<br/>{ roll: 101, name: 'Asha', deptCode: 'CSE' }"] --> L["$lookup<br/>localField: deptCode<br/>foreignField: code"]
    D["departments:<br/>{ code: 'CSE', name: 'Computing' }"] --> L
    L --> O["Output:<br/>{ roll: 101, name: 'Asha',<br/>dept: [{ name: 'Computing' }] }"]
```

**PYQ:** 2025–26, Q2(d) — 7 marks (sorting and join operations in MongoDB with practical use cases). [MongoDB CRUD](https://www.mongodb.com/docs/manual/crud/) · [MongoDB `$lookup`](https://www.mongodb.com/docs/manual/reference/operator/aggregation/lookup/)

### 8. Connecting Node.js to MongoDB (standalone + Express CRUD API)

**Example A — Minimal standalone native-driver CRUD (`mongo-driver-demo.js`):**

```js
// File: mongo-driver-demo.js (npm install mongodb@6)
const { MongoClient } = require("mongodb");

async function main() {
  const client = new MongoClient(process.env.MONGO_URI || "mongodb://127.0.0.1:27017");
  try {
    await client.connect();
    const students = client.db("bcs502_demo").collection("students");
    await students.insertOne({ roll: 101, name: "Asha", score: 78 });
    console.log("Found:", await students.findOne({ roll: 101 }, { projection: { _id: 0 } }));
    await students.updateOne({ roll: 101 }, { $set: { score: 90 } });
    console.log("Updated:", await students.findOne({ roll: 101 }, { projection: { _id: 0 } }));
    await students.deleteOne({ roll: 101 });
  } finally {
    await client.close();
  }
}
main().catch(err => { console.error(err); process.exitCode = 1; });
```

**Example B — Express 5 + MongoDB 6 CRUD REST API (`students-api.js`):**

```mermaid
flowchart LR
    accTitle: REST API to MongoDB CRUD workflow
    accDescr: Client sends HTTP request to Express route, which validates input, executes a MongoClient collection command, and maps the result to an HTTP status and JSON response.
    C["HTTP Client"] --> E["Express Route &<br/>Input Validation"]
    E --> N["MongoClient<br/>(insertOne/findOne/<br/>updateOne/deleteOne)"]
    N --> M[("MongoDB<br/>bcs502.students")]
    M --> R["Result / counts / error 11000"]
    R --> H["HTTP status (201/200/204/404/409)"]
```

```js
// File: students-api.js (npm install express@5 mongodb@6)
const express = require("express");
const { MongoClient } = require("mongodb");

const app = express();
app.use(express.json());
const client = new MongoClient(process.env.MONGO_URI || "mongodb://127.0.0.1:27017");
const validRoll = roll => Number.isSafeInteger(roll) && roll > 0;
const validName = name => typeof name === "string" && name.trim() !== "";

async function start() {
  await client.connect();
  const students = client.db("bcs502").collection("students");
  await students.createIndex({ roll: 1 }, { unique: true });
  const projection = { _id: 0 };

  app.param("roll", (req, res, next, value) => {
    const roll = Number(value);
    if (!/^[1-9][0-9]*$/.test(value) || !validRoll(roll)) {
      return res.status(400).json({ error: "Invalid roll" });
    }
    req.roll = roll;
    next();
  });

  app.post("/students", async (req, res) => {
    const { roll, name } = req.body ?? {};
    if (!validRoll(roll) || !validName(name)) {
      return res.status(400).json({ error: "Supply a positive integer roll and a name" });
    }
    const student = { roll, name: name.trim() };
    await students.insertOne({ ...student });
    res.location("/students/" + roll).status(201).json(student);
  });

  app.get("/students/:roll", async (req, res) => {
    const student = await students.findOne({ roll: req.roll }, { projection });
    if (!student) return res.status(404).json({ error: "Student not found" });
    res.json(student);
  });

  app.patch("/students/:roll", async (req, res) => {
    const { name } = req.body ?? {};
    if (!validName(name)) return res.status(400).json({ error: "Supply a name" });
    const result = await students.updateOne({ roll: req.roll }, { $set: { name: name.trim() } });
    if (!result.matchedCount) return res.status(404).json({ error: "Student not found" });
    res.sendStatus(204);
  });

  app.delete("/students/:roll", async (req, res) => {
    const result = await students.deleteOne({ roll: req.roll });
    if (!result.deletedCount) return res.status(404).json({ error: "Student not found" });
    res.sendStatus(204);
  });

  app.use((error, req, res, next) => {
    if (error.code === 11000) return res.status(409).json({ error: "Roll already exists" });
    if (error.type === "entity.parse.failed") return res.status(400).json({ error: "Invalid JSON" });
    return res.status(500).json({ error: "Server error" });
  });
  app.listen(3000, "127.0.0.1", () => console.log("Student API on 3000"));
}

start().catch(async error => {
  console.error(error.message);
  await client.close();
  process.exitCode = 1;
});
```

| Request | Body | Expected response |
| --- | --- | --- |
| `POST /students` | `{"roll":101,"name":"Asha"}` | `201 Created`, `Location: /students/101`, JSON body |
| `POST /students` (duplicate) | `{"roll":101,"name":"Asha"}` | `409 Conflict` (Mongo error code `11000`) |
| `GET /students/101` | — | `200 OK`, `{"roll":101,"name":"Asha"}` |
| `PATCH /students/101` | `{"name":"Asha Rao"}` | `204 No Content` (`matchedCount` checks existence) |
| `DELETE /students/101` | — | `204 No Content`; next GET returns `404` |

**PYQ:** 2025–26, Q6(b) — 7 marks (Node.js application using MongoDB performing CRUD operations). [MongoDB Node.js Driver](https://www.mongodb.com/docs/drivers/node/current/)

---

## Exam practice and revision

### Two-mark questions
1. What are the conventions of an ordinary JavaBean, and what is introspection?
2. Define a Stateless session bean and a Stateful session bean.
3. Distinguish Node.js's event loop from libuv's worker pool.
4. State the difference between `package.json` and `package-lock.json` (and local vs global npm installs).
5. Does `use bcs502` create a database on disk immediately in MongoDB? Explain.

### Seven-mark questions (with answer outlines)
1. **Draw EJB architecture and compare Stateful, Stateless and historical Entity beans.** (§2–4: architecture diagram → container services → lifecycle → tables.)
2. **Explain Node.js runtime architecture, REPL, npm, callbacks and EventEmitter.** (§5: runtime diagram → setup/npm → callback + `EventEmitter` order.)
3. **Explain creating a RESTful API using Express and Node.js.** (§6 & §8: middleware diagram → REST principles → HTTP verbs → `students-api.js`.)
4. **Describe MongoDB CRUD, sorting and `$lookup` join operations with examples.** (§7: hierarchy + `$lookup` diagram → `students`/`departments` commands + trace.)
5. **Design a Node.js application performing CRUD operations with MongoDB.** (§8: workflow diagram → `students-api.js` → status code table.)

### Verified PYQ quick set
- **2024–25:** Q1(f) JavaBean (2m); Q2(d) Stateful vs Stateless session beans (7m); Q6(a) Node.js architecture & setup (7m); Q6(b) NPM functionalities (7m).
- **2025–26:** Q1(f) Stateless session bean (2m); Q2(d) MongoDB sorting and join operations (7m); Q6(a) RESTful API using Node.js (7m); Q6(b) Node.js + MongoDB CRUD app (7m).

### Common misconceptions
- Confusing a plain JavaBean with an Enterprise JavaBean (or trying to deploy `@Stateful` EJB on bare Tomcat).
- Saying a stateless session bean cannot have *any* instance fields.
- Labelling modern Jakarta Persistence `@Entity` classes as legacy EJB entity beans.
- Claiming Node.js executes *all* I/O synchronously on a single thread (network uses OS async I/O; async fs uses libuv worker pool; *sync* fs blocks).
- Expecting MongoDB `$lookup` to return a single flat object or enforce foreign keys (it returns an array field).

### Active recall
1. In `events-demo.js`, does `"Enrolled 101"` print before or after `"Done"`? Why?
2. What HTTP status does `students-api.js` return for a duplicate `roll`, and which MongoDB error triggers it?
3. Explain the difference between CMP and BMP in historical EJB entity beans.

> [!tip]- Check your answers
> 1. **Before** `"Done"`, because `EventEmitter.emit()` invokes registered listeners **synchronously** in registration order.
> 2. **`409 Conflict`**, triggered by MongoDB duplicate-key error code **`11000`** from the unique index on `roll`.
> 3. **CMP** lets the EJB container generate SQL and manage persistence automatically from mappings; **BMP** requires the bean developer to write JDBC SQL inside lifecycle callbacks while the container handles transactions.

### Compact revision summary
JavaBeans expose properties via naming conventions. EJBs add container-managed transactions, security, pooling and lifecycle (`@Stateful` keeps per-client state; `@Stateless` pools; legacy Entity Beans used CMP/BMP, distinct from modern JPA `@Entity`). Node.js combines V8 + libuv (OS async network I/O + worker pool for async fs); `npm` manages packages; Express routes HTTP through middleware; REST models stateless resources. MongoDB stores BSON documents with CRUD, `.sort()` and left-outer `$lookup` aggregations.

[Official BCS502 syllabus, printed page 5](https://mimt.org/pdf/B.Tech.%20CS_CE%20and%20CSE%20Syllabus%20%203rd%20Year%202024-25.pdf#page=5)
