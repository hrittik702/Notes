---
type: finding
project: Stayly - Airbnb Clone
status: current
---

# Feature Verification & Test Results

Verification status and empirical testing matrix for Stayly application features.

## Feature Testing Matrix

| Feature Area | Test Scenario | Expected Result | Status |
| :--- | :--- | :--- | :--- |
| **Listing CRUD** | Create listing with valid attributes | Listing persists to MongoDB and redirects to show page | `Passed` |
| **Listing Validation** | Submit listing with negative price | Server rejects with 400 Bad Request error banner | `Passed` |
| **Review Creation** | Add rating and text to existing listing | Review appended to Listing `reviews` array | `Passed` |
| **Cascade Delete** | Delete listing with active reviews | Listing removed and all linked reviews purged from DB | `Passed` |
| **Error Handling** | Request invalid `/listings/:id` ObjectId | Custom error handler renders descriptive 404 page | `Passed` |
| **Session Persistence** | User session survival across server restarts | Session retained in MongoStore | `Pending` |
