---
type: unit
course: Web Technology
course_code: BCS502
unit: 1
priority: Normal
status: active
tags:
  - web-technology
  - bcs502
  - unit-1
aliases:
  - WT Unit I
  - BCS502 Unit I
---

# Unit I — Web Fundamentals, HTML and XML

**Preparation priority: Normal (10% emphasis).** Because HTML and basic web concepts are already familiar, this unit stays concise while covering every official BCS502 topic, including legacy frames and full XML validation/parsing.

## Part A — Web fundamentals

### 1. Introduction, history and Internet vs World Wide Web

**Web technology** comprises the protocols, markup languages, programming environments, servers and browsers used to create, deliver and interact with resources over the Web.

A foundational examination distinction separates the **Internet** from the **World Wide Web (WWW)**:

| Dimension | Internet | World Wide Web (WWW) |
| --- | --- | --- |
| Nature | Global network of interconnected networks (infrastructure) | Information service operating over the Internet |
| Core protocols | IP, TCP, UDP (TCP/IP suite) | HTTP/HTTPS, URLs/URIs, HTML |
| Scope | Hosts many services: Web, email, file transfer, remote login, DNS | Primarily interlinked documents and web applications |
| Origin | ARPANET (1969), TCP/IP migration (1983) | Proposed by Tim Berners-Lee at CERN (1989) |

