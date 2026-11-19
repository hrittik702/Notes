---
type: knowledge
domain: web-development
status: active
---

# Express Architecture

## Definition / Purpose

Express is a minimal, unopinionated web framework for Node.js that provides a robust layer of HTTP utility methods, routing primitives, and middleware pipeline orchestration.

## Core Concepts

- **Middleware Pipeline**: Functions that receive `(req, res, next)`. Middleware can execute code, modify `req`/`res`, terminate requests, or pass control down the stack via `next()`.
- **Router Modularization**: Sub-routers (`express.Router()`) decouple feature endpoints (e.g., `/api/listings`, `/api/users`).
- **Error-Handling Middleware**: Defined with 4 arguments `(err, req, res, next)` to capture uncaught rejections and standard errors.

## Examples

```javascript
const express = require("express");
const app = express();

app.use(express.json());

app.use("/api/v1/auth", authRouter);

app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(err.status || 500).json({ error: err.message });
});
```

## Practical Use

Web backends for applications like [[Stayly - Airbnb Clone|Stayly]].

## Related Concepts

- [[REST API Design|REST API Design]]
- [[Node.js Runtime|Node.js Runtime]]
- [[Mongoose ODM|Mongoose ODM]]
