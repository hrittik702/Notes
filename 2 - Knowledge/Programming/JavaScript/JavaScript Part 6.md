### 1. What are Functions?

- Functions are reusable blocks of code.
- Defined using `function` keyword or expressions.
- Can be invoked multiple times with different inputs.

**Example:**

```js
function greet() {
  console.log("Hello!");
}
greet(); // Output: Hello!
```

**Revision Q:** Why are functions considered reusable?

### 2. Functions with Arguments

- Arguments allow passing data into functions.
- Parameters are placeholders; arguments are actual values.

**Example:**

```js
function add(a, b) {
  return a + b;
}
console.log(add(2, 3)); // Output: 5
```

**Revision Q:** What’s the difference between parameters and arguments?

### 3. The `return` Keyword
 
- `return` sends a value back from a function.
- Ends function execution immediately.

**Example:**

```js
function square(x) {
  return x * x;
}
let result = square(4); // result = 16
```

**Revision Q:** What happens if a function doesn’t use `return`?

### 4. Scope in JavaScript

- **Scope** defines where variables are accessible.

**Types:**

- **Global Scope**: Accessible everywhere.
- **Block Scope**: Variables declared with `let`/`const` inside `{}` are limited to that block.
- **Lexical Scope**: Inner functions can access variables from outer functions.

**Example (Block Scope):**
```js
{
  let x = 10;
  console.log(x); // 10
}
console.log(x); // Error: x is not defined
```

**Revision Q:** Why is `var` not block-scoped?

### 5. Function Expressions

- Functions can be stored in variables.
- Anonymous or named.

**Example:**

```js
const greet = function(name) {
  return "Hello " + name;
};
console.log(greet("Hrittik"));
```

**Revision Q:** How is a function expression different from a function declaration?

### 6. Higher Order Functions

- Functions that take other functions as arguments or return them.
- Enable functional programming patterns.

**Example (Taking a function):**

```
function applyTwice(fn, value) {
  return fn(fn(value));
}
function double(x) { return x * 2; }
console.log(applyTwice(double, 5)); // 20
```

**Revision Q:** Give one real-world use case of higher-order functions.

### 7. Methods

- Functions stored as object properties.
- Invoked using `object.method()` syntax.

**Example:**

```js
const person = {
  name: "Hrittik",
  greet() {
    console.log("Hi, I'm " + this.name);
  }
};
person.greet(); // Hi, I'm Hrittik
```

**Revision Q:** How does `this` behave inside methods?

### 📝 Key Takeaways

- Functions = reusable code blocks.
- Arguments & `return` make functions dynamic.
- Scope controls variable accessibility.
- Function expressions and higher-order functions enable advanced patterns.
- Methods are functions tied to objects.