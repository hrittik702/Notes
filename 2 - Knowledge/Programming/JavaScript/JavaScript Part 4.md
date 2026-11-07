### for Loops

- Syntax:
```js
    for (initialization; condition; update) {
      // code block
    }
```

- Executes repeatedly until condition becomes false.
- Common use: ranges, arrays, repeated tasks.

💡 **Revision Question:** What happens if you forget to update the loop variable?

### Infinite Loops

- Occur when condition never becomes false.
- Example:
```js
    while (true) {
      // endless loop
    }
```

- Can freeze browser/program if uncontrolled.

💡 **Revision Question:** What’s one practical use case of an intentional infinite loop?

### while Loops

- Syntax:
```js
    while (condition) {
      // code
    }
```

- Runs until condition is false.
- Useful when iteration count isn’t fixed.

💡 **Revision Question:** How is `while` different from `for` in terms of use cases?

### break Keyword

- Exits loop immediately.
- Example:
```js
    for (let i = 1; i <= 10; i++) {
      if (i === 5) break;
      console.log(i);
    }
```

💡 **Revision Question:** What’s the difference between `break` and `return`?

### Loops with Arrays

- Iterating over arrays using index or `for-of`.

```js
    let arr = [10, 20, 30];
    for (let i = 0; i < arr.length; i++) {
      console.log(arr[i]);
    }
```

💡 **Revision Question:** Which loop is best for arrays: `for`, `for-of`, or `forEach`?

### Loops with Nested Arrays

- Example:
  
```js
    let matrix = [[1,2],[3,4],[5,6]];
    for (let i = 0; i < matrix.length; i++) {
      for (let j = 0; j < matrix[i].length; j++) {
        console.log(matrix[i][j]);
      }
    }
```
    
💡 **Revision Question:** How would you flatten a nested array using loops?

### for-of Loops

- Iterates directly over values.
- Example:

```js
    for (let num of [1,2,3]) {
      console.log(num);
    }
```
    

💡 **Revision Question:** Why can’t `for-of` be used on objects directly?

### Nested for-of Loop

- Example:

```js
    let matrix = [[1,2],[3,4]];
    for (let row of matrix) {
      for (let val of row) {
        console.log(val);
      }
    }
```

💡 **Revision Question:** Compare nested `for` vs nested `for-of` loops.

### Key Takeaways

- Loops are the backbone of iteration in JS.
- Always dry run complex loops.
- Use `break` and `continue` carefully.
- Choose the right loop (`for`, `while`, `for-of`) based on context.

