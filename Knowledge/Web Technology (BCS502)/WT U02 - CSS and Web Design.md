---
type: unit
course: Web Technology
course_code: BCS502
unit: 2
priority: Normal
status: active
tags:
  - web-technology
  - bcs502
  - unit-2
aliases:
  - WT Unit II
  - BCS502 Unit II
---

# Unit II — CSS and Web Design

**Preparation priority: Normal (10% emphasis).** Because CSS fundamentals are already familiar, this unit stays concise while ensuring complete BCS502 syllabus coverage — including box-model arithmetic, legacy floats, image sprites and semantic page layout.

## Part A — CSS fundamentals

### 1. Introduction, syntax and ways to integrate CSS

**CSS (Cascading Style Sheets)** separates visual presentation from HTML structure by matching elements with **selectors** and applying `property: value;` **declarations**. In `p.note { color: navy; }`, `p.note` is the selector and `color: navy` is the declaration. Key advantages: centralized styling across pages, smaller HTML files, browser caching of external stylesheets, easier maintenance and responsive layouts.

| Method | How it is attached | Scope & typical use | Priority in normal cascade |
| --- | --- | --- | --- |
| **Inline CSS** | `<h1 style="color: navy">Title</h1>` | Single element; quick override/demo | Usually overrides author stylesheet rules for same property |
| **Internal CSS** | `<style>p { color: navy; }</style>` in `<head>` | Single HTML document | Same specificity rules as external |
| **External CSS** | `<link rel="stylesheet" href="site.css">` | Entire multi-page site (cacheable, preferred) | Same specificity rules; source order breaks ties |

**PYQ:** 2025–26, Q2(b) — 7 marks (define CSS, base-font rule, integration methods); 2025–26, Q4(b) — 7 marks (apply style rule to `<h1>` via `style` attribute).

### 2. Selectors, specificity and cascade basics

| Selector type | Example | Matches |
| --- | --- | --- |
| Element / type | `p` | Every `<p>` element |
| **ID selector** | `#notice` | The single unique element with `id="notice"` |
| **Class selector** | `.panel` | Every element carrying `class="panel"` (reusable) |
| Grouping | `h1, h2, h3` | Any element matching any listed selector |
| Attribute (presence) | `input[required]` | Inputs having the `required` attribute |
| Attribute (exact) | `input[type="email"]` | Inputs whose `type` equals `email` |
| Attribute (prefix / suffix / substring) | `[href^="https"]`, `[href$=".pdf"]`, `[class*="box"]` | Starts with / ends with / contains value |
| Pseudo-class | `a:hover`, `a:focus-visible`, `li:first-child` | Element state or structural position |
| Pseudo-element | `p::first-line`, `.panel::before` | Sub-part of an element or generated content box |

**ID vs Class:** Use `#id` once per page for a unique landmark/hook (higher specificity); use `.class` repeatedly across components for shared styling.

**Cascade and specificity order (simplified):**
1. **Origin & importance** (e.g., `!important` declarations override normal ones).
2. **Inline styles** beat normal author stylesheet selectors.
3. **Specificity tuple** `(IDs, classes/attributes/pseudo-classes, elements/pseudo-elements)` — compare left to right (e.g., `#nav .item` `(1,1,0)` beats `.nav .item a` `(0,2,1)`).
4. **Source order:** Last declared rule wins on a tie.

**PYQ:** 2024–25, Q1(d) — 2 marks (ID vs class). **PYQ:** 2025–26, Q1(c) — 2 marks (CSS attribute selectors).

---

## Part B — Styling properties

### 3. Backgrounds, text, fonts, colors, lists, tables and dimensions

