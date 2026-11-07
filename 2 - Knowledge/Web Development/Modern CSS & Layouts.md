---
type: knowledge
domain: web-development
status: active
---

# Modern CSS & Layouts

## Definition / Purpose

Cascading Style Sheets (CSS) governs the visual styling, spatial layout, typography, and responsive presentation of web documents across screen media and print formats.

## Core Concepts

- **CSS Box Model**: Content $\rightarrow$ Padding $\rightarrow$ Border $\rightarrow$ Margin. Configured globally with `box-sizing: border-box`.
- **Flexbox (1D Layout)**: Distribution of space and alignment along a single main axis and cross axis (`justify-content`, `align-items`).
- **CSS Grid (2D Layout)**: Explicit rows and columns grid definition (`grid-template-columns`, `grid-template-rows`, `fr` units).
- **Print Media (`@media print`)**: Specialized rules controlling paper dimensions, margins, multi-column text flows, table page splitting, and hiding screen chrome.

## Examples

```css
.container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
}
```

## Practical Use

Responsive UI design, cross-device dashboards, and print export stylesheets like `obsidian-pdf-master.css`.

## Related Concepts

- [[HTML & DOM|HTML & DOM]]
- [[Web Development MOC|Web Development MOC]]
