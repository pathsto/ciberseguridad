---
original: 5f2a7827b9a8
---
# One more column in a table with rows

## The file that creates the tables arrives late

Fictional case. A neighbourhood seed bank records its packets in a SQLite database, a file with tables. This is `sobres` (packets), with its species and quantity:

| id | especie | cantidad |
| --- | --- | --- |
| 1 | Albahaca (basil) | 40 |
| 2 | Zapallo (squash) | 12 |
| 3 | Acelga (chard) | 75 |

Now they want to know where each packet came from. Is it enough to add `origen` (origin) to the `CREATE TABLE` that builds the database? For a new database, yes. It does nothing to the one that already exists: with `IF NOT EXISTS`, the statement sees there’s a table with that name and finishes; without it, it fails. Deleting the table and creating it again loses the packets.

What’s needed is a program that changes the tables **and keeps what they have**. That’s a **migration**.

## Adding the column

```sql
ALTER TABLE sobres ADD COLUMN origen TEXT;
```

`ALTER TABLE` changes the shape of a table that’s already there. `ADD COLUMN` adds a column to it, always at the end. The three rows are still there. What do they say in `origen`? It depends on how the column is written. `sin dato` means “no data”:

| The new column | The old rows | A new row that doesn’t name it |
| --- | --- | --- |
| `origen TEXT` | `NULL`, no value | `NULL` |
| `origen TEXT DEFAULT 'sin dato'` | `sin dato` | `sin dato` |
| `origen TEXT NOT NULL DEFAULT 'sin dato'` | `sin dato` | `sin dato`; and if someone sends `NULL`, the database rejects it |
| `origen TEXT NOT NULL` | It isn’t added | |

`DEFAULT` gives the default value. `NOT NULL` forbids it from being missing. The last line forbids it from being missing and doesn’t say what to put in the three rows that are already there. SQLite doesn’t guess:

```text
Cannot add a NOT NULL column with default value NULL
```

Nothing changed: the table is still as it was.

And there’s a trap here. **If the table has no rows, that same statement works.** Whoever tests their migration on a freshly created database sees it pass, and the error appears the day they run it on the real data. A migration is tested with rows.

## The default value also claims something

What about `DEFAULT 'propio'` (our own)? It makes no difference to the database. But from that day on the table would say that the basil, the squash and the chard are home-grown, and nobody checked. The default value is written once and speaks for **all** the old rows. `sin dato` makes nothing up.

Sometimes the organisation does make a decision: “whatever nobody classified is treated as normal”. That’s fine, and it has a cost: afterwards you can’t tell what someone looked at from what nobody looked at.

## A number to know how far it has got

How does the program know whether that database already has the change? SQLite keeps in each file a whole number for anyone who wants to use it: `user_version`. It starts at 0, and SQLite neither looks at it nor changes it.

```sql
PRAGMA user_version;
PRAGMA user_version = 1;
```

The first line reads it; the second changes it. That’s how migrations get numbered: number 1 takes the database from version 0 to 1; the next one, from 1 to 2. Each one looks at the number before starting. If its change is already done, it does nothing.

It’s a note, not a check. If someone writes `1` without adding the column, the database says 1 and the column isn’t there.

## When adding isn’t enough

`ADD COLUMN` doesn’t do everything. It can’t add a `UNIQUE` column, for example. SQLite also has statements for changing a name and for removing a column. For almost everything else, its documentation gives a recipe: create a new table with the right shape, move the rows to it, delete the old one and give its name to the new one, all in a single transaction. In this class, adding is enough.

> **Source:** which columns can be added, which value the old rows read and the recipe for the other changes, from “ALTER TABLE ADD COLUMN” and “Making Other Kinds Of Table Schema Changes”, in [ALTER TABLE](https://www.sqlite.org/lang_altertable.html); `user_version`, from [PRAGMA](https://www.sqlite.org/pragma.html#pragma_user_version). Both, from the SQLite project, in the public domain. Changes: translation, summary and our own examples. The page makes no distinction between an empty table and one with rows; that the statement works on the empty one was checked in the lab’s test, with SQLite 3.45.1.