| Category | Key properties | Concise example |
| --- | --- | --- |
| **Background** | `background-color`, `background-image`, `background-repeat`, `background-position`, `background-size`, `background-attachment` | `background: #f2f6fb url("banner.png") center / cover no-repeat;` |
| **Text format** | `color`, `text-align`, `text-decoration`, `text-transform`, `text-indent`, `letter-spacing`, `word-spacing`, `line-height` | `p { text-align: left; line-height: 1.5; }` |
| **Fonts** | `font-family` (with fallback), `font-size`, `font-style`, `font-weight`, `font-variant` | `body { font-family: system-ui, sans-serif; font-size: 2.5rem; }` |
| **Lists** | `list-style-type`, `list-style-image`, `list-style-position` | `ul { list-style-type: square; list-style-position: inside; }` |
| **Tables** | `border-collapse`, `border-spacing`, `padding`, `text-align`, `border` | `table { border-collapse: collapse; } th, td { padding: 4px 8px; }` |
| **Dimensions** | `width`, `height`, `min-width`, `max-width`, `min-height`, `max-height` | `img { max-width: 100%; height: auto; }` |

**Font sizing note (PYQ: 2025–26, Q2(b)).** To scale all page text to 2.5 times the browser/system base root font size: `html { font-size: 100%; } body { font-size: 2.5rem; }` (with a default 16 px root, `2.5rem = 40px`). **PYQ:** 2024–25, Q4(b) — 7 marks (font properties and significance).

**CSS Color formats:**

| Format | Example | Note |
| --- | --- | --- |
| Named | `navy` | Predefined CSS keywords |
| HEX | `#15345a` | 6-digit RGB (or 3-digit `#abc`, 8-digit with alpha) |
| RGB / RGBA | `rgb(21 52 90)`, `rgba(21, 52, 90, 0.5)` | Channels 0–255; alpha 0–1 |
| HSL / HSLA | `hsl(213 62% 22%)`, `hsla(213, 62%, 22%, 0.5)` | Hue (deg), saturation (%), lightness (%) |

**Common units:** `px` (CSS pixels), `%` (relative to containing block/parent), `em` (current/parent font size), `rem` (root `<html>` font size), `vw`/`vh` (viewport percentage).

**Block elements vs replaced objects.** Block elements (`div`, `p`, `h1`, `section`) start on a new line and fill available inline space by default. Inline elements (`span`, `a`, `strong`) flow inside lines. Replaced inline objects like `<img>` have intrinsic dimensions; apply `max-width: 100%; height: auto;` so they shrink gracefully inside narrow containers without distortion.

---

## Part C — CSS box model

### 4. Box-model layers and numerical calculation

Every HTML box consists of four concentric areas from inside out: **content** → **padding** (inner spacing) → **border** (`border-width`, `border-style`, `border-color`, `border-radius`) → **margin** (outer spacing). Note that adjoining vertical margins between block boxes can collapse into the larger margin; horizontal margins add normally.

```mermaid
flowchart TB
    accTitle: CSS box model layers
    accDescr: Margin surrounds the border, which encloses padding, which encloses the element content.
    subgraph M["Margin (outer transparent space)"]
        subgraph B["Border (width, style, color, radius)"]
            subgraph P["Padding (inner space)"]
                C["Content (text, image, children)"]
            end
        end
    end
```

**Worked numerical example.** Suppose `#notice` has:
- `width: 200px`
- `padding: 16px` (left = 16 px, right = 16 px → 32 px horizontal)
- `border: 2px solid` (left = 2 px, right = 2 px → 4 px horizontal)
- `margin: 8px` (left = 8 px, right = 8 px → 16 px horizontal)

| Calculation | `box-sizing: content-box` (default) | `box-sizing: border-box` |
| --- | --- | --- |
| Content width | `200px` (declared width) | `200 − 32 − 4 = 164px` |
| Visible border-box width (`getBoundingClientRect().width`) | `200 + 32 + 4 = 236px` | `200px` (declared width includes padding + border) |
| Total outer footprint (with left+right margins) | `236 + 16 = 252px` | `200 + 16 = 216px` |

*(Note: `margin` is never included inside `border-box` width.)* **PYQ:** 2024–25, Q1(c) — 2 marks (use of margin); 2024–25, Q2(b) — 7 marks (padding, margin and border). [MDN Box Model](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Box_model)

---

