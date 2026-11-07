# Introduction to Web Technology

**Web Technology** refers to the technologies, protocols, languages, software, and standards used to create, deliver, access, and manage information and applications over the Web.

The Web is built on several layers:

```text
Internet Infrastructure
        ↓
TCP/IP Networking
        ↓
DNS + HTTP/HTTPS
        ↓
Web Server
        ↓
HTML / CSS / JavaScript / XML
        ↓
Web Browser
        ↓
User
```

The **Internet** is the underlying global network infrastructure, while the **World Wide Web (WWW)** is one service that operates over that infrastructure. MDN describes the Internet as the backbone of the Web, while HTTP provides the client-server communication used to fetch Web resources.

---

## 1 Introduction to Web Technology

### 1.1 Internet

The **Internet** is a global network of interconnected computer networks that communicate using the Internet protocol suite, commonly called **TCP/IP**.

In simple words:

```text
Internet
   ↓
Network of networks
   ↓
Computers + routers + servers + devices
   ↓
Communicate using protocols
```

Examples of services that use the Internet:

```text
Web
Email
File Transfer
Remote Login
Online Gaming
Video Conferencing
Cloud Services
```

The Internet is therefore **infrastructure**, not the same thing as the Web.

---

### 1.2 World Wide Web

The **World Wide Web (WWW)** is a system of **interlinked resources identified by URLs/URIs** and accessed using Web technologies such as HTTP and Web browsers.

It was invented by **Tim Berners-Lee at CERN in 1989**. The first proposal was submitted in March 1989, the project was formalized with Robert Cailliau in 1990, and the first Web server and browser were running by the end of 1990.

Basic Web architecture:

```text
User
 ↓
Web Browser
 ↓
HTTP/HTTPS Request
 ↓
Web Server
 ↓
HTML / CSS / JS / Other Resources
 ↓
HTTP/HTTPS Response
 ↓
Browser renders page
```

---

### 1.3 Internet vs World Wide Web

This is an extremely important exam question.

|Internet|World Wide Web|
|---|---|
|Global network infrastructure|Information system/service running over the Internet|
|Includes many services|One major Internet service|
|Uses protocols such as IP, TCP, UDP|Uses HTTP/HTTPS, URLs/URIs, HTML, etc.|
|Supports Web, email, FTP, DNS, etc.|Primarily provides linked Web resources|
|Infrastructure|Application/service|

#### Example

```text
Internet
│
├── WWW
├── Email
├── FTP
├── VoIP
├── DNS
└── Other services
```

So:

> **Internet ≠ Web**

The Web uses the Internet, but the Internet contains much more than the Web.

---

## 2 Web Development Strategies

**Web development strategy** is the planned approach used to determine what a website/web application should accomplish, who will use it, how it will be designed, developed, tested, deployed, and maintained.

The most important principle is:

```text
Do not start with code.
Start with goals.
```

MDN recommends defining the purpose, goals, required work, and order of work before implementation.

---

### 2.1 Why Web Development Strategy is Needed

Without planning:

```text
Idea
 ↓
Random coding
 ↓
Changing requirements
 ↓
Broken UI
 ↓
Security problems
 ↓
Deployment problems
 ↓
Developer questioning life choices
```

With planning:

```text
Goal
 ↓
Requirements
 ↓
Design
 ↓
Development
 ↓
Testing
 ↓
Deployment
 ↓
Maintenance
```

---

### 2.2 Main Steps of Web Development Strategy

```text
1. Identify Goal
        ↓
2. Identify Target Users
        ↓
3. Gather Requirements
        ↓
4. Plan Information Architecture
        ↓
5. Design UI/UX
        ↓
6. Select Technology
        ↓
7. Develop
        ↓
8. Test
        ↓
9. Deploy
        ↓
10. Maintain and Improve
```

---

### 2.3 Identify the Goal

First ask:

```text
What problem will the website solve?
```

Example:

> Build a college portal for students.

Possible objectives:

```text
View attendance
View results
Download notices
Check timetable
Pay fees
```

A project without a clearly defined objective is just an expensive collection of HTML files.

---

### 2.4 Identify Target Users

Determine who will use the system.

Example:

```text
College Portal
│
├── Students
├── Faculty
├── Admin
└── Parents
```

Different users may require different interfaces and permissions.

---

### 2.5 Requirement Analysis

Requirements describe what the system should do.

#### Functional Requirements

Describe system functionality.

Example:

```text
User can login
Student can view marks
Faculty can update attendance
Admin can publish notices
```

#### Non-Functional Requirements

Describe qualities or constraints.

Example:

```text
Security
Performance
Availability
Accessibility
Scalability
Responsiveness
Maintainability
```

---

### 2.6 Information Architecture

Information architecture means organizing content and navigation logically.

Example:

```text
Home
│
├── About
├── Courses
├── Faculty
├── Notices
├── Results
└── Contact
```

The user should be able to predict where information belongs.

W3C accessibility guidance also emphasizes meaningful headings, clear navigation, and understandable structure.

---

### 2.7 Technology Selection

Depending on the project:

```text
Frontend
├── HTML
├── CSS
└── JavaScript

Backend
├── Node.js
├── Java
├── Python
├── PHP
└── etc.

Database
├── MySQL
├── PostgreSQL
├── MongoDB
└── etc.
```

Technology should be selected according to requirements, not because the developer watched one tutorial at 2 a.m.

---

### 2.8 Prototype

A prototype is an early representation of the proposed system.

Examples:

```text
Wireframe
Mockup
Clickable prototype
Low-fidelity UI
```

Purpose:

```text
Idea
 ↓
Prototype
 ↓
Feedback
 ↓
Improve design
 ↓
Development
```

Early feedback reduces the cost of discovering design problems later. W3C similarly recommends evaluating early and regularly during Web projects.

---

### 2.9 Responsive Design

A website should adapt to different screen sizes.

```text
Desktop
   ↓
Tablet
   ↓
Mobile
```

Responsive design uses techniques such as:

```text
Flexible layouts
Relative sizing
Media queries
Responsive images
```

W3C accessibility guidance specifically recommends designing for different viewport sizes and supporting zoomed layouts without clipping or unnecessary horizontal scrolling.

---

### 2.10 Testing Strategy

A Web project should be tested for:

```text
Functionality
UI
Usability
Compatibility
Performance
Security
Accessibility
Responsive behavior
```

Example:

```text
Login Form
   ↓
Valid input?
Invalid input?
Empty input?
Wrong password?
Mobile layout?
Keyboard accessibility?
```

---

### 2.11 Deployment

Deployment means making the website/application available to users.

Typical flow:

```text
Local Development
       ↓
Testing
       ↓
Build
       ↓
Upload / Deploy
       ↓
Web Server / Cloud
       ↓
Domain
       ↓
Users
```

---

### 2.12 Maintenance

After deployment:

```text
Monitor
 ↓
Fix Bugs
 ↓
Update Content
 ↓
Patch Security
 ↓
Improve Performance
 ↓
Add Features
```

Web development is therefore a **continuous process**, not "I uploaded `index.html`, job done."

W3C recommends ongoing review, monitoring, user feedback, and adaptation to new technologies.

---

## 3 History of Internet

The history of the Internet and the history of the Web are related but different.

---

### 3.1 Early Networking

The Internet evolved from research networking efforts including **ARPANET**.

Early networks focused on:

```text
Resource Sharing
 ↓
Remote Computing
 ↓
File Transfer
 ↓
Electronic Mail
```

Internet Society's historical account describes resource sharing as a major early motivation and explains how networking evolved toward a general-purpose infrastructure.

---

### 3.2 ARPANET

**ARPANET = Advanced Research Projects Agency Network**

It was an important early packet-switched network from which Internet technologies evolved.

Initially, ARPANET used **NCP (Network Control Protocol)**.

