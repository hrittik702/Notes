# 27. JavaScript (Part 9) — DOM

## 1. What is DOM?

- **DOM** stands for **Document Object Model**.
- When a browser loads an HTML page, it creates a **tree-like representation** of the HTML document.
- This representation is called the **DOM**.
- JavaScript can use the DOM to:
    - Select HTML elements.
    - Change content.
    - Change styles.
    - Change attributes.
    - Add elements.
    - Remove elements.
    - Respond to user interactions.

### Example HTML

```
<body>
  <h1>Hello</h1>
  <p>Welcome to my website</p>
</body>
```

The browser represents it roughly like:

```
Document
   |
  html
   |
  body
  /  \
h1    p
```

JavaScript can access these elements through the DOM.

```
let heading = document.querySelector("h1");

heading.textContent = "Hello Hrittik!";
```

The HTML displayed in the browser changes without manually editing the HTML file.

### Important

- **HTML** defines the structure.
- **CSS** defines the appearance.
- **JavaScript + DOM** allows us to dynamically manipulate the page.

**Revision Q:** What is DOM, and why is it important for JavaScript?

---

## 2. Selecting an Element by ID

- An HTML element can have an `id` attribute.
- JavaScript can select that element using `document.getElementById()`.

### HTML

```
<h1 id="title">Hello World</h1>
```

### JavaScript

```
let heading = document.getElementById("title");

console.log(heading);
```

- `getElementById()` returns the element whose `id` matches the given string.

### Changing Content

```
let heading = document.getElementById("title");

heading.textContent = "Hello Hrittik!";
```

HTML displayed on the page becomes:

```
<h1 id="title">Hello Hrittik!</h1>
```

### Important

- An `id` should generally be **unique** within a page.

**Revision Q:** Which method is used to select an element using its `id`?

---

## 3. Selecting Elements by Class Name

- Multiple HTML elements can have the same class.
- `document.getElementsByClassName()` selects elements having a particular class.

### HTML

```
<p class="text">First paragraph</p>
<p class="text">Second paragraph</p>
<p class="text">Third paragraph</p>
```

### JavaScript

```
let paragraphs = document.getElementsByClassName("text");

console.log(paragraphs);
```

- The result is an **HTMLCollection**.
- It can contain multiple elements.

### Accessing an Individual Element

```
let paragraphs = document.getElementsByClassName("text");

console.log(paragraphs[0]);
console.log(paragraphs[1]);
```

### Changing Multiple Elements

```
let paragraphs = document.getElementsByClassName("text");

for (let paragraph of paragraphs) {
  paragraph.style.color = "red";
}
```

- Since multiple elements can be returned, we can loop through them.

**Revision Q:** What does `getElementsByClassName()` return when multiple elements have the same class?

---

## 4. Selecting Elements by Tag Name

- `document.getElementsByTagName()` selects elements using their HTML tag name.

### HTML

```
<p>First</p>
<p>Second</p>
<p>Third</p>
```

### JavaScript

```
let paragraphs = document.getElementsByTagName("p");

console.log(paragraphs);
```

- All `<p>` elements are selected.

### Accessing an Element

```
console.log(paragraphs[0]);
```

### Looping Through Elements

```
let paragraphs = document.getElementsByTagName("p");

for (let paragraph of paragraphs) {
  paragraph.style.color = "blue";
}
```

You can select different tags:

```
document.getElementsByTagName("h1");
document.getElementsByTagName("div");
document.getElementsByTagName("button");
```

**Revision Q:** Which method is used to select elements based on their HTML tag name?

---

## 5. Query Selectors

- `querySelector()` allows us to select an element using a **CSS selector**.
- It returns the **first matching element**.

### Selecting by Tag

```
let heading = document.querySelector("h1");
```

### Selecting by ID

```
let heading = document.querySelector("#title");
```

### Selecting by Class

```
let paragraph = document.querySelector(".text");
```

### Selecting Nested Elements

```
<div class="container">
  <p>Hello</p>
</div>
```

```
let paragraph = document.querySelector(".container p");
```

- `querySelector()` returns only the **first matching element**.

### `querySelectorAll()`

- `querySelectorAll()` returns **all matching elements**.

```
let paragraphs = document.querySelectorAll(".text");

console.log(paragraphs);
```

- The result is a **NodeList**.

### Difference

```
document.querySelector(".text");
```

- First matching element.

```
document.querySelectorAll(".text");
```

- All matching elements.

**Revision Q:** What is the difference between `querySelector()` and `querySelectorAll()`?

---

## 6. Setting Content in Elements

JavaScript provides different properties for changing the content of an HTML element.

### `textContent`

