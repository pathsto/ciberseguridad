---
original: f1c74b2ac8c1
---
# Solution: the migration notes

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. SQLite doesn’t touch that number.** **Evidence:** the `PRAGMA` page says `user_version` is there for the application to use and that SQLite doesn’t use it. **Smallest test:** `python3 consultar.py antes-de-1.db "ALTER TABLE arreglos ADD COLUMN prioridad TEXT" "PRAGMA user_version"` answers 0. Without that line, the next run tries the change again and stops with `duplicate column name: prioridad`. **What was needed:** telling what the database does from what your program notes down.

**5. A database with no rows accepts changes that one with rows rejects.** Dante’s works on both, but the note speaks of any migration, and the next one is going to be tested with that rule. **Evidence:** part 2, step 3: the same statement, `NOT NULL` with no default value, passes with the table empty and fails with 300 repairs. **Smallest test:** those two requests. **What was needed:** asking what the real database has that the test one doesn’t.

**7. Going back to the copy doesn’t fix the page: it breaks it.** **Evidence:** the table in part 4. The new code with the old database gives 500, because it asks for a column that isn’t there. What was added afterwards is lost as well. **Smallest test:** `python probar_codigo.py` with the copy and the database, and look at the third combination. The first thing is to leave the database as it is and go back to the old code, or correct the new one. **What was needed:** separating what’s wrong, the code or the data.

## The correct ones that look like them

- **1** is correct: that’s what a default value does. That nobody looked at them is the cost of that decision.
- **3 and 4** are both correct. Inside a transaction, `VACUUM` answers with an error. And since the copy goes first, the cut doesn’t undo it: that’s why the retry needs another name.
- **6** speaks of the same two versions of the code as 7 and is correct: the old `INSERT` names its columns, and the database puts in `normal`.
- **8** is correct: the two repairs whose state changed don’t move any count.
- **9** is correct: the number is looked at before copying.

The shortcuts don’t work: there are pairs with both correct, 5 has no pair, and the two longest, 1 and 9, are correct.

> **Source:** that SQLite doesn’t use `user_version`, from [PRAGMA](https://www.sqlite.org/pragma.html#pragma_user_version), from the SQLite project, in the public domain. The case is our own, and the smallest tests were run in the lab’s test.
