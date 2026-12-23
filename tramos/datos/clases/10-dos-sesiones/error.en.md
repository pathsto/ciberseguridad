---
original: 5cfce38cfd45
---
# The desk notes

Fictional case. Whoever programmed the caving group's equipment loans left these notes for the next person. The database is the one from the practice: item 1 is the drill and there is one left. Every session uses PostgreSQL's default mode. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what each window types, in what order, what you expect to see and what was seen. Without a virtual machine, cite the step of a transcript from the practice. For the correct ones, write what supports them.

> **Notes for two windows**
>
> 1. Inside one transaction, the same `SELECT` can give 1 first and 0 later.
> 2. If A took the drill off and hasn't committed yet, B still sees it as available and gets no warning.
> 3. After an `UPDATE 0`, the transaction is still open, and an `INSERT` of the loan would go in just the same.
> 4. With `BEGIN` before reading, the number you read doesn't change until your `COMMIT`.
> 5. While A has the drill reserved, B can lend a helmet without waiting.
> 6. Whoever waited with `FOR UPDATE` gets the number there was when they asked, so they'd better read again before deciding.
> 7. With the condition inside the `UPDATE` and a look at how many rows it changed, you don't need a `SELECT` beforehand to avoid lending too many.
> 8. If B waits with the condition in the `UPDATE` and A cancels, B can take the drill.
> 9. It's enough for A to read with `FOR UPDATE`. B can go on as in part 3 of the practice, because its `UPDATE` waits.

The next person is going to work with these notes: whatever you don't correct, they'll believe.
