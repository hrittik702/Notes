---
type: unit
course: DBMS
unit: 1
aliases:
  - DBMS Unit 1 - Foundations & ER Modeling
  - Foundations and ER Modeling
  - ER Modeling
  - Unit 1
tags:
  - dbms
  - dbms/unit-01
---

# DBMS Unit 1 — Foundations & ER Modeling

This unit covers DBMS basics, architecture, ER/EER modeling, and ER-to-relational mapping.

## Concept map

```text
                         DATABASE MANAGEMENT SYSTEM
                                    │
             ┌──────────────────────┴──────────────────────┐
             │                                             │
      DATABASE FUNDAMENTALS                         DATA MODELING
             │                                             │
      ┌──────┴─────────┐                       ┌────────────┴────────────┐
      │                │                       │                         │
 Database System    Architecture              ER Model                 EER Model
      │                │                       │                         │
 File System vs DBMS  3-Schema                Entities                 Generalization
 Schema / Instance    Architecture            Attributes               Specialization
 Data Independence    DBMS Structure          Relationships             Inheritance
 DDL / DML            Interfaces              Keys                      Aggregation
                                              Constraints               Higher-degree
                                                                         Relationships
                                                       │
                                                       ↓
                                             ER → Relational Tables
```

---

## Introduction to Database Management System

A **Database Management System (DBMS)** is software used to define, create, store, organize, retrieve, update, and manage data in a database.

A simple way to think about it is:

```text
User / Application
        ↓
      DBMS
        ↓
    Database
        ↓
Stored Data + Metadata
```

A **database** is the organized collection of related data.

A **DBMS** is the software that manages that data.

A **database system** is the broader environment containing the database, DBMS, applications, users, hardware, and associated procedures.

Examples of DBMSs include:

```text
MySQL
PostgreSQL
Oracle Database
Microsoft SQL Server
SQLite
```

The exact architecture and features differ between systems, but the central purpose remains management of persistent structured data.

---

## 1 Overview of Database Management System

### 1.1 What is Data?

**Data** means recorded facts or observations that can be stored and processed.

Example:

```text
101
Hrittik
Information Technology
20
```

These values individually are data.

When organized meaningfully:

```text
Roll_No   Name      Branch                  Age
101       Hrittik   Information Technology  20
```

they become structured database information.

#### Data vs Information

```text
Data
 ↓
Raw facts
 ↓
Processing
 ↓
Meaningful information
```

Example:

```text
Data:
85, 72, 91, 88

Processing:
Average = 84

Information:
Student's average marks = 84
```

---

### 1.2 What is a Database?

A **database** is an organized collection of related data designed to be stored and accessed efficiently.

Example: A college database may contain:

```text
STUDENT
FACULTY
COURSE
DEPARTMENT
EXAM
ATTENDANCE
FEES
```

with relationships among them.

For example:

```text
STUDENT
   │
   │ belongs to
   ↓
DEPARTMENT

STUDENT
   │
   │ enrolls in
   ↓
COURSE
```

---

### 1.3 What is DBMS?

A DBMS provides facilities for:

```text
Define database structure
        ↓
Store data
        ↓
Retrieve data
        ↓
Insert / update / delete data
        ↓
Enforce constraints
        ↓
Control access
        ↓
Handle concurrent users
        ↓
Recover from failures
```

