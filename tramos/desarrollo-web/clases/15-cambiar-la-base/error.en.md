---
original: cf13eca05d8e
---
# The migration notes

Fictional case. Dante migrated the repairs as in the practice: the `prioridad` column is `NOT NULL`, with `normal` by default; the copy has the date and time in its name, and the column and the number go in one transaction. The same `app_vieja.py` and `app_nueva.py` are in use. These notes are for whoever carries on. They’re tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you’d do and what you expect to see. For the correct ones, write what supports them.

> **Notes on migration 1**
>
> 1. The repairs that were already there were left as `normal`, even though nobody looked at them one by one to decide it.
> 2. There’s no need to write `PRAGMA user_version = 1`: SQLite raises that number when a table changes.
> 3. The copy is made before the `BEGIN`, because `VACUUM` doesn’t run inside a transaction.
> 4. If the process dies before the `COMMIT`, the column isn’t left behind, and the copy already made is.
> 5. If a migration ends well on a freshly created database, with no rows, it also ends well on ours.
> 6. Until the new code is ready, repairs can go on being added with the old code to the migrated database.
> 7. If the new page shows the priority wrong, the first thing is to go back to the copy: that fixes it.
> 8. The database and the copy having the same number of repairs doesn’t mean they have the same data.
> 9. Running the migration again, once it has ended well, neither changes the database nor leaves another copy.

Whoever receives the database is going to follow these notes to the letter: what you don’t correct, they’ll do.