Later, it transitioned to **TCP/IP**.

---

### 3.3 TCP/IP Transition

On **January 1, 1983**, ARPANET transitioned from NCP to TCP/IP. This is one of the most important dates in Internet history.

```text
ARPANET
   ↓
NCP
   ↓
TCP/IP transition
   ↓
Interconnected networks
   ↓
Modern Internet
```

TCP and IP have different responsibilities:

```text
TCP
↓
Reliable transport
Ordering
Flow control
Recovery from loss

IP
↓
Addressing
Packet forwarding/routing
```

Internet Society explains this separation in its history of the Internet.

---

## 4 History of the World Wide Web

The Internet existed before the Web.

This distinction matters.

```text
Internet
   ↓
already existed
   ↓
WWW developed later
```

---

### 4.1 1989

Tim Berners-Lee submitted the first proposal for the system that became the World Wide Web at CERN in **March 1989**.

The original problem was practical:

> Scientists at different universities and institutions needed easier information sharing.

---

### 4.2 1990

The proposal was formalized with Robert Cailliau in November 1990.

By the end of 1990:

```text
First Web Server
        +
First Web Browser/Editor
        +
HTML
        +
HTTP
        +
URL
```

were in place at CERN.

---

### 4.3 1991

The Web software became available beyond the original CERN environment, allowing other researchers and institutions to use it.

---

### 4.4 1993

CERN placed the Web software into the **public domain on 30 April 1993**, helping accelerate widespread adoption.

Mosaic also became an important early graphical browser in 1993.

---

### 4.5 Web History Timeline

```text
1960s
  ↓
Early packet-network research

1969
  ↓
ARPANET

1983
  ↓
TCP/IP becomes standard for ARPANET

1989
  ↓
Tim Berners-Lee's Web proposal

1990
  ↓
First Web server + browser

1991
  ↓
Web spreads beyond CERN

1993
  ↓
CERN releases Web software publicly
  ↓
Mosaic accelerates graphical Web adoption

1994+
  ↓
Rapid commercial and public growth
```

---

## 5 Internet vs Web vs Web Page vs Website

These terms are often mixed up.

### Internet

```text
Global network infrastructure
```

### Web

```text
Service built over the Internet
```

### Web Page

```text
A single document/resource
```

Example:

```text
https://example.com/about.html
```

### Website

```text
Collection of related web pages/resources
```

Example:

```text
example.com
│
├── index.html
├── about.html
├── contact.html
└── products.html
```

---

## 6 Protocols Governing the Web

A **protocol** is a set of rules that defines how communicating systems exchange information.

Example:

```text
Client
  │
  │ Request
  ↓
Protocol Rules
  ↓
Server
  │
  │ Response
  ↓
Client
```

The Web does not operate using one giant magical "Internet protocol." Different protocols operate at different layers and perform different jobs.

---

## 7 Protocol Stack

A simplified Internet/Web stack:

```text
Application Layer
│
├── HTTP / HTTPS
├── DNS
├── SMTP
├── FTP
└── SSH
        ↓
Transport Layer
│
├── TCP
└── UDP
        ↓
Internet Layer
│
└── IP
        ↓
Link / Network Access
│
└── Ethernet / Wi-Fi
```

For your exam, remember:

```text
Application → HTTP, DNS, FTP, SMTP
Transport   → TCP, UDP
Internet    → IP
```

---

## 8 HTTP

**HTTP = HyperText Transfer Protocol**

HTTP is an application-layer, stateless, client-server protocol used to transfer resources over the Web.

Basic architecture:

```text
Client / Browser
       │
       │ HTTP Request
       ↓
   Web Server
       │
       │ HTTP Response
       ↓
Client / Browser
```

---

### 8.1 HTTP Request

Example:

```http
GET /index.html HTTP/1.1
Host: example.com
```

A request may contain:

```text
Method
Target / path
Protocol version
Headers
Optional body
```

Typical methods:

```text
GET
POST
PUT
DELETE
HEAD
```

IETF's HTTP Semantics specification defines these standardized methods and their semantics.

---

### 8.2 HTTP Response

Example:

```http
HTTP/1.1 200 OK
Content-Type: text/html
```

A response contains:

```text
Status code
Headers
Optional body
```

Common status codes:

```text
200 → Success
301 → Permanent redirect
302 → Temporary redirect
400 → Bad Request
401 → Unauthorized
403 → Forbidden
404 → Not Found
500 → Internal Server Error
```

MDN documents the request/response model and common status behavior.

---

### 8.3 GET

`GET` requests a representation of a resource.

Example:

```http
GET /products.html HTTP/1.1
```

Used for:

```text
Fetching a page
Fetching an image
Fetching data
```

---

### 8.4 POST

`POST` asks the server to process submitted data.

Common example:

```text
HTML Form
   ↓
POST
   ↓
Server
```

For example, submitting a registration form.

IETF explicitly describes POST as a method used for processing submitted content and gives HTML form submission as an example.

---

## 9 HTTPS

**HTTPS = HTTP over TLS**

It provides HTTP communication protected by TLS.

Conceptually:

```text
HTTP
 +
TLS security
 =
HTTPS
```

The security goals include confidentiality and integrity, with authentication of the server in the TLS setup. IETF defines the `https` URI scheme for HTTP communication secured by TLS.

Typical default ports:

```text
HTTP  → 80
HTTPS → 443
```

---

## 10 HTTP vs HTTPS

|HTTP|HTTPS|
|---|---|
|HTTP communication|HTTP secured with TLS|
|No TLS encryption|TLS protection|
|Default port 80|Default port 443|
|Data is not protected by TLS|Confidentiality/integrity protections provided by TLS|
|Suitable for non-sensitive public communication|Essential for modern authenticated/secure Web communication|

#### Important

HTTPS does **not** mean the website itself is trustworthy.

It means the communication channel is protected by TLS according to the protocol's security properties.

A phishing site can have HTTPS too. Humanity has unfortunately discovered ways to secure scams.

---

## 11 DNS

**DNS = Domain Name System**

DNS maps human-readable domain names to network information such as IP addresses.

Example:

```text
www.example.com
       ↓
      DNS
       ↓
  IP address
       ↓
Connect to server
```

DNS was introduced because maintaining host name to address mappings in a single file was becoming impractical as the Internet grew.

---

### 11.1 Why DNS is Needed

Humans prefer:

```text
example.com
```

Networks communicate using addresses such as:

```text
192.0.2.10
```

DNS bridges the two.

```text
Domain Name
     ↓
DNS Query
     ↓
IP Address
     ↓
Connection
```

---

## 12 FTP

**FTP = File Transfer Protocol**

FTP is designed for transferring files between systems.

Its objectives include reliable and efficient file transfer and sharing of files between hosts.

Example:

```text
Local Computer
      │
      │ FTP
      ↓
Remote Server
```

Uses:

```text
Upload files
Download files
Manage remote files
```

---

## 13 Email Protocols

Email uses multiple protocols.

```text
Sender
  ↓
SMTP
  ↓
Mail Server
  ↓
SMTP
  ↓
Recipient Mail Server
  ↓
IMAP / POP3
  ↓
Recipient Mail Client
```

---

### 13.1 SMTP

**SMTP = Simple Mail Transfer Protocol**

Its objective is to transfer electronic mail reliably and efficiently.

Main purpose:

```text
Sending / transferring email
```

---

### 13.2 POP3

**POP3 = Post Office Protocol version 3**

POP3 allows a client to retrieve mail from a server. Traditional POP3 usage commonly downloads messages to the client rather than providing extensive server-side mailbox manipulation.

---

### 13.3 IMAP

**IMAP = Internet Message Access Protocol**

It is designed around accessing and managing mailboxes on the server, allowing messages and folders to remain synchronized across clients.

For exams:

