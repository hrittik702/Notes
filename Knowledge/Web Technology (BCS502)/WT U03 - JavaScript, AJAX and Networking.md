---
type: unit
course: Web Technology
course_code: BCS502
unit: 3
priority: Very high
status: active
tags:
  - web-technology
  - bcs502
  - unit-3
aliases:
  - WT Unit III
  - BCS502 Unit III
---

# Unit III — JavaScript, AJAX and Networking

**Preparation priority: Very high (25% emphasis).** Part A concisely reviews JavaScript, DOM/forms and AJAX (since you already use them). Part B teaches **Java networking from fundamentals** with sequence diagrams, complete client–server programs and comparison tables.

---

## Part A — JavaScript and AJAX

### 1. Language essentials, arrays, objects and numeric sorting

JavaScript executes client-side behavior in browsers and also runs in hosts such as Node.js.

- **Variables & scope:** `const` prevents rebinding, `let` allows reassignment (both block-scoped), and `var` is function-scoped.
- **Data types:** 7 primitives — `string`, `number`, `bigint`, `boolean`, `undefined`, `symbol`, `null` *(legacy quirk: `typeof null === "object"`)*. Arrays, functions and plain records are objects.
- **Operators & control flow:** Arithmetic (`+`, `-`, `*`, `/`, `%`), relational (`<`, `<=`, `>`, `>=`), strict equality (`===`, `!==`), logical (`&&`, `||`, `!`). Branches use `if`/`else` and `switch`. Loops use `for`, `for...of` (values), `for...in` (enumerable keys) and `while`/`do...while`.
- **Functions:** Declared with `function name(a, b) { return ...; }` or arrow functions `(a, b) => ...`; a function without an explicit `return` evaluates to `undefined`.

**Example 1 — Creating and accessing an object:**

```js
const student = {
  roll: 101,
  name: "Asha",
  marks: 78,
  summary() { return `${this.name} (${this.roll}): ${this.marks}`; }
};
console.log(student.name);       // "Asha" (dot notation)
console.log(student["marks"]);   // 78 (bracket notation)
console.log(student.summary());  // "Asha (101): 78"
```

**Example 2 — Sorting an array numerically (`PYQ: 2025–26, Q2(c)`).**
JavaScript's default `Array.prototype.sort()` **mutates the array in place** and converts elements to **UTF-16 strings** before comparing. Therefore `[10, 2, 9].sort()` compares `"10"` vs `"2"` lexicographically and returns `[10, 2, 9]` — wrong for numbers!

Pass a numeric comparator on a copy: `[...values].sort((a, b) => a - b)`. For an examination question asking for a **user-defined sorting function**, write insertion sort without mutating input:

```js
// File: sort.js
function ascending(values) {
  const a = [...values];
  for (let i = 1; i < a.length; i++) {
    const item = a[i];
    let j = i;
    while (j > 0 && a[j - 1] > item) {
      a[j] = a[j - 1];
      j--;
    }
    a[j] = item;
  }
  return a;
}
console.log(ascending([10, 2, 9])); // [2, 9, 10]
```

**Trace:** Start `[10, 2, 9]`. Pass `i = 1` (`item = 2`): shift `10` right → `[2, 10, 9]`. Pass `i = 2` (`item = 9`): shift `10` right → `[2, 9, 10]`. Worst-case time complexity is O(n²); input remains unchanged.

**PYQ:** 2025–26, Q2(c) — 7 marks (user-defined JavaScript function to sort array values).

### 2. Document object (DOM), events, forms and validation

When a browser parses HTML, it constructs the **Document Object Model (DOM)** — a live tree of nodes accessed through `document`.

```mermaid
flowchart TD
    accTitle: DOM tree and JavaScript updates
    accDescr: The document root contains html and body, branching to form lookup with input roll and output paragraph result. JavaScript reads the input and updates result.
    D["document"] --> B["body"]
    B --> F["form#lookup"]
    F --> I["input name='roll'"]
    F --> BTN["button (Find)"]
    B --> O["p#result"]
    J["JS submit listener"] -.->|"Reads value"| I
    J -.->|"Sets textContent"| O
```

