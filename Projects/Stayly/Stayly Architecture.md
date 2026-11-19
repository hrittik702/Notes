---
type: note
project: Stayly - Airbnb Clone
status: active
---

# Stayly Architecture

Comprehensive technical architecture for the Stayly rental marketplace platform.

## System Architecture

Stayly implements a clean Model-View-Controller (MVC) server-side rendered architecture:

```
Browser Client <─── HTTP / REST ───> Express Router <─── Controllers ───> Mongoose ODM <───> MongoDB
                                           │
                                           └─── Views (EJS Engine + Partials)
```

## Technology Stack & Global References

- **Backend Runtime**: [[Node.js Runtime|Node.js]] event loop and non-blocking I/O.
- **Routing & Middleware Pipeline**: [[Express Architecture|Express]] modular routers (`/listings`, `/reviews`) and error middleware.
- **Data Layer**: [[MongoDB & Document Model|MongoDB]] document database orchestrated with [[Mongoose ODM|Mongoose ODM]].
- **View Engine**: [[EJS Templating|EJS]] layouts with reusable UI partials.
- **API Contracts**: [[REST API Design|RESTful HTTP interface]] for resource manipulation.

## Core Data Schemas

### Listing Schema
- `title`: String (required)
- `description`: String
- `image`: URL string with fallback defaults
- `price`: Number (non-negative)
- `location`: String (city / area)
- `country`: String
- `reviews`: Array of `[Schema.Types.ObjectId]`, referencing `Review`
- `owner`: `Schema.Types.ObjectId`, referencing `User`

### Review Schema
- `comment`: String (required)
- `rating`: Number (1–5 scale)
- `createdAt`: Date (default: `Date.now`)
- `author`: `Schema.Types.ObjectId`, referencing `User`