```text
SMTP  → Send mail
POP3  → Retrieve/download mail
IMAP  → Access/manage mailbox on server
```

---

## 14 TCP and IP

### TCP

**TCP = Transmission Control Protocol**

Provides reliable, ordered transport between applications.

Conceptually:

```text
Application
    ↓
TCP
    ↓
Segments
    ↓
IP
```

TCP handles transport functions such as sequencing, reliability, flow control and recovery from loss.

---

### IP

**IP = Internet Protocol**

Responsible primarily for logical addressing and forwarding packets between networks.

```text
Source
  ↓
IP Packet
  ↓
Routers
  ↓
Destination
```

---

### TCP vs IP

|TCP|IP|
|---|---|
|Transport protocol|Internet-layer protocol|
|Reliability|Addressing/routing|
|Ordering|Packet forwarding|
|Flow/recovery mechanisms|Network delivery|

#### Memory

```text
TCP → "Can the data arrive reliably?"
IP  → "Where should the packet go?"
```

---

## 15 Writing Web Projects

A **Web project** is a planned software project that creates a website or Web application to satisfy defined users, requirements, and business/technical goals.

A professional Web project is more than writing HTML files.

---

### 15.1 Web Project Lifecycle

```text
Idea
 ↓
Requirement Analysis
 ↓
Planning
 ↓
Design
 ↓
Development
 ↓
Testing
 ↓
Deployment
 ↓
Maintenance
```

---

### 15.2 Requirement Analysis

Determine:

```text
What should the website do?
Who will use it?
What information is required?
What features are needed?
What constraints exist?
```

Example: E-commerce system

```text
User Registration
Login
Product Search
Cart
Payment
Order Tracking
Admin Dashboard
```

---

### 15.3 Web Team

A large project can involve:

```text
Project Manager
UX/UI Designer
Frontend Developer
Backend Developer
Database Developer
DevOps Engineer
Content Writer
QA Tester
Security Engineer
```

For a small student project, one person may do several roles.

---

### 15.4 Content Planning

Determine:

```text
Text
Images
Videos
Documents
Navigation
Metadata
Forms
```

Content should be organized logically.

---

### 15.5 Design

Design includes:

```text
Layout
Navigation
Color
Typography
Interaction
Responsive behavior
Accessibility
```

Modern Web guidance emphasizes semantic structure, meaningful headings, accessible forms, understandable links, and responsive design.

---

### 15.6 Development

The project is implemented using appropriate technologies.

```text
HTML
 ↓
Structure

CSS
 ↓
Presentation

JavaScript
 ↓
Behavior

Backend
 ↓
Business Logic

Database
 ↓
Persistent Data
```

---

### 15.7 Testing

Test:

```text
Functional correctness
Links
Forms
Browser compatibility
Responsive layout
Performance
Security
Accessibility
```

---

### 15.8 Deployment

```text
Source Code
   ↓
Build
   ↓
Server
   ↓
Domain / DNS
   ↓
Public Internet
```

---

## 16 Connecting to the Internet

To access Internet services, a device needs:

```text
Device
 ↓
Network Interface
 ↓
Local Network
 ↓
Router / Gateway
 ↓
ISP
 ↓
Internet
```

---

### 16.1 Basic Components

#### Network Interface

Examples:

```text
Ethernet
Wi-Fi
Mobile network
```

#### Router

Connects different networks and forwards packets.

#### ISP

**ISP = Internet Service Provider**

Provides connectivity between the customer network and the Internet.

---

## 17 How Your Browser Connects to a Website

Suppose you enter:

```text
https://www.example.com
```

The simplified process is:

```text
1. Enter URL
        ↓
2. Resolve domain using DNS
        ↓
3. Connect to server
        ↓
4. Establish secure TLS connection
        ↓
5. Send HTTPS request
        ↓
6. Server processes request
        ↓
7. Server sends response
        ↓
8. Browser parses HTML
        ↓
9. Browser requests CSS/images/JS
        ↓
10. Browser renders page
```

MDN describes this process as DNS resolution followed by network communication and HTTP request/response exchange; browsers then make additional requests for referenced resources.

---

## 18 Internet Services and Tools

The Internet provides many services.

```text
Internet Services
│
├── World Wide Web
├── Email
├── File Transfer
├── Remote Login
├── Search
├── Messaging
├── Video Conferencing
├── VoIP
├── Cloud Services
└── Online Collaboration
```

---

### 18.1 World Wide Web

Accesses linked Web resources through browsers.

```text
Browser
   ↓
HTTP/HTTPS
   ↓
Web Server
```

---

### 18.2 Email

Used for electronic communication.

Protocols include:

```text
SMTP → Sending
POP3 → Retrieval
IMAP → Mailbox access
```

---

### 18.3 File Transfer

FTP is used for file transfer between systems.

---

### 18.4 Remote Login

Allows a user to access another computer over the network.

Historically:

```text
Telnet
```

Modern secure alternative:

```text
SSH
```

#### Important

```text
Telnet
   ↓
Remote login
   ↓
No encryption by default

SSH
   ↓
Secure remote access
   ↓
Encrypted communication
```

---

### 18.5 Search Engines

Search engines help users find information on the Web.

Conceptually:

```text
Crawler
 ↓
Collect Web pages
 ↓
Index
 ↓
Search Query
 ↓
Ranking
 ↓
Results
```

---

### 18.6 Video Conferencing

Examples include:

```text
Audio
Video
Screen sharing
Chat
File sharing
```

The service typically uses multiple application/network protocols underneath.

---

### 18.7 Cloud Services

Cloud services provide remote access to:

```text
Storage
Computation
Databases
Applications
Infrastructure
```

Example:

```text
Your Computer
      ↓
Internet
      ↓
Cloud Provider
      ↓
Remote Resources
```

---

## 19 Internet Tools

These are tools used to access, test, diagnose, or manage network services.

|Tool|Purpose|
|---|---|
|Web Browser|Access Web pages|
|Email Client|Send/read email|
|FTP Client|Transfer files|
|SSH Client|Secure remote access|
|`ping`|Test basic network reachability|
|`traceroute` / `tracert`|Show route/path information|
|`nslookup`|Query DNS information|
|`dig`|Detailed DNS queries|
|`curl`|Make HTTP and other network requests|
|`wget`|Download resources|

Example:

```bash
curl https://example.com
```

This can send an HTTP request and display the returned content.

---

## 20 Client-Server Computing

The **client-server model** is a computing architecture in which a client requests a service and a server provides that service.

Basic model:

```text
Client
  │
  │ Request
  ↓
Server
  │
  │ Response
  ↓
Client
```

HTTP explicitly follows the client-server request/response model.

---

## 21 Client

A **client** is a program or device that initiates a request for a service.

Examples:

```text
Web Browser
Email Client
Mobile App
FTP Client
```

For Web applications:

```text
Chrome
Firefox
Edge
Safari
```

can act as clients.

---

## 22 Server

A **server** is a system or software component that waits for requests and provides services/resources.

Examples:

```text
Web Server
Database Server
Mail Server
FTP Server
Application Server
```

A Web server receives HTTP requests and sends HTTP responses.

---

## 23 Client-Server Example

Suppose you open:

```text
https://example.com
```

```text
Browser
(Client)
   │
   │ HTTPS Request
   ↓
Web Server
(Server)
   │
   │ HTTPS Response
   ↓
Browser
   │
   ↓
Render page
```

---

## 24 Three-Tier Architecture

Modern Web applications often use more than two logical layers.

```text
             Client
        Web Browser / App
               │
               ↓
       ┌─────────────────┐
       │ Application     │
       │ / Web Server    │
       └────────┬────────┘
                │
                ↓
       ┌─────────────────┐
       │ Database Server │
       └─────────────────┘
```

This is commonly described as:

