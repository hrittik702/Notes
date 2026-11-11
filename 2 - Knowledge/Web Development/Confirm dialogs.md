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

Your real delete form needs to pause when the user clicks Delete. The `submit` event lets you cancel the submission:

```js
const form = document.querySelector('#deleteForm');
form.addEventListener('submit', (e) => {
  e.preventDefault();      // stop the browser from sending it
  d.showModal();           // ask first
});
```

## Step 4 : Submit after the user confirms

Run the real submit from the dialog's close handler : 

```js
d.addEventListener('close', () => {
  if (d.returnValue === 'confirm') form.requestSubmit();
});
```

There is a trap here. `requestSubmit()` fires the `submit` event again, and your handler from step 3 would block it again, so you’d get an endless loop. Add a flag to say “already confirmed.

```js
form.addEventListener('submit', (e) => {
  if (form.dataset.confirmed === '1') return;   // let it through
  e.preventDefault();
  d.showModal();
});

d.addEventListener('close', () => {
  if (d.returnValue === 'confirm') {
    form.dataset.confirmed = '1';
    form.requestSubmit();
  }
});
```

> Why `requestSubmit()` and not `submit()`? `submit()` skips the submit event and HTML validation. `requestSubmit()` behaves like a real click, so other code that listens for submit, like your double-submit guard, still runs.
## Step 5 : Make it reusable with data attributes

To Make it reusable component : To reuse it on every form, put the message on the form and read it with a single listener.

```html
<form action="/members/5/delete" method="POST"
      data-confirm="Delete Ravi? This cannot be undone.">
```

```js
document.addEventListener('submit', (e) => {
  const form = e.target;
  if (!form.dataset.confirm) return;   // this form doesn't ask
  if (form.dataset.confirmed === '1') return;
  e.preventDefault();
  msgEl.textContent = form.dataset.confirm; // fill the dialog
  pendingForm = form;           // remember which form
  d.showModal();
});
```

## Thought Process
1. select the form which is being triggered by 
`const form = e.target`
2. stop the default submit request
3. set text message of confirm attribute
4. pending form = null
5. show the modal
6. on cancel set pending form = null
7. on confirm pendingForm.submit() and close the dialog