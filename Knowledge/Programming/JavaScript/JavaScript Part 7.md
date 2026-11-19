# 25. JavaScript (Part 7)

## 1. `'this'` in JavaScript

- `this` is a special keyword that refers to an **object**.
- The value of `this` depends mainly on **how a function is called**, not where it is written.
- `this` is commonly used inside object methods to access properties of the same object.

**Example:**

```
const person = {
  name: "Hrittik",

  greet() {
    console.log(this.name);
  }
};

person.greet(); // Hrittik
```

- Here, `person.greet()` is called using `person`.
- Therefore, inside `greet()`, `this` refers to the `person` object.

### `this` in a Regular Function

- In a regular function, `this` depends on the calling context.
- In **strict mode**, if a regular function is called without an object, `this` is `undefined`.

```
"use strict";

function show() {
  console.log(this);
}

show(); // undefined
```

### `this` with Object Methods

```
const student = {
  name: "Hrittik",

  introduce() {
    console.log("My name is " + this.name);
  }
};

student.introduce();
// My name is Hrittik
```

- `this.name` means "the `name` property of the object that called this method."

**Revision Q:** What does `this` refer to inside an object method?

---

## 2. `try...catch` in JavaScript

- `try...catch` is used for **handling runtime errors**.
- Code that might produce an error is placed inside the `try` block.
- If an error occurs, JavaScript stops executing the `try` block and moves to the `catch` block.

**Syntax:**

```
try {
  // Code that may cause an error
} catch (error) {
  // Code to handle the error
}
```

**Example:**

```
try {
  console.log(username);
} catch (error) {
  console.log("Something went wrong!");
}
```

- `username` is not defined.
- Normally, this would produce a `ReferenceError`.
- `catch` catches that error so the program can continue running.

### The `error` Object

- The `catch` block receives an **error object**.
- It contains useful information about the error.

```
try {
  console.log(username);
} catch (error) {
  console.log(error.name);
  console.log(error.message);
}
```

Possible output:

```
ReferenceError
username is not defined
```

### `finally`

- `finally` runs **whether an error occurs or not**.
- It is useful for cleanup operations.

```
try {
  console.log("Trying...");
} catch (error) {
  console.log("Error occurred");
} finally {
  console.log("This always runs");
}
```

Output:

```
Trying...
This always runs
```

### Important

- `try...catch` does **not** catch every type of problem.
- It catches errors that occur during the execution of the `try` block.
- It does not magically fix your code. Humanity has not invented that block yet.

**Revision Q:** What is the purpose of `try...catch`, and when does the `catch` block execute?

---

## 3. Arrow Functions

- Arrow functions provide a **shorter syntax** for writing functions.
- They are introduced using the `=>` syntax.
- Arrow functions are especially common with array methods such as `map()`, `filter()`, and `forEach()`.

### Regular Function

```
function add(a, b) {
  return a + b;
}
```

### Arrow Function

```
const add = (a, b) => {
  return a + b;
};
```

Both perform the same operation.

### Arrow Function with One Parameter

- Parentheses around a single parameter are optional.

```
const square = x => {
  return x * x;
};
```

This is also valid:

```
const square = (x) => {
  return x * x;
};
```

### Arrow Function with Multiple Parameters

- Parentheses are required when there are multiple parameters.

```
const add = (a, b) => {
  return a + b;
};
```

### Arrow Function with No Parameters

- Empty parentheses are required when there are no parameters.

```
const greet = () => {
  console.log("Hello!");
};
```

### Arrow Functions and `this`

- Arrow functions **do not have their own `this`**.
- They inherit `this` from their surrounding lexical scope.
- This is one of the biggest differences between regular functions and arrow functions.

```
const person = {
  name: "Hrittik",

  greet: () => {
    console.log(this.name);
  }
};
```

- This does **not** behave like a normal object method.
- The arrow function does not get `this` from `person`.

**Revision Q:** What is the main syntactical advantage of an arrow function?

---

## 4. Implicit Return in Arrow Functions

- An arrow function can return a value **implicitly**.
- When the function contains only one expression, `{}` and `return` can be omitted.

### Normal Arrow Function