```text
Presentation Layer
       ↓
Application Layer
       ↓
Data Layer
```

Example:

```text
Browser
   ↓
Node.js / Java / Python Backend
   ↓
MySQL / PostgreSQL
```

---

## 25 Static vs Dynamic Website

### Static Website

Server returns pre-existing files.

```text
Browser
   ↓
Request
   ↓
Web Server
   ↓
HTML file
   ↓
Browser
```

Example:

```text
index.html
about.html
contact.html
```

---

### Dynamic Website

Server generates or retrieves content based on requests/data.

```text
Browser
   ↓
Request
   ↓
Application Server
   ↓
Business Logic
   ↓
Database
   ↓
Generated Response
   ↓
Browser
```

Example:

```text
Student enters Roll_No
        ↓
Backend
        ↓
Database
        ↓
Student record
        ↓
HTML response
```

MDN distinguishes static and dynamic websites using essentially this request-processing model.

---

## 26 Web Page Designing with HTML

## HTML

**HTML = HyperText Markup Language**

HTML is the markup language used to structure content on the Web.

It defines the meaning and structure of a document using elements.

HTML is **not a programming language**.

```text
HTML
 ↓
Structure
```

```text
CSS
 ↓
Presentation
```

```text
JavaScript
 ↓
Behavior
```

---

## 27 Basic HTML Document Structure

```html
<!DOCTYPE html>
<html>
<head>
    <title>Student Page</title>
</head>

<body>
    <h1>Welcome</h1>
    <p>Hello World</p>
</body>
</html>
```

Structure:

```text
HTML Document
│
├── <!DOCTYPE html>
│
├── <html>
│   │
│   ├── <head>
│   │      └── Metadata / title / links
│   │
│   └── <body>
│          └── Visible page content
```

MDN describes the basic HTML document, elements, attributes, and the purpose of the `head` and `body` sections.

---

## 28 HTML Element

An element usually consists of:

```html
<tag>Content</tag>
```

Example:

```html
<p>Hello</p>
```

Here:

```text
<p>       → Opening tag
Hello     → Content
</p>      → Closing tag
```

Some elements are **void elements**, meaning they do not have closing tags.

Example:

```html
<img src="photo.jpg" alt="Student photo">
```

---

## 29 HTML Attributes

Attributes provide additional information about elements.

Example:

```html
<a href="https://example.com">Visit</a>
```

Here:

```text
href
 ↓
Attribute
```

General form:

```html
<tag attribute="value">
```

---

## 30 HTML Lists

HTML provides three standard list types:

```text
Unordered List
Ordered List
Description List
```

MDN explicitly identifies these three list types.

---

### 30.1 Unordered List

Used when order does not matter.

```html
<ul>
    <li>HTML</li>
    <li>CSS</li>
    <li>JavaScript</li>
</ul>
```

Conceptual output:

```text
• HTML
• CSS
• JavaScript
```

Structure:

```text
<ul>
   ↓
<li>
<li>
<li>
```

---

### 30.2 Ordered List

Used when order matters.

```html
<ol>
    <li>Login</li>
    <li>Select Course</li>
    <li>Submit Form</li>
</ol>
```

Output conceptually:

```text
1. Login
2. Select Course
3. Submit Form
```

---

### 30.3 Description List

Used for terms and their descriptions.

```html
<dl>
    <dt>HTML</dt>
    <dd>Markup language for Web structure.</dd>

    <dt>CSS</dt>
    <dd>Styles Web documents.</dd>
</dl>
```

Structure:

```text
<dl>
   │
   ├── <dt> Term
   │
   └── <dd> Description
```

---

### 30.4 Nested List

Lists can be nested.

```html
<ul>
    <li>Frontend
        <ul>
            <li>HTML</li>
            <li>CSS</li>
            <li>JavaScript</li>
        </ul>
    </li>

    <li>Backend</li>
</ul>
```

---

## 31 HTML Tables

Tables are used to represent **tabular data** organized into rows and columns. Modern HTML guidance specifically says tables should be used for data, not for page layout.

Basic structure:

```text
<table>
    ↓
<tr>  Row
    ↓
<th> Header
<td> Data
```

---

### 31.1 Basic Table Example

```html
<table border="1">
    <tr>
        <th>Roll No</th>
        <th>Name</th>
        <th>Branch</th>
    </tr>

    <tr>
        <td>101</td>
        <td>Amit</td>
        <td>IT</td>
    </tr>

    <tr>
        <td>102</td>
        <td>Riya</td>
        <td>CSE</td>
    </tr>
</table>
```

Output:

|Roll No|Name|Branch|
|---|---|---|
|101|Amit|IT|
|102|Riya|CSE|

---

## 32 Important Table Tags

|Tag|Purpose|
|---|---|
|`<table>`|Table|
|`<tr>`|Table row|
|`<th>`|Header cell|
|`<td>`|Data cell|
|`<caption>`|Table caption|
|`<thead>`|Table header section|
|`<tbody>`|Table body|
|`<tfoot>`|Table footer|

MDN recommends semantic table structure and explains rows, cells, headers, captions, and table sections.

---

## 33 `rowspan` and `colspan`

### `colspan`

Combines columns.

```html
<td colspan="2">Total</td>
```

Conceptually:

```text
┌───────────────┐
│     Total     │
└───────────────┘
    2 columns
```

---

### `rowspan`

Combines rows.

```html
<td rowspan="2">IT</td>
```

Conceptually:

```text
┌─────┐
│ IT  │
│     │
└─────┘
  ↑
2 rows
```

---

## 34 HTML Images

Images are embedded using the `<img>` element.

Basic syntax:

```html
<img src="student.jpg" alt="Student photograph">
```

Important attributes:

```text
src
alt
width
height
```

MDN recommends appropriate image dimensions and meaningful alternatives for accessibility.

---

### 34.1 `src`

Specifies image resource location.

```html
<img src="logo.png">
```

---

### 34.2 `alt`

Provides alternative text.

```html
<img
    src="student.jpg"
    alt="Amit Maurya"
>
```

If the image cannot be displayed or a screen reader is being used, the alternative text communicates the image's purpose.

---

### 34.3 Width and Height

```html
<img
    src="photo.jpg"
    alt="College campus"
    width="500"
    height="300"
>
```

These dimensions communicate intended display dimensions; CSS is generally preferred for presentation control.

---

### 34.4 Image with Link

```html
<a href="home.html">
    <img
        src="home.png"
        alt="Home"
    >
</a>
```

---

### 34.5 Figure and Caption

```html
<figure>
    <img src="campus.jpg" alt="College campus">
    <figcaption>College main building</figcaption>
</figure>
```

This associates an image with its caption.

---

## 35 HTML Frames

**Frames** were historically used to divide the browser window into multiple independent document areas.

A classic frame layout:

```text
┌─────────────────────────────────┐
│             Header              │
├───────────┬─────────────────────┤
│           │                     │
│ Navigation│      Content        │
│           │                     │
├───────────┴─────────────────────┤
│             Footer              │
└─────────────────────────────────┘
```

Historically this was done using:

```html
<frameset>
<frame>
```

---

### 35.1 Historical `frameset` Example

```html
<frameset cols="30%,70%">
    <frame src="menu.html">
    <frame src="content.html">
</frameset>
```

Meaning:

```text
Browser Window
│
├── 30% → menu.html
└── 70% → content.html
```

---

### 35.2 Vertical Frames

```html
<frameset cols="20%,60%,20%">
    <frame src="left.html">
    <frame src="center.html">
    <frame src="right.html">
</frameset>
```

Conceptually:

```text
┌───────┬───────────────────┬───────┐
│ LEFT  │      CENTER       │ RIGHT │
└───────┴───────────────────┴───────┘
```

---

### 35.3 Horizontal Frames

