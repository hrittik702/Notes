# JavaScript (Part 8)

## 1. Array Methods

- JavaScript provides built-in **methods** to perform common operations on arrays.
- Array methods can be used to:
    - Add or remove elements.
    - Search for elements.
    - Transform elements.
    - Filter elements.
    - Check conditions.
    - Calculate values.
- Some important array methods are:
    - `push()`
    - `pop()`
    - `shift()`
    - `unshift()`
    - `forEach()`
    - `map()`
    - `filter()`
    - `every()`
    - `some()`
    - `reduce()`
    - `includes()`
    - `indexOf()`

### `push()`

- Adds one or more elements to the **end** of an array.
- Returns the new length of the array.

```
let fruits = ["Apple", "Mango"];

fruits.push("Banana");

console.log(fruits);
// ["Apple", "Mango", "Banana"]
```

### `pop()`

- Removes the **last element** from an array.
- Returns the removed element.

```
let fruits = ["Apple", "Mango", "Banana"];

let removed = fruits.pop();

console.log(removed); // Banana
console.log(fruits); // ["Apple", "Mango"]
```

### `shift()`

- Removes the **first element** from an array.

```
let fruits = ["Apple", "Mango", "Banana"];

fruits.shift();

console.log(fruits);
// ["Mango", "Banana"]
```

### `unshift()`

- Adds one or more elements to the **beginning** of an array.

```
let fruits = ["Mango", "Banana"];

fruits.unshift("Apple");

console.log(fruits);
// ["Apple", "Mango", "Banana"]
```

### `forEach()`

- Executes a function once for every element in an array.
- It is mainly used when you want to **perform an action** for each element.
- It does not create a new array.

```
let numbers = [1, 2, 3, 4];

numbers.forEach((num) => {
  console.log(num);
});
```

Output:

```
1
2
3
4
```

**Revision Q:** What is the difference between `push()` and `pop()`?

---

## 2. `map()` and `filter()`

### `map()`

- `map()` creates a **new array** by applying a function to every element.
- The number of elements in the new array is normally the same as the original array.

**Syntax:**

```
array.map((element) => {
  // return new value
});
```

**Example:**

```
let numbers = [1, 2, 3, 4];

let doubled = numbers.map((num) => {
  return num * 2;
});

console.log(doubled);
// [2, 4, 6, 8]
```

- Original array remains unchanged.

```
console.log(numbers);
// [1, 2, 3, 4]
```

### Implicit Return with `map()`

```
let numbers = [1, 2, 3, 4];

let squared = numbers.map(num => num * num);

console.log(squared);
// [1, 4, 9, 16]
```

### `filter()`

- `filter()` creates a **new array** containing only the elements that satisfy a condition.
- The callback must return `true` or `false`.

**Example:**

```
let numbers = [1, 2, 3, 4, 5, 6];

let evenNumbers = numbers.filter((num) => {
  return num % 2 === 0;
});

console.log(evenNumbers);
// [2, 4, 6]
```

- `true` → element is included.
- `false` → element is excluded.

### `map()` vs `filter()`

|`map()`|`filter()`|
|---|---|
|Transforms elements|Selects elements|
|Usually same number of elements|Can have fewer elements|
|Returns a new array|Returns a new array|
|Callback returns transformed value|Callback returns `true`/`false`|

**Example:**

```
let numbers = [1, 2, 3, 4, 5];

let doubled = numbers.map(num => num * 2);
let greaterThanTwo = numbers.filter(num => num > 2);

console.log(doubled);
// [2, 4, 6, 8, 10]

console.log(greaterThanTwo);
// [3, 4, 5]
```

**Revision Q:** What is the main difference between `map()` and `filter()`?

---

## 3. `every()` and `some()`

### `every()`

- `every()` checks whether **all elements** satisfy a condition.
- It returns a **Boolean**: `true` or `false`.

```
let numbers = [2, 4, 6, 8];

let result = numbers.every(num => num % 2 === 0);

console.log(result);
// true
```

- Every number is even, so the result is `true`.

```
let numbers = [2, 4, 5, 8];

let result = numbers.every(num => num % 2 === 0);

console.log(result);
// false
```

- Because `5` is not even.