**Event propagation flow.** DOM events travel through three phases: **capturing** (root → target), **target** (element clicked/submitted), and **bubbling** (target → root). Event delegation attaches one listener on a parent container and inspects `event.target` during bubbling.

```mermaid
flowchart LR
    accTitle: JavaScript event propagation flow
    accDescr: An event travels down from document to the target element during capturing, fires at target, then bubbles back up to document.
    D1["document -> body -> form"] -->|"1. Capturing phase"| T["2. Target phase<br/>(button clicked)"]
    T -->|"3. Bubbling phase"| D2["form -> body -> document"]
```

**Concise examples — DOM update, button click, reading and validating a form:**

```js
// 3. Accessing & modifying HTML elements
const heading = document.getElementById("title");
heading.textContent = "Student Portal";
heading.classList.add("highlight");

// 4. Handling a button click
const btn = document.querySelector("#checkBtn");
btn.addEventListener("click", event => {
  console.log("Clicked:", event.currentTarget.id);
});

// 5. Reading form values & 6. Validating input
const form = document.forms.namedItem("lookup");
form.addEventListener("submit", event => {
  const roll = Number(form.elements.namedItem("roll").value);
  // Or read all successful named controls with: new FormData(form)
  if (!Number.isInteger(roll) || roll <= 0) {
    event.preventDefault(); // stop browser submission
    document.getElementById("result").textContent = "Enter a positive integer roll.";
  }
});
```

Client-side validation improves user feedback instantly, but **server-side validation is always mandatory** because browser checks can be bypassed.

**PYQ:** 2025–26, Q5(a) — 7 marks (accessing and manipulating documents and forms using JavaScript).

### 3. AJAX and asynchronous HTTP

**AJAX (Asynchronous JavaScript and XML)** is the browser pattern of issuing background HTTP requests from JavaScript and updating **part** of the current page without triggering a full-page reload.

- **Important clarification:** Despite "XML" in the name, AJAX does **not** require XML. Responses commonly use **JSON**, XML, HTML fragments or plain text.
- **Asynchronous ≠ parallel JS execution:** Browser JavaScript runs on a single main call stack. When `xhr.send()` or `fetch()` is called, the **browser's networking subsystem** performs the HTTP I/O in the background while the JS thread stays responsive to clicks/typing. When the response arrives, the browser queues the callback/promise microtask onto the event loop to run on the main JS thread.

```mermaid
flowchart TB
    accTitle: Traditional full-page reload vs AJAX partial update
    accDescr: Traditional navigation sends a request and redraws the whole HTML page, while AJAX exchanges small data and updates only the target DOM node.
    subgraph T["Traditional request"]
        T1["Submit form"] --> T2["Server returns full HTML page"] --> T3["Browser reloads entire page"]
    end
    subgraph A["AJAX request"]
        A1["Submit handled by JS"] --> A2["Async request returns JSON/XML/text"] --> A3["JS updates only p#result"]
    end
```

```mermaid
sequenceDiagram
    accTitle: AJAX asynchronous request-response sequence
    accDescr: Submit listener prevents navigation, shows Loading, fires an async GET request, keeps UI responsive, then updates the DOM when JSON arrives.
    participant U as User
    participant D as Browser JS & DOM
    participant S as HTTP Server
    U->>D: Submit roll 101
    D->>D: preventDefault(), show "Loading..."
    D->>S: Async GET /data.json
    Note over D: UI remains responsive (no freeze)
    S-->>D: 200 OK {"roll":101,"name":"Asha"}
    D->>D: Check status === 200, update p#result
    D-->>U: Displays "Asha"
```

**Example 7 — Sending an AJAX request with `XMLHttpRequest` and updating the DOM (`lookup.html`).**
Save `{"roll":101,"name":"Asha"}` as `data.json` beside `lookup.html`. Run `python3 -m http.server 8088 --bind 127.0.0.1` and open `http://127.0.0.1:8088/lookup.html`.