```html
<frameset rows="20%,60%,20%">
    <frame src="top.html">
    <frame src="middle.html">
    <frame src="bottom.html">
</frameset>
```

---

### 35.4 Important Current-HTML Note

The old:

```text
<frame>
<frameset>
<noframes>
```

elements are **obsolete and non-conforming in the current HTML standard**.

WHATWG recommends using:

```text
<iframe>
+
CSS
```

or server-side techniques instead.

So for your exam:

```text
Syllabus / historical question
      ↓
Study <frameset> and <frame>

Modern Web development
      ↓
Use CSS layouts + <iframe> when embedding another document
```

---

## 36 `iframe`

`<iframe>` embeds another document inside the current page.

Example:

```html
<iframe
    src="https://example.com"
    width="600"
    height="400"
    title="Example website">
</iframe>
```

Conceptually:

```text
Main Web Page
┌──────────────────────────────┐
│                              │
│      Embedded Document       │
│      ┌─────────────────┐     │
│      │                 │     │
│      │    iframe       │     │
│      │                 │     │
│      └─────────────────┘     │
│                              │
└──────────────────────────────┘
```

---

## 37 HTML Forms

A **form** provides controls through which users enter and submit data.

MDN describes forms as one of the main mechanisms for user interaction and data collection on the Web.

Basic structure:

```html
<form>
    ...
</form>
```

---

## 38 Basic Form Example

```html
<form action="/register" method="post">

    <label for="name">Name:</label>
    <input
        type="text"
        id="name"
        name="name"
    >

    <label for="email">Email:</label>
    <input
        type="email"
        id="email"
        name="email"
    >

    <button type="submit">
        Register
    </button>

</form>
```

Flow:

```text
User enters data
      ↓
HTML Form
      ↓
GET / POST
      ↓
Server
      ↓
Processing
```

---

## 39 Important Form Attributes

### `action`

Specifies where the form data is submitted.

```html
<form action="/login">
```

---

### `method`

Specifies the HTTP method used for submission.

Common values:

```text
GET
POST
```

Example:

```html
<form action="/login" method="post">
```

---

## 40 GET vs POST in Forms

|GET|POST|
|---|---|
|Data becomes part of target URI/query|Data is sent in request content|
|Useful for retrieval/search|Common for submitting data|
|URL may expose submitted values|Values are not placed in URL by the method itself|
|Can be bookmarked/shared as URL|Typically not represented as a bookmarkable query URL|
|Sensitive data should generally not be put in URL merely because POST exists|Often used for sensitive/private form submission, but HTTPS is still required|

IETF specifically notes that GET form data may appear in the target URI, while POST places submitted representation data in the request content.

#### Important

```text
POST ≠ encryption
```

Security comes from mechanisms such as:

```text
HTTPS / TLS
```

not merely from choosing POST.

---

## 41 Form Controls

Common form controls:

```text
text input
password
email
number
radio button
checkbox
select
textarea
file
submit button
reset button
```

---

### 41.1 Text Input

```html
<input type="text" name="name">
```

---

### 41.2 Password

```html
<input type="password" name="password">
```

---

### 41.3 Radio Button

Used when one option should normally be selected from a group.

```html
<input
    type="radio"
    name="gender"
    value="male"
>
Male

<input
    type="radio"
    name="gender"
    value="female"
>
Female
```

Same `name` groups the choices.

---

### 41.4 Checkbox

Used when multiple selections may be allowed.

```html
<input
    type="checkbox"
    name="skill"
    value="cpp"
>
C++

<input
    type="checkbox"
    name="skill"
    value="java"
>
Java
```

---

### 41.5 Select

```html
<select name="branch">
    <option value="it">IT</option>
    <option value="cse">CSE</option>
    <option value="ece">ECE</option>
</select>
```

---

### 41.6 Textarea

```html
<textarea
    name="message"
    rows="5"
    cols="30">
</textarea>
```

---

### 41.7 Submit Button

```html
<button type="submit">
    Submit
</button>
```

---

## 42 XML

**XML = Extensible Markup Language**

XML is a markup language designed for representing structured data.

Unlike HTML, XML does not come with a fixed set of presentation-oriented tags.

Example:

```xml
<student>
    <name>Amit</name>
    <branch>IT</branch>
    <rollNo>101</rollNo>
</student>
```

Here the tags describe the data.

---

## 43 HTML vs XML

|HTML|XML|
|---|---|
|Designed for Web document structure/presentation|Designed for structured data representation|
|Uses predefined standard elements|Users can define meaningful element names|
|Browser rendering is a core use case|Data storage/exchange/processing is a major use|
|HTML semantics are defined by the standard|XML provides rules for document structure|
|More forgiving parsing behavior in browsers|XML requires well-formed structure|

XML's specification defines well-formedness constraints and the logical/physical structure of XML documents.

---

## 44 Features of XML

Important features:

```text
Extensible
Self-descriptive
Hierarchical
Text-based
Platform independent
Language independent
Supports structured data
Supports validation
```

Example:

```xml
<student>
    <name>Riya</name>
    <age>21</age>
</student>
```

The element names themselves describe the data.

---

## 45 Basic XML Structure

```xml
<?xml version="1.0" encoding="UTF-8"?>

<students>

    <student>
        <rollNo>101</rollNo>
        <name>Amit</name>
        <branch>IT</branch>
    </student>

    <student>
        <rollNo>102</rollNo>
        <name>Riya</name>
        <branch>CSE</branch>
    </student>

</students>
```

Tree structure:

```text
students
│
├── student
│   ├── rollNo
│   ├── name
│   └── branch
│
└── student
    ├── rollNo
    ├── name
    └── branch
```

---

## 46 XML Well-Formedness

An XML document must follow XML syntax rules to be **well-formed**.

Important rules include:

```text
1. Exactly one root element
2. Elements must be properly nested
3. Every non-empty element must have a closing tag
4. Attribute values must be quoted
5. XML is case-sensitive
```

Example of correct XML:

```xml
<student>
    <name>Amit</name>
</student>
```

Incorrect:

```xml
<student>
    <name>Amit</student>
</name>
```

The elements are improperly nested.

The XML specification defines violations of well-formedness constraints as fatal errors for conforming processors.

---

## 47 XML Elements

Example:

```xml
<student>
    <name>Amit</name>
</student>
```

Here:

```text
student → element
name    → child element
Amit    → text content
```

---

## 48 XML Attributes

Example:

```xml
<student rollNo="101">
    <name>Amit</name>
</student>
```

Here:

```text
rollNo="101"
       ↑
    Attribute
```

Attributes are useful for additional information about an element.

---

## 49 DTD

**DTD = Document Type Definition**

A DTD defines the allowed structure and legal elements/attributes of an XML document.

It can be used to validate whether an XML document conforms to the declared structure.

Basic relationship:

```text
XML Document
      │
      ↓
     DTD
      │
      ↓
Validation Rules
```

---

## 50 Why DTD is Needed

Suppose we define:

```xml
<student>
    <name>Amit</name>
    <rollNo>101</rollNo>
</student>
```

We may want to require:

```text
student must contain:
name
rollNo
branch
```

DTD can define this structure.

---

## 51 Internal DTD

DTD can be written inside the XML document.

Example:

```xml
<?xml version="1.0"?>

<!DOCTYPE student [
    <!ELEMENT student (name, rollNo)>
    <!ELEMENT name (#PCDATA)>
    <!ELEMENT rollNo (#PCDATA)>
]>

<student>
    <name>Amit</name>
    <rollNo>101</rollNo>
</student>
```

Explanation:

```text
<!ELEMENT student (name, rollNo)>
```

means that `student` is expected to contain:

```text
name
rollNo
```

`#PCDATA` means parsed character data.

---

## 52 External DTD

The DTD can also be stored separately.

#### Student.xml

