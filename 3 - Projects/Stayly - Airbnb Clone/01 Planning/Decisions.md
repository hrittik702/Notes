---
type: decision
project: Stayly - Airbnb Clone
status: accepted
---

# Architectural & Methodological Decisions

Authoritative record of architectural choices and technical designs for Stayly.

## ADR-01: Denormalized Review References with Mongoose Cascade Deletion
- **Decision**: Store review ObjectId references within each Listing document, and attach a post("findOneAndDelete") Mongoose middleware hook on the Listing schema.
- **Reason**: When a listing is deleted, all associated reviews must be cleanly purged from the Review collection to prevent database bloat and orphan references.
- **Status**: [VERIFIED] / Implemented.

## ADR-02: Asynchronous Error Handling via wrapAsync Higher-Order Wrapper
- **Decision**: Wrap all async controller functions in an error-catching utility (wrapAsync) that automatically routes caught rejections to Express next(err).
- **Reason**: Eliminates redundant try-catch blocks across controller endpoints, enforcing centralized error management.
- **Status**: [VERIFIED] / Implemented.

## ADR-03: Two-Tier Form and Server Validation
- **Decision**: Combine HTML5 client-side validation (needs-validation Bootstrap classes) with server-side validation middleware.
- **Reason**: Guarantees zero malformed or malicious payload injections at the database trust boundary while maintaining responsive UI feedback.
- **Status**: [ACCEPTED] / Active.
