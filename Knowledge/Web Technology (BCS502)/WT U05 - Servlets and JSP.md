---
type: unit
course: Web Technology
course_code: BCS502
unit: 5
priority: Critical
status: active
tags:
  - web-technology
  - bcs502
  - unit-5
aliases:
  - WT Unit V
  - BCS502 Unit V
---

# Unit V — Servlets and JSP

**Preparation priority: Critical (30% emphasis).** This is your least familiar BCS502 unit, so it teaches **Java Servlets and Java Server Pages (JSP) from fundamentals** using bridges from Express and EJS, step-by-step lifecycle diagrams, complete working examples and exam-ready comparisons.

## 1. Conceptual bridge from Express and EJS

These comparisons help build intuition, but they are **learning analogies, not exact technical equivalents**:

| Familiar concept (Node / Express / EJS) | Related Java Web concept | Where the analogy stops |
| --- | --- | --- |
| Express route handlers (`app.get`, `app.post`) | **Servlet** mapped with `@WebServlet` (`doGet`, `doPost`) | A Servlet container manages instance lifecycle; concurrent threads share one Servlet instance |
| Express `req` object | **`HttpServletRequest`** | `getParameter()` reads query/form-encoded fields; JSON bodies are parsed separately |
| Express `res` object | **`HttpServletResponse`** | Set content type/encoding before obtaining writer (`getWriter()`) |
| Express middleware (`(req, res, next)`) | **Servlet Filter** (`jakarta.servlet.Filter`) | Configured via `@WebFilter` or `web.xml`, calls `chain.doFilter(req, res)` |
| EJS templates (`<%= %>`) | **JSP** (Java Server Pages) | JSP compiles into a Servlet; **critical trap:** EJS `<%= %>` HTML-escapes by default, whereas JSP `<%= %>` and `${}` do **not**! |
| Express session middleware + store | **`HttpSession`** | Tracking (`JSESSIONID`), timeouts and lifecycle are managed by the Servlet container |