```xml
<?xml version="1.0"?>

<!DOCTYPE student SYSTEM "student.dtd">

<student>
    <name>Amit</name>
    <rollNo>101</rollNo>
</student>
```

#### student.dtd

```text
<!ELEMENT student (name, rollNo)>
<!ELEMENT name (#PCDATA)>
<!ELEMENT rollNo (#PCDATA)>
```

Flow:

```text
Student.xml
     │
     ├── references
     ↓
student.dtd
     │
     ↓
Validation rules
```

---

## 53 Valid XML vs Well-Formed XML

This distinction matters.

#### Well-Formed

XML obeys XML syntax rules.

#### Valid

XML is well-formed **and** conforms to a declared DTD/schema when validation is being performed.

Therefore:

```text
Valid XML
   =
Well-formed
   +
Conforms to declared validation rules
```

W3C distinguishes well-formedness constraints from validity constraints, and validating processors can check declarations such as those in a DTD.

---

## 54 DTD Declaration Types

DTD can define:

```text
Elements
Attributes
Entities
```

Example:

```text
<!ELEMENT student (name, rollNo)>
```

defines an element structure.

Example:

```text
<!ATTLIST student
    rollNo CDATA #REQUIRED
>
```

defines an attribute.

---

## 55 DTD Quantifiers

Common symbols:

```text
? → zero or one
* → zero or more
+ → one or more
```

Example:

```text
<!ELEMENT student (name, phone*)>
```

means:

```text
name
+
zero or more phone elements
```

---

## 56 XML Schema

**XML Schema**, commonly represented using **XSD**, is a more expressive schema language for XML.

W3C's XML Schema specification defines an XML-based schema language with structural components, data types, namespaces, and validation mechanisms.

---

## 57 Why XML Schema is Used

XML Schema can define:

```text
Elements
Attributes
Data types
Restrictions
Order
Occurrences
Namespaces
```

Example:

```xml
<xs:element
    name="age"
    type="xs:integer">
</xs:element>
```

This tells the validator that `age` should be an integer.

---

## 58 XML Schema vs DTD

|DTD|XML Schema (XSD)|
|---|---|
|Older schema mechanism|More expressive schema language|
|Not written using XML syntax|Written using XML syntax|
|Limited data types|Richer built-in data types|
|Less flexible for namespaces/types|Better support for namespaces and data typing|
|Compact syntax|More verbose|
|Useful for basic structure|More powerful validation|

W3C's XSD specification provides structural definitions, data types, namespaces, and schema-validation mechanisms.

---

## 59 DTD vs XML Schema Example

#### XML

```xml
<student>
    <name>Amit</name>
    <age>20</age>
</student>
```

#### DTD

```text
<!ELEMENT student (name, age)>
<!ELEMENT name (#PCDATA)>
<!ELEMENT age (#PCDATA)>
```

DTD checks the broad structure.

#### XSD

```xml
<xs:element name="age" type="xs:integer"/>
```

XSD can additionally specify the data type.

Thus:

```text
DTD
 ↓
Structure

XSD
 ↓
Structure + richer typing + constraints
```

---

## 60 XML Object Models

An **XML object model** represents XML data in a form that software can access and manipulate.

The most common conceptual model for XML documents is a **tree**.

Example:

```xml
<student>
    <name>Amit</name>
    <branch>IT</branch>
</student>
```

Tree:

```text
             Document
                │
             student
             /     \
          name    branch
           │        │
         "Amit"    "IT"
```

DOM uses this tree model. W3C describes DOM as an API representing documents through an object structure resembling the document structure.

---

## 61 DOM

**DOM = Document Object Model**

DOM represents an XML document as an in-memory tree of nodes.

Oracle's XML documentation describes DOM as a tree structure in which nodes represent components of the XML document and can be traversed or modified.

---

### 61.1 DOM Tree

XML:

```xml
<student>
    <name>Amit</name>
    <branch>IT</branch>
</student>
```

DOM:

```text
Document
   │
   └── student
       ├── name
       │    └── "Amit"
       │
       └── branch
            └── "IT"
```

---

## 62 DOM Operations

With DOM, a program can:

```text
Create nodes
Read nodes
Modify nodes
Delete nodes
Traverse tree
```

This makes DOM useful when an application needs random access or modification of document structure.

---

## 63 DOM Processing Flow

```text
XML File
   ↓
Parser
   ↓
Build complete tree in memory
   ↓
DOM Tree
   ↓
Application
   ↓
Read / Modify / Traverse
```

Example:

```text
                 XML
                  │
                  ↓
               Parser
                  │
                  ↓
          ┌───────────────┐
          │   DOM Tree    │
          └───────┬───────┘
                  │
        ┌─────────┼─────────┐
        ↓         ↓         ↓
      Read      Modify    Delete
```

---

## 64 SAX

**SAX = Simple API for XML**

SAX is an **event-driven** XML processing model.

Instead of building the entire XML document tree in memory, the parser reads the document and invokes application handlers as it encounters parts of the document. Oracle's JAXP documentation describes SAX as an event-driven model.

---

## 65 SAX Processing

XML:

```xml
<student>
    <name>Amit</name>
</student>
```

SAX conceptually generates events:

```text
Start Document
      ↓
Start Element: student
      ↓
Start Element: name
      ↓
Characters: Amit
      ↓
End Element: name
      ↓
End Element: student
      ↓
End Document
```

The application handles these events.

---

## 66 DOM vs SAX

This is extremely important.

|DOM|SAX|
|---|---|
|Tree-based|Event-based|
|Builds document representation|Processes stream of events|
|Usually requires more memory|Usually more memory-efficient|
|Easy navigation in both directions|Cannot naturally go backward|
|Easy modification|Mainly suited to sequential processing|
|Good for random access|Good for large/stream-like processing|

Oracle specifically notes that SAX is fast and efficient and that its event-driven model is useful for state-independent processing, while DOM is useful when applications need to display, navigate, or modify XML structures.

---

## 67 DOM vs SAX Memory Diagram

#### DOM

```text
Large XML
    ↓
Load entire document
    ↓
Memory
┌─────────────────────┐
│      Complete       │
│      XML Tree       │
└─────────────────────┘
```

#### SAX

```text
Large XML
    ↓
Read sequentially
    ↓
Event
Event
Event
Event
Event
    ↓
Application
```

So:

```text
DOM → More memory, easier navigation
SAX → Less memory, sequential processing
```

---

## 68 When to Use DOM

Use DOM when:

```text
Document is manageable in memory
Need random access
Need to navigate repeatedly
Need to modify document
Need tree representation
```

Example:

```text
Read student XML
 ↓
Find student
 ↓
Change branch
 ↓
Add element
 ↓
Save
```

DOM is suitable because the tree can be traversed and modified.

---

## 69 When to Use SAX

Use SAX when:

```text
XML is large
Sequential reading is sufficient
Memory should be conserved
Only selected data/events are needed
```

Example:

```text
10 GB XML log file
      ↓
Find <error> elements
      ↓
Process them
      ↓
Do not build whole tree
```

SAX is especially useful for fast, sequential processing.

---

## 70 Presenting XML

XML mainly represents **data**, not its visual presentation.

Example:

```xml
<student>
    <name>Amit</name>
    <branch>IT</branch>
</student>
```

This describes data, but it doesn't inherently specify:

```text
font
color
layout
spacing
page design
```

Presentation can be added using technologies such as:

```text
CSS
XSLT
```

---

## 71 Presenting XML using CSS

Conceptually:

```text
XML
 ↓
CSS
 ↓
Styled representation
```

Example XML:

```xml
<student>
    <name>Amit</name>
</student>
```

A stylesheet can specify visual properties for elements.

The important conceptual distinction:

```text
XML
 ↓
What the data means

CSS
 ↓
How it looks
```

---

## 72 Presenting XML using XSLT