```html
<!-- File: lookup.html -->
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Student lookup</title></head>
<body>
<form id="lookup">
  <label>Roll <input name="roll" type="number" min="1" required></label>
  <button>Find</button>
</form>
<p id="result" role="status"></p>
<script>
  const form = document.getElementById("lookup");
  const result = document.getElementById("result");
  const button = form.querySelector("button");

  form.addEventListener("submit", event => {
    event.preventDefault();
    const roll = Number(form.elements.namedItem("roll").value);
    result.textContent = "Loading…";
    button.disabled = true;

    const xhr = new XMLHttpRequest();
    xhr.open("GET", "data.json", true); // true = asynchronous
    xhr.responseType = "json";
    xhr.timeout = 5000;
    xhr.addEventListener("load", () => {
      if (xhr.status !== 200 || xhr.response === null) {
        result.textContent = "Lookup failed";
        return;
      }
      result.textContent = xhr.response.roll === roll ? xhr.response.name : "No match";
    });
    xhr.addEventListener("error", () => { result.textContent = "Network error"; });
    xhr.addEventListener("timeout", () => { result.textContent = "Lookup timed out"; });
    xhr.addEventListener("loadend", () => { button.disabled = false; });
    xhr.send();
  });
</script>
</body>
</html>
```

*(Exam note: `XMLHttpRequest.readyState` moves `0 UNSENT → 1 OPENED → 2 HEADERS_RECEIVED → 3 LOADING → 4 DONE`. Using the `load` event fires once state reaches `4 DONE`.)*

**Example 8 — Modern Fetch API equivalent.** Notice Fetch only rejects on network failures, not HTTP 404/500 — always check `response.ok`:

```js
async function lookupName(roll) {
  const response = await fetch("data.json");
  if (!response.ok) throw new Error("HTTP " + response.status);
  const student = await response.json();
  return student.roll === roll ? student.name : "No match";
}
```

| Advantages of AJAX | Limitations / trade-offs |
| --- | --- |
| Partial updates save bandwidth and preserve UI state | Must explicitly handle loading, error, timeout and stale responses |
| Smoother, app-like interaction without full reloads | Browser history/Back button requires extra handling (History API) |
| Decouples client UI from backend data format (JSON/XML/text) | Cross-origin requests require CORS headers; initial HTML may lack dynamic content for simple crawlers |

**PYQ:** 2024–25, Q1(e) — 2 marks (what is AJAX and why used). **PYQ:** 2025–26, Q5(b) — 7 marks (AJAX advantages, working and example). [MDN XMLHttpRequest](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest) · [MDN Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)

---

## Part B — Java networking

> [!note] Why this section starts from fundamentals
> Java's `java.net` package wraps operating-system sockets and HTTP utilities. Once you see **IP → Port → Socket → Stream/Datagram**, every Java networking class maps cleanly onto one real concept.

### 4. Networking foundations: IP, DNS, ports, sockets, TCP and UDP

Every network conversation connects **one running program (process)** on a client machine to **one running program** on a server machine.

- **Analogy (then the exact mechanism):** Think of an **IP address** as a building's street address and a **port** as the apartment number inside it. Technically, the OS kernel routes packets between hosts using the IP address, and then **demultiplexes** incoming transport segments to the right listening process using the tuple `(protocol, IP address, port number)`.
- **IPv4 vs IPv6:**
  - **IPv4:** 32-bit address written in dotted decimal, e.g., `192.0.2.10` (loopback: `127.0.0.1`).
  - **IPv6:** 128-bit address written in colon-separated hex groups, e.g., `2001:db8::10` (loopback: `::1`).
- **Hostname & DNS:** Humans remember names like `example.org`. **DNS (Domain Name System)** translates hostnames into IP addresses via a resolver hierarchy (and local `/etc/hosts` or caches).
- **Ports:** 16-bit unsigned integers (`0`–`65535`):
  - **Well-known (`0`–`1023`):** HTTP `80`, HTTPS `443`, SSH `22`, DNS `53`.
  - **Registered (`1024`–`49151`):** Common app/dev ports (e.g., Tomcat `8080`, MongoDB `27017`, our demo `5050`/`5051`).
  - **Ephemeral/dynamic (`49152`–`65535` typical):** Auto-assigned temporarily to client sockets.
- **Socket address:** The combination `IP + Port` (Java class: `InetSocketAddress`), e.g., `127.0.0.1:5050`.
- **Client vs Server:** The **server** binds to a known port and waits for requests; the **client** initiates contact toward the server's IP and port.
- **TCP vs UDP:** TCP gives a reliable, ordered, connection-oriented byte stream (handles loss/reordering/flow control). UDP sends independent connectionless datagrams with lower setup overhead and no built-in delivery, ordering or retransmission guarantees.

