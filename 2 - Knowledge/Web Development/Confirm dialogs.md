## Step 1  : HTML has a built-in `<dialog>` element. It stays hidden until JavaScript opens it.

```html
<dialog id="d">
<p>Are you sure?</p>
<button id="close">Close</button>
</dialog>
<button id="open">Open</button>

<script>
const d = document.getElementById('d');
document.getElementById('open').addEventListener('click', () => d.showModal());
document.getElementById('close').addEventListener('click', () => d.close());
</script>
```

## Step 2 : Return a choice from the dialog : 

A `<form method="dialog">` inside the dialog closes it when a button is clicked, and it sets `dialog.returnValue` to that button’s `value`.

```html
<dialog id="d">
  <form method="dialog">
    <p>Delete this?</p>
    <button value="cancel">Cancel</button>
    <button value="confirm">Delete</button>
  </form>
</dialog>
```

- Inspect it 
```js
d.addEventListener('close', () => {
  console.log(d.returnValue);   // "cancel", "confirm", or "" if Esc was pressed
});
```

## Step 3 : Stop a form from submitting 