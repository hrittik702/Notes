### String Methods

- Built‑in functions for manipulating strings
- Examples: `.length`, `.slice()`, `.indexOf()`, `.replace()`
- Edge case: Strings are immutable, methods return new strings

### Trim Method

- Removes whitespace from both ends of a string
- Syntax: `" hello ".trim();` → `"hello"`
- Edge case: Does not affect spaces inside the string

### Strings are Immutable in JS

- Strings cannot be changed directly
- Operations return new strings instead of modifying original
- Edge case: Assigning new value replaces the whole string

### ToUpperCase and ToLowerCase

- Convert strings to uppercase or lowercase
- Syntax: `"abc".toUpperCase();` → `"ABC"`
- Edge case: Locale differences may affect casing in some languages

### Methods with Arguments - indexOf

- Finds the position of a substring
- Syntax: `"hello".indexOf("e");` → `1`
- Edge case: Returns `-1` if substring not found

### Method Chaining

- Multiple methods applied in sequence
- Example: `" hello ".trim().toUpperCase();` → `"HELLO"`
- Edge case: Works only because methods return new strings

### Slice Method

- Extracts part of a string or array
- Syntax: `"abcdef".slice(1,4);` → `"bcd"`
- Edge case: Negative indices count from the end

### Replace & Repeat Method

- `replace()` → replaces first match by default
- `repeat()` → repeats string multiple times
- Example: `"abc".repeat(3);` → `"abcabcabc"`
- Edge case: Use regex with `replace()` for global replacement

### Array (Data Structure)

- Ordered collection of values
- Created with `[]` or `new Array()`
- Edge case: Arrays are mutable, unlike strings

### Visualizing Arrays

- Arrays store elements at numeric indices starting from `0`
- Example: `[10,20,30]` → index `0=10`, `1=20`, `2=30`
- Edge case: Sparse arrays can have empty slots

### Creating Arrays

- Syntax: `let arr = [1,2,3];`
- Can hold mixed types (numbers, strings, objects)
- Edge case: `new Array(5)` creates empty slots, not values

### Arrays are Mutable

- Elements can be changed directly
- Example: `arr[0] = 100;`
- Edge case: Even `const` arrays can be mutated

### Array Methods

- Common methods: `.push()`, `.pop()`, `.shift()`, `.unshift()`, `.concat()`
- Example: `arr.push(4);` adds element at end
- Edge case: Methods modify array in place

### indexOf & includes Method

- `indexOf()` → returns index of element or `-1`
- `includes()` → returns true/false if element exists
- Edge case: Strict equality check, no type coercion

### Concatenation & Reverse

- `concat()` → merges arrays
- `reverse()` → reverses array in place
- Edge case: `reverse()` mutates original array

### Slice in Arrays

- Extracts portion without modifying original
- Example: `arr.slice(1,3);`
- Edge case: Negative indices count from end

### Splice in Arrays

- Adds/removes elements in place
- Syntax: `arr.splice(start, deleteCount, newItems...)`
- Example: `arr.splice(1,2,"x");`
- Edge case: Mutates original array

### Sort in Arrays

- Sorts elements lexicographically by default
- Example: `[3,1,2].sort();` → `[1,2,3]`
- Edge case: For numbers, use compare function `(a,b)=>a-b`

### Arrays References

- Arrays are reference types
- Assigning one array to another copies reference, not values
- Edge case: Changes in one affect the other

### Constant Arrays

- Declared with `const` but still mutable
- Example: `const arr=[1,2]; arr.push(3);` works
- Edge case: Cannot reassign the whole array

### Nested Arrays

- Arrays inside arrays
- Example: `[[1,2],[3,4]]`
- Access with double indices: `arr[0][1]` → `2`
- Edge case: Deeply nested arrays require loops or recursion