```mermaid
flowchart LR
    accTitle: IP address and port relationship
    accDescr: One host IP address serves multiple concurrent processes distinguished by protocol and port number.
    N["Incoming packets to<br/>host IP 127.0.0.1"] --> K["OS Transport Layer<br/>demultiplex by (protocol, port)"]
    K -->|"TCP : 8080"| W["Web Server (Tomcat)"]
    K -->|"TCP : 5050"| T["TcpServer (Java)"]
    K -->|"UDP : 5051"| U["UdpReceive (Java)"]
```

### 5. `InetAddress` — representing IPs and factory vs instance methods

`java.net.InetAddress` represents an **IP address** (without a port) and performs hostname/DNS lookups.

**Why no `new InetAddress(...)`?** `InetAddress` has **no public constructor**. Instead, it uses **static factory methods** so Java can perform DNS resolution, inspect IPv4 vs IPv6 format, return the right subclass (`Inet4Address` or `Inet6Address`), and handle caching or errors (`UnknownHostException`).

```mermaid
flowchart LR
    accTitle: DNS hostname resolution via InetAddress
    accDescr: Java passes a hostname or IP literal to InetAddress.getByName, which queries the configured resolver or parses the literal, returning an InetAddress combined with a port in InetSocketAddress.
    H["Hostname or IP literal<br/>(e.g. 'localhost')"] --> F["InetAddress.getByName()"]
    F --> R["OS resolver / DNS / cache"]
    R --> A["InetAddress<br/>(IPv4 or IPv6 object)"]
    A --> S["new InetSocketAddress(addr, 5050)<br/>(IP + port endpoint)"]
```

| Method | Kind | Return type | Purpose |
| --- | --- | --- | --- |
| `getByName(String host)` | **Static factory** | `InetAddress` | Resolves hostname (or parses IP literal) to one IP address |
| `getAllByName(String host)` | **Static factory** | `InetAddress[]` | Returns **all** IP addresses mapped to a hostname |
| `getLocalHost()` | **Static factory** | `InetAddress` | Returns address of the local machine (can throw `UnknownHostException`) |
| `getLoopbackAddress()` | **Static factory** | `InetAddress` | Returns the loopback address (`127.0.0.1` or `::1`) |
| `getHostName()` | **Instance** | `String` | Returns hostname (performs reverse DNS lookup if only IP is known) |
| `getHostAddress()` | **Instance** | `String` | Returns IP string in textual form (e.g., `"127.0.0.1"`) |
| `isReachable(int timeout)` | **Instance** | `boolean` | Best-effort reachability test (ICMP echo or TCP port 7) within timeout ms |
| `isLoopbackAddress()` | **Instance** | `boolean` | Checks whether this address is loopback |

> [!warning] Caveat on `isReachable()`
> `isReachable(timeout)` tests **host-level reachability** using ICMP or TCP port 7 where OS privileges and firewalls permit. It is **not** a reliable check for whether an application server (such as HTTP on port 8080) is running and healthy — test by connecting to that service's actual port instead.

**Verified Java program (`ResolveHost.java`):**

```java
// File: ResolveHost.java
import java.net.InetAddress;

public class ResolveHost {
    public static void main(String[] args) throws Exception {
        String host = args.length == 0 ? "localhost" : args[0];
        for (InetAddress address : InetAddress.getAllByName(host)) {
            System.out.println(address.getHostAddress() + " loopback="
                    + address.isLoopbackAddress());
        }
    }
}
```

- **Run (JDK 17+):** `javac ResolveHost.java && java ResolveHost 127.0.0.1`
- **Output:** `127.0.0.1 loopback=true` (running with `localhost` may also list the IPv6 loopback `0:0:0:0:0:0:0:1 loopback=true`).

**PYQ:** 2024–25, Q2(c) — 7 marks (factory methods in networking with examples); Q5(b) — 7 marks (importance of `InetAddress`). [Oracle InetAddress API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/net/InetAddress.html)

### 6. `URL` and `URLConnection`

A **URL (Uniform Resource Locator)** specifies *where* a resource lives and *how* to fetch it.

