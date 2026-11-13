---
type: knowledge
domain: web-development
status: active
tags:
  - web-development
---
## 1. Introduction to CSS

**CSS (Cascading Style Sheets):** A stylesheet language used to describe the presentation and layout of HTML documents.

**Basic syntax:**

```
selector {
    property: value;
}
```
### Types of CSS

1. **Inline CSS:** Applied directly inside an HTML element using `style`.

```css
<p style="color:red;">Hello</p>
```

2. **Internal CSS:** Written inside the `<style>` tag in HTML.

```css
<style>
    p { color: red; }
</style>
```

3. **External CSS:** Aseparate `.css` file and connected using `<link>`.

```css
<link rel="stylesheet" href="style.css">
```

## 2. CSS Properties

### A. Background Properties 
Used to control the background of an element.

|Property|Purpose|
|---|---|
|`background-color`|Sets background color|
|`background-image`|Sets background image|
|`background-repeat`|Repeats background image|
|`background-position`|Sets image position|
|`background-size`|Controls image size|
|`background-attachment`|Fixed or scrolling background|

```css
body {
    background-color: lightblue;
    background-image: url("bg.jpg");
    background-size: cover;
    background-repeat: no-repeat;
}
```

### B. Text Formatting Properties

| Property          | Purpose                           |
| ----------------- | --------------------------------- |
| `color`           | Text color                        |
| `text-align`      | Left, right, center, justify      |
| `text-decoration` | Underline, overline, line-through |
| `text-transform`  | Uppercase, lowercase, capitalize  |
| `text-indent`     | Indents first line                |
| `letter-spacing`  | Space between letters             |
| `word-spacing`    | Space between words               |
| `line-height`     | Space between lines               |

### C. Controlling Fonts

| Property       | Purpose          |
| -------------- | ---------------- |
| `font-family`  | Font type        |
| `font-size`    | Font size        |
| `font-style`   | Normal, italic   |
| `font-weight`  | Boldness of text |
| `font-variant` | Small caps, etc. |

```css
p {
    font-family: Arial;
    font-size: 18px;
    font-weight: bold;
    font-style: italic;
}
```

## 3. Block Elements and Objects

**Block elements:** Occupy the available width by default and start on a new line.

Examples: `<div>`, `<p>`, `<h1>`, `<section>`.

**Inline elements:** Occupy only the required space and generally remain on the same line.

Examples: `<span>`, `<a>`, `<strong>`.

**Inline-block:** ==Behaves like an inline element== but allows width and height.

```css
div { display: block; }
span { display: inline; }
button { display: inline-block; }
```

## 4. Working with Lists and Tables

### List Styling

| Property              | Purpose                   |
| --------------------- | ------------------------- |
| `list-style-type`     | Bullet or numbering style |
| `list-style-image`    | Image as list marker      |
| `list-style-position` | Inside or outside marker  |
| `list-style`          | Shorthand property        |

```css
ul {
    list-style-type: square;
    list-style-position: inside;
}
```

### Table Styling

Important properties:

- `border`: Adds borders.

- `border-collapse`: Combines adjacent borders.

- `border-spacing`: Sets space between cells.

- `padding`: Adds space inside cells.
 
- `text-align`: Aligns cell content. 

```css
table {
    width: 100%;
    border-collapse: collapse;
}

td, th {
    border: 1px solid black;
    padding: 10px;
}
```

## 5. CSS ID and Class

Used to select and style HTML elements.

**ID selector (**`#`**):** Used to identify a particular element. An ID should be unique within a page.

```css
#header {
    color: blue;
}
```

**Class selector (**`.`**):** Used to apply the same styling to multiple elements.

```css
.box {
    background: lightgray;
}
```

HTML:

```css
<h1 id="header">Welcome</h1>
<p class="box">First paragraph</p>
<p class="box">Second paragraph</p>
```

## 6. CSS Box Model

Every HTML element is represented as a rectangular box consisting of four parts.

1. Content: Actual text or image.
2. Padding: Space between content and border.
3. Border: Boundary around padding and content.
4. Margin: Space outside the border.

### Box Model Representation

```mermaid
flowchart TB
    subgraph M["MARGIN"]
        direction TB
        subgraph B["BORDER"]
            direction TB
            subgraph P["PADDING"]
                direction TB
                C["CONTENT"]
            end
        end
    end

    style M fill:#fef3c7,stroke:#d97706,stroke-width:3px,color:#78350f
    style B fill:#fed7aa,stroke:#ea580c,stroke-width:3px,color:#7c2d12
    style P fill:#dbeafe,stroke:#2563eb,stroke-width:3px,color:#1e3a8a
    style C fill:#bbf7d0,stroke:#16a34a,stroke-width:2px,color:#14532d
```

### A. Border Properties

- `border-width`: Thickness of border.

- `border-style`: Solid, dotted, dashed, double.

- `border-color`: Border color.

- `border-radius`: Rounded corners.

```css
div {
    border: 2px solid black;
    border-radius: 10px;
}
```

### B. Padding Properties

Space inside the border.

```css
div {
    padding: 20px;
    padding-top: 10px;
}
```

### C. Margin Properties

Space outside the border.

```css
div {
    margin: 20px;
    margin-top: 10px;
}
```

==**Important:** `box-sizing: border-box` includes padding and border within the declared width and height.==

## 7. Advanced CSS

### A. Grouping Selectors

Multiple selectors can share the same CSS rules using commas.

```css
h1, h2, p {
    color: blue;
}
```

### B. Dimension Properties

Control the dimensions of elements.

|Property|Purpose|
|---|---|
|`width`|Element width|
|`height`|Element height|
|`min-width`|Minimum width|
|`max-width`|Maximum width|
|`min-height`|Minimum height|
|`max-height`|Maximum height|

