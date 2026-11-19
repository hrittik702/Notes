---
type: knowledge
domain: web-development
status: active
---

# EJS Templating

## Definition / Purpose

Embedded JavaScript (EJS) is a simple templating language that generates dynamic HTML markup with plain JavaScript syntax executed on the server.

## Core Concepts

- **Tags Syntax**:
  - `<% code %>`: Executes JavaScript control-flow without rendering output.
  - `<%= expression %>`: Escapes HTML and renders output string.
  - `<%- expression %>`: Renders raw, unescaped HTML string.
  - `<%# comment %>`: Template comment.
- **Partials & Layouts**: Reusable component includes (`<%- include("partials/header") %>`) to maintain DRY views.

## Practical Use

Server-side rendered web applications, administrative dashboards, and prototyping without complex frontend build systems.

## Related Concepts

- [[HTML & DOM|HTML & DOM]]
- [[Express Architecture|Express Architecture]]
