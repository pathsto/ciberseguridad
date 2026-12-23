---
original: d4d8dc76f244
---
# The database guide

Fictional case. Iara moved the repairs application to a database, as in the practice, with `IF NOT EXISTS` in the three tables. This guide is for whoever carries on. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you’d do and what you expect to see. For the correct ones, write what supports them.

> **Guide to the repairs database**
>
> 1. If the tables are created and have no rows, `/arreglos` answers 200 and shows the notice.
> 2. Foreign keys are turned on in `conexion()`, because the `PRAGMA` holds only for the connection that asks for it.
> 3. If the file’s name is misspelled in `DATABASE`, `sqlite3.connect` warns that it doesn’t exist.
> 4. After restarting the server, the page shows the same because the data are in `arreglos.db`.
> 5. If another program changes a repair and hasn’t committed yet, our page goes on showing what was there before.
> 6. Running `crear-base` twice doesn’t delete any repair.
> 7. A new column in `esquema.sql` reaches the table that already exists when `crear-base` is run.
> 8. The `ORDER BY` can be removed: SQLite always returns the newest row first.
> 9. In the detail, `fetchone()` doesn’t fail if the repair isn’t there: our function has to decide the 404.

Whoever receives the application is going to follow this guide to the letter: what you don’t correct, they’ll do.