```text
http://127.0.0.1:8088/data.json?year=3#top
\__/   \_______/ \__/ \________/ \____/ \_/
 |         |      |       |        |     |
protocol  host   port   path     query  fragment (ref)
```

- Only the **path** and **query** are sent to the HTTP server. The **fragment** (`#top`) stays inside the client/browser.
- **`URL` getter methods:** `getProtocol()`, `getHost()`, `getPort()` *(returns `-1` when no explicit port is written)*, `getPath()`, `getQuery()`, `getRef()` (fragment), `getDefaultPort()`.
- **Modern Java note (Java 20+):** Direct `new URL("...")` constructors are **deprecated** because they skip strict RFC syntax validation. Prefer **`URI.create("...").toURL()`** (throws `IllegalArgumentException` or `MalformedURLException` cleanly).

**`URLConnection` workflow:** Calling `url.openConnection()` creates a configurable connection object *without* immediately sending network bytes. Configure timeouts/headers first, then call `connect()` — or call `getInputStream()` / `getContentType()`, which connects implicitly. For HTTP status codes (like `404` or `500`), cast to the subclass **`HttpURLConnection`** for `getResponseCode()` and `getErrorStream()`.

```mermaid
sequenceDiagram
    accTitle: URLConnection request-response sequence
    accDescr: Java program creates a URLConnection, sets timeouts, calls getInputStream which triggers an HTTP GET, and reads the response stream.
    participant J as ReadUrl.java
    participant C as URLConnection
    participant S as HTTP Server (8088)
    J->>C: URI.create(...).toURL().openConnection()
    J->>C: setConnectTimeout(3000), setReadTimeout(3000)
    J->>C: getInputStream() (connects implicitly)
    C->>S: GET /data.json HTTP/1.1
    S-->>C: 200 OK + JSON body
    C-->>J: InputStream -> BufferedReader reads lines
```

**Verified Java program (`ReadUrl.java`):**

```java
// File: ReadUrl.java
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.URI;
import java.net.URLConnection;
import java.nio.charset.StandardCharsets;

public class ReadUrl {
    public static void main(String[] args) throws Exception {
        URLConnection connection = URI.create(
                "http://127.0.0.1:8088/data.json").toURL().openConnection();
        connection.setConnectTimeout(3000);
        connection.setReadTimeout(3000);
        try (BufferedReader reader = new BufferedReader(
                new InputStreamReader(connection.getInputStream(), StandardCharsets.UTF_8))) {
            for (String line; (line = reader.readLine()) != null; ) {
                System.out.println(line);
            }
        }
    }
}
```

- **Prerequisite:** Local HTTP server from §3 serving `data.json` on `127.0.0.1:8088`.
- **Expected output:** `{"roll":101,"name":"Asha"}`.

**PYQ:** 2024–25, Q5(a) — 7 marks (structure and purpose of URLs in networking). [Oracle URLConnection API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/net/URLConnection.html)

### 7. TCP/IP client (`Socket`) and server (`ServerSocket`)

TCP communication uses **two distinct Java classes on the server**:
1. **`ServerSocket`** binds to a known local port (e.g., `5050`) and **waits** (`accept()`). It does **not** carry application data itself.
2. When a client `Socket` connects, `accept()` unblocks and returns a **new connected `Socket`** dedicated to that client. The original `ServerSocket` can continue accepting other clients (in real servers, each accepted socket is handed to a worker thread or pool).

**Crucial concepts:**
- **Blocking calls:** `accept()` blocks until a client connects. `readLine()` blocks until a newline (`\n` / `\r\n`) or end-of-stream (`null`). Always set `setSoTimeout(ms)` so a silent peer does not hang the program forever.
- **Streams & framing:** TCP is an unstructured **byte stream**, not discrete messages. Wrap `getInputStream()` / `getOutputStream()` with UTF-8 readers/writers, terminate messages with `println()` (newline framing), and pass `true` for auto-flush on `PrintWriter`.
- **Resource cleanup:** Always use `try-with-resources` so sockets close even when an `IOException` occurs.