The standard database literature treats the DBMS as the software layer through which users and applications access and manipulate stored data. ([DB Book](https://www.db-book.com/Previous-editions/db5/slide-dir/ch1.pdf?utm_source=chatgpt.com "Chapter 1:  Introduction"))

---

### 1.4 Database vs DBMS vs Database System

|Term|Meaning|Example|
|---|---|---|
|**Data**|Raw facts|`101`, `Amit`, `IT`|
|**Database**|Organized collection of data|College database|
|**DBMS**|Software managing the database|MySQL, Oracle|
|**Database System**|DB + DBMS + applications/users/environment|College information system|

#### Remember

```text
Database
   ↓
Stores data

DBMS
   ↓
Manages data

Database System
   ↓
Complete environment
```

---

## 2 Database System vs File System

Before DBMSs became dominant, organizations commonly stored information using separate files.

For example:

```text
college/
│
├── students.txt
├── fees.txt
├── attendance.txt
├── hostel.txt
└── exams.txt
```

This appears simple.

Then reality arrives.

The same student's phone number may exist in four files.

```text
students.txt
    ↓
9876543210

fees.txt
    ↓
9876543210

hostel.txt
    ↓
9876543201   ← outdated
```

Now the organization has inconsistent data.

That is one of the major motivations for database systems.

---

### 2.1 File System Approach

Under a traditional file-based approach:

```text
Application 1 ───→ File 1
Application 2 ───→ File 2
Application 3 ───→ File 3
Application 4 ───→ File 4
```

Each application may maintain its own data files.

---

### 2.2 DBMS Approach

With a DBMS:

```text
Application 1 ──┐
Application 2 ──┤
Application 3 ──┼──→ DBMS ──→ Central Database
Application 4 ──┘
```

The DBMS provides controlled access to shared data.

---

### 2.3 Problems with File Systems

#### 2.3.1 Data Redundancy

The same data may be stored in multiple places.

Example:

```text
Student information

students.dat
fees.dat
hostel.dat
library.dat
```

All may store:

```text
Roll_No
Name
Phone
Address
```

Repeated data consumes storage and creates maintenance problems.

---

### 2.3.2 Data Inconsistency

If the same value appears in multiple files, updating one copy but not another produces inconsistent information.

Example:

```text
students.txt
Phone = 9876543210

hostel.txt
Phone = 9876543200
```

Which one is correct?

The answer, inevitably, is "whichever spreadsheet someone last remembered to edit."

---

### 2.3.3 Difficulty in Accessing Data

Suppose a principal asks:

> Find all IT students whose attendance is below 75% and whose fees are unpaid.

With separate files, an application may have to independently process several files and combine the information.

A DBMS can represent the required relationships and support a query over multiple tables.

---

### 2.3.4 Data Isolation

Data may be scattered across different files and formats.

```text
CSV
TXT
Binary
Excel
Application-specific files
```

Combining them becomes difficult.

---

### 2.3.5 Integrity Problems

An integrity constraint is a rule that data should satisfy.

Example:

```text
Age >= 0
Marks <= 100
Roll_No must be unique
```

In a file system, enforcing such rules consistently across many applications is difficult.

A DBMS provides centralized mechanisms for many such constraints.

---

### 2.3.6 Security Problems

A file system may make it difficult to provide fine-grained access.

For example:

```text
Student:
    Can view own marks

Teacher:
    Can update marks

Accounts office:
    Can access fee records

DBA:
    Full database administration
```

DBMSs provide authorization mechanisms to help enforce such access policies.

---

### 2.3.7 Concurrent Access Problems

Suppose two employees update the same record simultaneously.

```text
User A ──→ Student record
User B ──→ Student record
```

Without proper concurrency control, one update may overwrite another.

Database systems provide transaction and concurrency mechanisms for such situations.

---

### 2.3.8 Atomicity and Recovery Problems

Suppose a bank transfer is:

```text
Account A: -₹5000
Account B: +₹5000
```

If the system crashes after debiting A but before crediting B, the database must recover to a consistent state.

DBMSs provide transaction and recovery mechanisms for such requirements.

---

### 2.4 Database System vs File System

| Feature                 | File System                          | DBMS                           |
| ----------------------- | ------------------------------------ | ------------------------------ |
| Data redundancy         | Usually higher                       | Can be reduced                 |
| Data consistency        | Harder to maintain                   | Better controlled              |
| Data sharing            | Limited                              | Strong support                 |
| Security                | Application-dependent                | Centralized authorization      |
| Integrity constraints   | Hard to enforce globally             | Built-in mechanisms            |
| Concurrent access       | Difficult                            | Concurrency-control mechanisms |
| Backup/recovery         | Usually application/system dependent | DBMS-supported mechanisms      |
| Data independence       | Low                                  | Higher                         |
| Complex queries         | More programming required            | Query languages                |
| Relationship management | Difficult                            | Explicitly modeled             |
| Multiple users          | More difficult                       | Designed for multi-user access |

The database approach is specifically intended to address issues such as redundancy, sharing, integrity, security, and program-data dependence. ([Miami University Bookstore](https://campusstore.miamioh.edu/fundamentals-database-systems-6th-elmasri/bk/9780321369574 "Fundamentals of Database Systems"))

---

## 3 Database System Concepts and Architecture

A database system is not simply:

```text
Database = Tables
```

The DBMS must manage:

```text
Users
Applications
Queries
Metadata
Storage
Indexes
Transactions
Security
Recovery
```

This is why database software is considerably more complicated than a folder full of CSV files.

---

## 4 Data Models

A **data model** is a collection of concepts used to describe the structure of data, relationships among data, constraints, and sometimes operations on data.

The main idea is:

```text
Real World
    ↓
Data Model
    ↓
Database Design
    ↓
Database
```

---

### 4.1 Why Do We Need Data Models?

Consider a college.

The real world contains:

```text
Students
Teachers
Departments
Courses
Classrooms
Examinations
```

A DBMS cannot simply store "the real world."

We need a model.

For example:

```text
STUDENT
---------
Roll_No
Name
Age

DEPARTMENT
----------
Dept_ID
Dept_Name
```

and:

```text
STUDENT ─── belongs_to ─── DEPARTMENT
```

The data model provides this conceptual structure.

---

### 4.2 Types of Data Models

A useful classification is:

```text
Data Models
│
├── High-Level / Conceptual
│       ↓
│      ER Model
│
├── Logical / Representational
│       ↓
│      Relational
│      Hierarchical
│      Network
│
└── Physical / Low-Level
        ↓
     Storage structures
     Files
     Indexes
```

#### High-Level Model

Describes the database in terms close to how humans understand the problem.

Example:

```text
Student
Teacher
Course
Enrolls
```

ER is a major example.

#### Logical / Representational Model

Describes data using structures supported by DBMSs.

Example:

```text
STUDENT(Roll_No, Name, Dept_ID)
```

#### Physical Model

Describes how data is stored internally.

For example:

```text
Pages
Records
Indexes
File organization
```

---

## 5 Schema, Instance and Database State

These three terms are extremely important.

---

### 5.1 Schema

A **database schema** describes the structure of the database.

Think of a schema as a **blueprint**.

Example:

```text
STUDENT(
    Roll_No,
    Name,
    Branch,
    Age
)
```

The schema tells us what attributes exist and how the data is organized.

It does not represent the actual current rows.

---

### 5.2 Instance

A **database instance** is the actual data stored in the database at a particular moment.

Example:

```text
Roll_No | Name   | Branch | Age
--------|--------|--------|----
101     | Amit   | IT     | 20
102     | Riya   | CSE    | 21
103     | Karan  | IT     | 22
```

This is an instance of the schema.

---

### 5.3 Schema vs Instance

|Schema|Instance|
|---|---|
|Structure of database|Actual stored data|
|Blueprint|Current state|
|Changes relatively rarely|Changes frequently|
|Describes organization|Contains values|

Programming analogy:

```text
Schema  ≈ class / type definition
Instance ≈ current objects / values
```

Not identical, but useful for intuition. Stanford's database notes similarly compare schema to structural definitions and data to the current database state.

---

### 5.4 Database State

The complete contents of a database at a particular time are called a **database state** or **database instance**.

```text
Schema
  ↓
defines structure

Database State
  ↓
contains current data
```

After an INSERT:

```text
Old State
   ↓
INSERT
   ↓
New State
```

The schema usually remains unchanged.

---

## 6 Three-Schema Architecture

The **three-schema architecture** divides the database description into three levels:

```text
              USERS / APPLICATIONS
                       │
                       ↓
              ┌─────────────────┐
              │ External Level  │
              └─────────────────┘
                       │
                External/
                Conceptual
                  Mapping
                       ↓
              ┌─────────────────┐
              │Conceptual Level │
              └─────────────────┘
                       │
                Conceptual/
                  Internal
                   Mapping
                       ↓
              ┌─────────────────┐
              │ Internal Level  │
              └─────────────────┘
                       │
                       ↓
                Physical Storage
```

This architecture separates user views, the overall logical structure, and physical storage. It was introduced specifically to support **data independence**. ([NPTEL](https://archive.nptel.ac.in/content/storage2/courses/106106095/pdf/1_Introduction.pdf?utm_source=chatgpt.com "Introduction"))

---

### 6.1 External Level

The **external level** describes the part of the database relevant to a particular user or group of users.

It is also called the **view level**.

Example college database:

```text
Student View
    ↓
Roll_No
Name
Branch
Marks
```

Accounts office may have:

```text
Accounts View
    ↓
Roll_No
Name
Fee_Status
Amount_Due
```

The two users do not need the same view of the database.

NPTEL's introductory database material uses similar examples where different sections of a library system see different portions of the database. ([NPTEL](https://archive.nptel.ac.in/content/storage2/courses/106106095/pdf/1_Introduction.pdf?utm_source=chatgpt.com "Introduction"))

---

### 6.2 Conceptual Level

The **conceptual level** describes the complete logical structure of the database.

Example:

```text
STUDENT
DEPARTMENT
COURSE
FACULTY
ENROLLMENT
```

and their relationships.

It hides physical storage details.

---

### 6.3 Internal Level

The **internal level** describes how the data is physically stored.

For example:

```text
Disk Pages
    ↓
Records
    ↓
Indexes
    ↓
File organization
    ↓
Storage structures
```

Users normally do not need to know these details.

---

### 6.4 Three Levels in One Example

Suppose:

```text
Student:
Roll_No = 101
Name = Amit
Branch = IT
```

#### External

Student sees:

```text
Amit
IT
```

#### Conceptual

The DBMS understands:

```text
STUDENT(
    Roll_No,
    Name,
    Branch
)
```

#### Internal

The system may store the record inside database pages and access it through indexes or other storage structures.

---

## 7 Data Independence

**Data independence** is the ability to change the schema at one level without requiring unnecessary changes at the next higher level.

This is one of the most important reasons for separating the three levels.

There are two types:

```text
Data Independence
│
├── Physical Data Independence
│
└── Logical Data Independence
```

---

## 8 Physical Data Independence

**Physical data independence** means changing the internal storage structure without changing the conceptual schema.

Example:

Initially:

```text
STUDENT
   ↓
Heap file
```

Later:

```text
STUDENT
   ↓
B+ Tree / indexed organization
```

or:

```text
Storage location changes
File organization changes
Index added
Compression changes
```

while the logical schema remains:

```text
STUDENT(
    Roll_No,
    Name,
    Branch
)
```

So:

```text
Physical Storage
       ↓
    changes
       ↓
Conceptual Schema
       ↓
   unaffected
```

This is called **physical data independence**. ([CiteSeerX](https://citeseerx.ist.psu.edu/document?doi=a09c2227e548e0e26ee3076af5a422cfc91a28db&repid=rep1&type=pdf&utm_source=chatgpt.com "Semantic Information Integration Inside and"))

---

## 9 Logical Data Independence

**Logical data independence** means changing the conceptual schema without requiring unnecessary changes to external schemas.

Example:

Original:

```text
STUDENT(
    Roll_No,
    Name,
    Branch
)
```

Later:

```text
STUDENT(
    Roll_No,
    Name,
    Branch,
    Email
)
```

A particular external view that only needs:

```text
Roll_No
Name
Branch
```

may continue unchanged.

Conceptually:

```text
Conceptual Schema
       ↓
     changes
       ↓
External Views
       ↓
remain usable
```

Logical data independence is generally harder to achieve than physical data independence because changes to logical structure can affect user views and application assumptions. The three-schema architecture exists partly to create this insulation. ([CiteSeerX](https://citeseerx.ist.psu.edu/document?doi=a09c2227e548e0e26ee3076af5a422cfc91a28db&repid=rep1&type=pdf&utm_source=chatgpt.com "Semantic Information Integration Inside and"))

---

## 10 Physical vs Logical Data Independence

|Physical Data Independence|Logical Data Independence|
|---|---|
|Internal level changes|Conceptual level changes|
|Concerned with storage|Concerned with logical structure|
|Example: new index|Example: adding a logical attribute|
|Internal schema changes|Conceptual schema changes|
|External/conceptual schemas should remain unaffected|External schemas should ideally remain unaffected|

#### Memory Trick

```text
Physical = Place / Storage
Logical  = Structure / Meaning
```

---

## 11 Database Languages

A DBMS provides languages for defining and manipulating the database.

Important concepts include:

```text
DDL
DML
```

Classical database texts also discuss view-definition and storage-definition facilities, though modern systems often integrate several of these capabilities into one language such as SQL. ([Oromia TVET eLibrary](https://dl.ojocv.gov.et/admin_/book/Fundamentals-of-Database-Systems-5th-Editi.pdf?utm_source=chatgpt.com "Microsoft Word - 1.doc"))

---

## 12 Data Definition Language (DDL)

**DDL = Data Definition Language**

DDL is used to define and modify the structure of the database.

Typical operations include:

```text
CREATE
ALTER
DROP
```

Example:

```sql
CREATE TABLE Student (
    Roll_No INT,
    Name VARCHAR(50),
    Branch VARCHAR(20)
);
```

Here we are defining the **structure**, not entering student records.

---

### 12.1 DDL Responsibilities

DDL can be used to define things such as:

```text
Tables
Schemas
Constraints
Views
Indexes
Other database objects
```

Example:

```text
CREATE
   ↓
Define object

ALTER
   ↓
Modify structure

DROP
   ↓
Remove object
```

---

## 13 Data Manipulation Language (DML)

**DML = Data Manipulation Language**

DML is used to retrieve and modify data stored in the database.

Typical operations include:

```text
SELECT
INSERT
UPDATE
DELETE
```

Example:

```sql
INSERT INTO Student
VALUES (101, 'Amit', 'IT');
```

This modifies the contents of the database, not its structure.

---

### 13.1 DDL vs DML

|DDL|DML|
|---|---|
|Defines structure|Manipulates data|
|Schema-oriented|Data-oriented|
|`CREATE`|`INSERT`|
|`ALTER`|`UPDATE`|
|`DROP`|`DELETE`|
|Changes database definition|Changes/retrieves database contents|

#### Easy Memory

```text
DDL → Define
DML → Manipulate
```

---

## 14 Database Interfaces

A **database interface** is the mechanism through which users or applications interact with the DBMS.

A user does not necessarily type SQL directly.

Common interfaces include:

```text
Command-line interface
Menu-based interface
Forms-based interface
Graphical interface
Natural-language interface
Application/programmatic interface
DBA interface
```

These interface types are described in standard DBMS material, including menu-based, forms-based, GUI, natural-language, parametric-user and DBA interfaces. ([Sathyabama University](https://www.sathyabama.ac.in/sites/default/files/course-material/2020-10/SCS1306.pdf?utm_source=chatgpt.com "SCS1306 – DATABASE MANAGEMENT SYSTEM"))

---

### 14.1 Command-Line Interface

User directly enters commands.

```text
mysql>
SELECT * FROM Student;
```

Useful for:

```text
Developers
DBAs
Students
Database administrators
```

---

### 14.2 Forms-Based Interface

User fills a form.

```text
Name:      Amit
Roll No:   101
Branch:    IT
```

When the user submits the form, the application generates database operations.

---

### 14.3 Menu-Based Interface

User selects predefined options.

```text
1. View Profile
2. View Marks
3. View Attendance
4. Pay Fees
```

The user doesn't need to know database syntax.

---

### 14.4 Graphical User Interface

The user interacts with visual components such as:

```text
Buttons
Menus
Tables
Dialogs
Schema diagrams
```

Examples include graphical database administration tools.

---

### 14.5 Natural Language Interface

A system accepts requests in natural language.

Example:

```text
"Show students from the IT department."
```

The interface attempts to translate this into an appropriate database operation. ([Hemanth Raj Hemu](https://hemanthrajhemu.github.io/FutureVisionBIE/5CSE/PDF_FILES/UP_DBMS/NW_UP_DBMS_5_MOD_1.pdf?utm_source=chatgpt.com "2.3 Database Languages and Interfaces 41"))

---

### 14.6 Application Interface

Most modern users interact with databases indirectly:

```text
User
 ↓
Web / Mobile Application
 ↓
Application Server
 ↓
DBMS
 ↓
Database
```

Example:

```text
College Portal
      ↓
Backend
      ↓
Database
```

You click "View Attendance."

You usually do not type:

```sql
SELECT ...
```

The application does that for you. Humanity built abstractions specifically so humans could avoid talking directly to databases.

---

## 15 Overall Database Structure

A DBMS internally contains several major components.

A classical DBMS architecture can be represented as:

```text
                   Users / Applications
                           │
             ┌─────────────┴─────────────┐
             │                           │
       Queries / DDL                Application calls
             │                           │
             └─────────────┬─────────────┘
                           ↓
                   ┌───────────────┐
                   │ Query Processor│
                   └───────┬───────┘
                           ↓
                   ┌───────────────┐
                   │Storage Manager│
                   └───────┬───────┘
                           ↓
              ┌────────────────────────┐
              │      Disk Storage      │
              │                        │
              │ Data                   │
              │ Indexes                │
              │ Data Dictionary        │
              │ Statistics             │
              └────────────────────────┘
```

The classical DBMS structure includes a **query processor** and **storage manager**, with storage containing data, indexes, metadata/catalog information and statistics. ([DB Book](https://www.db-book.com/Previous-editions/db5/slide-dir/ch1.pdf?utm_source=chatgpt.com "Chapter 1:  Introduction"))

---

### 15.1 Query Processor

The query processor handles database queries and commands.

It includes components such as:

```text
DDL Interpreter
Query Parser / Compiler
Query Optimizer
Execution Engine
```

Conceptually:

```text
SQL Query
   ↓
Parse
   ↓
Validate
   ↓
Optimize
   ↓
Execution Plan
   ↓
Execute
```

Modern DBMS implementations differ internally, but this layered processing is a standard architectural concept. Stanford's database implementation material describes parsing, checking, logical planning, optimization, physical planning and execution.

---

### 15.2 Storage Manager

The storage manager provides the interface between the higher-level query-processing components and physical database storage.

Major responsibilities include:

```text
File management
Buffer management
Storage access
Authorization/integrity
Transaction management
```

Classic DBMS architecture diagrams show buffer management, file management, authorization/integrity management and transaction management as major storage-side components. ([DB Book](https://www.db-book.com/Previous-editions/db5/slide-dir/ch1.pdf?utm_source=chatgpt.com "Chapter 1:  Introduction"))

---

### 15.3 Buffer Manager

The buffer manager manages pages brought between disk storage and main memory.

```text
Disk
 ↓
Database Page
 ↓
Buffer Pool / RAM
 ↓
Query Execution
```

Because disk access is much slower than memory access, efficient buffer management is critical to DBMS performance.

---

### 15.4 File Manager

Responsible for organizing database files and records on storage.

It deals with things such as:

```text
Files
Pages
Records
Storage allocation
```

---

### 15.5 Transaction Manager

Responsible for coordinating transactions and helping maintain correct behavior when multiple operations or users are involved.

---

### 15.6 Data Dictionary / System Catalog

The **data dictionary**, also called the **system catalog**, stores metadata.

Metadata means:

```text
Data about data
```

Example:

```text
Table name
Column name
Column type
Constraints
Indexes
Users
Privileges
Statistics
```

Example:

```text
STUDENT
--------------------------------
Roll_No   INT
Name      VARCHAR
Branch    VARCHAR
```

This information describes the database rather than being ordinary student data.

---

## 16 Database System Environment

A complete database environment can be viewed as:

```text
Database System
│
├── Hardware
├── Software
├── Data
├── Procedures
├── Database users
├── DBA
└── Applications
```

#### Hardware

```text
CPU
RAM
Disk / SSD
Network
Servers
```

#### Software

```text
DBMS
Operating System
Applications
Utilities
```

#### Data

```text
User data
Metadata
Indexes
Logs
Statistics
```

#### People

Typical roles include:

```text
Database Administrator
Database Designer
Application Programmer
End User
DBMS Developer
```

---

## 17 Data Modeling Using the Entity-Relationship Model

The **Entity-Relationship (ER) model** is a high-level conceptual data model used to describe entities, their attributes, and relationships among them.

It is particularly useful during **conceptual database design**, before converting the design into relational tables.

The basic ER model contains:

```text
Entities
   +
Attributes
   +
Relationships
   +
Constraints
```

---

## 18 Why Use the ER Model?

Suppose the requirement is:

> A college has many departments. Each department has many students. Students can enroll in multiple courses.

Trying to directly write SQL immediately is a bad design process.

First model the concepts:

```text
STUDENT
DEPARTMENT
COURSE
```

then relationships:

```text
DEPARTMENT ── has ── STUDENT

STUDENT ── enrolls ── COURSE
```

Then determine constraints:

```text
One department → many students

One student → many courses
One course → many students
```

Then convert the design into tables.

This conceptual-design role is central to standard ER modeling.

---

## 19 ER Model Concepts

The most important concepts are:

```text
Entity
Entity Type
Entity Set
Attribute
Relationship
Relationship Type
Relationship Set
Role
Key
Constraints
```

Let's separate them properly.

---

## 20 Entity

An **entity** is a distinguishable real-world object or concept about which data is stored.

Examples:

```text
Student
Teacher
Course
Department
Book
Employee
Project
```

A particular student:

```text
Roll_No = 101
Name = Amit
```

is one **entity instance**.

---

## 21 Entity Type

An **entity type** describes the common structure of a collection of similar entities.

Example:

```text
STUDENT
----------------
Roll_No
Name
Branch
Age
```

This describes what information a student entity has.

Think:

```text
Entity Type
     ↓
Blueprint / definition
```

---

## 22 Entity Set

An **entity set** is a collection of entities of the same type at a particular time.

Example:

```text
STUDENT entity set

101 Amit
102 Riya
103 Karan
104 Rahul
```

So:

```text
Entity Type:
STUDENT

Entity:
Amit

Entity Set:
All students
```

This distinction is frequently confused.

---

## 23 Entity Type vs Entity vs Entity Set

|Concept|Meaning|Example|
|---|---|---|
|Entity Type|Definition/classification|`STUDENT`|
|Entity|One real-world instance|Student 101|
|Entity Set|Collection of entities|All students|

#### Programming analogy

```text
class Student
      ↓
one Student object
      ↓
collection of Student objects
```

Again, analogy, not identity.

---

## 24 Attributes

An **attribute** is a property describing an entity.

For STUDENT:

```text
STUDENT
   │
   ├── Roll_No
   ├── Name
   ├── Age
   ├── Branch
   └── Phone
```

Examples:

```text
Student → Roll_No
Student → Name
Student → Age
```

---

## 25 Types of Attributes

Important attribute types:

```text
Attribute
│
├── Simple
├── Composite
├── Single-valued
├── Multivalued
├── Stored
├── Derived
└── Key attribute
```

---

### 25.1 Simple Attribute

A **simple attribute** cannot be meaningfully divided into smaller attributes within the model.

Example:

```text
Age
Gender
Salary
```

---

### 25.2 Composite Attribute

A **composite attribute** can be divided into components.

Example:

```text
Address
  │
  ├── House_No
  ├── Street
  ├── City
  ├── State
  └── PIN
```

Therefore:

```text
Address = Composite Attribute
```

---

### 25.3 Single-Valued Attribute

An entity has one value for that attribute.

Example:

```text
Student
   ↓
Date_of_Birth
```

A student normally has one recorded date of birth.

---

### 25.4 Multivalued Attribute

An entity may have multiple values.

Example:

```text
Student
   ↓
Phone_Number
   ↓
{9876..., 8765...}
```

A person may have multiple phone numbers.

In Chen notation, a multivalued attribute is represented by a **double oval**.

---

### 25.5 Stored Attribute

A stored attribute is directly stored.

Example:

```text
Date_of_Birth = 15-04-2005
```

---

### 25.6 Derived Attribute

A derived attribute can be calculated from other attributes.

Example:

```text
Date_of_Birth
      ↓
   calculate
      ↓
     Age
```

So:

```text
Age = derived attribute
DOB  = stored attribute
```

In standard ER notation, a derived attribute is commonly represented using a **dashed oval**.

---

### 25.7 Key Attribute

An attribute that helps uniquely identify an entity is a key attribute.

Example:

```text
STUDENT
   │
   └── Roll_No
```

In Chen-style notation, the key attribute is typically **underlined**.

---

## 26 Relationship

A **relationship** represents an association between entities.

Example:

```text
Amit
  │
  │ enrolled in
  ↓
Database Systems
```

At the entity-type level:

```text
STUDENT ── ENROLLS_IN ── COURSE
```

Relationship examples:

```text
Employee ── works_for ── Department

Student ── enrolls_in ── Course

Doctor ── treats ── Patient
```

---

## 27 Relationship Type

A **relationship type** describes the structure of an association among entity types.

Example:

```text
STUDENT ── ENROLLS ── COURSE
```

`ENROLLS` is a relationship type connecting:

```text
STUDENT
    and
COURSE
```

---

## 28 Relationship Set

A **relationship set** contains the actual relationship instances.

Example:

```text
Amit  ── enrolls ── DBMS
Riya  ── enrolls ── DBMS
Karan ── enrolls ── DSA
```

So:

```text
Relationship Type:
ENROLLS

Relationship Set:
All current ENROLLS instances
```

---

## 29 Role in a Relationship

A role describes the function an entity plays in a relationship.

This becomes especially important when the same entity type participates more than once.

Example:

```text
EMPLOYEE
    │
    │ supervises
    │
    └──────── EMPLOYEE
```

The two instances play different roles:

```text
EMPLOYEE → Supervisor
EMPLOYEE → Subordinate
```

This is called a **recursive/unary relationship** because the same entity type participates twice.

---

## 30 Basic ER Diagram Notation

The classic Chen-style notation can be remembered as:

```text
Entity            → Rectangle

Weak Entity       → Double Rectangle

Relationship      → Diamond

Identifying Rel.  → Double Diamond

Attribute         → Oval

Key Attribute     → Underlined Oval

Multivalued       → Double Oval

Derived Attribute → Dashed Oval

Total Participation → Double Line
```

The standard ER material used in database courses employs these concepts to describe entities, relationships, weak entities and structural constraints.

---

## 31 Basic ER Diagram Example

Consider:

> Every student belongs to a department.

Conceptually:

```text
          ┌──────────────┐
          │   STUDENT    │
          └──────────────┘
             /   |   \
            /    |    \
       Roll_No  Name  Age
             \
              \
           belongs_to
               ◇
               │
               │
        ┌──────────────┐
        │  DEPARTMENT  │
        └──────────────┘
           /        \
        Dept_ID    Name
```

The important idea is:

```text
STUDENT
  │
  │ belongs_to
  ↓
DEPARTMENT
```

---

## 32 Complete ER Diagram Example

Suppose we have:

```text
STUDENT
---------
Roll_No
Name
Age
Branch

COURSE
---------
Course_ID
Course_Name
Credits
```

and:

```text
A student can enroll in many courses.
A course can have many students.
```

Then:

```text
                ┌──────────────┐
                │   STUDENT    │
                └──────────────┘
                 /    |      \
                /     |       \
           Roll_No   Name     Age
                \
                 \
                  ◇ ENROLLS ◇
                        |
                      /   \
                     /     \
              ┌──────────────┐
              │    COURSE    │
              └──────────────┘
                 /        \
            Course_ID    Course_Name
```

This is a **many-to-many** relationship.

---

## 33 Mapping Constraints

Mapping constraints specify the number of entities that can participate in a relationship.

They are primarily described using **cardinality ratios** and **participation constraints**.

```text
Mapping Constraints
│
├── Cardinality
│   ├── 1:1
│   ├── 1:N
│   ├── N:1
│   └── M:N
│
└── Participation
    ├── Total
    └── Partial
```

The ER literature explicitly distinguishes key/cardinality constraints from participation constraints.

---

## 34 Cardinality Ratio

Cardinality tells us how many entities can be associated with entities on the other side.

---

### 34.1 One-to-One Relationship

```text
1 : 1
```

One entity from A is associated with at most one entity from B, and vice versa.

Example:

```text
PERSON ─── HAS ─── PASSPORT
```

Conceptually:

```text
One Person
    ↓
One Passport

One Passport
    ↓
One Person
```

---

### 34.2 One-to-Many Relationship

```text
1 : N
```

One entity from A can be associated with many entities from B.

Example:

```text
DEPARTMENT ─── HAS ─── STUDENT
```

One department:

```text
IT
 ↓
Amit
Riya
Karan
Rahul
```

But each student belongs to one department under this business rule.

Therefore:

```text
DEPARTMENT 1 ───────── N STUDENT
```

---

### 34.3 Many-to-One

The same relationship viewed from the opposite direction:

```text
STUDENT N ───────── 1 DEPARTMENT
```

So:

```text
1:N
```

and:

```text
N:1
```

can describe the same relationship from opposite directions.

---

### 34.4 Many-to-Many

```text
M : N
```

Example:

```text
STUDENT ─── ENROLLS ─── COURSE
```

One student:

```text
Amit
 ↓
DBMS
DSA
OS
```

One course:

```text
DBMS
 ↓
Amit
Riya
Karan
Rahul
```

Therefore:

```text
STUDENT M ───────── N COURSE
```

This is one of the most important relationships when converting ER diagrams into relational tables.

---

## 35 Cardinality Example

Suppose:

```text
Department 1 ─────── N Employee
```

Means:

```text
Department
    │
    ├── Employee 1
    ├── Employee 2
    ├── Employee 3
    └── Employee 4
```

But:

```text
Employee
    ↓
one Department
```

under the stated business rule.

---

## 36 Participation Constraints

Participation tells us whether **every entity** must participate in a relationship.

There are two types:

```text
Total Participation
Partial Participation
```

## 37 Total Participation

Every entity in the entity set **must** participate in the relationship.

Example:

> Every employee must belong to a department.

Then:

```text
EMPLOYEE
   ║
   ║
   ◇ WORKS_FOR
   ║
   ║
DEPARTMENT
```

The employee's participation is mandatory.

In Chen notation, total participation is commonly represented using a **double line**.

---

## 38 Partial Participation

Participation is optional.

Example:

> A department may or may not have a manager.

Then:

```text
DEPARTMENT
     │
     ◇ MANAGED_BY
     │
  EMPLOYEE
```

Some departments may not participate in `MANAGED_BY`.

In standard Chen-style notation, partial participation is represented by a **single line**.

---

## 39 Cardinality vs Participation

This distinction is extremely important.

#### Cardinality

Answers:

> **How many?**

```text
1:1
1:N
M:N
```

#### Participation

Answers:

> **Is participation mandatory?**

```text
Total
Partial
```

Example:

```text
Department 1 ─── N Employee
```

and:

```text
Employee → Total participation
Department → Partial participation
```

These are different properties.

---

## 40 Structural Constraints

Structural constraints can be expressed more precisely using minimum and maximum cardinalities.

Example:

```text
Employee (1,1) ─── WORKS_FOR ─── Department (0,N)
```

Meaning:

#### Employee side

```text
(1,1)
```

Each employee:

```text
minimum = 1
maximum = 1
```

so every employee must work for exactly one department.

#### Department side

```text
(0,N)
```

Each department:

```text
minimum = 0
maximum = many
```

so a department may have zero or many employees.

This min-max form is useful when business rules require more precision than simple 1:N notation. ER teaching material commonly discusses degree, participation, and cardinality as separate relationship properties. ([Harper College Pressbooks](https://harpercollege.pressbooks.pub/relationaldatabases/chapter/entity-relationship-modeling/?utm_source=chatgpt.com "Entity Relationship Modeling – Relational Databases"))

---

## 41 Keys in ER Model

A **key** is used to uniquely identify entities.

Important terms:

```text
Super Key
Candidate Key
Primary Key
```

---

## 42 Super Key

A **super key** is a set of one or more attributes that uniquely identifies an entity.

Consider:

```text
STUDENT

Roll_No
Name
Email
Phone
Branch
```

Suppose:

```text
Roll_No
```

is unique.

Then these are super keys:

```text
{Roll_No}

{Roll_No, Name}

{Roll_No, Branch}

{Roll_No, Name, Email}
```

Why?

Because each set contains `Roll_No`, which already uniquely identifies the student.

---

## 43 Candidate Key

A **candidate key** is a **minimal super key**.

Minimal means:

> No proper subset of the candidate key can still uniquely identify the entity.

Suppose:

```text
Roll_No
Email
```

are each unique.

Candidate keys are:

```text
{Roll_No}
{Email}
```

But:

```text
{Roll_No, Name}
```

is not a candidate key because `Roll_No` alone is already sufficient.

---

## 44 Primary Key

A **primary key** is the candidate key selected by the database designer as the main identifier.

Suppose:

```text
Candidate Keys:

{Roll_No}
{Email}
```

Choose:

```text
Primary Key = Roll_No
```

Then:

```text
Email
```

becomes an alternate candidate key.

---

## 45 Super Key vs Candidate Key vs Primary Key

|Super Key|Candidate Key|Primary Key|
|---|---|---|
|Any unique attribute set|Minimal super key|Selected candidate key|
|May contain unnecessary attributes|Cannot contain unnecessary attributes|Chosen for identification|
|Many possible|One or more possible|One chosen primary key|
|`{Roll_No, Name}` can be one|`{Roll_No}` can be one|`Roll_No` selected|

#### Memory

```text
Super Key
    ↓ remove unnecessary attributes
Candidate Key
    ↓ choose one
Primary Key
```

---

## 46 Composite Key

Sometimes one attribute is not enough to uniquely identify a relationship instance.

Example:

```text
ENROLLMENT
----------------
Student_ID
Course_ID
Semester
```

Suppose a student can enroll in several courses.

Then:

```text
(Student_ID, Course_ID)
```

may form a composite key.

This concept becomes especially important when converting M:N relationships into tables.

---

## 47 Strong Entity

A **strong entity** can be uniquely identified using its own key.

Example:

```text
STUDENT
---------
Roll_No  ← key
Name
Age
```

A student can exist independently of a particular relationship with another entity.

In classic ER notation:

```text
┌──────────────┐
│   STUDENT    │
└──────────────┘
```

---

## 48 Weak Entity

A **weak entity** cannot be uniquely identified by its own attributes alone.

It depends on another entity, called the **owner/identifying entity**, for identification.

Example:

```text
EMPLOYEE
   ↓
DEPENDENT
```

Suppose:

```text
Dependent_Name = Rahul
```

is not globally unique.

Two employees may both have a dependent named Rahul.

Therefore:

```text
Employee_ID + Dependent_Name
```

may be required to identify the dependent.

---

### 48.1 Weak Entity Example

```text
EMPLOYEE
---------
Emp_ID
Name

DEPENDENT
---------
Dependent_Name
Age
Relationship
```

The dependent is identified using:

```text
Emp_ID + Dependent_Name
```

So:

```text
EMPLOYEE
    │
    ◇ HAS
    │
DEPENDENT
```

In Chen notation:

```text
Weak Entity
    ↓
Double Rectangle

Identifying Relationship
    ↓
Double Diamond
```

The weak entity depends on the owner entity for identification, and its identifying relationship is constrained accordingly.

---

## 49 Strong Entity vs Weak Entity

|Strong Entity|Weak Entity|
|---|---|
|Has its own key|Does not have a complete key independently|
|Independent identification|Depends on owner entity|
|Single rectangle|Double rectangle|
|Can exist independently|Existence/identification depends on owner|
|Example: Employee|Example: Dependent|

---

## 50 Generalization

**Generalization** is a bottom-up abstraction process in which several lower-level entity types with common characteristics are combined into a higher-level superclass.

Example:

```text
CAR
TRUCK
BUS
```

All are:

```text
VEHICLE
```

So:

```text
        VEHICLE
           △
          ISA
        /     \
      CAR    TRUCK
```

Common attributes:

```text
Vehicle_ID
Manufacturer
Model
```

are placed in:

```text
VEHICLE
```

while specialized attributes remain in subclasses.

Generalization and specialization are central EER concepts in Elmasri & Navathe's EER chapter. ([Krisoe](https://www.kriso.ee/fundamentals-database-systems-7th-edition-db-9780133970777.html?utm_source=chatgpt.com "Fundamentals of Database Systems 7th edition - Ramez Elmasri, Shamkant Navathe - 9780133970777 - Book | Kriso.ee"))

---

## 51 Why Generalization is Needed

Suppose:

```text
CAR
---------
Vehicle_ID
Model
Manufacturer
Doors

TRUCK
---------
Vehicle_ID
Model
Manufacturer
Load_Capacity
```

There is duplication:

```text
Vehicle_ID
Model
Manufacturer
```

These common properties can be generalized:

```text
             VEHICLE
        ┌─────────────────┐
        │ Vehicle_ID      │
        │ Model           │
        │ Manufacturer    │
        └─────────────────┘
                 △
                ISA
              /     \
             /       \
           CAR       TRUCK
           │            │
          Doors     Load_Capacity
```

---

## 52 Specialization

**Specialization** is the opposite direction.

It starts with a general superclass and creates more specific subclasses.

Example:

```text
EMPLOYEE
   ↓
Specialization
   ↓
┌──────────────┬──────────────┐
│              │              │
ENGINEER     MANAGER       SECRETARY
```

So:

```text
General
  ↓
Specific
```

Examples:

```text
Employee
   ↓
Manager
Engineer
Technician
```

---

## 53 Generalization vs Specialization

|Generalization|Specialization|
|---|---|
|Bottom-up|Top-down|
|Combines entity types|Divides entity type|
|Creates superclass|Creates subclasses|
|Focuses on common features|Focuses on distinguishing features|
|CAR + TRUCK → VEHICLE|EMPLOYEE → MANAGER + ENGINEER|

#### Memory

```text
Generalization:
Specific → General

Specialization:
General → Specific
```

---

## 54 Superclass and Subclass

In:

```text
             EMPLOYEE
                △
               ISA
             /     \
        ENGINEER   MANAGER
```

```text
EMPLOYEE
    ↓
Superclass

ENGINEER
MANAGER
    ↓
Subclasses
```

A subclass inherits attributes and relationships from the superclass.

For example:

```text
EMPLOYEE
---------
Emp_ID
Name
Salary

ENGINEER
---------
Emp_ID
Name
Salary
Programming_Language
```

Conceptually, `ENGINEER` inherits:

```text
Emp_ID
Name
Salary
```

and adds:

```text
Programming_Language
```

This inheritance behavior is one of the important additions provided by EER modeling. ([studylib.net](https://studylib.net/doc/27986547/book?utm_source=chatgpt.com "Fundamentals of Database Systems: 7th Edition Textbook | Elmasri & Navathe"))

---

## 55 Constraints on Generalization / Specialization

Two important constraints are:

```text
Disjointness
Completeness
```

---

### 55.1 Disjoint Specialization

An entity can belong to **at most one** subclass in the specialization.

Example:

```text
EMPLOYEE
    ↓
Hourly Employee
Salaried Employee
```

If the business rule says an employee cannot simultaneously be both:

```text
Disjoint
```

---

### 55.2 Overlapping Specialization

An entity can belong to multiple subclasses.

Example:

```text
EMPLOYEE
   ↓
ENGINEER
MANAGER
```

One employee can be:

```text
Engineer + Manager
```

Therefore:

```text
Overlapping
```

---

## 56 Total vs Partial Specialization

#### Total Specialization

Every superclass entity must belong to at least one subclass.

Example:

```text
Every Employee is either
Salaried or Hourly.
```

Therefore:

```text
EMPLOYEE
   ↓
All employees
   ↓
must enter some subclass
```

#### Partial Specialization

Some superclass entities may belong to no subclass.

Example:

```text
EMPLOYEE
   ↓
MANAGER
ENGINEER
```

Some employees may be neither manager nor engineer.

---

## 57 Generalization Constraints Summary

```text
Specialization
│
├── Disjoint
│     ↓
│   At most one subclass
│
├── Overlapping
│     ↓
│   Multiple subclasses allowed
│
├── Total
│     ↓
│   Every superclass entity must be in a subclass
│
└── Partial
      ↓
    Some superclass entities may belong to none
```

Elmasri & Navathe explicitly discuss disjoint/overlapping and total/partial constraints on specialization and generalization hierarchies. ([studylib.net](https://studylib.net/doc/27986547/book?utm_source=chatgpt.com "Fundamentals of Database Systems: 7th Edition Textbook | Elmasri & Navathe"))

---

## 58 Aggregation

**Aggregation** is an abstraction mechanism that allows a relationship set, together with its participating entities, to be treated as a higher-level entity-like object so that it can participate in another relationship.

This is needed when we want to model a **relationship involving another relationship**.

This sounds unnecessarily complicated until you see an example.

---

## 59 Aggregation Example

Suppose:

```text
EMPLOYEE ─── WORKS_ON ─── PROJECT
```

Now we want to say:

> A manager monitors an employee's work on a particular project.

We are not simply relating:

```text
Manager
    ↔ Employee
```

because the manager is specifically monitoring the **WORKS_ON relationship**.

Conceptually:

```text
EMPLOYEE ── WORKS_ON ── PROJECT
       \                  /
        \________________/
              |
         Aggregated
          structure
              |
              ↓
          MONITORS
              ↑
            MANAGER
```

Aggregation lets the `EMPLOYEE-WORKS_ON-PROJECT` structure be treated as a higher-level object in another relationship. The Ramakrishnan & Gehrke ER material uses the same basic idea, with an aggregated relationship participating in another relationship.

---

## 60 Generalization vs Aggregation

This distinction is frequently examined.

#### Generalization

Describes:

```text
IS-A
```

Example:

```text
ENGINEER IS-A EMPLOYEE
```

#### Aggregation

Describes a higher-level abstraction around a relationship or a whole-part association.

In ER conceptual modeling, aggregation is particularly used to represent relationships involving relationships.

#### Memory

```text
Generalization
     ↓
    IS-A

Aggregation
     ↓
Relationship treated as higher-level object
```

---

## 61 Reduction of ER Diagram to Tables

This is one of the most important practical topics in the entire unit.

The ER model is conceptual.

A relational DBMS ultimately stores the design as relations/tables.

Therefore:

```text
ER Diagram
     ↓
Mapping Rules
     ↓
Relational Schema
     ↓
Tables
```

Elmasri & Navathe and NPTEL both explicitly treat ER-to-relational mapping as a systematic transformation process. ([Paperzz](https://paperzz.com/doc/6756980/chapter-7--?utm_source=chatgpt.com "Chapter 7 -"))

---

## 62 Mapping Strong Entity to Table

For each strong entity type:

```text
Entity
   ↓
Table
```

Example ER entity:

```text
STUDENT
---------
Roll_No
Name
Age
Branch
```

becomes:

```text
STUDENT(
    Roll_No,
    Name,
    Age,
    Branch
)
```

The entity's key becomes the table's primary key.

---

## 63 Mapping Composite Attributes

Suppose:

```text
Address
 ├── House_No
 ├── Street
 ├── City
 └── PIN
```

Do not create one relational column containing the entire composite structure unless that is deliberately the chosen implementation.

Instead:

```text
STUDENT(
    Roll_No,
    Name,
    House_No,
    Street,
    City,
    PIN
)
```

Composite attributes are mapped through their component attributes.

---

## 64 Mapping Multivalued Attributes

Suppose:

```text
STUDENT
   │
   └── Phone_Number
           ↓
     multiple values
```

A relational table should not normally contain:

```text
Phone = "9876..., 8765..., 7654..."
```

as one conceptual atomic field.

Instead create a separate table:

```text
STUDENT
---------
Roll_No
Name

STUDENT_PHONE
-------------
Roll_No
Phone
```

with:

```text
Primary Key = (Roll_No, Phone)
```

This is the standard mapping approach for multivalued attributes.

---

## 65 Mapping Derived Attributes

A derived attribute is generally **not stored unnecessarily**.

Example:

```text
DOB
 ↓
Age
```

Rather than storing both permanently:

```text
DOB
Age
```

the system can calculate:

```text
Age = Current_Date - DOB
```

when required.

The exact implementation depends on the DBMS and application design.

---

## 66 Mapping 1:1 Relationship

Suppose:

```text
PERSON 1 ─── HAS ─── PASSPORT 1
```

There are several valid mapping choices.

A common choice is to place the primary key of one entity as a foreign key in the other.

Example:

```text
PERSON
---------
Person_ID PK
Name
Passport_ID FK
```

Or the reverse may be appropriate depending on participation and semantics.

If the two entities always have the same existence and lifecycle, merging them into one relation can sometimes be appropriate.

---

## 67 Mapping 1:N Relationship

Suppose:

```text
DEPARTMENT 1 ───── N EMPLOYEE
```

The primary key of the **1-side** becomes a foreign key in the **N-side**.

Therefore:

```text
DEPARTMENT
------------
Dept_ID PK
Dept_Name

EMPLOYEE
------------
Emp_ID PK
Name
Dept_ID FK
```

Why?

Because each employee needs to know which department it belongs to.

The mapping rule is:

```text
1-side PK
    ↓
Foreign key
    ↓
N-side table
```

This is a critical exam rule.

---

## 68 Mapping M:N Relationship

Suppose:

```text
STUDENT M ─── ENROLLS ─── N COURSE
```

You cannot simply place:

```text
Course_ID
```

inside STUDENT because one student may have many courses.

You cannot simply place:

```text
Student_ID
```

inside COURSE because one course may have many students.

Therefore create a separate relationship table.

```text
STUDENT
---------
Student_ID PK
Name

COURSE
---------
Course_ID PK
Course_Name

ENROLLMENT
---------
Student_ID FK
Course_ID FK
```

Then:

```text
Primary Key =
(Student_ID, Course_ID)
```

if that pair uniquely identifies an enrollment.

---

## 69 Relationship Attributes

Suppose:

```text
STUDENT ─── ENROLLS ─── COURSE
```

and the relationship has:

```text
Enrollment_Date
Grade
```

Then those attributes belong to the relationship.

When mapped to a table:

```text
ENROLLMENT
-------------------------
Student_ID
Course_ID
Enrollment_Date
Grade
```

This is exactly why relationships are not simply decorative diamonds. They can carry important information.

---

## 70 Mapping Weak Entity

Suppose:

```text
EMPLOYEE
---------
Emp_ID PK

DEPENDENT
---------
Dependent_Name
Age
Relationship
```

The weak entity is identified using the owner's key.

Therefore:

```text
DEPENDENT
--------------------------
Emp_ID
Dependent_Name
Age
Relationship
```

Possible key:

```text
(Emp_ID, Dependent_Name)
```

Here:

```text
Emp_ID
   ↓
Foreign key to EMPLOYEE
```

and:

```text
(Emp_ID, Dependent_Name)
   ↓
Composite primary key
```

The standard ER-to-relational mapping algorithm explicitly includes separate mapping rules for regular entities, weak entities, 1:1, 1:N, M:N, multivalued attributes and n-ary relationships. ([Paperzz](https://paperzz.com/doc/6756980/chapter-7--?utm_source=chatgpt.com "Chapter 7 -"))

---

## 71 Mapping N-ary Relationships

For an n-ary relationship:

```text
ENTITY A
ENTITY B
ENTITY C
...
ENTITY N
```

create a separate relation containing foreign keys referencing the participating entities.

Example:

```text
SUPPLIER
PART
PROJECT
```

relationship:

```text
SUPPLIES
```

becomes:

```text
SUPPLIES
-----------------
Supplier_ID FK
Part_ID FK
Project_ID FK
Quantity
```

The primary key depends on the actual cardinality constraints.

For an unconstrained many-to-many-to-many style relationship, the combination of the participating keys may form the primary key.

---

## 72 Complete ER-to-Table Example

Suppose:

```text
DEPARTMENT 1 ───── N STUDENT

STUDENT M ───── N COURSE
```

ER structure:

```text
             ┌──────────────┐
             │  DEPARTMENT  │
             └──────────────┘
                    │
                   1│
                    │
                    N
                    │
             ┌──────────────┐
             │   STUDENT    │
             └──────────────┘
                    │
                   M│
                    │
                    N
                    │
             ┌──────────────┐
             │    COURSE    │
             └──────────────┘
```

Relational schema:

```text
DEPARTMENT(
    Dept_ID PK,
    Dept_Name
)

STUDENT(
    Student_ID PK,
    Name,
    Dept_ID FK
)

COURSE(
    Course_ID PK,
    Course_Name
)

ENROLLMENT(
    Student_ID FK,
    Course_ID FK,
    PRIMARY KEY(Student_ID, Course_ID)
)
```

This example captures:

```text
Entity mapping
1:N mapping
M:N mapping
Primary keys
Foreign keys
Composite primary key
```

---

## 73 ER-to-Relational Mapping Summary

|ER Construct|Relational Mapping|
|---|---|
|Strong entity|Relation/table|
|Key attribute|Primary key|
|Simple attribute|Column|
|Composite attribute|Component columns|
|Multivalued attribute|Separate relation|
|Derived attribute|Usually computed, not stored|
|1:1 relationship|Foreign key in one side / possible merge|
|1:N relationship|FK from 1-side placed in N-side|
|M:N relationship|Separate relation|
|Weak entity|Relation containing owner key + partial key|
|N-ary relationship|Separate relation containing participating keys|

This mapping correspondence is consistent with the standard Elmasri & Navathe ER-to-relational mapping algorithm. ([Paperzz](https://paperzz.com/doc/6756980/chapter-7--?utm_source=chatgpt.com "Chapter 7 -"))

---

## 74 Extended Entity-Relationship Model

The **Extended Entity-Relationship Model**, or **EER Model**, extends the basic ER model with additional concepts needed for richer and more complex database designs.

```text
EER Model
   =
Basic ER Model
   +
Additional abstraction mechanisms
```

Important EER concepts include:

```text
Superclass
Subclass
Inheritance
Specialization
Generalization
Disjoint / overlapping constraints
Total / partial constraints
Categories / UNION types
```

Elmasri & Navathe's EER material explicitly describes the EER model as extending basic ER with subclasses, superclasses, inheritance, specialization/generalization, categories and related constraints. ([Krisoe](https://www.kriso.ee/fundamentals-database-systems-7th-edition-db-9780133970777.html?utm_source=chatgpt.com "Fundamentals of Database Systems 7th edition - Ramez Elmasri, Shamkant Navathe - 9780133970777 - Book | Kriso.ee"))

---

## 75 Inheritance in EER

Inheritance means that a subclass inherits characteristics of its superclass.

Example:

```text
             EMPLOYEE
             /      \
            /        \
       ENGINEER      MANAGER
```

EMPLOYEE:

```text
Emp_ID
Name
Address
Salary
```

ENGINEER inherits:

```text
Emp_ID
Name
Address
Salary
```

and adds:

```text
Programming_Language
```

MANAGER inherits the same common attributes and may add:

```text
Management_Level
```

---

## 76 Category / UNION Type

An EER model can also represent a subclass whose members come from different superclasses.

Example:

```text
OWNER
  ↑
  │
  ├── PERSON
  │
  └── COMPANY
```

A real estate property may be owned by:

```text
Person
OR
Company
```

A **category**, or union type, models such a subclass formed from the union of multiple superclasses. Elmasri & Navathe include categories as part of the EER model. ([Krisoe](https://www.kriso.ee/fundamentals-database-systems-7th-edition-db-9780133970777.html?utm_source=chatgpt.com "Fundamentals of Database Systems 7th edition - Ramez Elmasri, Shamkant Navathe - 9780133970777 - Book | Kriso.ee"))

---

## 77 Relationship of Higher Degree

The **degree of a relationship** is the number of entity types participating in the relationship.

Important degrees:

```text
Unary   → 1 entity type
Binary  → 2 entity types
Ternary → 3 entity types
n-ary   → n entity types
```

This definition is standard in ER modeling. ([Harper College Pressbooks](https://harpercollege.pressbooks.pub/relationaldatabases/chapter/entity-relationship-modeling/?utm_source=chatgpt.com "Entity Relationship Modeling – Relational Databases"))

---

## 78 Unary Relationship

A unary relationship involves one entity type.

It is also called a **recursive relationship** when the same entity type participates in different roles.

Example:

```text
EMPLOYEE
   │
   ◇ SUPERVISES
   │
   └──────── EMPLOYEE
```

Roles:

```text
Supervisor
Subordinate
```

Example:

```text
Amit supervises Rahul
```

Both are employees.

---

## 79 Binary Relationship

A binary relationship involves two entity types.

Examples:

```text
STUDENT ─── ENROLLS ─── COURSE

EMPLOYEE ─── WORKS_FOR ─── DEPARTMENT

DOCTOR ─── TREATS ─── PATIENT
```

Binary relationships are the most common relationship form in database modeling. ([Harper College Pressbooks](https://harpercollege.pressbooks.pub/relationaldatabases/chapter/entity-relationship-modeling/?utm_source=chatgpt.com "Entity Relationship Modeling – Relational Databases"))

---

## 80 Ternary Relationship

A ternary relationship involves three entity types.

Example:

```text
SUPPLIER
    \
     \
      ◇ SUPPLIES
     /          \
    /            \
  PART          PROJECT
```

Meaning:

> Supplier S supplies Part P to Project J.

This is a single three-way fact.

---

## 81 Why Not Always Replace a Ternary Relationship with Binary Relationships?

This is extremely important.

Suppose:

```text
SUPPLIER
PART
PROJECT
```

and the fact is:

```text
Supplier S supplies Part P to Project J
```

If we replace it with:

```text
SUPPLIER ── supplies ── PART

PROJECT ── uses ── PART
```

we may accidentally imply combinations that were never present.

For example:

```text
Supplier A supplies Part X to Project 1
Supplier A supplies Part Y to Project 2
```

Binary relationships might lose the exact association:

```text
A → X → Project 1
A → Y → Project 2
```

and permit incorrect combinations.

Research on higher-degree relationships specifically discusses the danger of replacing ternary/higher-degree relationships with inappropriate binary structures. ([ResearchGate](https://www.researchgate.net/publication/220225388_Improving_Database_Design_Through_the_Analysis_of_Relationships?utm_source=chatgpt.com "(PDF) Improving database design through the analysis of relationships"))

---

## 82 Binary vs Ternary Relationship

#### Binary

```text
A ─── R ─── B
```

Two entity types.

#### Ternary

```text
       A
        \
         \
          R
         / \
        B   C
```

Three entity types.

#### Important

```text
Degree = Number of participating entity types

Cardinality = How many instances can participate
```

Do not confuse:

```text
Ternary
```

with:

```text
3:N
```

They describe completely different things.

---

## 83 Higher-Degree Relationship

General form:

```text
R(E1, E2, E3, ..., En)
```

where:

```text
n = number of participating entity types
```

Examples:

```text
Unary    → 1
Binary   → 2
Ternary  → 3
4-ary    → 4
n-ary    → n
```

An n-ary relationship is represented conceptually by one relationship connecting all participating entity types. ([Dokumen](https://dokumen.pub/database-modeling-and-design-logical-design-fifth-edition-5nbsped-9780123820204-2010049921.html?utm_source=chatgpt.com "Database Modeling and Design: Logical Design, Fifth Edition [5&nbsp;ed.] 9780123820204, 2010049921 - DOKUMEN.PUB"))

---

## 84 Degree vs Cardinality

This is a classic exam trap.

#### Degree

Number of entity types participating:

```text
Student ─ Course
   ↓
Degree = 2
```

```text
Supplier ─ Part ─ Project
       ↓
Degree = 3
```

#### Cardinality

Number of entity instances that can participate:

```text
1:1
1:N
M:N
```

So:

```text
Degree = "How many entity types?"

Cardinality = "How many entity instances?"
```

---

## 85 Complete University Database Example

Let's connect the entire unit.

Suppose a college has:

```text
Departments
Students
Faculty
Courses
```

Requirements:

```text
1. Every student has a unique Roll_No.
2. Every student belongs to one department.
3. A department can have many students.
4. Students can enroll in many courses.
5. A course can have many students.
6. Each enrollment stores Grade.
7. Employees can be specialized into Faculty and Staff.
```

---

### 85.1 Entities

```text
STUDENT
DEPARTMENT
COURSE
EMPLOYEE
FACULTY
STAFF
```

---

### 85.2 Relationships

```text
DEPARTMENT ── HAS ── STUDENT

STUDENT ── ENROLLS ── COURSE

EMPLOYEE
   ↓ ISA
FACULTY
STAFF
```

---

### 85.3 Cardinalities

```text
DEPARTMENT 1 ─── N STUDENT

STUDENT M ─── N COURSE
```

---

### 85.4 Relationship Attribute

```text
ENROLLS
   │
   ├── Grade
   └── Enrollment_Date
```

These attributes belong to the enrollment relationship, not simply to Student or Course.

---

### 85.5 Relational Design

```text
DEPARTMENT(
    Dept_ID PK,
    Dept_Name
)

STUDENT(
    Roll_No PK,
    Name,
    Age,
    Dept_ID FK
)

COURSE(
    Course_ID PK,
    Course_Name
)

ENROLLMENT(
    Roll_No FK,
    Course_ID FK,
    Grade,
    Enrollment_Date,
    PRIMARY KEY(Roll_No, Course_ID)
)

EMPLOYEE(
    Emp_ID PK,
    Name
)

FACULTY(
    Emp_ID PK/FK,
    Designation
)

STAFF(
    Emp_ID PK/FK,
    Job_Type
)
```

Now the conceptual model has been converted into an implementable relational structure.

---

## 86 One Complete Concept Map

```text
                    REAL WORLD
                        │
                        ↓
                REQUIREMENTS
                        │
                        ↓
                 ER MODEL
                        │
        ┌───────────────┼────────────────┐
        │               │                │
     Entities       Attributes      Relationships
        │               │                │
        └───────────────┼────────────────┘
                        ↓
                  Constraints
                        │
                        ├── Cardinality
                        ├── Participation
                        └── Keys
                        │
                        ↓
                      EER
                        │
        ┌───────────────┼─────────────────┐
        │               │                 │
   Generalization   Specialization   Aggregation
        │               │                 │
        └───────────────┼─────────────────┘
                        ↓
                ER → Relational Mapping
                        │
                        ↓
                     Tables
                        │
                        ↓
                      DBMS
                        │
                        ↓
                  Physical Storage
```

---

## 87 Important Differences to Memorize

### 87.1 Database vs File System

|Database System|File System|
|---|---|
|Centralized DB management|Separate application files|
|Lower redundancy possible|More redundancy likely|
|Query language|Application-specific processing|
|Integrity mechanisms|More application-dependent|
|Concurrency support|More difficult|
|Recovery mechanisms|More application/system dependent|
|Data independence|Better|
|Security|Centralized authorization mechanisms|

---

### 87.2 Schema vs Instance

|Schema|Instance|
|---|---|
|Structure|Actual values|
|Blueprint|Current state|
|Relatively stable|Changes frequently|
|`STUDENT(Roll_No, Name)`|Actual student rows|

---

### 87.3 Physical vs Logical Data Independence

```text
Physical
    ↓
Internal storage changes

Logical
    ↓
Conceptual structure changes
```

---

### 87.4 DDL vs DML

```text
DDL → Defines structure

DML → Manipulates data
```

Example:

```sql
CREATE TABLE Student (...);   -- DDL

INSERT INTO Student ...;      -- DML
```

---

### 87.5 Entity Type vs Entity Set

```text
Entity Type → definition

Entity      → one instance

Entity Set  → collection of instances
```

---

### 87.6 Cardinality vs Participation

```text
Cardinality
    ↓
How many?

Participation
    ↓
Mandatory or optional?
```

---

### 87.7 Super Key vs Candidate Key vs Primary Key

```text
Super Key
     ↓
Minimal
     ↓
Candidate Key
     ↓
Chosen
     ↓
Primary Key
```

---

### 87.8 Strong vs Weak Entity

|Strong|Weak|
|---|---|
|Independent identity|Depends on owner|
|Own key|Partial key + owner key|
|Single rectangle|Double rectangle|
|Example: Employee|Example: Dependent|

---

### 87.9 Generalization vs Specialization

```text
Generalization:
Specific → General

Specialization:
General → Specific
```

---

### 87.10 Generalization vs Aggregation

```text
Generalization
     ↓
IS-A

Aggregation
     ↓
Relationship treated as a higher-level abstraction
```

---

### 87.11 1:N vs M:N

#### 1:N

```text
Department 1 ─── N Student
```

Usually:

```text
FK goes to N-side
```

#### M:N

```text
Student M ─── N Course
```

Usually:

```text
Create separate relationship table
```

---

### 87.12 Degree vs Cardinality

```text
Degree
↓
Number of entity types

Cardinality
↓
Number of entity instances
```

---

## 88 Most Important ER Diagram Rules

Remember these visually:

```text
┌───────────────┐
│     ENTITY    │
└───────────────┘
       ↓
    Rectangle
```

```text
        ◇
   RELATIONSHIP
        ↓
     Diamond
```

```text
       (Name)
          |
          |
          ○
          ↓
      Attribute
```

```text
       ║
       ║
   Total Participation
```

```text
   (( Phone ))
        ↓
   Multivalued
```

```text
   - - (Age) - -
        ↓
    Derived
```

```text
┌────────────────┐
║  WEAK ENTITY   ║
└────────────────┘
```

```text
       ◇
      ◇ ◇
       ↓
Identifying Relationship
```

And:

```text
          Superclass
              │
             ISA
           /     \
          /       \
     Subclass    Subclass
```

---

## 89 How to Approach an ER Diagram Question

When a question gives you a real-world scenario, use this procedure.

#### Step 1: Identify nouns

Look for:

```text
Student
Course
Department
Teacher
Book
Employee
```

These are possible entities.

#### Step 2: Identify properties

Look for:

```text
Name
ID
Age
Address
Salary
```

These are possible attributes.

#### Step 3: Identify verbs

Look for:

```text
enrolls
works_for
manages
teaches
owns
```

These are possible relationships.

#### Step 4: Identify keys

Ask:

> What uniquely identifies this entity?

```text
Student → Roll_No
Course → Course_ID
```

#### Step 5: Determine cardinality

Ask:

```text
One-to-one?
One-to-many?
Many-to-many?
```

#### Step 6: Determine participation

Ask:

```text
Must every entity participate?

Yes → Total

No → Partial
```

#### Step 7: Check for weak entities

Ask:

> Can this entity be uniquely identified without another entity?

If not, investigate whether it is a weak entity.

#### Step 8: Check for generalization

Ask:

> Are there multiple entity types sharing common properties?

Example:

```text
Car
Truck
Bus
   ↓
Vehicle
```

#### Step 9: Check for aggregation

Ask:

> Does another relationship need to participate in a relationship?

If yes, aggregation may be appropriate.

#### Step 10: Check relationship degree

Ask:

```text
How many entity types participate?
```

```text
1 → Unary
2 → Binary
3 → Ternary
>3 → Higher degree
```

---

## 90 Common ER Modeling Mistakes

### Mistake 1: Treating every noun as an entity

Not every noun deserves a table.

For example:

```text
Student
Name
```

`Name` is normally an attribute, not an entity.

---

### Mistake 2: Treating every relationship as an entity

```text
Student ─── enrolls ─── Course
```

`ENROLLS` is a relationship unless its semantics require independent existence or more complex modeling.

---

### Mistake 3: Confusing entity with attribute

Bad:

```text
STUDENT
   ↓
ADDRESS entity
```

when the system only needs:

```text
Address
```

as a simple/composite attribute.

Whether something should be an attribute or entity depends on its meaning and how it is used. Standard ER design material explicitly highlights **entity vs attribute** and **entity vs relationship** as major design decisions.

---

### Mistake 4: Putting M:N directly into one table

Wrong conceptual relational design:

```text
STUDENT
----------------
Student_ID
Course_ID1
Course_ID2
Course_ID3
```

Better:

```text
STUDENT
COURSE
ENROLLMENT
```

---

### Mistake 5: Confusing cardinality with participation

```text
1:N
```

does not tell you whether participation is mandatory.

You still need:

```text
Total / Partial
```

---

### Mistake 6: Replacing every ternary relationship with binaries

This can lose the semantics of the original three-way association.

Higher-degree relationship design depends on the actual business meaning. ([InteleQti](https://inteleqti.openjournals.ge/index.php/intelecti/article/view/11687?utm_source=chatgpt.com "Some Issues of Using Higher Degree Relationships Between Entities in Relational Databases | Intellect"))

---

### Mistake 7: Thinking Candidate Key = Primary Key

Wrong.

```text
Candidate Keys:
A
B
C

Primary Key:
one selected candidate
```

---

## 91 Important Exam-Oriented Definitions

#### DBMS

> A DBMS is software that enables users and applications to define, create, store, retrieve, modify, and manage data in a database.

#### Database

> A database is an organized collection of related data.

#### Schema

> A schema is the structural description of a database.

#### Instance

> An instance is the actual state of the database at a particular point in time.

#### Data Independence

> Data independence is the ability to change the schema at one level of a database system without requiring unnecessary changes at the next higher level.

#### DDL

> DDL is used to define and modify the database schema and database objects.

#### DML

> DML is used to retrieve and manipulate data stored in the database.

#### Entity

> An entity is a distinguishable real-world object or concept represented in the database.

#### Attribute

> An attribute is a property that describes an entity.

#### Relationship

> A relationship represents an association among entities.

#### Super Key

> A super key is a set of attributes that uniquely identifies an entity.

#### Candidate Key

> A candidate key is a minimal super key.

#### Primary Key

> A primary key is the candidate key selected as the principal identifier of entities in an entity type or tuples in a relation.

#### Generalization

> Generalization is a bottom-up abstraction process that combines entity types sharing common characteristics into a higher-level superclass.

#### Specialization

> Specialization is a top-down process of defining subclasses from a superclass.

#### Aggregation

> Aggregation is an abstraction mechanism that treats a relationship set and its participating entities as a higher-level object so that it can participate in another relationship.

#### EER Model

> The EER model extends the basic ER model with concepts such as subclasses, superclasses, inheritance, specialization, generalization, and categories.

#### Relationship Degree

> The degree of a relationship is the number of entity types participating in that relationship.

---

## 92 One-Minute Revision

```text
Database
   ↓
Organized related data

DBMS
   ↓
Software managing database

Schema
   ↓
Structure

Instance
   ↓
Current data

Three Schema Levels
   ↓
External
Conceptual
Internal

Data Independence
   ↓
Physical
Logical

DDL
   ↓
Define structure

DML
   ↓
Manipulate data

ER Model
   ↓
Entities
Attributes
Relationships
Constraints

Mapping Constraints
   ↓
1:1
1:N
M:N

Participation
   ↓
Total
Partial

Keys
   ↓
Super
Candidate
Primary

Generalization
   ↓
Specific → General

Specialization
   ↓
General → Specific

Aggregation
   ↓
Relationship treated as higher-level abstraction

Degree
   ↓
Unary
Binary
Ternary
n-ary

ER → Relational
   ↓
Tables
PKs
FKs
Relationship tables
```

---

## 93 Memory Tricks

#### Three-schema architecture

```text
External → What user sees
Conceptual → What database logically means
Internal → How it is stored
```

#### Data independence

```text
Physical → Storage
Logical  → Structure
```

#### Keys

```text
Super → Any unique set
Candidate → Minimal unique set
Primary → Selected candidate
```

#### ER notation

```text
Rectangle → Entity
Oval      → Attribute
Diamond   → Relationship
Double Rectangle → Weak Entity
Double Diamond   → Identifying Relationship
Double Oval      → Multivalued Attribute
Dashed Oval      → Derived Attribute
Underline        → Key Attribute
Double Line      → Total Participation
```

#### Relationship types

```text
Unary   → 1 entity type
Binary  → 2
Ternary → 3
n-ary   → n
```

---

## 94 Final Conceptual Picture

The entire unit can be understood as one chain:

```text
                    REAL WORLD
                        │
                        ↓
                  REQUIREMENTS
                        │
                        ↓
                   DATA MODEL
                        │
                        ↓
                    ER MODEL
                        │
         ┌──────────────┼──────────────┐
         │              │              │
      Entities       Attributes    Relationships
         │              │              │
         └──────────────┼──────────────┘
                        ↓
                    ER Constraints
                        │
            ┌───────────┼────────────┐
            │           │            │
        Cardinality  Participation  Keys
            │           │            │
            └───────────┼────────────┘
                        ↓
                       EER
                        │
        ┌───────────────┼────────────────┐
        │               │                │
   Generalization   Specialization   Aggregation
        │               │                │
        └───────────────┼────────────────┘
                        ↓
                 ER-to-Table Mapping
                        │
                        ↓
               RELATIONAL SCHEMA
                        │
                        ↓
                      DBMS
                        │
             ┌──────────┴──────────┐
             │                     │
       Query Processor       Storage Manager
             │                     │
             └──────────┬──────────┘
                        ↓
                   DATABASE STORAGE
```

This is the conceptual backbone of the unit. The source material from Elmasri & Navathe places the same progression across database architecture, ER modeling, EER modeling, and ER/EER-to-relational mapping, while NPTEL follows database architecture → ER model → keys → ER-to-relational conversion. ([Miami University Bookstore](https://campusstore.miamioh.edu/fundamentals-database-systems-6th-elmasri/bk/9780321369574 "Fundamentals of Database Systems"))

---

## 95 📝 Key Takeaways

```text
1. Database = organized related data.
2. DBMS = software that manages the database.
3. Database system = database + DBMS + users/applications/environment.
4. File systems suffer from redundancy, inconsistency, isolation and weaker centralized control.
5. Schema = structure; instance = current data.
6. Three-schema architecture = External, Conceptual, Internal.
7. Physical data independence concerns storage-level changes.
8. Logical data independence concerns conceptual-level changes.
9. DDL defines structure.
10. DML manipulates/retrieves data.
11. ER model is used for conceptual database design.
12. Entity = identifiable real-world object.
13. Attribute = property of entity.
14. Relationship = association among entities.
15. Cardinality = 1:1, 1:N, M:N.
16. Participation = total or partial.
17. Super key = any unique attribute set.
18. Candidate key = minimal super key.
19. Primary key = selected candidate key.
20. Weak entity depends on an owner entity for identification.
21. Generalization = specific → general.
22. Specialization = general → specific.
23. Aggregation models a relationship as a higher-level abstraction.
24. Degree = number of participating entity types.
25. ER model can be mapped to relational tables using systematic rules.
26. M:N relationships generally require separate relationship tables.
```

---

## 96 Revision Q:

#### Basic Concepts

**Q1. What is a database?**

A database is an organized collection of related data.

**Q2. What is DBMS?**

Software used to define, store, retrieve, manipulate and manage databases.

**Q3. Differentiate database and DBMS.**

Database stores data; DBMS manages that data.

**Q4. What problems exist in file-based systems?**

Redundancy, inconsistency, data isolation, difficult access, integrity, security, concurrency and recovery problems.

---

#### Architecture

**Q5. What is a database schema?**

The structural description of the database.

**Q6. What is a database instance?**

The actual data stored at a particular time.

**Q7. Explain the three-schema architecture.**

```text
External
   ↓
Conceptual
   ↓
Internal
```

**Q8. What is physical data independence?**

Ability to change internal storage without unnecessarily changing the conceptual schema.

**Q9. What is logical data independence?**

Ability to change the conceptual schema without unnecessarily changing external schemas.

---

#### Database Languages

**Q10. What is DDL?**

Data Definition Language used to define database structures.

**Q11. What is DML?**

Data Manipulation Language used to retrieve and manipulate stored data.

**Q12. What are database interfaces?**

Mechanisms such as command-line, forms, menus, GUI, natural-language and application interfaces through which users communicate with a DBMS.

---

#### ER Model

**Q13. What is an entity?**

A distinguishable real-world object or concept.

**Q14. What is an entity type?**

A description of a class of similar entities.

**Q15. What is an entity set?**

A collection of entities of an entity type.

**Q16. What is an attribute?**

A property describing an entity.

**Q17. What is a relationship?**

An association among entities.

**Q18. What is a relationship degree?**

The number of entity types participating in the relationship.

---

#### Constraints and Keys

**Q19. What is cardinality?**

It specifies how many entity instances can be associated.

**Q20. What is participation?**

It specifies whether participation is mandatory or optional.

**Q21. What is a super key?**

Any attribute set that uniquely identifies an entity.

**Q22. What is a candidate key?**

A minimal super key.

**Q23. What is a primary key?**

The selected candidate key.

---

#### EER

**Q24. What is generalization?**

Combining lower-level entity types into a higher-level superclass.

**Q25. What is specialization?**

Dividing a superclass into more specific subclasses.

**Q26. What is inheritance?**

Subclasses receive applicable attributes/relationships of their superclass.

**Q27. What is aggregation?**

Treating a relationship and participating entities as a higher-level abstraction so it can participate in another relationship.

**Q28. What is EER?**

An extension of ER that adds richer concepts such as specialization, generalization, inheritance and categories.

---

#### ER to Relational

**Q29. How is a strong entity converted into a relation?**

Create a table containing its simple attributes and choose its key as primary key.

**Q30. How is a 1:N relationship mapped?**

Place the primary key of the 1-side as a foreign key in the N-side.

**Q31. How is an M:N relationship mapped?**

Create a separate relation containing the keys of the participating entities and any relationship attributes.

**Q32. How is a weak entity mapped?**

Create a relation containing the owner's key plus the weak entity's partial key and other attributes.

---

## 97 Exam Priority Map

For this particular unit, the concepts that deserve the most attention are:

```text
                    UNIT I
                      │
          ┌───────────┴───────────┐
          │                       │
      ARCHITECTURE              ER/EER
          │                       │
   ┌──────┼──────┐       ┌────────┼─────────┐
   │      │      │       │        │         │
Schema  3-Level Data   ER       Keys    Constraints
Instance Arch. Indep.  Model
   │      │      │       │        │         │
   │      │      │       │        │         │
   └──────┴──────┘       ├── Generalization
                         ├── Aggregation
                         ├── EER
                         ├── ER → Tables
                         └── Higher Degree
```

For written exams, **3-schema architecture + data independence + ER notation + mapping constraints + keys + generalization/specialization + aggregation + ER-to-table mapping + higher-degree relationships** form the conceptual core. This aligns closely with the topic structure in the standard textbooks and the NPTEL database sequence. ([Miami University Bookstore](https://campusstore.miamioh.edu/fundamentals-database-systems-6th-elmasri/bk/9780321369574 "Fundamentals of Database Systems"))

#### Research sources used

- The exact TCS 402 syllabus wording and topic sequence: ([CiteSeerX](https://citeseerx.ist.psu.edu/document?doi=a9b43865ff1de604e32167305afc79374a775d4c&repid=rep1&type=pdf&utm_source=chatgpt.com "U.P.TECHNICAL UNIVERSITY, LUCKNOW"))
    
- Elmasri & Navathe, _Fundamentals of Database Systems_, chapters covering database architecture, ER, EER, and ER/EER-to-relational mapping: ([Miami University Bookstore](https://campusstore.miamioh.edu/fundamentals-database-systems-6th-elmasri/bk/9780321369574 "Fundamentals of Database Systems"))
    
- NPTEL IIT Madras, _Introduction to Database Systems_, covering architecture, ER model, entities, relationships, weak entities, keys and ER-to-relational conversion:
    
- Ramakrishnan & Gehrke ER material covering conceptual design, entities, relationships, key constraints, participation, weak entities, ISA hierarchies, aggregation, and binary/ternary modeling:
    
- Stanford/MIT material on DBMS architecture, data independence and query-processing structure: ([DB Book](https://www.db-book.com/Previous-editions/db5/slide-dir/ch1.pdf?utm_source=chatgpt.com "Chapter 1:  Introduction"))

---

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS - Fundamentals|DBMS Fundamentals]]
- [[DBMS U02 - Relational Model and SQL|DBMS Unit 2 - Relational Data Model & Relational Languages]]
- [[DBMS - Structured Query Language|Structured Query Language (SQL)]]
- [[DBMS U03 - Normalization|DBMS Unit 3 - Normalization]]
