---
type: knowledge
domain: databases
status: active
---

# MongoDB & Document Model

## Definition / Purpose

MongoDB is a document-oriented NoSQL database that stores data in flexible, schema-free JSON-like BSON (Binary JSON) documents, optimizing for high write throughput and horizontal sharding.

## Core Concepts

- **Document vs Table**: Collections hold BSON documents rather than fixed-column relational rows.
- **Embedding vs Referencing**:
  - *Embedding*: Denormalizes child entities directly inside parent document (fast atomic reads, limited by 16MB document cap).
  - *Referencing*: Stores ObjectId references across documents (normalized, requires multi-query lookups or `$lookup` aggregation).
- **Aggregation Pipeline**: Multi-stage data transformation framework (`$match`, `$group`, `$project`, `$unwind`).

## Practical Use

Rapid application prototyping, content management systems, user profiles, and operational telemetry.

## Related Concepts

- [[Mongoose ODM|Mongoose ODM]]
- [[DBMS U01 - Foundations and ER Modeling#1. Database systems and file processing|DBMS Fundamentals]]
- [[Stayly - Airbnb Clone|Stayly]]