## Part D — Advanced CSS

### 5. Display, normal flow, positioning, float, clear and alignment

Key **`display`** values: `block` (new line, accepts dimensions), `inline` (flows in line, ignores width/height), `inline-block` (flows in line, accepts width/height), `none` (removed from layout and rendering — unlike `visibility: hidden`, which hides pixels while **preserving layout space**), plus modern layout modes `flex` (1D row/column) and `grid` (2D rows and columns).

```mermaid
flowchart TD
    accTitle: Normal document flow
    accDescr: Block elements stack vertically while inline elements flow horizontally within lines and wrap when needed.
    H["Block: heading (full width)"] --> P["Next block: paragraph"]
    P --> L["Inline line: text + link + span"]
    L --> W["Wraps to next line if narrow"]
    P --> F["Following block: footer"]
```

**CSS Positioning modes:**

```mermaid
flowchart TD
    accTitle: CSS positioning relationships
    accDescr: Static, relative and sticky stay in normal flow while absolute and fixed leave normal flow and anchor to a containing block or viewport.
    P["position property"] --> IN["In normal flow<br/>(reserves space)"]
    P --> OUT["Out of normal flow<br/>(space not reserved)"]
    IN --> S["static: default flow"]
    IN --> R["relative: offset from normal spot"]
    IN --> T["sticky: sticks inside scroll container"]
    OUT --> A["absolute: nearest positioned ancestor"]
    OUT --> F["fixed: usually viewport"]
```

| Value | Reserves flow space? | Reference box for `top`/`right`/`bottom`/`left` | Typical use |
| --- | --- | --- | --- |
| `static` | Yes | Offsets ignored (default) | Ordinary paragraphs |
| `relative` | Yes | Element's own normal position | Subtle offset or anchor for `absolute` child |
| `absolute` | No | Nearest non-`static` ancestor's padding box | Corner badge inside a card |
| `fixed` | No | Usually viewport *(transformed ancestors create a containing block)* | Persistent help button or top bar |
| `sticky` | Yes | Scrolls normally, then sticks at inset within its containing block | Section heading with `top: 0` |

**Floating and clearing.** `float: left` or `float: right` shifts a box to that side so inline content wraps around it. `clear: both` (or `left`/`right`) forces the next block below preceding floats. If a parent wraps only floated children and collapses in height, set `display: flow-root` on the parent (modern clearfix).

```mermaid
flowchart LR
    accTitle: Float and clear behaviour
    accDescr: Text lines wrap beside a left-floated image, and a cleared block drops below the float.
    I["Floated box<br/>float: left"] --> L["Inline text wraps<br/>on the right side"]
    L --> W["Text resumes full width<br/>after float ends"]
    I --> C["Next block with<br/>clear: both starts below"]
```

**Alignment summary:**
- `text-align: center` — aligns **inline** content inside a block (not the block itself).
- `margin-inline: auto` — centers a block that has a smaller `width`/`max-width`.
- `vertical-align` — aligns inline/inline-block boxes or table-cell content vertically.
- Flexbox (`justify-content`, `align-items`) and Grid (`place-items`) — modern alignment.

**Pseudo-classes vs pseudo-elements.** Pseudo-classes select element **states** or structure (`:hover`, `:active`, `:focus-visible`, `:visited`, `:first-child`, `:nth-child(n)`). Pseudo-elements target a **sub-part** or generate content (`::before`, `::after`, `::first-line`, `::first-letter`).