```mermaid
flowchart LR
    accTitle: TCP client-server socket architecture
    accDescr: ServerSocket listens on port 5050 and accepts a connection from a client Socket on an ephemeral port, returning a connected server Socket for bidirectional byte streams.
    C["Client Socket<br/>(ephemeral local port)"] -->|"connect to 127.0.0.1:5050"| L["ServerSocket<br/>(listens on port 5050)"]
    L -->|"accept() returns"| S["Connected Server Socket<br/>(handles this client)"]
    C <-->|"TCP byte stream<br/>(InputStream / OutputStream)"| S
```

```mermaid
sequenceDiagram
    accTitle: TCP connection and data exchange
    accDescr: Server binds and blocks on accept. Client connects, sends PING newline, server replies PONG newline, and both close their sockets.
    participant C as TcpClient
    participant S as TcpServer (:5050)
    Note over S: bind(127.0.0.1:5050), block on accept()
    C->>S: TCP connect (3-way handshake)
    Note over C,S: accept() returns connected Socket
    C->>S: "PING\n" (auto-flush)
    S->>S: readLine() == "PING"
    S-->>C: "PONG\n"
    C->>C: Prints "PONG"
    Note over C,S: try-with-resources closes sockets
```

**Verified working pair — `TcpServer.java` and `TcpClient.java`:**

```java
// File: TcpServer.java
import java.io.*;
import java.net.*;
import java.nio.charset.StandardCharsets;

public class TcpServer {
    public static void main(String[] args) throws IOException {
        try (ServerSocket listener = new ServerSocket()) {
            listener.bind(new InetSocketAddress("127.0.0.1", 5050));
            System.out.println("Listening on 5050");
            try (Socket peer = listener.accept()) {
                peer.setSoTimeout(3000);
                var in = new BufferedReader(new InputStreamReader(
                        peer.getInputStream(), StandardCharsets.UTF_8));
                var out = new PrintWriter(new OutputStreamWriter(
                        peer.getOutputStream(), StandardCharsets.UTF_8), true);
                String line = in.readLine();
                if (line != null) out.println(line.equals("PING") ? "PONG" : "UNKNOWN");
            }
        }
    }
}
```

```java
// File: TcpClient.java
import java.io.*;
import java.net.*;
import java.nio.charset.StandardCharsets;

public class TcpClient {
    public static void main(String[] args) throws IOException {
        try (Socket peer = new Socket()) {
            peer.connect(new InetSocketAddress("127.0.0.1", 5050), 3000);
            peer.setSoTimeout(3000);
            var in = new BufferedReader(new InputStreamReader(
                    peer.getInputStream(), StandardCharsets.UTF_8));
            var out = new PrintWriter(new OutputStreamWriter(
                    peer.getOutputStream(), StandardCharsets.UTF_8), true);
            out.println("PING");
            System.out.println(in.readLine());
        }
    }
}
```

**Execution order & expected output:**
1. Compile both: `javac TcpServer.java TcpClient.java`
2. Terminal 1 (start first): `java TcpServer` → prints `Listening on 5050` and waits.
3. Terminal 2 (start second): `java TcpClient` → prints `PONG` and exits. Server then closes and exits.

*(If you start `TcpClient` first, it immediately throws `ConnectException: Connection refused` because nothing is listening on port 5050. Note: this demo accepts one client and exits.)*

**PYQ:** 2025–26, Q1(e) — 2 marks (state TCP server socket). [Oracle Socket API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/net/Socket.html) · [Oracle ServerSocket API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/net/ServerSocket.html)

### 8. Datagram communication (UDP)

UDP sends **discrete packets (datagrams)** with no prior connection handshake. Java uses two classes:
- **`DatagramSocket`:** The mailbox endpoint (`send(packet)` and `receive(packet)`). A receiver binds to a known port; a sender can use any ephemeral port.
- **`DatagramPacket`:** The envelope holding a `byte[]` buffer, offset, length, and (when sending) destination `InetAddress` and port.

**Key UDP caveats:**
- **No delivery guarantees:** UDP does not guarantee delivery, ordering, duplicate suppression or retransmission.
- **Buffer sizing:** Always decode only `packet.getOffset()` through `packet.getLength()` — not the full 128-byte buffer! If a datagram exceeds the receive buffer, excess bytes are silently discarded (truncated).
- **Performance nuance:** Do **not** assume UDP is universally faster than TCP under every workload. UDP avoids TCP's handshake and head-of-line blocking, making it attractive for DNS queries or real-time media, but if your application re-implements reliability and congestion control on top of UDP, total throughput can be equal or worse than tuned TCP.

