---
original: 37f01b97e3bb
---
# Solution: the database guide

The wrong ones are **3**, **7** and **8**.

## The three wrong ones

**3. It gives no warning: it creates an empty file.** The error arrives with the first query, and says something else: `no such table: arreglos`. **Evidence:** in part 2, `crear-base` created `arreglos.db` without anyone having made it before. **Smallest test:** `python -c "import sqlite3; sqlite3.connect('no-existe.db').close()"` ends without an error and leaves the file; afterwards, delete it. Whoever follows this sentence will look for the problem in the tables, when it’s in the name. **What was needed:** separating opening a file from reading a table.

**7. `IF NOT EXISTS` looks at the name and nothing else.** The table `arreglos` is already there, so that statement does nothing, and the command answers `Listo.`. **Evidence:** the `CREATE TABLE` page says that, if the table already exists, it has no effect. **Smallest test:** in a copy of the folder, add a column to `esquema.sql`, run `crear-base` and ask for that column: `no such column`. **What was needed:** not confusing “it ended without an error” with “it’s now as the file says”.

**8. Without `ORDER BY` no order is promised.** **Evidence:** SQLite’s documentation says it’s undefined. **Smallest test:** remove the `ORDER BY`, restart the server and request the list. In the lab’s test it came out 7, 9, 12, 13, 15: by number, and not from newest to oldest. Looking at the first one is enough: it’s neither 13 nor 12, which have the newest date. Afterwards, put it back. **What was needed:** telling what happened once from what someone guarantees.

## The correct ones that look like them

- **1** is correct, and differs from 3 in what is missing: there, rows are missing; in 3, the tables are.
- **6** is about the same command as 7 and is correct: it doesn’t delete. Not deleting and updating are two different things.
- **4 and 5** are both correct. Cases 4 and 3a support them.
- **2** is correct: `conexiones.py` gives 0 in the plain connection and 1 in the application’s.
- **9** is correct: `fetchone()` returns `None`, and without the `if` a blank page would come out with 200.

The shortcuts don’t work: there are pairs with both correct, 8 has no partner, and the wrong ones are neither the longest nor the shortest.

> **Source:** `IF NOT EXISTS`, from [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), and the undefined order, from §4 of [SELECT](https://www.sqlite.org/lang_select.html), both by SQLite, in the public domain. The case is our own.
