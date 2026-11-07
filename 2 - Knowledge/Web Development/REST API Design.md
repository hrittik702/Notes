---
type: knowledge
domain: web-development
status: active
---

# REST API Design

## Definition / Purpose

Representational State Transfer (REST) is an architectural style for networked systems relying on stateless communication, uniform resource identifiers (URIs), standard HTTP methods, and hypermedia representation.

## Core Concepts

- **HTTP Verbs & Idempotence**:
  - `GET`: Read resource (Safe, Idempotent).
  - `POST`: Create subordinate resource (Unsafe, Non-idempotent).
  - `PUT`: Complete resource replacement (Unsafe, Idempotent).
  - `PATCH`: Partial resource modification (Unsafe, Non-idempotent).
  - `DELETE`: Remove resource (Unsafe, Idempotent).
- **Status Codes**: 2xx (Success), 3xx (Redirection), 4xx (Client Errors), 5xx (Server Errors).
- **Statelessness**: Every request contains all context and credentials required for processing without server session state.

## Practical Use

Standard protocol for web microservices, mobile backends, and public web APIs.

## Related Concepts

- [[Express Architecture|Express Architecture]]
- [[Node.js Runtime|Node.js Runtime]]