### `some()`

- `some()` checks whether **at least one element** satisfies a condition.
- It also returns `true` or `false`.

```
let numbers = [1, 3, 5, 6];

let result = numbers.some(num => num % 2 === 0);

console.log(result);
// true
```

- At least one number, `6`, is even.

### `every()` vs `some()`

|`every()`|`some()`|
|---|---|
|Checks all elements|Checks whether at least one matches|
|Returns `true` only if all pass|Returns `true` if any one passes|
|Returns Boolean|Returns Boolean|

**Revision Q:** What will `every()` return if even one element fails the condition?

---

## 4. `reduce()` Method

- `reduce()` is used to reduce an array into a **single value**.
- It can be used for:
    - Sum.
    - Product.
    - Maximum/minimum.
    - Counting.
    - Building objects or other data structures.

**Syntax:**

```
array.reduce((accumulator, currentValue) => {
  return updatedAccumulator;
}, initialValue);
```

### Basic Example

```
let numbers = [1, 2, 3, 4];

let sum = numbers.reduce((acc, curr) => {
  return acc + curr;
}, 0);

console.log(sum);
// 10
```

Here:

- `acc` = accumulator.
- `curr` = current element.
- `0` = initial value.

The process is approximately:

```
0 + 1 = 1
1 + 2 = 3
3 + 3 = 6
6 + 4 = 10
```

### Using Implicit Return

```
let numbers = [1, 2, 3, 4];

let sum = numbers.reduce((acc, curr) => acc + curr, 0);

console.log(sum);
// 10
```

### Finding Product

```
let numbers = [1, 2, 3, 4];

let product = numbers.reduce((acc, curr) => {
  return acc * curr;
}, 1);

console.log(product);
// 24
```

### Important

- `reduce()` does not necessarily return an array.
- It returns whatever value the reducer produces.
- That value can be a number, string, object, array, etc.

**Revision Q:** What is the main purpose of `reduce()`, and what are `acc` and `curr`?

---

## 5. Finding Maximum in an Array

- JavaScript provides `Math.max()` to find the largest number.
- `Math.max()` expects numbers as separate arguments.

```
console.log(Math.max(10, 20, 5, 30));
// 30
```

But if the numbers are inside an array:

```
let numbers = [10, 20, 5, 30];

console.log(Math.max(numbers));
```

This does **not** work as expected because the entire array is passed as one argument.

### Using Spread Operator

```
let numbers = [10, 20, 5, 30];

let maximum = Math.max(...numbers);

console.log(maximum);
// 30
```

- `...numbers` expands the array into individual values.

### Finding Maximum Using `reduce()`

```
let numbers = [10, 20, 5, 30];

let maximum = numbers.reduce((max, current) => {
  return Math.max(max, current);
});

console.log(maximum);
// 30
```

### Finding Minimum

The same idea works with `Math.min()`:

```
let numbers = [10, 20, 5, 30];

let minimum = Math.min(...numbers);

console.log(minimum);
// 5
```

**Revision Q:** Why do we use `Math.max(...numbers)` instead of `Math.max(numbers)`?

---

## 6. Default Parameters

- **Default parameters** allow a function parameter to have a default value.
- The default value is used when the argument is `undefined` or not provided.

**Example:**

```
function greet(name = "Guest") {
  console.log("Hello " + name);
}

greet("Hrittik");
// Hello Hrittik

greet();
// Hello Guest
```

- When `"Hrittik"` is passed, it replaces the default value.
- When no argument is passed, `"Guest"` is used.

### Another Example

```
function add(a, b = 10) {
  return a + b;
}

console.log(add(5));
// 15

console.log(add(5, 20));
// 25
```

### Default Parameter with `undefined`

```
function greet(name = "Guest") {
  console.log(name);
}

greet(undefined);
// Guest
```

- `undefined` triggers the default value.

### Default Parameter with `null`

```
function greet(name = "Guest") {
  console.log(name);
}

greet(null);
// null
```

- `null` does **not** trigger the default value.
- Default parameters are applied when the value is `undefined`.

**Revision Q:** When is a default parameter value used?

---

## 7. Spread Operator

