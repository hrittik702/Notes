### Introduction

- JavaScript is a programming language for web development
- Runs in browsers to make pages interactive
- Edge case: JS is single‑threaded but can handle async tasks via event loop

### Using the Console

- Console is used for debugging and output (`console.log()`)
- Other methods: `console.error()`, `console.warn()`, `console.table()`
- Edge case: Console output is not visible to end users, only developers

### What is a Variable?

- Variables store data values
- Declared using `let`, `const`, or `var`
- Edge case: Uninitialized variables are `undefined`

### Data Types in JS

- Primitive types: string, number, boolean, null, undefined, symbol, bigint
- Non‑primitive: objects, arrays, functions
- Edge case: `typeof null` returns `"object"` because of the bug in 1995 initial development of JavaScript and it is not fixed yet to preserve backward compatibility.

### Numbers in JS

- All numbers are floating‑point (no separate int type)
- Special values: `Infinity`, `-Infinity`, `NaN`
- Edge case: Precision issues with decimals (e.g., `0.1 + 0.2 ≠ 0.3`)

### Operations in JS

- Arithmetic: `+`, `-`, `*`, `/`, `%`, `**`
- Comparison: `==`, `===`, `!=`, `!==`, `<`, `>`
- Edge case: `==` does type coercion, `===` checks strict equality

### NaN in JS

- Stands for “Not a Number”
- Result of invalid numeric operations (e.g., `0/0`, `parseInt("abc")`)
- Edge case: `NaN !== NaN` (always false)

### Operator Precedence

- Defines order of evaluation in expressions
- Example: `*` and `/` before `+` and `-`
- Edge case: Use parentheses `()` to override precedence

### let, const & var Keywords

- `let` → block‑scoped, reassignable
- `const` → block‑scoped, not reassignable
- `var` → function‑scoped, hoisted
- Edge case: `const` objects can be mutated internally, only reference is fixed

### Assignment Operators

- Shorthand for updating values
- Examples: `+=`, `-=`, `*=`, `/=`, `%=`, `**=`
- Edge case: Works with strings too (`+=` concatenates)