**PYQ:** 2024–25, Q4(a) — 7 marks (pseudo-classes and pseudo-elements). **PYQ:** 2025–26, Q1(d) — 2 marks (floating in CSS). [MDN position](https://developer.mozilla.org/en-US/docs/Web/CSS/position) · [MDN float](https://developer.mozilla.org/en-US/docs/Web/CSS/float)

### 6. Navigation bars and image sprites

**Navigation bar.** Wrap primary links inside `<nav aria-label="Primary"><ul><li><a>...</a></li></ul></nav>`, remove bullets (`list-style: none`), lay items horizontally (`display: flex; flex-wrap: wrap;`), and provide distinct `:hover` and keyboard `:focus-visible` states.

```mermaid
flowchart LR
    accTitle: Navigation bar structure
    accDescr: A nav landmark wraps an unordered list of list items containing interactive anchor links with hover and focus states.
    N["nav landmark"] --> U["ul (list-style: none, flex)"]
    U --> L1["li -> a (Schedule)"]
    U --> L2["li -> a (Labs)"]
    U --> L3["li -> a (Contact)"]
    L1 -.-> S["States: :hover, :focus-visible"]
```

**Image sprites.** A sprite sheet combines multiple icons into a single image file to reduce historical HTTP round-trips. Display one icon at a time by fixing the element's box size and shifting `background-position`:

```mermaid
flowchart LR
    accTitle: Image sprite working
    accDescr: A single 48 by 24 pixel sprite sheet holds two icons; shifting background-position reveals the chosen 24 by 24 icon through the viewport box.
    S["Single sprite.png (48 x 24 px)<br/>[Icon 1: x=0..24] [Icon 2: x=24..48]"] --> V1["Box 24x24, pos: 0 0<br/>shows Icon 1"]
    S --> V2["Box 24x24, pos: -24px 0<br/>shows Icon 2"]
```

```css
/* Illustrative sprite CSS (requires a 48x24 sprite.png asset) */
.icon { display: inline-block; width: 24px; height: 24px; background: url("sprite.png") no-repeat; }
.icon-home { background-position: 0 0; }
.icon-mail { background-position: -24px 0; }
```

Keep an accessible text label or `aria-label` on icon-only links.

### 7. Page layout and site designing

A standard semantic webpage layout uses `<header>`, `<nav>`, `<main>`, `<aside>` (sidebar) and `<footer>`. Historically, multi-column layouts floated `<main>` and `<aside>`; today, Flexbox and CSS Grid provide cleaner responsive layouts with `@media` breakpoints.

```mermaid
flowchart TD
    accTitle: Semantic page layout with sidebar
    accDescr: Header spans the top, followed by navigation bar, a two-column area with main content and sidebar, and footer across the bottom.
    H["Header: site title / logo"] --> N["Navigation bar: primary links"]
    N --> G["Two-column content row"]
    subgraph G["Content area (CSS Grid / stacks on mobile)"]
        direction LR
        M["Main content<br/>(unique page body)"]
        A["Sidebar / aside<br/>(quick links, notices)"]
    end
    G --> F["Footer: contact / copyright"]
```

**Complete verified page layout (`layout.html`).** Save and open in a browser. `#notice` demonstrates the `236px` `content-box` width; the layout includes header, nav, main content, sidebar and footer, and stacks to one column below `640px`.

```html
<!-- File: layout.html -->
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Workshop layout</title>
<style>
  body { margin: 0; color: #15345a; background-color: #f2f6fb; font-family: system-ui, sans-serif; }
  header, nav, main, aside, footer { padding: 0.75rem; }
  nav ul { display: flex; flex-wrap: wrap; gap: 1rem; padding: 0; list-style: none; }
  nav a:hover, nav a:focus-visible { text-decoration-thickness: 3px; }
  .layout { display: grid; grid-template-columns: 3fr 1fr; gap: 1rem; }
  aside { background-color: #e4edf8; }
  #notice { box-sizing: content-box; width: 200px; padding: 16px; border: 2px solid; margin: 8px; }
  .panel { background-color: white; }
  table { border-collapse: collapse; }
  th, td { border: 1px solid; padding: 4px 8px; text-align: left; }
  a[href="#schedule"] { font-weight: 700; }
  @media (max-width: 640px) { .layout { grid-template-columns: 1fr; } }
</style>
</head>
<body>
<header><h1 style="color: navy">Workshop</h1></header>
<nav aria-label="Primary"><ul><li><a href="#schedule">Schedule</a></li><li><a href="#contact">Contact</a></li></ul></nav>
<div class="layout">
  <main>
    <p id="notice" class="panel">Registration opens Monday.</p>
    <ul><li>Bring your ID card.</li></ul>
    <table id="schedule"><caption>Schedule</caption><tr><th scope="col">Day</th><th scope="col">Start</th></tr><tr><td>Mon</td><td>10:00</td></tr></table>
  </main>
  <aside><h2>Notices</h2><p>Lab closes at 17:00.</p></aside>
</div>
<footer id="contact">Workshop office</footer>
</body>
</html>
```

**Site design workflow:** List user tasks → sketch sitemap → wireframe desktop and mobile views → build consistent typography, color contrast and navigation → test keyboard accessibility, responsiveness and links.

**PYQ:** 2025–26, Q4(a) — 7 marks (design complete webpage layout with header, nav, main content and footer).

---

## Exam practice and revision

### Two-mark questions
1. Compare inline, internal and external CSS (one use case each).
2. State the difference between ID (`#`) and class (`.`) selectors.
3. Give two examples of CSS attribute selectors.
4. Explain the role of `margin`, `float` and `clear: both`.
5. Distinguish a pseudo-class from a pseudo-element.

### Seven-mark questions (with answer outlines)
1. **Explain the CSS box model with a diagram and numerical calculation.** (§4: diagram → 4 layers → `content-box` vs `border-box` arithmetic.)
2. **Compare the five CSS positioning modes.** (§5: flow diagram → table with reference boxes → examples.)
3. **Explain font properties, pseudo-classes/elements and base-relative sizing.** (§2–3: font table → `2.5rem` rule → state vs sub-part examples.)
4. **Design a semantic webpage layout with header, nav, main, sidebar and footer.** (§7: diagram → HTML + CSS grid + `@media` rule.)

### Verified PYQ quick set
- **2024–25:** Q1(c) margin properties (2m); Q1(d) ID vs class (2m); Q2(b) padding, margin and border (7m); Q4(a) pseudo-classes and pseudo-elements (7m); Q4(b) font properties (7m).
- **2025–26:** Q1(c) attribute selectors (2m); Q1(d) floating (2m); Q2(b) CSS + `2.5rem` rule + integration (7m); Q4(a) complete page layout (7m); Q4(b) inline `style` on `<h1>` (7m).

### Common misconceptions
- Including `margin` inside `box-sizing: border-box` width (only padding + border are included).
- Reusing the same `id` on multiple elements instead of a class.
- Expecting `text-align: center` to center a block element itself.
- Thinking `position: sticky` behaves identically to `fixed` everywhere (it stays in flow and requires a scrolling ancestor plus inset like `top: 0`).
- Confusing `display: none` (no space) with `visibility: hidden` (keeps space).

### Active recall
1. For `width: 300px; padding: 10px; border: 5px solid; margin: 20px;`, calculate visible border-box width under both `content-box` and `border-box`.
2. How does a sprite show the 3rd 32×32 icon placed horizontally in a 96×32 image?

> [!tip]- Check your answers
> 1. `content-box`: `300 + 20 + 10 = 330px` border-box width (`370px` with margins). `border-box`: `300px` border-box width (`270px` content, `340px` with margins).
> 2. Set box to `width: 32px; height: 32px;` and `background-position: -64px 0;` (shifted left by two 32 px icons).

### Compact revision summary
Selectors match elements; cascade/specificity chooses declarations. Box model = content + padding + border + margin (`border-box` keeps width predictable). Normal flow stacks blocks and wraps inline text. `static`/`relative`/`sticky` stay in flow; `absolute`/`fixed` leave flow. Floats wrap inline text (`clear: both` / `flow-root`). Sprites shift `background-position` over one sheet. Combine semantic HTML with CSS Grid/Flexbox and `@media` queries for responsive layouts.

[Official BCS502 syllabus, printed page 5](https://mimt.org/pdf/B.Tech.%20CS_CE%20and%20CSE%20Syllabus%20%203rd%20Year%202024-25.pdf#page=5)
