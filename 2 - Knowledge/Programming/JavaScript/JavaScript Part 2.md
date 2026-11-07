### console.log()

- Used to print output to the browser console
- Syntax: `console.log("Hello World");`
- Edge case: Can log multiple values at once (`console.log(a, b, c)`)

### Linking JS File

- External JS file linked with `<script src="script.js"></script>`
- Placed before closing `</body>` for better performance
- Edge case: If placed in `<head>`, use `defer` or `async` to avoid blocking

### Template Literals

- Strings enclosed in backticks `` ` ` ``
- Allow interpolation with `${expression}`
- Example: `` `Hello ${name}` ``
- Edge case: Support multi‑line strings without `\n`

### Operators in JS

- Arithmetic: `+`, `-`, `*`, `/`, `%`, `**`
- Assignment: `=`, `+=`, `-=`, etc.
- Edge case: `+` also concatenates strings

### Comparison Operators

- `==` → equality with type coercion
- `===` → strict equality (no coercion)
- `!=` vs `!==` → inequality checks
- Edge case: `0 == false` is true, but `0 === false` is false

### Comparison for Non-numbers

- Strings compared lexicographically (`"apple" < "banana"`)
- Booleans converted to numbers (`true = 1`, `false = 0`)
- Edge case: `"2" > 10` is true because `"2"` is coerced to number

### Conditional Statements

- Control flow based on conditions
- Syntax: `if`, `else if`, `else`, `switch`
- Edge case: Conditions evaluate truthy/falsy values, not just booleans

### if Statement

- Executes block if condition is true
- Example:

```js
if (x > 10) {
  console.log("x is greater than 10");
}
```

- Edge case: Only first true condition executes

### else if Statement

- Provides multiple conditional branches
- Example:

```js
if (x > 10) { ... }
else if (x > 5) { ... }
```

- Edge case: Checked in order; first match stops evaluation

### else Statement

- Executes when no previous conditions are true
- Example:
```js
if (x > 10) { ... }
else { console.log("x is 10 or less"); }
```

- Edge case: Always runs if all conditions fail

### Nested if-else

- Placing `if` inside another `if`
- Example:

```js
if (x > 0) {
  if (x % 2 === 0) console.log("Positive even");
}
```

- Edge case: Can become hard to read; use `switch` for clarity

### Logical Operators

- `&&` → AND, `||` → OR, `!` → NOT
- Example: `(x > 5 && y < 10)`
- Edge case: Short‑circuit evaluation stops once result is known

### truthy & falsy

- Truthy: non‑zero numbers, non‑empty strings, objects
- Falsy: `0`, `""`, `null`, `undefined`, `NaN`, `false`
- Edge case: `"0"` is truthy because it’s a non‑empty string

### Switch Statement

- Alternative to multiple `if-else`
- Example:

```js
switch(day) {
  case "Mon": console.log("Start"); break;
  default: console.log("Other");
}
```

- Edge case: Must use `break` to prevent fall‑through

### Alerts & Prompts

- `alert("Message")` → popup message
- `prompt("Enter name")` → input from user
- Edge case: Blocking functions; execution pauses until user responds
