---
original: 52bd39667053
---
# The guide for the workshop’s programs

Fictional case. Delfina is going to leave the workshop’s programs in someone else’s hands and wrote them this guide. The database is SQLite, with the options it comes with by default, and the Python programs connect with `isolation_level=None`. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you’d run in the lab and what you expect it to give. For the correct ones, write what supports them.

> **Guide for the programs that change the database**
>
> 1. Without `BEGIN`, each `UPDATE` is saved as soon as it finishes. If the program is cut off after the first, that change no longer undoes itself.
> 2. With `BEGIN`, if the program is killed before `COMMIT`, the database goes back to what was there before, even if both `UPDATE`s had already run.
> 3. If a constraint rejects the second `UPDATE` of a transaction, SQLite undoes the first one too, and the program can go on with something else.
> 4. If a constraint rejects an `UPDATE` that changes many rows, none of them is left changed, not even the ones that met the rule.
> 5. An `UPDATE` that finds no rows gives an error, so handling the errors is enough to know whether things have to be undone.
> 6. If you type `BEGIN` and the shell answers that it can’t start a transaction within a transaction, there’s one open that nobody closed.
> 7. A `SELECT` can show a change that isn’t saved yet, if it’s run by the same connection that made the change.
> 8. If the sum of the sites is the same before and after running the program, the whole move was made.
> 9. If a program works with PostgreSQL and a statement fails inside the transaction, it can’t go on as if nothing had happened: it has to roll back.

Whoever receives the programs will follow this guide to the letter: what you don’t correct, they’ll put into code.
