---
tags:
  - javascript
  - apna-college
domain: programming
status:
  - Ongoing
Update Date: 2026-10-02T19:32:00
---

![[JavaScript Overview#Phase 1 JavaScript Fundamentals]]

## Difference between `var`, `let` & `const` :

> ***Varriables*** : A varriable declaration creates a *binding between a identifier and a value*. 

```js
let age = 20;
```

```text
Identifier: age
      ↓
Binding
      ↓
Value: 20
```

> let & const are are block scoped

```js
{
    let x = 10;
    const y = 20;

    console.log(x); // 10
    console.log(y); // 20
}

console.log(x); // ReferenceError because not accessible out of block
console.log(y); // ReferenceError
```

but for `var` :

```js
function test() {
    if (true) {
        var x = 10;
    }
    console.log(x);
}

test();  // output = 10
```

because var doesn't care about the if- block it is function scope
```text
function test(){
│
├── if block
│   └── x → 10
│
└── x is still accessible here
}
```

> This is how javascript find scope : 

```text
Current scope
    ↓
Outer scope
    ↓
Outer scope
    ↓
Global scope
```

| Property                                                  |                   `var`                    |                 `let`                 |                `const`                |
| --------------------------------------------------------- | :----------------------------------------: | :-----------------------------------: | :-----------------------------------: |
| Introduced                                                |              Older JavaScript              |              ES6 (2015)               |              ES6 (2015)               |
| Scope                                                     |            **Function-scoped**             |           **Block-scoped**            |           **Block-scoped**            |
| Can reassign?                                             |                   ✅ Yes                    |                 ✅ Yes                 |                 ❌ No                  |
| ==Can redeclare in same scope?==                          |                   ✅ Yes                    |                 ❌ No                  |                 ❌ No                  |
| Must initialize immediately?                              |                    ❌ No                    |                 ❌ No                  |                 ✅ Yes                 |
| Before initialization                                     | `undefined` after declaration is processed |                **TDZ**                |                **TDZ**                |
| Hoisted?                                                  |                   ✅ Yes                    | ✅ Yes, but not initialized for access | ✅ Yes, but not initialized for access |
| Creates global object property in classic browser script? |                 Usually ✅                  |                   ❌                   |                   ❌                   |
| Designed for modern code?                                 |              Generally avoid               |                   ✅                   |                   ✅                   |
| Can be declared inside a block and accessed outside?      |       Often ✅ because function scope       |                   ❌                   |                   ❌                   |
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