**Key milestones.**
- **1969:** ARPANET connected early research hosts using packet switching (initially running NCP).
- **1 January 1983:** ARPANET migrated to **TCP/IP**, establishing the modern Internet's packet-routing foundation (IP) and reliable transport (TCP).
- **1989–1990:** Tim Berners-Lee proposed the Web at CERN (formalized with Robert Cailliau in 1990) and built the first browser, server, HTML, HTTP and URL.
- **30 April 1993:** CERN released the Web software into the public domain; graphical browsers such as Mosaic accelerated public adoption. [CERN Web history](https://home.cern/science/computing/birth-web)

### 2. Client–server computing and protocols governing the Web

In **client–server computing**, a **client** (such as a browser) initiates requests for resources or actions, and a **server** processes those requests, optionally queries a data store, and returns responses.

```mermaid
flowchart LR
    accTitle: Client and server architecture
    accDescr: A browser sends an HTTP request to a web server, which may query a database before returning an HTTP response.
    C["Client / Browser<br/>renders UI, handles input"] -->|"HTTP/HTTPS request"| S["Web Server / App<br/>routing and logic"]
    S -->|"Query or write if needed"| D[("Database")]
    D -->|"Result set"| S
    S -->|"HTTP/HTTPS response"| C
```

Web traffic rides on a layered **TCP/IP protocol stack**:

- **Application layer:** HTTP, HTTPS, DNS, SMTP, IMAP, FTP/SFTP, SSH.
- **Transport layer:** TCP (reliable, ordered byte stream) and UDP (connectionless datagrams).
- **Internet layer:** IP (IPv4/IPv6 addressing and routing).
- **Link layer:** Ethernet, Wi-Fi, cellular networks.

| Term | Role in a Web visit |
| --- | --- |
| **URL** | Identifies a resource with scheme, host, optional port, path and query (e.g., `https://example.org/students?year=3`). |
| **DNS** | Domain Name System; translates hostnames (like `example.org`) into IP addresses, using resolvers and caches. |
| **IP** | Addresses network interfaces and routes packets between hosts across networks. |
| **TCP** | Provides a reliable, ordered byte stream; carries HTTP/1.1 and HTTP/2. (HTTP/3 uses QUIC over UDP.) |
| **HTTP** | Stateless application-layer request–response protocol defining methods, status codes, headers and bodies. |
| **HTTPS** | HTTP secured over **TLS**, authenticating the server, encrypting traffic and protecting integrity in transit. |

```mermaid
sequenceDiagram
    accTitle: HTTP request and response cycle
    accDescr: The browser resolves a hostname via DNS, establishes a TLS-secured connection, requests a page, and receives status, headers and body.
    participant B as Browser
    participant D as DNS Resolver
    participant S as Web Server
    B->>D: Query IP for example.org
    D-->>B: Return IP address
    B->>S: TCP + TLS handshake
    B->>S: GET /students HTTP/1.1
    S-->>B: 200 OK + headers + HTML body
    Note over B: Parse HTML and fetch linked CSS/JS/images
```

**PYQ:** 2024–25, Q1(b) — 2 marks (client–server computing). **PYQ:** 2025–26, Q1(a) — 2 marks (define HTTP); 2025–26, Q1(b) — 2 marks (client–server computing).

### 3. Static vs dynamic websites

| Feature | Static webpage | Dynamic webpage |
| --- | --- | --- |
| Generation | Served directly as a stored file (HTML/CSS/images) | Generated at request time using input, session state, time or database records |
| Example | Department brochure or policy page | Exam result page generated for a submitted roll number |
| Server work | Minimal (read and send file) | Runs application logic, templates or API queries |
| Caching & speed | Easily cached at CDNs; low server load | Requires care with caching and per-request data |

A static HTML page becomes **dynamic** either on the **server** (e.g., Node.js/Express, Servlets, JSP inserting database values into HTML before sending) or on the **client** (JavaScript updating the DOM after fetching data asynchronously via AJAX/Fetch).

**PYQ:** 2025–26, Q2(a) — 7 marks (types of HTML pages, static vs dynamic, making pages dynamic). *(Supporting overlap — KCS052 2023–24, Q3(a): static vs dynamic websites.)*

### 4. Web development strategies and writing web projects

A **web development strategy** is a structured plan that defines *what* a site must achieve, *who* uses it, and *how* it will be designed, built, tested, deployed and maintained.

```mermaid
flowchart LR
    accTitle: Web development lifecycle
    accDescr: The web project lifecycle progresses from goals and requirements through design, implementation, testing, deployment and maintenance.
    G["1. Goals &<br/>target users"] --> R["2. Requirements<br/>functional & non-functional"]
    R --> D["3. IA, wireframes<br/>& prototype"]
    D --> I["4. Implement<br/>frontend, backend, DB"]
    I --> T["5. Test<br/>logic, UI, security"]
    T --> P["6. Deploy<br/>hosting, domain, TLS"]
    P --> M["7. Maintain<br/>monitor, patch, iterate"]
```

**Steps for writing a web project** (illustrate with a college workshop registration site):
1. **Goals and audience:** Decide what problem the site solves and identify user roles (students, faculty, admins).
2. **Requirements:** Separate **functional** requirements (register student, list slots) from **non-functional** requirements (security, accessibility, responsiveness, performance).
3. **Information architecture & prototyping:** Plan sitemap/navigation (`Home → Register → Confirmation`) and create low-fidelity wireframes before coding.
4. **Technology selection:** Choose static files, server-rendered templates or SPA + API based on project needs.
5. **Implementation:** Build semantic HTML, responsive CSS, client validation, server endpoints and database schema.
6. **Testing:** Check empty, valid, invalid and duplicate inputs, mobile viewports, keyboard navigation and error responses.
7. **Deployment & maintenance:** Host on a server/cloud, configure domain/DNS and HTTPS, monitor logs, fix bugs and update content.

**PYQ:** 2024–25, Q1(a) — 2 marks (define web development strategies); Q2(a) — 7 marks (detailed note on web development strategies); Q3(a) — 7 marks (steps in writing a web project).

### 5. Connecting to the Internet, services and tools

**Connecting to the Internet.** A device joins a local network via Ethernet, Wi-Fi or cellular radio. In a typical LAN/home connection, **DHCP** assigns an IP address, subnet prefix, default gateway (router) and DNS resolver address. The router forwards outbound IP packets through an **ISP (Internet Service Provider)**. When troubleshooting connectivity, verify the local link, gateway reachability and DNS resolution separately. In web development, Internet access enables documentation/standards lookup, package installation (npm/Maven), remote Git collaboration, testing against external APIs, cloud deployment and live monitoring.

| Internet service | Primary protocol(s) | Common tool / client |
| --- | --- | --- |
| World Wide Web | HTTP, HTTPS | Web browser, `curl` |
| Electronic mail | SMTP (send), IMAP/POP3 (retrieve) | Mail client, webmail |
| File transfer | FTP (legacy/unencrypted), SFTP (over SSH) | `sftp`, FileZilla |
| Remote login | SSH (replaced unencrypted Telnet) | `ssh` client |
| Name resolution | DNS | `nslookup`, `dig` |
| Reachability check | ICMP (where permitted) | `ping`, `traceroute` |

**PYQ:** 2024–25, Q3(b) — 7 marks (significance of connecting to the Internet for web development). **PYQ:** 2025–26, Q3(b) — 7 marks (Internet services and tools).

---

## Part B — HTML

### 6. Document structure, lists, tables and images

HTML marks up **document structure and meaning**. `<!doctype html>` enables standards mode, `<head>` holds metadata (`<meta charset="utf-8">`, `<title>`, stylesheets) and `<body>` holds visible content. Common semantic/structural elements include headings (`<h1>`–`<h6>`), paragraphs (`<p>`), links (`<a>`), containers (`<div>`, `<span>`) and landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`).

- **Lists:** `<ul>` (unordered bullets), `<ol>` (ordered numbering), `<li>` (list item), and **description lists** `<dl>` pairing terms (`<dt>`) with descriptions (`<dd>`). *(Supporting overlap — KCS052 2023–24, Q4(b): definition list.)*
- **Tables:** `<table>` with `<caption>`, rows `<tr>`, header cells `<th>` (with `scope="col"` or `"row"`), data cells `<td>`, plus `<thead>`/`<tbody>` for grouping.
- **Images:** `<img src="campus.png" alt="Main campus building">` — provide meaningful `alt` text for informative images and empty `alt=""` for purely decorative ones.

### 7. Legacy frames vs modern `iframe`

The BCS502 syllabus explicitly lists **frames**. Traditional HTML 4 frames divided the browser viewport into multiple independent documents using `<frameset>` **instead of** `<body>`:

```html
<!-- Legacy HTML 4 frameset (illustrative only; obsolete in HTML5) -->
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Frameset//EN">
<html>
<head><title>Legacy Frameset</title></head>
<frameset rows="30%,70%">
  <frame src="header.html" name="top">
  <frameset cols="25%,75%">
    <frame src="menu.html" name="nav">
    <frame src="content.html" name="main">
  </frameset>
  <noframes><body>Frames are not supported.</body></noframes>
</html>
```

| Aspect | Legacy `<frameset>` / `<frame>` | Modern `<iframe>` |
| --- | --- | --- |
| Status | **Obsolete** in HTML5 (do not use for new sites) | Standard HTML element |
| Placement | `<frameset>` replaces `<body>` | Embedded inside a normal `<body>` |
| Typical drawbacks/use | Breaks bookmarking, accessibility and navigation consistency | Embeds isolated external content (e.g., map/video) with `title` and `sandbox` |

Example: `<iframe src="map.html" title="Campus map"></iframe>` nests `map.html` inside a regular document. *(Supporting overlap — KCS052 2023–24, Q4(a): dividing a page with frames.)*

### 8. Forms, input controls and GET vs POST

An HTML `<form>` collects user input and submits it as `name=value` pairs to the URL in `action` using the HTTP verb in `method`.

```html
<!-- File: register.html -->
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Workshop registration</title></head>
<body>
  <h1>Workshop registration</h1>
  <ul><li>Bring your ID card</li></ul>
  <table>
    <caption>Workshop slots</caption>
    <tr><th scope="col">Day</th><th scope="col">Start</th></tr>
    <tr><td>Monday</td><td>10:00</td></tr>
  </table>
  <form action="/register" method="post">
    <label>Email <input name="email" type="email" required></label>
    <label>Track
      <select name="track"><option value="web">Web</option></select>
    </label>
    <label><input type="checkbox" name="updates" value="yes"> Email updates</label>
    <button type="submit">Register</button>
  </form>
</body>
</html>
```

**Verification notes:** Opening `register.html` in a browser enforces `type="email"` and `required` validation. With a valid email `asha@example.org`, `FormData` submits `email=asha@example.org` and `track=web`; `updates=yes` is included **only when checked**. Other common controls include `text`, `password`, `number`, `radio` (shared `name` for one choice), `<textarea>` (multi-line text) and `<input type="hidden">`. Always **revalidate on the server** because client checks can be bypassed.

| Feature | `method="get"` | `method="post"` |
| --- | --- | --- |
| Where data travels | Appended to URL query string (`?email=...`) | Sent in HTTP request body |
| Bookmarking / history | Yes — visible in URL and browser logs | Not directly bookmarkable |
| Practical payload size | Limited by URL length limits in browsers/servers | Suitable for larger payloads and file uploads |
| Intended semantics | Safe retrieval / filtering / search | Creating or submitting data for processing |
| Security note | Never put passwords in URLs | **Not encrypted by itself** — always use HTTPS |

---

## Part C — XML

### 9. XML introduction, syntax rules and XML vs HTML

**XML (Extensible Markup Language)** is a W3C standard for storing, structuring and exchanging data using custom, domain-defined tags.

**Five strict XML syntax rules:**
1. **Single root element** enclosing all other elements.
2. **Proper closing tags** for every element (empty elements use `<tag/>`).
3. **Case sensitivity:** `<Student>` and `<student>` are distinct tags.
4. **Proper nesting:** `<a><b></b></a>` is legal; `<a><b></a></b>` is a syntax error.
5. **Quoted attribute values:** `roll="101"`, never `roll=101`.

Literal markup characters inside text must be escaped using predefined entities: `&lt;` (`<`), `&gt;` (`>`), `&amp;` (`&`), `&quot;` (`"`) and `&apos;` (`'`). An optional XML declaration (`<?xml version="1.0" encoding="UTF-8"?>`), if present, must appear first with no leading whitespace.

| Aspect | HTML | XML |
| --- | --- | --- |
| Purpose | Displaying/structuring documents for browsers | Storing, structuring and exchanging data |
| Tag set | Predefined tags (`<h1>`, `<table>`, `<p>`) | Custom, extensible tags defined by author |
| Case sensitivity | Element/attribute names generally case-insensitive | Strictly case-sensitive |
| Error handling | Browsers attempt to recover from malformed HTML | Strict: parser **stops** on syntax errors |
| Validation | Document rules checked by validators | Validated against DTD or XSD grammars |

### 10. Well-formed vs valid XML, DTD and XSD

- **Well-formed XML:** Obeys all XML structural syntax rules (parseable without syntax error).
- **Valid XML:** Well-formed **and** conforms to a declared grammar (DTD or XSD). Every valid document is well-formed, but a well-formed document need not be valid.

Consistent running example saved as `students.xml`:

```xml
<?xml version="1.0"?>
<!DOCTYPE students SYSTEM "students.dtd">
<students>
  <student roll="101"><name>Asha</name><marks>78</marks></student>
</students>
```

```mermaid
flowchart TD
    accTitle: Student XML document tree
    accDescr: Root element students holds a student element with attribute roll and child elements name and marks containing text nodes.
    S["students (root element)"] --> R["student (element)"]
    R -.-> A["@roll = 101 (attribute)"]
    R --> N["name (element)"]
    R --> M["marks (element)"]
    N --> T["Text: Asha"]
    M --> U["Text: 78"]
```

**External DTD (`students.dtd`).** A Document Type Definition constrains element order, nesting, occurrence and attributes:

```dtd
<!ELEMENT students (student+)>
<!ELEMENT student (name, marks)>
<!ATTLIST student roll CDATA #REQUIRED>
<!ELEMENT name (#PCDATA)>
<!ELEMENT marks (#PCDATA)>
```

**Internal DTD variant.** Replace the `<!DOCTYPE ... SYSTEM ...>` line in `students.xml` with:

```xml
<!DOCTYPE students [
  <!ELEMENT students (student+)>
  <!ELEMENT student (name, marks)>
  <!ATTLIST student roll CDATA #REQUIRED>
  <!ELEMENT name (#PCDATA)>
  <!ELEMENT marks (#PCDATA)>
]>
```

| DTD symbol | Meaning | Example |
| --- | --- | --- |
| `,` | Elements must appear in exact sequence | `(name, marks)` |
| `\|` | Choice between alternatives | `(email \| phone)` |
| `?` | Zero or one occurrence | `phone?` |
| `*` | Zero or more occurrences | `student*` |
| `+` | One or more occurrences | `student+` |
| `#PCDATA` | Parsed character data (text) | `<!ELEMENT name (#PCDATA)>` |
| `#REQUIRED` | Mandatory attribute | `roll CDATA #REQUIRED` |

**Limitation of DTD:** `<marks>absent</marks>` **passes** `students.dtd` because `#PCDATA` accepts any text. To enforce typed values, use **XML Schema Definition (XSD)** (`students.xsd`):

```xml
<!-- File: students.xsd -->
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
  <xs:element name="students">
    <xs:complexType><xs:sequence>
      <xs:element name="student" maxOccurs="unbounded">
        <xs:complexType>
          <xs:sequence>
            <xs:element name="name" type="xs:string"/>
            <xs:element name="marks" type="xs:nonNegativeInteger"/>
          </xs:sequence>
          <xs:attribute name="roll" type="xs:positiveInteger" use="required"/>
        </xs:complexType>
      </xs:element>
    </xs:sequence></xs:complexType>
  </xs:element>
</xs:schema>
```

In XSD, a **simple type** holds only text (e.g., `xs:string`, `xs:nonNegativeInteger`, `xs:date`, `xs:boolean`), while a **complex type** contains child elements and/or attributes (e.g., `student`).

**Verification with `xmllint`.**
```bash
xmllint --noout --valid students.xml
xmllint --noout --schema students.xsd students.xml
```
- Valid `students.xml`: **passes** both DTD (internal and external) and XSD.
- Changing `78` to `absent`: **passes** DTD, **fails** XSD.
- Removing `roll="101"`: **fails** both DTD and XSD.

*(Note: `students.xsd` enforces non-negative integers; add `<xs:restriction>` with `maxInclusive` if a 0–100 bound is desired.)*

```mermaid
flowchart LR
    accTitle: XML validation using DTD and XSD
    accDescr: An XML processor first checks well-formedness syntax, then validates the document against a chosen DTD or XSD grammar.
    A["XML document"] --> B{"Well-formed<br/>syntax?"}
    B -->|"No"| E["Syntax / parse error"]
    B -->|"Yes"| C["Validate against<br/>DTD or XSD"]
    C --> D{"Conforms to<br/>grammar?"}
    D -->|"Yes"| P["Valid XML"]
    D -->|"No"| F["Validation error"]
```

| Feature | DTD | XML Schema (XSD) |
| --- | --- | --- |
| Syntax | Non-XML declaration syntax | Valid XML syntax (`<xs:schema>`) |
| Data types | Very limited (text/CDATA/ID/IDREF) | Rich types (`xs:integer`, `xs:date`, `xs:boolean`, restrictions) |
| Namespace support | Poor / manual prefix handling | First-class XML namespace support |
| Complexity | Shorter, quick for simple structures | More verbose, far more expressive |

### 11. Object models, presenting and using XML

An **XML object model** represents parsed markup as programmatic nodes rather than raw text. In the W3C **DOM** model, key node types are: **Document**, **Element** (`<student>`), **Attribute** (`roll="101"`), and **Text** (`Asha`).

**Presenting and using XML.** XML carries data without built-in visual styling. Two common presentation approaches are:
- **CSS** (`<?xml-stylesheet type="text/css" href="style.css"?>`): Styles existing elements visually without reordering or transforming the structure.
- **XSLT (Extensible Stylesheet Language Transformations):** Transforms XML into another format such as HTML tables, filtered summaries or plain text.

XML is widely used for configuration files, document formats (SVG, XHTML, DOCX/XML) and legacy/enterprise data exchange (e.g., SOAP).

### 12. XML processors: DOM and SAX

An **XML processor (parser)** reads XML markup and exposes it to applications. The two syllabus access models are **DOM** (tree-based) and **SAX** (event-based). Validation is a separate configurable feature.

```mermaid
flowchart LR
    accTitle: DOM tree parsing workflow
    accDescr: A DOM parser reads the entire XML file into a navigable in-memory node tree that supports random access and modification.
    X["students.xml"] --> P["DOM Parser<br/>loads full document"]
    P --> T["In-memory Node Tree<br/>students -> student -> name, marks"]
    T --> O["Random access, search<br/>and edit/delete nodes"]
```

```mermaid
flowchart LR
    accTitle: SAX event-based parsing workflow
    accDescr: A SAX parser streams XML sequentially and fires callbacks to an application handler without building a full tree.
    X["students.xml"] --> P["SAX Parser<br/>reads sequentially"]
    P --> E1["startElement: student"]
    P --> E2["startElement: name"]
    P --> E3["characters: Asha"]
    P --> E4["endElement: name / student"]
    E1 & E2 & E3 & E4 --> H["Application handler<br/>tracks needed state only"]
```

**Trace for `<student roll="101"><name>Asha</name><marks>78</marks></student>`:**
- **DOM:** Navigate to the `<student>` node, inspect attribute `roll`, read/update `<marks>` text node freely.
- **SAX:** Fires `startElement("students")` → `startElement("student", roll="101")` → `startElement("name")` → `characters("Asha")` → `endElement("name")` → `startElement("marks")` → `characters("78")` → `endElement("marks")` → `endElement("student")` → `endElement("students")`. *Important caveat:* `characters()` may split a text node across multiple callbacks, so always buffer chunks until `endElement()`.

| Dimension | DOM | SAX |
| --- | --- | --- |
| Model | Tree-based (entire document in memory) | Event-based (streaming callbacks) |
| Access pattern | Random access; revisit any node | Forward-only, sequential pass |
| Modification | Easy to insert, edit or delete nodes | Read-only stream (handler must emit output separately) |
| Memory footprint | Proportional to full document tree | Minimal (depends only on state the handler keeps) |
| Best suited for | Small/medium XML needing edits or repeated queries | Very large XML files processed in one pass |

**PYQ:** 2025–26, Q3(a) — 7 marks (role of SAX and DOM in processing XML files). [W3C XML 1.0](https://www.w3.org/TR/xml/) · [W3C XSD Primer](https://www.w3.org/TR/xmlschema-0/) · [Oracle SAX Tutorial](https://docs.oracle.com/javase/tutorial/jaxp/sax/)

---

## Exam practice and revision

### Two-mark questions
1. Distinguish the Internet from the World Wide Web and name two non-Web Internet services.
2. Define HTTP and explain what HTTPS adds.
3. Define web development strategies and client–server computing.
4. Distinguish well-formed XML from valid XML.
5. Differentiate legacy `<frameset>`/`<frame>` from `<iframe>`.

### Seven-mark questions (with answer outlines)
1. **Explain client–server computing and the HTTP request–response cycle.** (§2: diagram → roles → DNS/TCP/TLS/HTTP layers → example GET/200 exchange.)
2. **Describe static vs dynamic websites and how static pages become dynamic.** (§3: comparison table → server-side vs client-side generation → college result example.)
3. **Explain web development strategies / steps in writing a web project.** (§4: lifecycle diagram → 7 steps applied to a college site.)
4. **Write an XML document with DTD and XSD, and compare DTD vs XSD.** (§10: `students.xml`, DTD symbols, `students.xsd`, validation flow, comparison table.)
5. **Differentiate DOM and SAX XML processors with a trace.** (§12: both diagrams → event trace → 5-row comparison table → when to pick each.)

### Verified PYQ quick set
- **2024–25:** Q1(a) web development strategies (2m); Q1(b) client–server computing (2m); Q2(a) web development strategies (7m); Q3(a) steps in writing a web project (7m); Q3(b) significance of connecting to the Internet (7m).
- **2025–26:** Q1(a) define HTTP (2m); Q1(b) client–server computing (2m); Q2(a) HTML pages vs dynamic pages (7m); Q3(a) SAX vs DOM in XML (7m); Q3(b) Internet services and tools (7m).
- *Practice / supporting overlap (KCS052 2023–24, different course):* Q3(a) static vs dynamic; Q4(a) HTML frames; Q4(b) definition list.

### Common misconceptions
- Treating the Web and the Internet as identical.
- Giving an HTML input only `id` without `name` (only named controls are submitted).
- Assuming `POST` encrypts form data (only HTTPS/TLS does).
- Treating well-formed XML as automatically valid, or assuming SAX always returns a whole text value in one `characters()` call.

### Active recall
1. Without looking, sketch the DNS → TLS → HTTP request–response sequence.
2. What happens under DTD vs XSD if `<name>` and `<marks>` are swapped in `students.xml`?
3. Which XML parser fits summing marks from a 2 GB export file, and why?

> [!tip]- Check your answers
> 1. Browser queries DNS resolver → IP returned → TCP + TLS handshake → `GET /path` → `200 OK` + headers + body → browser parses HTML and fetches linked assets.
> 2. **Both fail** because both `<!ELEMENT student (name, marks)>` and `<xs:sequence>` require exact element order.
> 3. **SAX**, because it streams sequentially keeping only a running sum in memory instead of loading a multi-gigabyte DOM tree.

### Compact revision summary
Internet = global TCP/IP network; Web = linked HTTP/URL resource system. Client requests, server responds. Static = stored file; dynamic = generated per request. HTML structures documents (`ul`/`ol`/`dl`, `table`, `img`, `form`; legacy `frameset` vs `iframe`). XML carries strict custom data; well-formed = syntax OK, valid = matches DTD (structure) or XSD (structure + types). DOM builds an editable tree; SAX streams ordered events.

[Official BCS502 syllabus, printed page 5](https://mimt.org/pdf/B.Tech.%20CS_CE%20and%20CSE%20Syllabus%20%203rd%20Year%202024-25.pdf#page=5)
