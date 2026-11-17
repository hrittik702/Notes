---
type: milestone
project: Stayly - Airbnb Clone
status: active
---

# Roadmap & Milestones

Strategic milestones and execution timeline for the Stayly platform.

## Milestones

### Phase 1: Core MVC & Listing CRUD (Completed)
- [x] Listing model definition with schema validation
- [x] RESTful routes for listing creation, display, editing, and deletion
- [x] Standardized EJS partial layouts (navbar, footer, flash alerts)

### Phase 2: User Reviews & Authentication (Active)
- [x] Review schema association to listings via ObjectId references
- [x] Cascade deletion hooks in Mongoose for orphaned reviews
- [ ] User authentication and session persistence via connect-mongo
- [ ] Role-based authorization for listing edits and review deletion

### Phase 3: Geospatial & Production Hardening (Upcoming)
- [ ] Mapbox Geocoding API integration for listing coordinates
- [ ] Interactive forward/reverse geocoded map renders on listing show pages
- [ ] Cloudinary CDN integration for multi-image uploads
- [ ] Production deployment and environment configuration
