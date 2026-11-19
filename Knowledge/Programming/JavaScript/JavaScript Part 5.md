### Object Literals

- Objects store data in key-value pairs
- Syntax:

```js
let student = {
  name: "Hrittik",
  age: 20,
  course: "B.Tech CS"
};
````

- Keys are strings, values can be any data type
💡 **Revision Question:** What is the difference between arrays and objects in terms of data storage?

### Creating Object Literals

- Objects can be created using `{}` or `new Object()`
- Example:
```js
let car = {
  brand: "Tesla",
  model: "Model S"
};
```

💡 **Revision Question:** Why is `{}` preferred over `new Object()`?

### Creating a Post

- Example of structured object:

```js
let post = {
  title: "Learning JS",
  content: "Objects are powerful!",
  likes: 100,
  comments: ["Great post!", "Very helpful"]
};
```

💡 **Revision Question:** How would you add a new comment to the `comments` array?

### Get Values

```js
console.log(post.title);
console.log(post["likes"]);
```

💡 **Revision Question:** When should you use bracket notation instead of dot notation?

### Conversion in Get Values

- Keys are always strings internally
- Example:

```js
let obj = { 1: "one" };
console.log(obj[1]); // "one"
```

💡 **Revision Question:** Why does `obj[1]` work even though the key was written as a number?

### Add / Update Values

- Add new property or update existing

```js
post.shares = 50;
post.likes = 200;
```

💡 **Revision Question:** What happens if you try to access a property that doesn’t exist?

### Nested Objects

- Objects inside objects

```js
let user = {
  name: "Hrittik",
  address: {
    city: "Gorakhpur",
    pin: 273001
  }
};
console.log(user.address.city);
```

💡 **Revision Question:** How would you safely access a deeply nested property?

### Array of Objects

- Useful for collections

```js
let users = [
  { name: "A", age: 21 },
  { name: "B", age: 22 }
];
console.log(users[0].name);
```

💡 **Revision Question:** How would you loop through an array of objects to print all names?

### Math Object

- Built-in object for mathematical operations

```js
console.log(Math.PI);
console.log(Math.sqrt(16));
console.log(Math.floor(4.9));
```

💡 **Revision Question:** What’s the difference between `Math.floor()` and `Math.round()`?

### Random Integers

- Generate random numbers

```js
let rand = Math.floor(Math.random() * 10) + 1;
console.log(rand);
```

💡 **Revision Question:** How would you generate a random integer between 50 and 100?

### Practice Qs

- Example: Create an object `book` with title, author, and year

```js
let book = {
  title: "JS Basics",
  author: "Apna College",
  year: 2026
};
```

💡 **Revision Question:** How would you update the year of the book to 2027?

### Guessing Game

- Example using random numbers and objects

```js
let number = Math.floor(Math.random() * 10) + 1;
let guess = 5;
if (guess === number) {
  console.log("Correct!");
} else {
  console.log("Try again!");
}
```

💡 **Revision Question:** How can you make the guessing game repeat until the user guesses correctly?

### Key Takeaways

- Objects store data in key-value pairs
- Dot and bracket notation are used to access values
- Objects can be nested or stored in arrays
- Math object provides useful methods
- Random numbers are generated using `Math.random()`