- `textContent` gets or sets the **text inside an element**.
- HTML tags provided through `textContent` are treated as plain text.

```
<h1 id="title">Hello</h1>
```

```
let heading = document.querySelector("#title");

heading.textContent = "Hello Hrittik!";
```

### Using HTML with `innerHTML`

- `innerHTML` gets or sets the HTML inside an element.

```
let container = document.querySelector("#container");

container.innerHTML = "<h2>Hello Hrittik!</h2>";
```

The browser interprets `<h2>` as an HTML element.

### `innerText`

- `innerText` represents the rendered text of an element.
- It is affected by CSS and visibility.

```
let heading = document.querySelector("h1");

console.log(heading.innerText);
```

### `textContent` vs `innerHTML`

```
element.textContent = "<b>Hello</b>";
```

Displays:

```
<b>Hello</b>
```

Whereas:

```
element.innerHTML = "<b>Hello</b>";
```

Displays:

**Hello**

because the browser interprets `<b>` as HTML.

### Important

- Use `textContent` when you want to insert **text**.
- Use `innerHTML` when you intentionally need to insert **HTML**.
- Avoid inserting untrusted user input with `innerHTML`, because it can create **XSS security problems**.

**Revision Q:** What is the difference between `textContent` and `innerHTML`?

---

## 7. Manipulating Attributes

- HTML elements contain **attributes** such as:
    - `id`
    - `class`
    - `src`
    - `href`
    - `alt`
    - `title`
- JavaScript can read, change, add, and remove attributes.

### `getAttribute()`

- Gets the value of an attribute.

```
<img id="photo" src="old.jpg">
```

```
let image = document.querySelector("#photo");

console.log(image.getAttribute("src"));
// old.jpg
```

### `setAttribute()`

- Sets or changes an attribute.

```
image.setAttribute("src", "new.jpg");
```

Now the image source is:

```
<img id="photo" src="new.jpg">
```

### Checking an Attribute

```
let image = document.querySelector("#photo");

console.log(image.hasAttribute("src"));
// true
```

### Removing an Attribute

```
image.removeAttribute("src");
```

### Example with Link

```
<a id="link" href="https://example.com">Visit</a>
```

```
let link = document.querySelector("#link");

link.setAttribute("href", "https://google.com");
```

**Revision Q:** Which methods are used to get, set, check, and remove an HTML attribute?

---

## 8. Manipulating Style

- JavaScript can directly modify an element's CSS using the `style` property.

### Changing Color

```
let heading = document.querySelector("h1");

heading.style.color = "blue";
```

### Changing Background

```
heading.style.backgroundColor = "yellow";
```

### Changing Multiple Properties

```
heading.style.color = "white";
heading.style.backgroundColor = "black";
heading.style.fontSize = "30px";
```

### CSS Property Naming

- CSS uses names such as:

```
background-color
font-size
margin-top
```

- JavaScript's `style` property uses **camelCase**:

```
element.style.backgroundColor = "red";
element.style.fontSize = "20px";
element.style.marginTop = "10px";
```

### Example

```
let box = document.querySelector(".box");

box.style.width = "200px";
box.style.height = "100px";
box.style.backgroundColor = "orange";
box.style.borderRadius = "10px";
```

### Important

- Inline style manipulation is useful for dynamic changes.
- For larger styling changes, using CSS classes with `classList` is usually cleaner.

**Revision Q:** How do you change an element's CSS properties using JavaScript?

---

## 9. `classList` Property

- `classList` provides methods for manipulating an element's CSS classes.
- It is generally cleaner than repeatedly modifying the `class` attribute manually.

### HTML

```
<div id="box" class="box">Hello</div>
```

### `add()`

- Adds a class.

```
let box = document.querySelector("#box");

box.classList.add("active");
```

Result:

```
<div id="box" class="box active">Hello</div>
```

### `remove()`

- Removes a class.

```
box.classList.remove("active");
```

### `toggle()`

- Adds the class if it doesn't exist.
- Removes the class if it already exists.

```
box.classList.toggle("active");
```

This is extremely useful for things like:

- Dark mode.
- Menus.
- Buttons.
- Modals.
- Dropdowns.

### `contains()`

- Checks whether an element has a particular class.

```
console.log(box.classList.contains("active"));
// true or false
```

### `replace()`

- Replaces one class with another.

```
box.classList.replace("box", "container");
```

### Example

```
<button id="btn">Toggle</button>
<div id="box" class="box">Hello</div>
```

```
.active {
  background-color: black;
  color: white;
}
```

```
let button = document.querySelector("#btn");
let box = document.querySelector("#box");

button.addEventListener("click", () => {
  box.classList.toggle("active");
});
```

Every click toggles the `active` class.