**XSLT = XSL Transformations**

XSLT transforms an XML source tree into another document/tree, including HTML output.

W3C defines XSLT as a language for transforming XML documents into other XML documents and supports HTML output methods.

Architecture:

```text
XML Data
   ↓
XSLT Stylesheet
   ↓
XSLT Processor
   ↓
HTML
   ↓
Browser
```

Example:

```text
students.xml
      +
students.xsl
      ↓
   XSLT
      ↓
 students.html
      ↓
 Browser
```

---

## 73 XPath

**XPath** is a language used to address and select parts/nodes of XML trees.

Example:

```text
/students/student/name
```

Conceptually:

```text
Root
 ↓
students
 ↓
student
 ↓
name
```

W3C describes XPath as an expression language for addressing nodes in XML trees and navigating their hierarchical structure.

---

## 74 Presenting and Using XML

XML can be used for:

```text
Data exchange
Configuration
Data storage
Document representation
Inter-application communication
Web services
Publishing
```

Typical flow:

```text
Application A
     ↓
    XML
     ↓
Network / Storage
     ↓
    XML
     ↓
Application B
```

The advantage is that applications written in different languages or running on different systems can exchange structured text-based data.

---

## 75 XML Processing

An **XML processor/parser** reads XML and makes its content available to an application.

Conceptual flow:

```text
XML Document
      ↓
XML Processor
      ↓
Check syntax
      ↓
Optional validation
      ↓
Expose data
      ↓
Application
```

XML processors can be broadly understood as:

```text
Validating
Non-validating
```

The XML specification distinguishes these processor classes by whether they validate against DTD-related constraints.

---

## 76 DOM and SAX as XML Processing Models

```text
                  XML
                   │
             XML Processor
                   │
          ┌────────┴────────┐
          │                 │
         DOM               SAX
          │                 │
      Tree Model        Event Model
          │                 │
      In-memory         Sequential
        access           processing
```

---

## 77 Complete HTML + XML Comparison

|HTML|XML|
|---|---|
|Structure Web documents|Represents structured data|
|Standard predefined vocabulary|Custom vocabulary|
|Browser rendering|Machine/data interchange and processing|
|Not normally used as a general schema language|Can be validated using DTD/XSD|
|Focuses on document semantics/presentation structure|Focuses on structured data representation|
|Current standard is HTML Living Standard|XML is standardized by W3C|

---

## 78 Complete DTD + XSD + DOM + SAX Map

```text
                       XML
                        │
              ┌─────────┴─────────┐
              │                   │
          Validation          Processing
              │                   │
        ┌─────┴─────┐       ┌─────┴─────┐
        │           │       │           │
       DTD         XSD     DOM         SAX
        │           │       │           │
   Structure      Richer   Tree       Events
   rules          types    model      model
```

---

## 79 Complete Web Architecture Example

Suppose you visit:

```text
https://college.example.com/students
```

The entire process can be understood as:

```text
                    USER
                      │
                      ↓
                WEB BROWSER
                      │
                 Enter URL
                      │
                      ↓
                     DNS
                      │
               Find IP Address
                      │
                      ↓
                TCP / TLS
                      │
                      ↓
              HTTPS Request
                      │
                      ↓
                WEB SERVER
                      │
                      ↓
             APPLICATION SERVER
                      │
                      ↓
                  DATABASE
                      │
                      ↓
              Application Logic
                      │
                      ↓
              HTTPS Response
                      │
                      ↓
                   HTML
                  / | \
                 /  |  \
              CSS  JS  Images
                 \  |  /
                  \ | /
                   ↓
               WEB BROWSER
                   ↓
             Rendered Web Page
```

This single flow connects:

```text
Internet
DNS
TCP/IP
HTTPS
Client-Server
Web Server
HTML
Images
Forms
Application Server
Database
```

---

## 80 Complete XML Processing Example

Suppose:

```xml
<students>
    <student>
        <rollNo>101</rollNo>
        <name>Amit</name>
        <branch>IT</branch>
    </student>

    <student>
        <rollNo>102</rollNo>
        <name>Riya</name>
        <branch>CSE</branch>
    </student>
</students>
```

Processing pipeline:

```text
students.xml
     ↓
XML Processor
     ↓
Validation
 ┌───┴────┐
DTD      XSD
 └───┬────┘
     ↓
Processing Model
 ┌───┴────┐
DOM      SAX
 │         │
Tree     Events
 │         │
 └────┬────┘
      ↓
 Application
      ↓
Display / Transformation / Data Processing
```

---

## 81 Important Differences to Memorize

### 81.1 Internet vs WWW

```text
Internet → Infrastructure / network of networks
WWW      → Service built on the Internet
```

---

### 81.2 HTTP vs HTTPS

```text
HTTP
 ↓
Web communication

HTTPS
 ↓
HTTP + TLS security
```

---

### 81.3 Client vs Server

|Client|Server|
|---|---|
|Initiates request|Handles request|
|Requests resource/service|Provides resource/service|
|Example: browser|Example: Web server|
|Usually user-facing|Usually service-providing|

---

### 81.4 Static vs Dynamic Web Page

```text
Static
Browser → Web Server → Existing File

Dynamic
Browser → Application Server → Logic/Database → Generated Response
```

---

### 81.5 HTML vs XML

```text
HTML → Web document structure

XML → Structured data
```

---

### 81.6 DTD vs XSD

```text
DTD
 ↓
Basic structure/validation

XSD
 ↓
Structure + rich data typing + constraints
```

---

### 81.7 DOM vs SAX

```text
DOM
 ↓
Tree
 ↓
Memory
 ↓
Random access / modification

SAX
 ↓
Events
 ↓
Sequential processing
 ↓
Lower memory usage
```

---

### 81.8 GET vs POST

```text
GET
 ↓
Retrieve resource
 ↓
Data commonly represented in URI

POST
 ↓
Submit/process data
 ↓
Data in request content
```

POST is not inherently encrypted. HTTPS provides TLS-based protection.

---

## 82 Protocol Summary Table

|Protocol|Full Form|Main Purpose|
|---|---|---|
|**HTTP**|HyperText Transfer Protocol|Web communication|
|**HTTPS**|HTTP Secure / HTTP over TLS|Secure Web communication|
|**DNS**|Domain Name System|Name resolution|
|**FTP**|File Transfer Protocol|File transfer|
|**SMTP**|Simple Mail Transfer Protocol|Sending/transferring email|
|**POP3**|Post Office Protocol 3|Retrieving email|
|**IMAP**|Internet Message Access Protocol|Server-side mailbox access|
|**TCP**|Transmission Control Protocol|Reliable transport|
|**IP**|Internet Protocol|Addressing and packet forwarding|
|**SSH**|Secure Shell|Secure remote access|

---

## 83 HTML Tag Summary

|Tag|Purpose|
|---|---|
|`<html>`|Root HTML element|
|`<head>`|Metadata|
|`<title>`|Document title|
|`<body>`|Visible page content|
|`<h1>`–`<h6>`|Headings|
|`<p>`|Paragraph|
|`<ul>`|Unordered list|
|`<ol>`|Ordered list|
|`<dl>`|Description list|
|`<li>`|List item|
|`<dt>`|Description term|
|`<dd>`|Description|
|`<table>`|Table|
|`<tr>`|Row|
|`<th>`|Header cell|
|`<td>`|Data cell|
|`<img>`|Image|
|`<figure>`|Figure|
|`<figcaption>`|Figure caption|
|`<form>`|Form|
|`<input>`|Input control|
|`<label>`|Input label|
|`<select>`|Selection list|
|`<option>`|Option|
|`<textarea>`|Multiline input|
|`<button>`|Button|
|`<iframe>`|Embedded document|

---

## 84 XML Concept Summary