Units: `px`, `%`, `em`, `rem`, `vw`, `vh`.

### C. Display Property

Controls how an element is displayed.

|Value|Meaning|
|---|---|
|`block`|Starts on new line|
|`inline`|Takes required width|
|`inline-block`|Inline with width and height|
|`none`|Hides element and removes its layout space|
|`flex`|Creates flexible layout|
|`grid`|Creates grid layout|

### D. Positioning

Controls the placement of elements.

|Value|Meaning|
|---|---|
|`static`|Default positioning|
|`relative`|Positioned relative to its normal position|
|`absolute`|Positioned relative to nearest positioned ancestor|
|`fixed`|Positioned relative to viewport|
|`sticky`|Switches between relative and fixed behavior while scrolling|

```css
.box {
    position: absolute;
    top: 20px;
    left: 30px;
}
```

### E. Floating

The `float` property moves an element to the left or right, allowing surrounding content to flow around it.

```css
img {
    float: left;
    margin-right: 10px;
}
```

Values: `left`, `right`, `none`.

`clear` prevents elements from wrapping around floated elements.

### F. Alignment

Used to align elements and content.

- `text-align`: Aligns inline content/text horizontally.

- `margin: auto`: Commonly centers a fixed-width block horizontally.

- `vertical-align`: Aligns inline or table-cell content vertically.

- Flexbox: Uses `justify-content` and `align-items`.

- Grid: Uses alignment properties such as `place-items`.


### G. Pseudo-classes

Used to define the special state of an element.

|Pseudo-class|Purpose|
|---|---|
|`:hover`|Mouse over element|
|`:active`|Element being activated|
|`:focus`|Element receives focus|
|`:visited`|Visited link|
|`:first-child`|First child element|
|`:nth-child(n)`|Selects child based on position|

```css
a:hover {
    color: red;
}
```

### H. Navigation Bar

A navigation bar provides links to different pages or website sections.

Example:

```css
ul {
    list-style: none;
    display: flex;
    background: black;
}

li a {
    display: block;
    color: white;
    padding: 15px;
    text-decoration: none;
}

li a:hover {
    background: gray;
}
```

### I. Image Sprites

An image sprite is a single image containing multiple smaller images or icons.

CSS displays a particular portion using `background-position`.

**Advantages:**

- Reduces HTTP requests.
- Improves loading efficiency.
- Useful for icons and buttons.

### J. Attribute Selectors

Select HTML elements based on their attributes or attribute values.

|Selector|Meaning|
|---|---|
|`[type]`|Elements having type attribute|
|`[type="text"]`|Exact attribute value|
|`[href^="https"]`|Value starts with https|
|`[href$=".pdf"]`|Value ends with .pdf|
|`[class*="box"]`|Value contains box|

```css
input[type="text"] {
    border: 1px solid blue;
}
```

## 8. CSS Colors

CSS supports several ways to specify colors.

|Format|Example|
|---|---|
|Named color|`red`|
|HEX|`#FF0000`|
|RGB|`rgb(255, 0, 0)`|
|RGBA|`rgba(255, 0, 0, 0.5)`|
|HSL|`hsl(0, 100%, 50%)`|
|HSLA|`hsla(0, 100%, 50%, 0.5)`|

**RGBA / HSLA:** The last value represents alpha (transparency), generally from 0 to 1.

## 9. Creating Page Layout and Site Designs

CSS is used to organize webpage content into different sections.

Common layout sections:

1. Header: Top section containing logo/title.
2. Navigation: Links to different pages.
3. Sidebar: Additional information or navigation.
4. Main content: Primary webpage content.
5. Footer: Bottom section containing copyright/contact details.

### Common Layout Techniques

- **Normal flow:** Default arrangement of HTML elements.
- **Float:** Places elements on left or right.
- **Flexbox:** One-dimensional layout (row or column).

- **CSS Grid:** Two-dimensional layout (rows and columns).
    
- **Positioning:** Controls precise element placement.
    

### Basic Page Layout Using CSS

```
.container {
    display: grid;
    grid-template-columns: 1fr 3fr;
    gap: 20px;
}

header, footer {
    grid-column: 1 / -1;
}

header {
    background: lightblue;
    padding: 20px;
}

aside {
    background: lightgray;
    padding: 20px;
}

main {
    padding: 20px;
}

footer {
    background: black;
    color: white;
    padding: 15px;
}
```

### Responsive Web Design

Responsive design makes websites adapt to different screen sizes.

It commonly uses:

- Flexible layouts.
    
- Relative units.
    
- Flexible images.
    
- Media queries.
    

Example:

```
@media (max-width: 600px) {
    .container {
        grid-template-columns: 1fr;
    }
}
```

---

## Quick Revision: Important Differences

|Concepts|Main difference|
|---|---|
|ID vs Class|Unique identifier vs reusable selector|
|Margin vs Padding|Outside border vs inside border|
|Block vs Inline|New line vs same line|
|Relative vs Absolute|Relative to normal position vs positioned ancestor|
|Display none vs Visibility hidden|Removes layout space vs preserves layout space|
|Flexbox vs Grid|One-dimensional vs two-dimensional layout|
|CSS vs HTML|Presentation vs structure|

## Important Exam Topics

1. Explain the CSS Box Model with a diagram.
    
2. Explain the three types of CSS.
    
3. Differentiate between ID and Class selectors.
    
4. Explain CSS positioning and its types.
    
5. Explain CSS Display and Float properties.
    
6. Explain pseudo-classes with examples.
    
7. Explain CSS Navigation Bar and Image Sprites.
    
8. Explain CSS selectors, including attribute selectors.
    
9. Explain CSS color formats.
    
10. Explain how CSS is used to create webpage layouts and responsive designs.