```mermaid
sequenceDiagram
    accTitle: UDP datagram communication
    accDescr: Receiver binds to port 5051 and waits. Sender transmits one self-contained HELLO datagram without establishing a connection.
    participant S as UdpSend
    participant R as UdpReceive (:5051)
    Note over R: Bind DatagramSocket(5051), wait with 15s timeout
    S->>R: DatagramPacket("HELLO", 127.0.0.1, 5051)
    Note over R: If delivered, read packet.getLength() bytes
```

**Verified working pair — `UdpReceive.java` and `UdpSend.java`:**

```java
// File: UdpReceive.java
import java.net.*;
import java.nio.charset.StandardCharsets;

public class UdpReceive {
    public static void main(String[] args) throws Exception {
        try (DatagramSocket socket = new DatagramSocket(
                new InetSocketAddress("127.0.0.1", 5051))) {
            socket.setSoTimeout(15000);
            byte[] buffer = new byte[128];
            DatagramPacket packet = new DatagramPacket(buffer, buffer.length);
            socket.receive(packet);
            System.out.println(new String(packet.getData(), packet.getOffset(),
                    packet.getLength(), StandardCharsets.UTF_8));
        }
    }
}
```

```java
// File: UdpSend.java
import java.net.*;
import java.nio.charset.StandardCharsets;

public class UdpSend {
    public static void main(String[] args) throws Exception {
        byte[] data = "HELLO".getBytes(StandardCharsets.UTF_8);
        try (DatagramSocket socket = new DatagramSocket()) {
            InetAddress host = InetAddress.getByName("127.0.0.1");
            socket.send(new DatagramPacket(data, data.length, host, 5051));
        }
    }
}
```

**Execution order:** Run `java UdpReceive` first (waits up to 15 s), then `java UdpSend` in a second terminal. Expected receiver output: `HELLO`.

### 9. Key Unit III comparison tables

**Table 1 — TCP vs UDP**

| Property | TCP | UDP |
| --- | --- | --- |
| Connection setup | Required (3-way handshake) | None |
| Data abstraction | Ordered, reliable byte stream | Discrete independent datagrams |
| Guarantees | Delivery, ordering, retransmission, flow control | Best-effort only (loss, reorder, duplicates possible) |
| Header overhead | Larger (20+ bytes) | Smaller (8 bytes) |
| Java classes | `ServerSocket`, `Socket` | `DatagramSocket`, `DatagramPacket` |
| Typical uses | HTTP/1.1–2, SSH, file transfer | DNS queries, live audio/video, HTTP/3 (via QUIC) |

**Table 2 — `Socket` vs `ServerSocket`**

| Aspect | `Socket` | `ServerSocket` |
| --- | --- | --- |
| Role | Bidirectional data communication endpoint | Passive listener waiting for incoming TCP connections |
| Who creates it | Client directly, or server via `accept()` | Server only |
| Key methods | `connect()`, `getInputStream()`, `getOutputStream()` | `bind()`, `accept()` (blocks), `close()` |

**Table 3 — `URL` vs `URLConnection`**

| Aspect | `URL` | `URLConnection` |
| --- | --- | --- |
| Responsibility | Represents/parses a resource address | Manages active communication and I/O with that resource |
| Creation | `URI.create(...).toURL()` | `url.openConnection()` |
| Typical operations | `getProtocol()`, `getHost()`, `getPort()`, `getPath()`, `getQuery()` | `setConnectTimeout()`, `getContentType()`, `getInputStream()` |

**Table 4 — Factory methods vs Instance methods (`InetAddress`)**

| Aspect | Static Factory Methods | Instance Methods |
| --- | --- | --- |
| Called on | Class itself (`InetAddress.getByName(...)`) | Existing object (`addr.getHostAddress()`) |
| Purpose | Construct/obtain an `InetAddress` (replaces public constructor) | Inspect or query that specific address object |
| Examples | `getByName()`, `getAllByName()`, `getLocalHost()`, `getLoopbackAddress()` | `getHostName()`, `getHostAddress()`, `isReachable()`, `isLoopbackAddress()` |