- The **spread operator** is written as `...`.
- It expands an iterable or object into individual elements/properties.
- It is commonly used with arrays and objects.

### Spread with Arrays

```
let numbers = [1, 2, 3];

console.log(...numbers);
// 1 2 3
```

Instead of treating `numbers` as one array, `...numbers` expands its elements.

### Copying an Array

```
let original = [1, 2, 3];

let copy = [...original];

console.log(copy);
// [1, 2, 3]
```

- This creates a new array.

### Combining Arrays

```
let boys = ["Aman", "Rahul"];
let girls = ["Anjali", "Priya"];

let students = [...boys, ...girls];

console.log(students);
// ["Aman", "Rahul", "Anjali", "Priya"]
```

### Adding Elements

```
let numbers = [2, 3, 4];

let newNumbers = [1, ...numbers, 5];

console.log(newNumbers);
// [1, 2, 3, 4, 5]
```

### Spread with Function Arguments

```
let numbers = [10, 20, 30];

console.log(Math.max(...numbers));
// 30
```

- The array is expanded into separate arguments.

**Revision Q:** What does the spread operator `...` do when used with an array?

---

## 8. Spread with Array Literals

- Spread can be used directly inside an **array literal**.
- It expands the elements of another array into the new array.

```
let arr1 = [1, 2, 3];

let arr2 = [...arr1];

console.log(arr2);
// [1, 2, 3]
```

### Combining Multiple Arrays

```
let arr1 = [1, 2];
let arr2 = [3, 4];

let combined = [...arr1, ...arr2];

console.log(combined);
// [1, 2, 3, 4]
```

### Copying and Adding

```
let fruits = ["Apple", "Mango"];

let newFruits = [...fruits, "Banana"];

console.log(newFruits);
// ["Apple", "Mango", "Banana"]
```

### Important

- Spread creates a **shallow copy** when used this way.
- It does not perform a deep copy of nested objects.

```
let original = [[1, 2], [3, 4]];

let copy = [...original];
```

- `copy` is a new outer array.
- The nested arrays are still shared references.

**Revision Q:** Does `[...array]` create a deep copy of a nested array?

---

## 9. Spread with Object Literals

- Spread can also be used with **object literals**.
- It copies enumerable own properties from one object into another object.

```
let user = {
  name: "Hrittik",
  age: 18
};

let copy = {
  ...user
};

console.log(copy);
// { name: "Hrittik", age: 18 }
```

### Combining Objects

```
let user = {
  name: "Hrittik"
};

let details = {
  age: 18,
  branch: "IT"
};

let student = {
  ...user,
  ...details
};

console.log(student);
// { name: "Hrittik", age: 18, branch: "IT" }
```

### Overwriting Properties

- If the same property exists in multiple objects, the property appearing **later** wins.

```
let user = {
  name: "Hrittik",
  age: 18
};

let updatedUser = {
  ...user,
  age: 19
};

console.log(updatedUser);
// { name: "Hrittik", age: 19 }
```

Here, `age: 19` overwrites the earlier `age: 18`.

### Object Spread is Shallow

```
let user = {
  name: "Hrittik",
  address: {
    city: "Delhi"
  }
};

let copy = {
  ...user
};
```

- `copy` is a new outer object.
- `copy.address` still references the same nested object as `user.address`.

**Revision Q:** If two objects have the same property while using object spread, which value is kept?

---

## 10. Rest Parameter

- The **rest parameter** is also written using `...`.
- It collects multiple arguments into a **single array**.
- It is used in a function's parameter list.

**Example:**

```
function sum(...numbers) {
  console.log(numbers);
}

sum(1, 2, 3, 4);
// [1, 2, 3, 4]
```

- `...numbers` collects all remaining arguments into the `numbers` array.

### Using Rest to Calculate Sum

```
function sum(...numbers) {
  return numbers.reduce((acc, curr) => acc + curr, 0);
}

console.log(sum(1, 2, 3));
// 6

console.log(sum(10, 20, 30, 40));
// 100
```

### Rest with Normal Parameters

- Rest parameters must come **last** in the parameter list.

```
function greet(greeting, ...names) {
  console.log(greeting);
  console.log(names);
}

greet("Hello", "Hrittik", "Aman", "Rahul");
```

