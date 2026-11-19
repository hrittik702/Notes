I'll help you work it out. First, I'll explain what the error means. Then there are three decisions for you to make, and a build order.

## What the error means

`issue.book_id` is a **foreign key** to `books.book_id`. MySQL enforces this rule: an `issue` row must always point at a book that exists. When you delete a book that still has `issue` rows, those rows would point at nothing. MySQL refuses, and your route sees the error.

This is the database protecting your loan history, so it's working correctly. The bug is that your app doesn't check first and doesn't handle the refusal. You'll see the same error for members, because `fk_member_id` works the same way.

The message says "delete or update". In your case the trigger is the **delete** route. An update of a book doesn't change `book_id`, so it normally can't cause this.

## Decision 1: what should happen to a book that has loan history?

You have to pick a policy before writing code. Look at these options and decide for each one whether it fits the library:

| Option                   | What it does                                                               | Question to ask yourself                                                                |
| ------------------------ | -------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| **Block the delete**     | Refuse and tell the user                                                   | Can staff still remove a book that was lost or damaged?                                 |
| **`ON DELETE CASCADE`**  | Deleting the book also deletes its loans (and fines, through their own FK) | What happens to your history, your reports and your SQL query results?                  |
| **`ON DELETE SET NULL`** | Keeps loans but clears `book_id`                                           | Can you do that when the column is `NOT NULL`? And what does "a loan for no book" mean? |
| **Soft delete**          | Keep the row and mark it retired                                           | What would you add to the table? What would every list query need to change?            |
|                          |                                                                            |                                                                                         |

I think no issued books can be delete but there is constraint on the any book have past issue record or current issue will not be deleted.

## Decision 2: which books may be deleted at all?

Think about three kinds of book:

1. A book added by mistake that was never issued. - yes
2. A book with past loans that are all returned. - No
3. A book that is out on loan right now. - No

For each, write down what you want the system to do. Your answer decides the checks you need. Is "has any loan history" the right test, or only "has an active loan"? Your earlier member delete used history, so be consistent.

## Decision 3: where do you catch it?

There are three places a check can live, and a robust app uses more than one:

1. **The page:** hide or disable the Delete button when the book has loans, and tell the user why. (You already did this on the member page with `canDelete`.) This is for user experience only, because anyone can send a POST by hand.
2. **The route:** before deleting, **ask the database** whether the book has loans. What query would you run? What do you do with the answer: delete, or flash a message and redirect?

```sql
select count(i.book_id) from issue i where book_id = ?Deleting_book_id;
```

```
Ans : Querry return either 0 or any number
if(0) delete
else not
```
1. **The database error:** as the final safety net, wrap the delete in `try/catch` and recognise this specific failure. The mysql2 error has a `code` property. Print `err.code` and `err.errno` once with `console.log` to find the value for this error. Why would you need this layer if layer 2 already checks? (Think about two staff members acting at the same moment.)
```bash
Server :: Online || http://localhost:4000
Connected to the MySQL database.
ER_ROW_IS_REFERENCED_2 1451
ER_ROW_IS_REFERENCED_2 1451
ER_ROW_IS_REFERENCED_2 1451
ER_ROW_IS_REFERENCED_2 1451
```

## A build order to follow

1. Reproduce the error on purpose: delete a book that has issues, and read the exact `err.code` from your terminal.
2. Write the check query in the MySQL shell first. Run it on a book with loans and on one without, and confirm the counts.
3. Put that query in the delete route, with a flash message and a redirect on the blocked path.
4. Add the `try/catch` layer for the code you found in step 1.
5. Make the Delete button on `books/view.ejs` reflect the same rule.
6. Apply the same pattern to members, since they hit the same wall.

## Test cases

- A book with no loans is deleted.
- A book with only returned loans is refused, with a clear message.
- A book that is on loan right now is refused.
- Typing `/books/ID/delete` for a book with loans can't delete it, because a plain link would be a GET, so confirm which method your route accepts.
- A made-up ID gives a "not found" response rather than a crash.

## Check your thinking

1. If you chose soft delete, which existing queries would need a `WHERE` change, and what would you forget first?
2. Why is it safer to check the count and also catch the database error, instead of only one of them?
3. If cascade really did delete a book's loans, what would happen to its fines?

Tell me which policy you pick in Decision 1 and why. Then show me your check query and route code, and I'll review them the way I did with your dialog.

```bash
Server :: Online || http://localhost:4000
Connected to the MySQL database.
[
  [ { 'count(i.book_id)': 1 } ],
  [ `count(i.book_id)` BIGINT(21) NOT NULL ]
]
ER_ROW_IS_REFERENCED_2 1451
[
  [ { 'count(i.book_id)': 1 } ],
  [ `count(i.book_id)` BIGINT(21) NOT NULL ]
]
ER_ROW_IS_REFERENCED_2 1451
[
  [ { 'count(i.book_id)': 1 } ],
  [ `count(i.book_id)` BIGINT(21) NOT NULL ]
]
ER_ROW_IS_REFERENCED_2 1451
```

```js
  

router.get('/:book_id/delete', async (req, res) => {

try {

const book_id = req.params.book_id;

const sql = `delete from books where book_id = ?`;

console.log(

await db.query('select count(i.book_id) from issue i where book_id = ?', [book_id])

);

await db.query(sql, [book_id]);

res.redirect('/books');

} catch (err) {

console.log(err.code, err.errno);

}

});
```