```
const square = (x) => {
  return x * x;
};

console.log(square(5)); // 25
```

### Implicit Return

```
const square = (x) => x * x;

console.log(square(5)); // 25
```

- `x * x` is automatically returned.
- This is called an **implicit return**.

### Multiple Expressions

If the function needs multiple statements, use `{}` and an explicit `return`.

```
const calculate = (a, b) => {
  let sum = a + b;
  return sum;
};
```

You cannot write:

```
const calculate = (a, b) => 
  let sum = a + b;
  return sum;
```

because an arrow function without `{}` expects a **single expression**.

### Returning an Object

- When using implicit return to return an object, wrap the object in parentheses.

```
const getUser = () => ({
  name: "Hrittik",
  age: 18
});
```

Without parentheses:

```
const getUser = () => {
  name: "Hrittik"
};
```

- JavaScript interprets `{}` as the function body, not an object being returned.

**Revision Q:** When can you use implicit return in an arrow function?

---

## 5. `setTimeout()` Function

- `setTimeout()` is used to execute a function **after a specified delay**.
- The delay is measured in **milliseconds**.
- `1000` milliseconds = `1` second.

**Syntax:**

```
setTimeout(function, delay);
```

**Example:**

```
setTimeout(() => {
  console.log("Hello!");
}, 2000);
```

Output appears after approximately **2 seconds**:

```
Hello!
```

### Using a Named Function

```
function greet() {
  console.log("Hello!");
}

setTimeout(greet, 2000);
```

- Notice that we write `greet`, not `greet()`.

```
setTimeout(greet, 2000);  // Correct
setTimeout(greet(), 2000); // Calls immediately
```

- `greet` passes the function.
- `greet()` executes the function immediately.

### `setTimeout()` with Arguments

```
function greet(name) {
  console.log("Hello " + name);
}

setTimeout(greet, 2000, "Hrittik");
```

Output after approximately 2 seconds:

```
Hello Hrittik
```

### Clearing a Timeout

- `setTimeout()` returns a timer ID.
- `clearTimeout()` can cancel the timer before it executes.

```
const timer = setTimeout(() => {
  console.log("Hello!");
}, 3000);

clearTimeout(timer);
```

- `"Hello!"` will not be printed because the timer was cancelled.

### Important

- `setTimeout()` does **not pause JavaScript execution**.
- It schedules a function to run later.

```
console.log("Start");

setTimeout(() => {
  console.log("Middle");
}, 2000);

console.log("End");
```

Output:

```
Start
End
Middle
```

**Revision Q:** Does `setTimeout()` pause the entire JavaScript program?

---

## 6. `setInterval()` Function

- `setInterval()` repeatedly executes a function after every specified interval.
- The delay is measured in **milliseconds**.

**Syntax:**

```
setInterval(function, delay);
```

**Example:**

```
setInterval(() => {
  console.log("Hello!");
}, 2000);
```

Output:

```
Hello!
Hello!
Hello!
...
```

- The function keeps executing approximately every 2 seconds.
- It continues until the interval is cancelled.

### Clearing an Interval

- `setInterval()` returns an interval ID.
- `clearInterval()` stops the interval.

```
const interval = setInterval(() => {
  console.log("Hello!");
}, 1000);

clearInterval(interval);
```

### Example with Counter

```
let count = 1;

const interval = setInterval(() => {
  console.log(count);
  count++;

  if (count > 5) {
    clearInterval(interval);
  }
}, 1000);
```

Output:

```
1
2
3
4
5
```

- The interval runs every second.
- Once `count` becomes greater than `5`, `clearInterval()` stops it.

### `setTimeout()` vs `setInterval()`

|`setTimeout()`|`setInterval()`|
|---|---|
|Runs once|Runs repeatedly|
|`clearTimeout()` cancels it|`clearInterval()` cancels it|
|Executes after a delay|Executes repeatedly after each interval|

**Revision Q:** What is the difference between `setTimeout()` and `setInterval()`?

---

## 7. `this` with Arrow Functions

- Arrow functions behave differently from regular functions when using `this`.
- A regular function gets its `this` based on **how it is called**.
- An arrow function does **not create its own `this`**.
- Instead, it takes `this` from its surrounding lexical scope.