**Table 5 — Connection-oriented vs Connectionless communication**

| Aspect | Connection-oriented (TCP) | Connectionless (UDP) |
| --- | --- | --- |
| State maintained | Endpoint tracks sequence numbers, buffers and session state | Each packet carries its own destination; no session state |
| Error recovery | Automatic acknowledgments and retransmission | Handled by application layer if needed |
| Framing | Application frames messages inside byte stream | Packet boundary is preserved per datagram |

---

## Exam practice and revision

### Two-mark questions
1. Why does `[10, 2, 9].sort()` produce `[10, 2, 9]` in JavaScript?
2. Define AJAX and list two response formats besides XML.
3. What is the difference between `InetAddress` factory methods and instance methods?
4. State the role of a TCP `ServerSocket` versus the `Socket` returned by `accept()`.
5. Why should `packet.getLength()` be passed when decoding a received `DatagramPacket`?

### Seven-mark questions (with answer outlines)
1. **Write a user-defined JavaScript function to sort an array numerically and trace `[10, 2, 9]`.** (§1: `ascending()` insertion sort → clone → trace.)
2. **Explain DOM access and form manipulation in JavaScript with an example.** (§2: DOM tree diagram → selection → `submit` + `preventDefault()` + validation.)
3. **Explain AJAX architecture, advantages, limitations and working with an example.** (§3: sequence diagram → `XMLHttpRequest` snippet + Fetch note → async vs parallel clarification.)
4. **Explain URL structure and `URLConnection`, and write a Java program reading a URL.** (§6: labelled URL diagram → `URI.create().toURL()` → `ReadUrl.java`.)
5. **Write a TCP client–server pair (or UDP sender–receiver pair) and explain the execution flow.** (§7 or §8: architecture/sequence diagram → paired Java programs → run order & output.)

### Verified PYQ quick set
- **2024–25:** Q1(e) AJAX (2m); Q2(c) factory methods in networking (7m); Q5(a) structure and purpose of URLs (7m); Q5(b) importance of `InetAddress` (7m).
- **2025–26:** Q1(e) TCP server socket (2m); Q2(c) JS array sorting function (7m); Q5(a) JS documents and forms (7m); Q5(b) AJAX advantages, working and example (7m).

### Common misconceptions
- Claiming AJAX *requires* XML (JSON is far more common).
- Thinking `async` AJAX runs JavaScript code on multiple parallel JS threads.
- Calling `new InetAddress(...)` (no public constructor exists — use factory methods).
- Relying on `isReachable()` to verify an HTTP server port is up.
- Treating UDP as *always* faster than TCP regardless of workload.
- Forgetting `\n` when the peer calls `BufferedReader.readLine()` (causes deadlock/timeout).

### Active recall
1. In `TcpServer.java`, what happens if `TcpClient` writes `out.print("PING")` (no newline) instead of `out.println("PING")`?
2. Sketch the 3-phase DOM event flow and explain which phase event delegation relies on.
3. Why is `new URL("http://...")` avoided in JDK 20+?

> [!tip]- Check your answers
> 1. `TcpServer`'s `readLine()` **blocks** waiting for a line terminator or EOF until its 3-second `SocketTimeoutException` fires (since the client is also waiting to read `"PONG"`).
> 2. Capturing → Target → Bubbling. Event delegation attaches one listener on an ancestor and relies on **bubbling**.
> 3. Direct `URL` constructors were deprecated in Java 20 because they do not strictly validate RFC syntax; use `URI.create("...").toURL()` instead.

### Compact revision summary
JS manipulates the DOM, validates forms (`preventDefault()`), and sorts numbers with a comparator or custom function. AJAX sends async browser HTTP requests (JSON/XML/text) without full reloads. In Java networking: IP identifies host, port identifies process, `InetAddress` resolves IPs via static factory methods, `URLConnection` reads resources, `ServerSocket.accept()` yields connected TCP `Socket` streams, and `DatagramSocket` sends/receives connectionless UDP `DatagramPacket` messages.

[Official BCS502 syllabus, printed page 5](https://mimt.org/pdf/B.Tech.%20CS_CE%20and%20CSE%20Syllabus%20%203rd%20Year%202024-25.pdf#page=5)
