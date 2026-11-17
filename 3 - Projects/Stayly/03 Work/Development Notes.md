---
type: note
project: Stayly - Airbnb Clone
status: active
---

# Stayly Development Notes

Active sprint notes, feature implementation progress, and engineering logs.

## Sprint Progress & Implementation Details

- **Modular Routers**: Configured isolated Express router instances for `/listings` and `/reviews` in `routes/`.
- **Centralized Error Handling**: Implemented higher-order utility `wrapAsync(fn)` to capture promise rejections and pass them to standard Express 4-argument error middleware.
- **Reusable Partials**: Constructed reusable EJS layout templates including `includes/navbar.ejs`, `includes/footer.ejs`, and `includes/flash.ejs`.
- **Review Association**: Bound review submission forms to parent listing IDs with automated redirect back to the listing detail view.

## Active Implementation Tasks

- [ ] Implement session persistence store with `connect-mongo`
- [ ] Configure Passport.js local strategy authentication for user registration and login
- [ ] Add Mapbox GL JS frontend client scripts to listing show view