```text
XML
│
├── Elements
├── Attributes
├── Text
├── Root element
│
├── Validation
│   ├── DTD
│   └── XSD
│
├── Object / Processing Models
│   ├── DOM
│   └── SAX
│
└── Presentation / Transformation
    ├── CSS
    ├── XPath
    └── XSLT
```

---

## 85 Common Exam Traps

### Trap 1: Internet and WWW are the same

Wrong.

```text
Internet ≠ WWW
```

---

### Trap 2: HTTP is the Internet

Wrong.

HTTP is an **application-layer protocol** used by the Web.

---

### Trap 3: HTTPS means the website is trustworthy

Wrong.

HTTPS protects the communication using TLS; it does not guarantee that the site's content or intentions are trustworthy.

---

### Trap 4: POST means secure

Wrong.

```text
POST → HTTP method
HTTPS → TLS-secured communication
```

---

### Trap 5: XML tags are predefined like HTML

Wrong.

XML allows application-specific element names.

---

### Trap 6: Valid XML = Well-formed XML

Not necessarily.

```text
Well-formed
    ↓
Correct XML syntax

Valid
    ↓
Well-formed
+
Conforms to declared DTD/schema
```

---

### Trap 7: DOM is event-based

Wrong.

```text
DOM → Tree-based
SAX → Event-based
```

---

### Trap 8: Frames are modern HTML

Not anymore.

The old `frame`/`frameset` model is obsolete in the current HTML standard.

---

## 86 📝 Key Takeaways

```text
1. Internet = global network infrastructure.
2. WWW = Web service built on the Internet.
3. Tim Berners-Lee proposed the Web at CERN in 1989.
4. First Web server and browser were developed at CERN in 1990.
5. CERN released the Web software publicly in 1993.
6. TCP/IP became standard for ARPANET in 1983.
7. Protocol = rules governing communication.
8. HTTP is an application-layer client-server protocol.
9. HTTPS = HTTP protected using TLS.
10. DNS maps domain names to network addresses.
11. FTP transfers files.
12. SMTP handles email transfer.
13. TCP provides reliable transport.
14. IP provides addressing and packet forwarding.
15. Client initiates requests.
16. Server provides services/resources.
17. Static pages return existing resources.
18. Dynamic applications generate responses using logic/data.
19. Web development requires planning, design, development, testing and maintenance.
20. HTML defines Web document structure.
21. HTML lists: ul, ol, dl.
22. HTML tables use table, tr, th and td.
23. Images use img with src and meaningful alt text.
24. Old frame/frameset elements are obsolete today, but remain relevant to this syllabus.
25. Forms collect and submit user data.
26. XML represents structured data.
27. XML is case-sensitive and requires proper nesting.
28. DTD defines XML document structure.
29. XSD provides richer schema and datatype facilities.
30. DOM represents XML as a tree.
31. SAX processes XML using events.
32. CSS can style XML.
33. XSLT transforms XML into formats such as HTML.
34. XPath addresses nodes in XML trees.
```

---

## 87 Revision Q:

### Introduction

**Q1. What is Web Technology?**

Web Technology is the collection of technologies, languages, standards, protocols and software used to create and deliver Web content and applications.

**Q2. What is the Internet?**

The Internet is a global interconnected network of networks communicating through Internet protocols.

**Q3. What is the WWW?**

The WWW is a Web-based information system operating over the Internet using technologies such as URLs, HTTP and browsers.

**Q4. Differentiate Internet and [WWW](http://www/).**

```text
Internet → Infrastructure
WWW      → Service running over that infrastructure
```

---

### History

**Q5. Who invented the Web?**

Tim Berners-Lee at CERN.

**Q6. When was the first Web proposal made?**

March 1989.

**Q7. When did ARPANET move to TCP/IP?**

January 1, 1983.

**Q8. When did CERN release Web software publicly?**

30 April 1993.

---

### Protocols

**Q9. What is a protocol?**

A protocol is a set of rules governing communication between systems.

**Q10. What is HTTP?**

An application-layer request/response protocol used for Web communication.

**Q11. What is HTTPS?**

HTTP communication secured using TLS.

**Q12. What is DNS?**

A system used to resolve domain names into network addressing information.

**Q13. What is FTP?**

A protocol for transferring files.

**Q14. What is SMTP?**

A protocol for transferring email.

**Q15. What is the difference between TCP and IP?**

```text
TCP → Reliable transport
IP  → Addressing and forwarding
```

---

### Client-Server

**Q16. What is a client?**

A program that initiates requests for services.

**Q17. What is a server?**

A system/software component that receives requests and provides services.

**Q18. Explain client-server architecture.**

```text
Client
  ↓
Request
  ↓
Server
  ↓
Response
  ↓
Client
```

---

### HTML

**Q19. What is HTML?**

HTML is a markup language used to structure Web documents.

**Q20. What are the types of HTML lists?**

```text
Unordered
Ordered
Description
```

**Q21. What is the purpose of `<table>`?**

To represent tabular data in rows and columns.

**Q22. What is the purpose of `rowspan`?**

To make a table cell span multiple rows.

**Q23. What is the purpose of `colspan`?**

To make a table cell span multiple columns.

**Q24. What is the purpose of `alt` in `<img>`?**

To provide alternative text describing the image.

**Q25. What is an HTML form?**

A mechanism for collecting and submitting user input.

**Q26. What is the difference between GET and POST?**

```text
GET  → Retrieve resource / parameters commonly in URI
POST → Submit data in request content
```

---

### XML

**Q27. What is XML?**

XML is a markup language for representing structured data.

**Q28. What is DTD?**

DTD defines the legal structure, elements and attributes of an XML document.

**Q29. What is XML Schema?**

A schema language used to define and validate XML structure, types and constraints.

**Q30. What is DOM?**

A tree-based document object model representing XML as nodes in memory.

**Q31. What is SAX?**

An event-driven API/model that processes XML sequentially.

**Q32. Differentiate DOM and SAX.**

```text
DOM → Tree-based
SAX → Event-based
```

**Q33. What is XSLT?**

A language for transforming XML documents into other representations, including HTML.

**Q34. What is XPath?**

A language for addressing/selecting nodes within XML trees.

---

## 88 Final Unit Map

```text
                  WEB TECHNOLOGY - UNIT 1
                           │
           ┌───────────────┴────────────────┐
           │                                │
       INTRODUCTION                    WEB PAGE DESIGN
           │                                │
   ┌───────┼──────────┐               ┌─────┴──────┐
   │       │          │               │            │
 History Protocols Client-Server     HTML         XML
   │       │          │               │            │
 Internet HTTP       Client           List         DTD
 WWW      HTTPS      Server           Table        XSD
 ARPANET  DNS        Request/Response Images       DOM
 TCP/IP   FTP                         Frames       SAX
          SMTP                        Forms        XSLT
          TCP                         │            XPath
          IP                          │
          │                           │
          └───────────────┬───────────┘
                          ↓
                    WEB APPLICATION
                          ↓
                      User / Browser
```

---

## 89 Final Mental Model

The entire unit can be understood through one chain:

```text
Internet
   ↓
Provides connectivity
   ↓
Protocols
   ↓
DNS + TCP/IP + HTTP/HTTPS
   ↓
Client ↔ Server
   ↓
Web Server / Application Server
   ↓
HTML / XML
   ↓
Browser / XML Processor
   ↓
DOM / SAX / Transformation
   ↓
Information presented to user
```

And the Web development side runs parallel to it:

```text
Problem
   ↓
Requirements
   ↓
Target Users
   ↓
Planning
   ↓
Design
   ↓
HTML / CSS / JS / XML
   ↓
Testing
   ↓
Deployment
   ↓
Maintenance
```

That is the backbone of Unit 1. Once this structure is clear, the individual definitions stop looking like 40 unrelated things someone decided to cram into eight lectures.