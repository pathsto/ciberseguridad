---
original: 69f2021fd4b9
---
# All or nothing, with its number and its copy

## Two changes that are really one

The packets’ migration has two changes: adding the column and raising the number. What happens if the computer switches off between one and the other?

A **transaction** is a group of changes that are all saved or none are: `BEGIN` opens it, `COMMIT` confirms it and `ROLLBACK` undoes it. In SQLite, `ALTER TABLE` and `user_version` go in there too. Look at the difference:

| It’s cut after | Without a transaction | With a transaction |
| --- | --- | --- |
| the copy | No column, version 0 | No column, version 0 |
| the `ALTER` | **With the column, version 0** | No column, version 0 |
| the `PRAGMA` | With the column, version 1 | No column, version 0 |
| the `COMMIT` | | With the column, version 1 |

The row in bold is the one that hurts. The database says it still has to be migrated, so the next run tries and stops: `duplicate column name: origen`. And it will always stop, until someone fixes it by hand. With the transaction there are only two possible endings, and from both of them you can run it again.

## Python doesn’t open the transaction for you

This code looks right:

```python
con = sqlite3.connect("semillas.db")
with con:
    con.execute("ALTER TABLE sobres ADD COLUMN origen TEXT NOT NULL DEFAULT 'sin dato'")
    con.execute("PRAGMA user_version = 1")
```

It protects nothing. `with con:` commits or undoes the transaction **that is open**; it doesn’t open any. And the `sqlite3` module, just as it comes today, opens one on its own only before `INSERT`, `UPDATE`, `DELETE` or `REPLACE`. There’s none of those here, so the `ALTER` is saved as soon as it finishes.

The way out is to write it yourself. With `isolation_level=None`, Python doesn’t open transactions on its own, and `con.execute("BEGIN")` opens yours. Watch out for `executescript` too: before starting, it commits whatever was pending.

## The copy goes first

The transaction covers a cut. It doesn’t cover a migration that ends well and did something you didn’t want. That’s what the copy is for:

```sql
VACUUM INTO 'antes-de-1.db';
```

It creates a new file with everything that was committed, at one consistent moment. It has three conditions:

- **It goes before the `BEGIN`.** Inside a transaction, SQLite answers `cannot VACUUM from within a transaction`.
- **The file has to be new.** If it already exists and has data, it answers `output file already exists` and leaves it alone. A migration that is cut and retried needs **another name on each attempt**, for example with the date and time. `antes-de-1` means “before 1”.
- **It has to have finished.** If the power goes out while it copies, that file may be left incomplete.

One gap remains: whatever someone adds between the copy and the `BEGIN` isn’t in the copy. That’s why the application is closed before migrating.

## To complete

Think about what goes in each `…` and why. `nombre_nuevo` returns a name that hasn’t been used. The first reason is written.

```python
def migrar(ruta):
    con = sqlite3.connect(ruta, isolation_level=None)
    if con.execute("PRAGMA user_version").fetchone()[0] >= …:
        return
    con.execute("VACUUM INTO ?", (nombre_nuevo(ruta),))
    con.execute("…")
    try:
        con.execute("ALTER TABLE sobres ADD COLUMN origen TEXT NOT NULL DEFAULT 'sin dato'")
        con.execute("PRAGMA user_version = 1")
        con.execute("COMMIT")
    except Exception:
        con.execute("…")
        raise
```

1. In the first gap goes `1`: it’s the number this migration leaves, so a database that already has it doesn’t need it.
2. In the second goes … It’s after the copy because …
3. In the third goes … And the `raise` below is needed because, without it, whoever runs the program …

> **Source:** `VACUUM INTO`, that it asks for a new or empty file and that a cut may leave it incomplete, from “VACUUM with an INTO clause”, in [VACUUM](https://www.sqlite.org/lang_vacuum.html), from the SQLite project, in the public domain; changes: translation, summary and our own examples. When the Python module opens a transaction, and what `with` and `executescript` do, from the [sqlite3 documentation](https://docs.python.org/3/library/sqlite3.html), by the Python Software Foundation, which is only linked; it warns that this mode will change in a future version. In 3.15 it’s still as told here. When it changes, Python will open the transaction by itself, and the program in “To complete” will stop at `VACUUM INTO` with `cannot VACUUM from within a transaction`. The table of cuts, the example with `with` and the messages were checked in the lab’s test.