### Regular Function

```
const person = {
  name: "Hrittik",

  greet: function() {
    console.log(this.name);
  }
};

person.greet(); // Hrittik
```

- Here, `this` refers to `person`.

### Arrow Function

```
const person = {
  name: "Hrittik",

  greet: () => {
    console.log(this.name);
  }
};

person.greet();
```

- The arrow function does not create its own `this`.
- Therefore, `this` is **not the `person` object**.

### Why Arrow Functions Are Useful with `setTimeout()`

This is a very important practical use.

```
const person = {
  name: "Hrittik",

  greet() {
    setTimeout(() => {
      console.log(this.name);
    }, 1000);
  }
};

person.greet();
```

Output:

```
Hrittik
```

- `greet()` is a regular method, so its `this` is `person`.
- The arrow function inside `setTimeout()` inherits `this` from `greet()`.
- Therefore, the arrow function also gets access to `person`.

### Compare with a Regular Function

```
const person = {
  name: "Hrittik",

  greet() {
    setTimeout(function() {
      console.log(this.name);
    }, 1000);
  }
};

person.greet();
```

- The regular function inside `setTimeout()` has its **own `this` behavior**.
- It does not automatically inherit `this` from `greet()`.

This is one reason arrow functions are extremely useful for callbacks.

### Key Rule

> **Regular function:** `this` is determined by how the function is called.  
> **Arrow function:** `this` is inherited from the surrounding scope.

**Revision Q:** Why is an arrow function useful when using `this` inside a `setTimeout()` callback?

---

## 8. Practice Questions

### Q1. What will be the output?

```
function greet() {
  console.log("Hello");
}

greet();
```

**Answer:**

```
Hello
```

---

### Q2. What will be the output?

```
const square = x => x * x;

console.log(square(4));
```

**Answer:**

```
16
```

---

### Q3. What will happen here?

```
try {
  console.log(x);
} catch (error) {
  console.log("Error handled");
}
```

**Answer:**

```
Error handled
```

Because `x` is not defined, a `ReferenceError` occurs and is caught by `catch`.

---

### Q4. What will be the output order?

```
console.log("A");

setTimeout(() => {
  console.log("B");
}, 1000);

console.log("C");
```

**Answer:**

```
A
C
B
```

---

### Q5. How many times will `"Hello"` print?

```
const id = setInterval(() => {
  console.log("Hello");
}, 1000);

setTimeout(() => {
  clearInterval(id);
}, 3500);
```

**Answer:**

Approximately **3 times**.

---

### Q6. What is wrong with this?

```
const add = (a, b) => {
  a + b;
};

console.log(add(2, 3));
```

**Answer:**

The function doesn't return anything.

```
const add = (a, b) => {
  return a + b;
};
```

Or using implicit return:

```
const add = (a, b) => a + b;
```

---

### Q7. What does `this` refer to here?

```
const user = {
  name: "Hrittik",

  greet() {
    console.log(this.name);
  }
};

user.greet();
```

**Answer:**

`this` refers to the `user` object.

---

### Q8. Which one has its own `this`?

```
function regular() {
  console.log(this);
}

const arrow = () => {
  console.log(this);
};
```

**Answer:**

The **regular function** has its own `this` behavior.

An arrow function does not have its own `this`; it inherits it from the surrounding scope.

---

## 📝 Key Takeaways

- `this` refers to a value determined by the **function's calling context** for regular functions.
- Object methods commonly use `this` to access properties of their object.
- `try...catch` is used to **handle runtime errors**.
- `finally` runs whether an error occurs or not.
- **Arrow functions** provide shorter function syntax.
- Arrow functions can use **implicit return** when returning a single expression.
- `setTimeout()` executes a function **once after a delay**.
- `setInterval()` executes a function **repeatedly at intervals**.
- `clearTimeout()` cancels a timeout.
- `clearInterval()` cancels an interval.
- Arrow functions **do not have their own `this`**.
- Arrow functions inherit `this` from their **lexical/surrounding scope**.
- This behavior makes arrow functions particularly useful for callbacks such as `setTimeout()`.