**Revision Q:** What is the purpose of `classList.toggle()`?

---

## 10. Navigation on the Page

- DOM navigation allows us to move between related elements in the DOM tree.
- An element can access:
    - Parent element.
    - Child elements.
    - Sibling elements.

### `parentElement`

- Returns the parent element.

```
<div>
  <p id="text">Hello</p>
</div>
```

```
let paragraph = document.querySelector("#text");

console.log(paragraph.parentElement);
```

### `children`

- Returns the child elements of an element.

```
let container = document.querySelector("#container");

console.log(container.children);
```

### `firstElementChild`

- Returns the first child element.

```
console.log(container.firstElementChild);
```

### `lastElementChild`

- Returns the last child element.

```
console.log(container.lastElementChild);
```

### `nextElementSibling`

- Returns the next sibling element.

```
let first = document.querySelector("#first");

console.log(first.nextElementSibling);
```

### `previousElementSibling`

- Returns the previous sibling element.

```
let second = document.querySelector("#second");

console.log(second.previousElementSibling);
```

### Example DOM

```
<div id="container">
  <p id="one">One</p>
  <p id="two">Two</p>
  <p id="three">Three</p>
</div>
```

```
let second = document.querySelector("#two");

console.log(second.parentElement);
// div

console.log(second.previousElementSibling);
// #one

console.log(second.nextElementSibling);
// #three
```

**Revision Q:** How can you access the parent, first child, and next sibling of an element?

---

## 11. Adding Elements to the Page

- JavaScript can create completely new HTML elements and add them to the DOM.

### `createElement()`

- Creates a new HTML element.

```
let paragraph = document.createElement("p");

paragraph.textContent = "Hello from JavaScript!";
```

At this point, the element exists in memory but has **not yet been added to the page**.

### `append()`

- Adds an element to the end of another element.

```
let container = document.querySelector("#container");

container.append(paragraph);
```

Now the paragraph appears inside `container`.

### Complete Example

```
<div id="container"></div>
```

```
let paragraph = document.createElement("p");

paragraph.textContent = "This paragraph was created using JavaScript.";

let container = document.querySelector("#container");

container.append(paragraph);
```

Result:

```
<div id="container">
  <p>This paragraph was created using JavaScript.</p>
</div>
```

### Adding a Button

```
let button = document.createElement("button");

button.textContent = "Click Me";

document.body.append(button);
```

- A new button is created and added to the page.

### `prepend()`

- Adds an element to the **beginning**.

```
container.prepend(paragraph);
```

**Revision Q:** What is the purpose of `document.createElement()`?

---

## 12. Removing Elements from the Page

- JavaScript can remove elements from the DOM.

### `remove()`

- The simplest way to remove an element is to call its `remove()` method.

```
let paragraph = document.querySelector("p");

paragraph.remove();
```

- The selected paragraph is removed from the page.

### Removing a Child

You can also remove a child through its parent.

```
let container = document.querySelector("#container");
let paragraph = document.querySelector("p");

container.removeChild(paragraph);
```

### `remove()` vs `removeChild()`

```
paragraph.remove();
```

- The element removes itself.

```
container.removeChild(paragraph);
```

- The parent removes its child.

### Example

```
<div id="container">
  <p id="text">Delete me</p>
</div>
```

```
let paragraph = document.querySelector("#text");

paragraph.remove();
```

After execution:

```
<div id="container"></div>
```

**Revision Q:** What is the difference between `remove()` and `removeChild()`?

---

## 📝 Key Takeaways

- **DOM = Document Object Model**.
- The browser creates a tree-like representation of the HTML document.
- JavaScript uses the DOM to dynamically interact with a webpage.
- `getElementById()` selects an element by its ID.
- `getElementsByClassName()` selects elements by class.
- `getElementsByTagName()` selects elements by tag name.
- `querySelector()` returns the **first matching element**.
- `querySelectorAll()` returns **all matching elements**.
- `textContent` changes or reads plain text.
- `innerHTML` changes or reads HTML content.
- `getAttribute()` reads an attribute.
- `setAttribute()` creates or changes an attribute.
- `hasAttribute()` checks whether an attribute exists.
- `removeAttribute()` removes an attribute.
- `element.style` allows direct CSS manipulation.
- `classList` provides methods such as `add()`, `remove()`, `toggle()`, `contains()`, and `replace()`.
- DOM navigation allows movement through **parents, children, and siblings**.
- `createElement()` creates a new DOM element.
- `append()` adds an element to the end of a parent.
- `prepend()` adds an element to the beginning of a parent.
- `remove()` removes an element from the DOM.
- `removeChild()` removes a child through its parent.
- DOM manipulation is the foundation for making static HTML pages **dynamic and interactive**.