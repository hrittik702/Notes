---
type: knowledge
domain: databases
status: active
---

# Mongoose ODM

## Definition / Purpose

Mongoose is an Object Data Modeling (ODM) library for MongoDB and Node.js that provides rigorous schema validation, type casting, middleware hooks, and business logic encapsulation.

## Core Concepts

- **Schemas & Models**: Schemas define document fields, data types, required constraints, and default values; Models compile schemas into database access interfaces.
- **Middleware Hooks (Pre & Post)**: Intercept document operations (e.g., hashing passwords `pre(save)`, cascade deletions `post(findOneAndDelete)`).
- **Population**: Automatically substitutes specified document paths with actual documents from other collections via reference IDs.

## Examples

```javascript
const mongoose = require("mongoose");

const listingSchema = new mongoose.Schema({
  title: { type: String, required: true },
  price: { type: Number, required: true, min: 0 },
  owner: { type: mongoose.Schema.Types.ObjectId, ref: "User" },
  createdAt: { type: Date, default: Date.now }
});

const Listing = mongoose.model("Listing", listingSchema);
```

## Practical Use

Backend database abstraction for full-stack Node.js projects like [[Stayly - Airbnb Clone|Stayly]].

## Related Concepts

- [[MongoDB & Document Model|MongoDB & Document Model]]
- [[Express Architecture|Express Architecture]]