Output:

```
Hello
["Hrittik", "Aman", "Rahul"]
```

This is invalid:

```
function test(...numbers, name) {
}
```

because a rest parameter must be the last parameter.

### Spread vs Rest

Both use `...`, but their jobs are opposite.

**Spread:**

```
let numbers = [1, 2, 3];

console.log(...numbers);
```

- **Expands** elements.

**Rest:**

```
function show(...numbers) {
  console.log(numbers);
}

show(1, 2, 3);
```

- **Collects** elements into an array.

### Easy Rule

> **Spread = Expand**  
> **Rest = Collect**

**Revision Q:** What is the difference between the spread operator and the rest parameter?

---

## 11. Destructuring

- **Destructuring** allows us to extract values from arrays or properties from objects and store them in variables.
- It provides a cleaner way to access data.

### Array Destructuring

```
let numbers = [10, 20, 30];

let [a, b, c] = numbers;

console.log(a); // 10
console.log(b); // 20
console.log(c); // 30
```

- Values are assigned according to their **position**.

### Skipping Values

```
let numbers = [10, 20, 30];

let [a, , c] = numbers;

console.log(a); // 10
console.log(c); // 30
```

- The second element is skipped.

### Default Values

```
let numbers = [10];

let [a, b = 20] = numbers;

console.log(a); // 10
console.log(b); // 20
```

- Since there is no second element, the default value `20` is used.

### Swapping Variables

Destructuring can be used to swap values without a temporary variable.

```
let a = 10;
let b = 20;

[a, b] = [b, a];

console.log(a); // 20
console.log(b); // 10
```

**Revision Q:** How does array destructuring decide which value goes into which variable?

---

## 12. Destructuring Objects

- Object destructuring extracts values using **property names**.
- Unlike arrays, object destructuring does not depend on property order.

```
let student = {
  name: "Hrittik",
  age: 18,
  branch: "IT"
};

let { name, age, branch } = student;

console.log(name);   // Hrittik
console.log(age);    // 18
console.log(branch); // IT
```

### Renaming Variables

- You can give the extracted property a different variable name.

```
let student = {
  name: "Hrittik",
  age: 18
};

let { name: studentName, age: studentAge } = student;

console.log(studentName);
// Hrittik

console.log(studentAge);
// 18
```

Here:

```
name → studentName
age  → studentAge
```

### Default Values

```
let student = {
  name: "Hrittik"
};

let { name, age = 18 } = student;

console.log(name); // Hrittik
console.log(age);  // 18
```

- Since `age` doesn't exist, the default value `18` is used.

### Nested Object Destructuring

```
let student = {
  name: "Hrittik",
  address: {
    city: "Lucknow",
    pincode: 226001
  }
};

let {
  address: { city }
} = student;

console.log(city);
// Lucknow
```

### Array vs Object Destructuring

|Array Destructuring|Object Destructuring|
|---|---|
|Uses `[]`|Uses `{}`|
|Based on position|Based on property name|
|`let [a, b] = arr`|`let {name, age} = obj`|

**Revision Q:** What is the main difference between array destructuring and object destructuring?

---

## 📝 Key Takeaways

- Array methods provide convenient ways to work with arrays.
- `push()` adds elements to the end.
- `pop()` removes the last element.
- `shift()` removes the first element.
- `unshift()` adds elements to the beginning.
- `forEach()` performs an action for every element.
- `map()` transforms every element and returns a **new array**.
- `filter()` returns a new array containing elements that satisfy a condition.
- `every()` returns `true` only when **all** elements satisfy a condition.
- `some()` returns `true` when **at least one** element satisfies a condition.
- `reduce()` reduces an array into a **single accumulated value**.
- `Math.max(...array)` can be used to find the maximum value in an array.
- **Default parameters** provide fallback values when an argument is `undefined`.
- **Spread (`...`)** expands elements/properties.
- Spread works with arrays and objects.
- **Rest (`...`)** collects multiple function arguments into an array.
- **Spread = Expand**, **Rest = Collect**.
- **Array destructuring** extracts values based on position.
- **Object destructuring** extracts values based on property names.
- Destructuring can also provide default values and rename variables.