> [!info] Coherent environment & `javax` vs `jakarta` namespace
> All executable examples in this unit target **JDK 17+**, **Jakarta Servlet 6.0**, and **Jakarta Server Pages 3.1** on **Apache Tomcat 10.1** (`jakarta.servlet.*`, `jakarta.servlet.http.*`, `jakarta.servlet.jsp.*`).
> - Deploy layout (directory or WAR named `bcs502`, URL prefix `/bcs502`): compiled `exam.*` classes in `WEB-INF/classes/exam/`, public HTML/JSP at web root, private MVC views in `WEB-INF/`, tag files in `WEB-INF/tags/`, TLD in `WEB-INF/exam.tld`.
> - **Legacy AKTU note:** Older textbooks and Tomcat 9 use the Java EE 8 **`javax.servlet.*`** namespace. Concepts and method names are identical; **never mix `javax.servlet` and `jakarta.servlet` imports** in the same application. [Apache Tomcat versions](https://tomcat.apache.org/whichversion.html)

---

## Part A — Java Servlets

### 2. Servlet fundamentals, web container and architecture

A **Servlet** is a server-side Java component invoked by a **Servlet container** (also called a web container) to process HTTP requests and generate dynamic responses.

- **Web server:** Speaks HTTP, delivers static files (HTML/CSS/images) and forwards dynamic requests.
- **Servlet container** *(e.g., **Apache Tomcat**)*: Provides HTTP connector + manages Servlet lifecycle, URL mapping, request/response objects, dispatching, sessions and JSP compilation.
- **Full application server** *(e.g., WildFly, GlassFish)*: Includes a Servlet container **plus** enterprise specs such as EJB, JTA and JMS.

**Complete request path:** Browser → HTTP request → Web server / container → Servlet → business logic / data → HTTP response → Browser.

```mermaid
flowchart LR
    accTitle: Servlet request architecture
    accDescr: Browser sends an HTTP request to Tomcat's connector. The web container maps the URL to a Servlet instance, invokes it with request and response objects, calls business logic, and returns the HTTP response.
    B["Browser"] -->|"HTTP Request"| H["HTTP Connector<br/>(Web Server)"]
    H --> C["Servlet Container (Tomcat)<br/>URL mapping, sessions"]
    C -->|"HttpServletRequest,<br/>HttpServletResponse"| S["Servlet Instance"]
    S -->|"Calls"| L["Business Logic /<br/>JavaBean / DB"]
    L --> S
    S -->|"Status, headers, body"| H
    H -->|"HTTP Response"| B
```

### 3. Servlet class hierarchy, `ServletConfig` and `ServletContext`

```mermaid
classDiagram
    accTitle: Servlet class and interface hierarchy
    accDescr: GenericServlet implements Servlet and ServletConfig, HttpServlet extends GenericServlet, and containers pass HttpServletRequest, HttpServletResponse and ServletContext.
    class Servlet {
        <<interface>>
        +init(ServletConfig)
        +service(ServletRequest, ServletResponse)
        +destroy()
        +getServletConfig()
        +getServletInfo()
    }
    class GenericServlet {
        <<abstract>>
        +init()
        +service(req, res)*
    }
    class HttpServlet {
        +service(HttpServletRequest, HttpServletResponse)
        #doGet(req, res)
        #doPost(req, res)
    }
    class ServletConfig {
        <<interface>>
        +getInitParameter(name)
        +getServletContext()
    }
    class ServletContext {
        <<interface>>
        +getAttribute(name)
        +setAttribute(name, val)
        +getInitParameter(name)
    }
    Servlet <|.. GenericServlet
    ServletConfig <|.. GenericServlet
    GenericServlet <|-- HttpServlet
    ServletConfig --> ServletContext
```

| Type | Responsibility |
| --- | --- |
| **`Servlet` interface** | Core contract of **5 methods**: `init()`, `service()`, `destroy()`, `getServletConfig()`, `getServletInfo()` |
| **`GenericServlet`** | Protocol-independent abstract base class implementing boilerplate plus convenient no-arg `init()` |
| **`HttpServlet`** | Extends `GenericServlet`; dispatches HTTP verbs (`GET` → `doGet()`, `POST` → `doPost()`, `PUT`, `DELETE`) |
| **`HttpServletRequest`** | Exposes HTTP method, URI, headers, query/form parameters (`getParameter`), cookies, session, attributes |
| **`HttpServletResponse`** | Sets status code, headers, `Content-Type`, cookies, redirects (`sendRedirect`), output writer/stream |

**`ServletConfig` vs `ServletContext`:**

| Feature | `ServletConfig` | `ServletContext` |
| --- | --- | --- |
| Scope | **One per Servlet** | **One per entire web application** |
| Typical data | Init params specific to that Servlet | App-wide shared attributes, context init params, logging |
| Access | `getServletConfig()` | `getServletContext()` or `request.getServletContext()` |

**PYQ:** 2024–25, Q1(g) — 2 marks (methods of the `Servlet` interface).

### 4. Servlet lifecycle and concurrency

The container controls a Servlet through four stages:
1. **Loading & instantiation:** Container loads the Servlet class and invokes its no-argument constructor (at first request or startup if `loadOnStartup` is set).
2. **Initialization (`init()`):** Called **once** before serving requests — good for opening shared read-only config or connection pools.
3. **Request processing (`service()`):** Called **once per incoming request**. `HttpServlet.service()` inspects the HTTP method and dispatches to `doGet()`, `doPost()`, etc. *(Distinguish: `init`/`service`/`destroy` are lifecycle methods; `doGet`/`doPost` are HTTP handler methods.)*
4. **Destruction (`destroy()`):** Called **once** when the application shuts down or undeploys, to release resources.

```mermaid
stateDiagram-v2
    accTitle: Servlet instance lifecycle
    accDescr: Container loads and instantiates the Servlet, runs init once, handles concurrent requests via service and doGet or doPost, then runs destroy once on removal.
    [*] --> Loaded: Load class & instantiate
    Loaded --> Ready: init(ServletConfig) [once]
    Ready --> Ready: service() -> doGet() / doPost() [per request]
    Ready --> Destroyed: destroy() [once]
    Destroyed --> [*]
```

> [!warning] Thread-safety hazard
> By default, a container creates **one Servlet instance** and invokes `service()` concurrently from **multiple threads** (one per simultaneous request). Store per-request values in **local variables** inside `doGet()`/`doPost()` — **never** in mutable instance fields!

**PYQ:** 2025–26, Q7(a) — 7 marks (describe Servlet lifecycle and its methods). [Jakarta Servlet 6.0 Specification](https://jakarta.ee/specifications/servlet/6.0/jakarta-servlet-spec-6.0)

### 5. Handling HTTP GET requests

GET requests retrieve resources; form fields travel in the URL query string (`?name=Asha`). Call `response.setContentType("text/html;charset=UTF-8")` **before** `response.getWriter()`.

```mermaid
sequenceDiagram
    accTitle: HTTP GET request sequence
    accDescr: Browser sends GET /greet?name=Asha, container invokes doGet, Servlet reads query parameter, escapes text, and writes HTML response.
    participant B as Browser
    participant C as Tomcat Container
    participant S as GreetGetServlet
    B->>C: GET /bcs502/greet?name=Asha
    C->>S: service() -> doGet(req, res)
    S->>S: getParameter("name") -> "Asha"
    S->>S: Escape HTML & set contentType UTF-8
    S-->>C: 200 OK "<p>Hello, Asha!</p>"
    C-->>B: HTTP Response
```

**Example 1 — Hello World Servlet (`HelloServlet.java`):**

```java
// File: HelloServlet.java
package exam;

import java.io.IOException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

@WebServlet("/hello")
public class HelloServlet extends HttpServlet {
    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        response.setContentType("text/html;charset=UTF-8");
        boolean shortView = "short".equals(request.getParameter("view"));
        response.getWriter().println(shortView ? "<p>Hello!</p>" : "<h1>Hello, World!</h1>");
    }
}
```

**Example 2 — GET query parameter Servlet (`GreetGetServlet.java`):**

```java
// File: GreetGetServlet.java
package exam;

import java.io.IOException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

@WebServlet("/greet")
public class GreetGetServlet extends HttpServlet {
    private static String esc(String s) {
        return s.replace("&", "&amp;").replace("<", "&lt;")
                .replace(">", "&gt;").replace("\"", "&quot;").replace("'", "&#39;");
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String name = request.getParameter("name");
        String display = (name == null || name.isBlank()) ? "Student" : esc(name.trim());
        response.setContentType("text/html;charset=UTF-8");
        response.getWriter().println("<p>Hello, " + display + "!</p>");
    }
}
```

GET `/bcs502/greet?name=Asha` → `200 OK`, `<p>Hello, Asha!</p>`. Missing `name` defaults to `Student`; `<script>` input is safely escaped.

### 6. Handling HTTP POST requests

POST submits form data inside the **HTTP request body** (`application/x-www-form-urlencoded`). Call `request.setCharacterEncoding("UTF-8")` **before** reading parameters so non-ASCII characters decode properly.

> [!warning] POST is NOT encryption
> Putting fields in a POST body keeps them out of the URL bar and server query logs, **not** hidden on the network. Anyone intercepting plain HTTP traffic can read a POST body — **always use HTTPS (TLS)** for transport security.

```mermaid
sequenceDiagram
    accTitle: HTTP POST form submission sequence
    accDescr: Browser posts form data in the HTTP body to /register. Tomcat invokes doPost, RegisterServlet validates the name, and returns 400 or confirmation HTML.
    participant B as Browser
    participant C as Tomcat Container
    participant S as RegisterServlet
    B->>C: POST /bcs502/register (body: name=Asha)
    C->>S: service() -> doPost(req, res)
    S->>S: setCharacterEncoding("UTF-8"), getParameter("name")
    alt Blank or missing name
        S-->>B: 400 Bad Request
    else Valid name
        S-->>B: 200 OK "<p>Registration received.</p>"
    end
```

**Example 3 — HTML form (`index.html`) + matching Servlet (`RegisterServlet.java`):**

```html
<!-- File: index.html -->
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Register</title></head>
<body>
<form action="register" method="post">
  <label>Name <input name="name" required></label>
  <button type="submit">Register</button>
</form>
</body>
</html>
```

```java
// File: RegisterServlet.java
package exam;

import java.io.IOException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

@WebServlet("/register")
public class RegisterServlet extends HttpServlet {
    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        request.setCharacterEncoding("UTF-8");
        String name = request.getParameter("name");
        if (name == null || name.isBlank()) {
            response.sendError(HttpServletResponse.SC_BAD_REQUEST, "Name is required");
            return;
        }
        response.setContentType("text/html;charset=UTF-8");
        response.getWriter().println("<p>Registration received.</p>");
    }
}
```

**PYQ:** 2024–25, Q2(e) — 7 marks (describe handling HTTP POST requests in Servlets).

### 7. Forwarding, including and redirecting requests

Servlets delegate work to another resource using either **`RequestDispatcher`** (server-side) or **`sendRedirect()`** (client-side).

```mermaid
sequenceDiagram
    accTitle: Server-side forward versus browser redirect
    accDescr: Forward passes the same request to a target inside the server keeping the original URL. Redirect replies 302 with Location so the browser issues a new GET request.
    participant B as Browser
    participant C as NavServlet
    participant T as Target Resource
    B->>C: GET /bcs502/navigate
    alt Forward (RequestDispatcher)
        C->>T: forward(same req, res) to /WEB-INF/result.jsp
        T-->>B: 200 OK (browser URL stays /navigate)
    else Redirect (sendRedirect)
        C-->>B: 302 Found, Location: /bcs502/hello
        B->>T: New GET /bcs502/hello
        T-->>B: 200 OK (browser URL changes to /hello)
    end
```

| Aspect | `forward()` (`RequestDispatcher`) | `include()` (`RequestDispatcher`) | `sendRedirect()` (`HttpServletResponse`) |
| --- | --- | --- | --- |
| Executed where? | **Server-side** (invisible to browser) | **Server-side** | **Client-side** (browser makes 2nd request) |
| Browser URL bar | Unchanged | Unchanged | **Changes** to new target URL |
| HTTP requests | **1** (same `req`/`res`, same method) | **1** (inserts target output, returns) | **2** (new `GET`, old request attributes **lost**) |
| Can target `WEB-INF/`? | **Yes** (protects private views) | **Yes** | **No** (blocked from direct browser access) |
| Typical use | Controller → JSP view (MVC) | Embedding header/banner fragment | External URLs or **POST–Redirect–GET** (`302`/`303`) |

*(Both `forward()` and `sendRedirect()` must be called **before the response is committed**. In Servlet 6.0 `sendRedirect()` sends `302`; for explicit PRG you may set status `303` + `Location`.)*

**Example 4 — Forward, include and redirect (`NavServlet.java` + private `WEB-INF/result.jsp`):**

```java
// File: NavServlet.java
package exam;

import java.io.IOException;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

@WebServlet("/navigate")
public class NavServlet extends HttpServlet {
    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException, ServletException {
        String mode = request.getParameter("mode");
        if ("redirect".equals(mode)) {
            response.sendRedirect(response.encodeRedirectURL(request.getContextPath() + "/hello"));
            return;
        }
        if ("include".equals(mode)) {
            response.setContentType("text/html;charset=UTF-8");
            request.getRequestDispatcher("/hello").include(request, response);
            response.getWriter().println("<p>Included above.</p>");
            return;
        }
        request.setAttribute("message", "Forwarded by the controller");
        request.getRequestDispatcher("/WEB-INF/result.jsp").forward(request, response);
    }
}
```

```jsp
<%-- File: WEB-INF/result.jsp --%>
<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<!doctype html><html lang="en"><head><title>Result</title></head>
<body><p>${requestScope.message}</p></body></html>
```

*(Direct browser access to `/bcs502/WEB-INF/result.jsp` returns `404` — keeping views protected inside `WEB-INF/`.)*

### 8. Session tracking: why HTTP is stateless & 4 techniques

HTTP is **stateless** — each request arrives independent of earlier requests. To keep a user logged in or remember a shopping cart across clicks, web apps use **session tracking**:

| Technique | How state / ID travels | Strengths & limitations |
| --- | --- | --- |
| **Cookies** | `Set-Cookie` → browser sends `Cookie` header automatically | Small (~4 KB limit), user can clear/block cookies, client-modifiable |
| **URL rewriting** | `response.encodeURL(url)` appends `;jsessionid=...` when needed | Works without cookies; breaks if links aren't rewritten; IDs can leak in logs/`Referer` |
| **Hidden form fields** | `<input type="hidden" name="user" value="...">` | Simple per-form flow; doesn't track normal `<a>` links; client can tamper with value |
| **`HttpSession`** | Server stores attributes; usually only `JSESSIONID` travels via cookie | Keeps sensitive state on server; uses server memory; expires on timeout/invalidation |

### 9. Cookies (session vs persistent + security attributes)

A **cookie** is a small `name=value` pair stored by the browser.
- **Session cookie** (`maxAge < 0`, default): Lives in browser memory and is typically discarded when the browser closes.
- **Persistent cookie** (`maxAge > 0`): Saved for `maxAge` seconds (e.g., `setMaxAge(3600)` for 1 hour).
- **Delete cookie:** Send same name/path with `setMaxAge(0)`.
- **Security attributes:** `setHttpOnly(true)` blocks client JS `document.cookie` access; `setSecure(true)` sends only over HTTPS; `SameSite` (e.g., `cookie.setAttribute("SameSite", "Lax")` in Servlet 6.0) mitigates CSRF depending on browser rules. *Never store passwords or raw secrets in cookies.*

```mermaid
sequenceDiagram
    accTitle: Cookie-based session tracking
    accDescr: First request lacks a cookie; Tomcat responds with Set-Cookie JSESSIONID. Subsequent requests send Cookie JSESSIONID so Tomcat retrieves the matching server-side session.
    participant B as Browser
    participant C as Tomcat Container
    participant S as Session Store
    B->>C: GET /bcs502/visit (no cookie)
    C->>S: getSession() creates ID + map
    C-->>B: Set-Cookie JSESSIONID=ABC123 (HttpOnly)
    B->>C: GET /bcs502/visit (Cookie: JSESSIONID=ABC123)
    C->>S: Lookup session ABC123
    S-->>C: attribute "visitor" = "Asha"
    C-->>B: 200 OK "Asha"
```

**Example 5 — Creating and reading cookies (`ThemeServlet.java`):**

```java
// File: ThemeServlet.java
package exam;

import java.io.IOException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

@WebServlet("/theme")
public class ThemeServlet extends HttpServlet {
    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        Cookie theme = new Cookie("theme", "dark");
        String context = request.getContextPath();
        theme.setPath(context.isEmpty() ? "/" : context);
        theme.setMaxAge(3600); // persistent for 1 hour
        theme.setHttpOnly(true);
        theme.setSecure(request.isSecure());
        theme.setAttribute("SameSite", "Lax"); // Servlet 6.0
        response.addCookie(theme);
        response.setStatus(HttpServletResponse.SC_NO_CONTENT);
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String theme = "light";
        Cookie[] cookies = request.getCookies(); // may be null!
        if (cookies != null) {
            for (Cookie cookie : cookies) {
                if ("theme".equals(cookie.getName()) && "dark".equals(cookie.getValue())) {
                    theme = "dark";
                    break;
                }
            }
        }
        response.setContentType("text/plain;charset=UTF-8");
        response.getWriter().print(theme);
    }
}
```

### 10. Session tracking with `HttpSession`

`HttpSession` stores user-specific objects on the **server**, linked across requests via a session ID (`JSESSIONID`).

| Method | Behavior |
| --- | --- |
| `request.getSession()` | Returns current valid session, or **creates a new one** if absent |
| `request.getSession(false)` | Returns current valid session, or **`null`** if absent (use when checking login!) |
| `session.setAttribute(name, obj)` | Stores an object under `name` |
| `session.getAttribute(name)` | Retrieves stored object (or `null`) |
| `session.removeAttribute(name)` | Removes one attribute without destroying the session |
| `session.setMaxInactiveInterval(sec)` | Sets inactivity timeout in seconds |
| `session.invalidate()` | Destroys the session and unbinds all attributes (use on logout) |

```mermaid
stateDiagram-v2
    accTitle: HttpSession lifecycle
    accDescr: Requests without a session start in Missing. getSession() transitions to Active. Subsequent requests reuse it until invalidate() or inactivity timeout ends it.
    [*] --> Missing
    Missing --> Active: request.getSession()
    Active --> Active: matching JSESSIONID (set/get/remove attribute)
    Active --> Invalidated: invalidate() or inactivity timeout
    Invalidated --> [*]
```

**Example 6 — Creating, reading, removing attribute and invalidating a session (`VisitServlet.java`):**
*(Educational session-state demo using a fixed visitor label — real authentication must verify hashed passwords and regenerate session IDs with `request.changeSessionId()`.)*

```java
// File: VisitServlet.java
package exam;

import java.io.IOException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

@WebServlet("/visit")
public class VisitServlet extends HttpServlet {
    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        HttpSession session = request.getSession(false);
        Object visitor = session == null ? null : session.getAttribute("visitor");
        response.setContentType("text/plain;charset=UTF-8");
        response.getWriter().print(visitor == null ? "No visitor" : visitor);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String action = request.getParameter("action");
        if ("logout".equals(action)) {
            HttpSession session = request.getSession(false);
            if (session != null) session.invalidate();
        } else if ("clear".equals(action)) {
            HttpSession session = request.getSession(false);
            if (session != null) session.removeAttribute("visitor");
        } else {
            HttpSession session = request.getSession();
            session.setMaxInactiveInterval(300);
            session.setAttribute("visitor", "Asha");
        }
        response.setStatus(HttpServletResponse.SC_NO_CONTENT);
    }
}
```

**Trace:** GET → `No visitor` → POST `/visit` (`204`, `Set-Cookie: JSESSIONID=...`) → GET → `Asha` → POST `/visit?action=clear` (`204`) → GET → `No visitor` → POST `/visit` → GET → `Asha` → POST `/visit?action=logout` (`204`, invalidated) → GET → `No visitor`.

**PYQ:** 2024–25, Q7(a) — 7 marks (using `HttpSession` for session tracking in Servlets).

---

## Part B — Java Server Pages (JSP)

### 11. JSP introduction, architecture and lifecycle

**Java Server Pages (JSP)** let you write HTML-heavy dynamic pages directly (similar in spirit to **EJS** in Node.js) with embedded expressions, directives and tags. Under the hood, **every JSP is automatically translated into a Java Servlet by the container**.

| Feature | Servlet | JSP |
| --- | --- | --- |
| Primary strength | Routing, validation, business logic, binary/JSON APIs | HTML-heavy presentation / view templates |
| Authoring style | Java class writing HTML strings | HTML template with tags/EL/expressions |
| Execution model | Compiled directly by developer | **Translated & compiled into a Servlet by container** |
| Recommended MVC role | **Controller** | **View** |

**Important lifecycle detail:** Translation and compilation happen **once** (on first request, precompilation, or after the `.jsp` file changes) — **NOT on every single request**.

```mermaid
flowchart LR
    accTitle: JSP architecture and translation pipeline
    accDescr: The JSP container translates the .jsp page into Java servlet source, compiles it to a class file once, loads it, and serves each request via _jspService.
    P["first.jsp<br/>(HTML + JSP tags)"] --> T["1. Translate<br/>to .java Servlet source"]
    T --> C["2. Compile<br/>to .class bytecode"]
    C --> L["3. Load & Instantiate"]
    L --> R["4. Serve requests<br/>(cached class)"]
```

```mermaid
stateDiagram-v2
    accTitle: JSP lifecycle
    accDescr: After translation and loading, jspInit runs once, _jspService runs for every request, and jspDestroy runs once at removal.
    [*] --> TranslatedCompiled: First access / modified
    TranslatedCompiled --> Initialized: jspInit() [once]
    Initialized --> Initialized: _jspService(req, res) [per request]
    Initialized --> Destroyed: jspDestroy() [once]
    Destroyed --> [*]
```

**First JSP example (`first.jsp`):**

```jsp
<%-- File: first.jsp --%>
<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<!doctype html><html lang="en"><head><title>First JSP</title></head>
<body><p>2 + 3 = <%= 2 + 3 %></p></body></html>
```

Accessed via Tomcat at `/bcs502/first.jsp`, the browser receives `<!doctype html>...<body><p>2 + 3 = 5</p></body></html>`. Opening `first.jsp` directly from disk does **not** execute it.

**PYQ:** 2025–26, Q1(g) — 2 marks (explain JSP).

### 12. JSP scripting elements (and where they land in the Servlet)

| Element | Syntax | Where placed in generated Servlet | Example |
| --- | --- | --- | --- |
| **Declaration** | `<%! ... %>` | **Class body** (fields & helper methods — *shared across threads!*) | `<%! private int twice(int n) { return 2 * n; } %>` |
| **Scriptlet** | `<% ... %>` | Inside **`_jspService()`** (local variables & control flow) | `<% int n = 3; %>` |
| **Expression** | `<%= ... %>` | Inside `_jspService()` as `out.print(...)` — **NO trailing semicolon!** | `<%= twice(n) %>` |

```mermaid
flowchart TB
    accTitle: JSP scripting elements inside generated Servlet
    accDescr: Declarations become class-level members shared across concurrent requests, while scriptlets and expressions run inside _jspService as per-request local code.
    subgraph CLS["Generated Servlet Class (e.g. first_jsp)"]
        DEC["Declaration &lt;%! %&gt;<br/>Class fields &amp; helper methods<br/>(SHARED across threads!)"]
        subgraph SVC["_jspService(request, response)  [Per Request]"]
            SCR["Scriptlet &lt;% %&gt;<br/>Local vars, if/for logic"]
            EXP["Expression &lt;%= %&gt;<br/>out.print(value) — NO semicolon"]
        end
    end
```

> [!warning] Concurrency & modern practice
> Mutable fields inside `<%! ... %>` are **shared by all concurrent users** — keep declarations to constants or stateless helper methods. Modern JSP prefers **Expression Language (`${...}`)** and **JSTL** (`<c:out>`) over scriptlets, though scriptlets remain important for AKTU exams.

### 13. All nine traditional JSP implicit objects & scopes

These nine objects are pre-declared inside `_jspService()` for scripting use (EL has separate maps like `param`, `requestScope`).

| Implicit Object | Underlying Type | Main Purpose / Caveat |
| --- | --- | --- |
| `request` | `HttpServletRequest` | Incoming request parameters (`request.getParameter("name")`), headers, attributes |
| `response` | `HttpServletResponse` | Outgoing status, headers, redirects (`response.sendRedirect(...)`) |
| `session` | `HttpSession` | User session — **unavailable** if `<%@ page session="false" %>` |
| `application` | `ServletContext` | App-wide shared attributes across all users (`application.getAttribute(...)`) |
| `out` | `JspWriter` | Writes response text (`out.print("Hi")`) |
| `config` | `ServletConfig` | Per-JSP servlet init parameters |
| `pageContext` | `PageContext` | Unified access to all 4 scopes and implicit objects |
| `page` | `Object` (`this`) | Reference to the current generated Servlet instance |
| `exception` | `Throwable` | **Available ONLY** on pages declaring `<%@ page isErrorPage="true" %>` |

**The four JSP scopes (narrowest → widest lifetime):**

```mermaid
flowchart LR
    accTitle: JSP implicit object scopes
    accDescr: Scopes expand from page (single JSP execution), to request (including forwards), to session (one user across requests), to application (all users).
    P["page<br/>(single JSP)"] --> R["request<br/>(same HTTP request / forward)"] --> S["session<br/>(one user across requests)"] --> A["application<br/>(entire web app, all users)"]
```

### 14. JSP directives

Directives configure the JSP **at translation time** (`<%@ directive attribute="value" %>`):

1. **`page` directive** — sets page-level settings:
   ```jsp
   <%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" import="java.util.List" session="true" errorPage="err.jsp" %>
   ```
   *(On `err.jsp`, set `<%@ page isErrorPage="true" %>` to expose `exception`.)*
2. **`include` directive** — statically splices another file's **source text at translation time** into the generated Servlet:
   ```jsp
   <%@ include file="fragment.jspf" %>
   ```
3. **`taglib` directive** — declares a tag library prefix mapped to a TLD URI or a tag-file directory:
   ```jsp
   <%@ taglib prefix="exam" tagdir="/WEB-INF/tags" %>
   ```

```mermaid
flowchart LR
    accTitle: JSP directive processing vs request-time include action
    accDescr: Directives like page, include and taglib execute once during translation into a single Servlet class, whereas jsp:include executes on every request.
    subgraph TT["Translation Time (once)"]
        D1["page / taglib directive"] --> S["Single generated Servlet"]
        D2["include directive<br/>(fragment.jspf source)"] --> S
    end
    subgraph RT["Request Time (every request)"]
        A1["jsp:include action"] --> O["Dynamic target output<br/>merged into response"]
    end
```

### 15. JSP standard actions (and include directive vs action)

Standard actions are XML-style tags processed **at request time**:

| Action | Syntax & Purpose |
| --- | --- |
| **`jsp:useBean`** | `<jsp:useBean id="student" class="exam.StudentBean" scope="request" />` — locates or creates a JavaBean |
| **`jsp:setProperty`** | `<jsp:setProperty name="student" property="name" param="name" />` — calls `setName(...)` from request param (or `property="*"` for matching names) |
| **`jsp:getProperty`** | `<jsp:getProperty name="student" property="roll" />` — outputs getter value *(performs **no** HTML escaping!)* |
| **`jsp:include`** | Dynamically executes another resource at request time and inserts its output |
| **`jsp:forward`** | Transfers request handling to another resource before response is committed |
| **`jsp:param`** | Passes an extra request parameter into `jsp:include` or `jsp:forward` |

```jsp
<jsp:include page="banner.jsp">
  <jsp:param name="kind" value="exam" />
</jsp:include>
```

```jsp
<jsp:forward page="banner.jsp">
  <jsp:param name="kind" value="exam" />
</jsp:forward>
```

**Include Directive (`<%@ include %>`) vs Include Action (`<jsp:include>`):**

| Aspect | `<%@ include file="..." %>` | `<jsp:include page="...">` |
| --- | --- | --- |
| When evaluated | **Translation time** (once) | **Request time** (every request) |
| What is included | Raw **source code** merged into one Servlet | **Output** of the executed target resource |
| Accepts `<jsp:param>`? | No | **Yes** |
| Dynamic target path? | No (static filename) | **Yes** (runtime expression allowed) |
| Best for | Static headers/configs sharing page variables | Dynamic fragments updated independently |

**PYQ:** 2024–25, Q7(b) — 7 marks (standard actions in JSP and applications). **PYQ:** 2025–26, Q7(b) — 7 marks (scripting elements, standard actions and directives with code snippets).

### 16. Custom tag libraries (tag file + Java handler/TLD + JSTL contrast)

**Custom tags** encapsulate reusable presentation logic so JSPs stay clean and readable instead of filling up with Java scriptlets.

```mermaid
flowchart LR
    accTitle: Custom tag processing flow
    accDescr: JSP imports a tag library via taglib directive, Tomcat resolves the tag to either a .tag file or a Java Tag Handler listed in a TLD, and injects the produced HTML.
    J["JSP Page<br/>&lt;%@ taglib prefix='exam' ... %&gt;<br/>&lt;exam:label /&gt;"] --> R{"Tag type?"}
    R -->|"tagdir"| TF["WEB-INF/tags/label.tag<br/>(no Java/TLD needed)"]
    R -->|"uri"| TLD["WEB-INF/exam.tld<br/>(Tag Library Descriptor)"] --> TH["Java Tag Handler<br/>(SimpleTagSupport.doTag)"]
    TF --> O["Rendered HTML output"]
    TH --> O
```

**Approach A — Tag File (runnable, zero Java boilerplate):**

```jsp
<%-- File: WEB-INF/tags/label.tag --%>
<%@ tag body-content="empty" %>
<strong>Exam example</strong>
```

```jsp
<%-- File: tags.jsp --%>
<%@ taglib prefix="exam" tagdir="/WEB-INF/tags" %>
<exam:label />
```

**Approach B — Java Tag Handler + TLD (classic syllabus architecture):**

```java
// File: BadgeTag.java
package exam;

import java.io.IOException;
import jakarta.servlet.jsp.tagext.SimpleTagSupport;

public class BadgeTag extends SimpleTagSupport {
    @Override
    public void doTag() throws IOException {
        getJspContext().getOut().print("<span class=\"badge\">BCS502</span>");
    }
}
```

```xml
<!-- File: WEB-INF/exam.tld -->
<taglib xmlns="https://jakarta.ee/xml/ns/jakartaee" version="3.1">
  <tlib-version>1.0</tlib-version>
  <short-name>exam</short-name>
  <uri>https://example.org/bcs502/tags</uri>
  <tag>
    <name>badge</name>
    <tag-class>exam.BadgeTag</tag-class>
    <body-content>empty</body-content>
  </tag>
</taglib>
```

*(Invoke in JSP via `<%@ taglib prefix="et" uri="https://example.org/bcs502/tags" %>` and `<et:badge />`.)*

**JSTL vs User-Defined Custom Tags:** **JSTL** (Jakarta Standard Tag Library) provides *pre-built standard tags* (`<c:out>`, `<c:if>`, `<c:forEach>`). **User-defined custom tags** are tags *you author* (via `.tag` files or `SimpleTagSupport` + `.tld`) for domain-specific UI components.

### 17. Worked JSP form processing with `StudentBean` (`PYQ: 2025–26, Q2(e)`)

This self-contained example mirrors `StudentBean` from Unit IV, reads POST form input, sets bean properties via standard actions, outputs the numeric `roll` via `<jsp:getProperty>`, and **HTML-escapes** the user-controlled `name` before rendering (preventing XSS!).

```mermaid
sequenceDiagram
    accTitle: JSP form and StudentBean interaction
    accDescr: Browser posts roll and name to student-form.jsp. Standard actions create/populate StudentBean, display safe roll via jsp:getProperty, and escape name via helper expression.
    participant B as Browser
    participant J as student-form.jsp
    participant E as exam.StudentBean
    B->>J: POST roll=101, name=Asha
    J->>E: jsp:useBean (scope="request")
    J->>E: jsp:setProperty (roll, name)
    J->>E: jsp:getProperty (roll) -> 101
    J->>E: htmlText(student.getName()) -> "Asha"
    J-->>B: Escaped HTML confirmation
```

```java
// File: StudentBean.java
package exam;

import java.io.Serializable;

public class StudentBean implements Serializable {
    private static final long serialVersionUID = 1L;
    private int roll;
    private String name = "";

    public StudentBean() {}
    public int getRoll() { return roll; }
    public void setRoll(int roll) { this.roll = roll; }
    public String getName() { return name; }
    public void setName(String name) { this.name = name == null ? "" : name; }
}
```

```jsp
<%-- File: student-form.jsp --%>
<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<%!
    private String htmlText(String text) {
        return text.replace("&", "&amp;").replace("<", "&lt;")
                   .replace(">", "&gt;").replace("\"", "&quot;")
                   .replace("'", "&#39;");
    }
%>
<% request.setCharacterEncoding("UTF-8"); %>
<jsp:useBean id="student" class="exam.StudentBean" scope="request" />
<jsp:setProperty name="student" property="name" param="name" />
<jsp:setProperty name="student" property="roll" param="roll" />
<!doctype html><html lang="en"><head><title>Student Form</title></head>
<body>
  <form action="student-form.jsp" method="post">
    <label>Roll <input name="roll" type="number" min="1" required></label>
    <label>Name <input name="name" required></label>
    <button type="submit">Submit</button>
  </form>
  <% if (!student.getName().isBlank()) { %>
    <p>Roll: <jsp:getProperty name="student" property="roll" /></p>
    <p>Hello, <%= htmlText(student.getName()) %>!</p>
  <% } %>
</body></html>
```

**Trace & safety:**
- First `GET /student-form.jsp` displays the form only (`student.getName()` is blank).
- `POST roll=101&name=Asha` renders `Roll: 101` and `Hello, Asha!`.
- `POST roll=101&name=<b>Asha</b>` renders literal `Hello, &lt;b&gt;Asha&lt;/b&gt;!` (no injected HTML).
- *Exam demo vs production:* Production apps use a Servlet controller, server-side validation error handling, CSRF tokens and JSTL `<c:out>` / EL escaping rather than inline scriptlets.

**PYQ:** 2025–26, Q2(e) — 7 marks (design a JSP page using scripting and standard actions to display user input).

### 18. JSP-based MVC architecture

In **Model–View–Controller (MVC)** with Servlets and JSP:
- **Controller (Servlet):** Receives the request, validates input, invokes the model, stores results in `request.setAttribute(...)`, and calls `RequestDispatcher.forward()`.
- **Model (JavaBean / service class):** Encapsulates data and business logic (independent of HTML).
- **View (private JSP under `WEB-INF/`):** Reads request attributes and renders HTML without business logic.

```mermaid
flowchart LR
    accTitle: Servlet and JSP MVC architecture
    accDescr: Browser hits a Controller Servlet, which calls the JavaBean/service Model, attaches results as request attributes, and forwards internally to a protected JSP View under WEB-INF.
    B["Browser"] -->|"HTTP Request"| C["Controller<br/>(Servlet)"]
    C -->|"1. Validate & call"| M["Model<br/>(JavaBean / Service)"]
    M -->|"2. Result data"| C
    C -->|"3. setAttribute + forward()"| V["View<br/>(WEB-INF/*.jsp)"]
    V -->|"4. HTML Response"| B
```

Our `NavServlet.java` + `WEB-INF/result.jsp` (§7) implements this exact handoff. [Jakarta Server Pages 3.1 Specification](https://jakarta.ee/specifications/pages/3.1/jakarta-server-pages-spec-3.1)

---

## Exam practice and revision

### Two-mark questions
1. List the five methods of the `Servlet` interface.
2. Differentiate `ServletConfig` and `ServletContext`.
3. What does `request.getSession(false)` return when no session exists?
4. Compare `forward()` and `sendRedirect()` in terms of browser URL and request attributes.
5. Distinguish a session cookie from a persistent cookie.
6. Why is `exception` not available on an ordinary JSP page?

### Seven-mark questions (with answer outlines)
1. **Explain Servlet architecture, class hierarchy and lifecycle.** (§2–4: architecture + class + lifecycle diagrams → 5 methods → concurrency warning.)
2. **Explain handling HTTP POST requests in Servlets with HTML form and code.** (§6: sequence diagram → `index.html` + `RegisterServlet.java` → HTTPS note.)
3. **Explain session tracking using Cookies and `HttpSession`.** (§8–10: stateless HTTP → 4-technique table → cookie sequence → `VisitServlet.java`.)
4. **Explain JSP architecture, lifecycle, scripting elements, directives and standard actions.** (§11–15: translation + lifecycle diagrams → generated-Servlet diagram → snippets + `<%@ include %>` vs `<jsp:include>` table.)
5. **Design a JSP page using scripting and standard actions to accept and display user input.** (§17: `StudentBean` + `student-form.jsp` → escaping note.)
6. **Explain custom tag libraries and JSP-based MVC.** (§16 & §18: tag-file + TLD/handler → JSTL contrast → MVC diagram.)

### Verified PYQ quick set
- **2024–25:** Q1(g) `Servlet` interface methods (2m); Q2(e) HTTP POST in Servlets (7m); Q7(a) `HttpSession` session tracking (7m); Q7(b) JSP standard actions (7m).
- **2025–26:** Q1(g) explain JSP (2m); Q2(e) JSP page with scripting + standard actions displaying user input (7m); Q7(a) Servlet lifecycle & methods (7m); Q7(b) scripting elements, standard actions & directives with snippets (7m).

### Common misconceptions
- Storing per-request user data in Servlet instance fields or JSP `<%! ... %>` declarations.
- Assuming HTTP `POST` encrypts form data (only HTTPS/TLS does).
- Calling `forward()` or `sendRedirect()` *after* writing and flushing the response body.
- Printing raw `request.getParameter(...)` inside JSP `<%= %>` or `<jsp:getProperty>` (unlike EJS `<%= %>`, JSP does **not** HTML-escape!).
- Assuming a JSP is translated/compiled on every HTTP request.
- Mixing `javax.servlet.*` and `jakarta.servlet.*` imports in one app.

### Active recall
1. Sketch where `<%! int x = 0; %>`, `<% int y = 0; %>`, and `<%= y %>` are placed inside the generated Servlet.
2. What happens on the next request if a Servlet sets `request.setAttribute("msg", "Hi")` and then calls `sendRedirect("hello")`?
3. Explain the difference between `<%@ include file="a.jspf" %>` and `<jsp:include page="a.jsp" />`.

> [!tip]- Check your answers
> 1. `<%! int x = 0; %>` becomes a **class field** (shared across threads!); `<% int y = 0; %>` becomes a **local variable** inside `_jspService()`; `<%= y %>` becomes `out.print(y);` inside `_jspService()`.
> 2. `"msg"` is **lost**, because `sendRedirect()` returns `302` and triggers a brand-new HTTP request from the browser. Use `forward()` to preserve request attributes.
> 3. `<%@ include %>` merges raw source **once at translation time** (no `<jsp:param>`). `<jsp:include>` invokes the target **at every request** and merges its output (supports `<jsp:param>` and dynamic paths).

### Compact revision summary
Tomcat manages Servlet lifecycle (`init` once → `service`/`doGet`/`doPost` concurrently → `destroy` once). `forward()` keeps same request & URL (`WEB-INF` allowed); `sendRedirect()` triggers a new client `GET` (302/303). Track sessions via Cookies, URL rewriting, hidden fields or server-side `HttpSession`. JSPs translate once into Servlets (`jspInit`, `_jspService`, `jspDestroy`) with 3 scripting elements, 9 implicit objects, 4 scopes, 3 directives, 6 standard actions, custom tags (`.tag` or `SimpleTagSupport` + `.tld`), and clean MVC (Servlet controller → `WEB-INF` JSP view).

[Official BCS502 syllabus, printed page 5](https://mimt.org/pdf/B.Tech.%20CS_CE%20and%20CSE%20Syllabus%20%203rd%20Year%202024-25.pdf#page=5)
