---
original: 4c4ff8d73411
---
# Half a move

## Two changes that are a single one

Fictional case. A workshop that restores carousels has two sites, the shed (`galpon`) and the square (`plaza`). It uses gouges to carve the horses, and each site hangs them on the hooks of a tool board. How many there are at each place is in a **database**: here, a file with tables that is handled by a program called SQLite.

The table is called `sedes` (sites) and has one row per site; `gubias` are the gouges. This is how it looks in the SQLite shell, where you type statements in a language called SQL. `SELECT` asks for data without changing it:

```text
sqlite> SELECT sede, gubias FROM sedes;
galpon|20
plaza|10
```

4 gouges have to be sent from the shed to the square. That’s two `UPDATE`s, the statement that changes rows that already exist. `SET` says which column changes and to what value, and `WHERE`, in which rows:

```sql
UPDATE sedes SET gubias = gubias - 4 WHERE sede = 'galpon';
UPDATE sedes SET gubias = gubias + 4 WHERE sede = 'plaza';
```

A program runs the first and is killed: someone stopped it, the machine froze, it doesn’t matter. When you look again:

```text
galpon|16
plaza|10
```

There were 30 gouges and now the database says 26. No row has an impossible value and no error appeared. To the workshop, the two changes were a single thing, a move. To the database they were two separate statements, and nobody told it that they went together.

## Telling the database that they go together

A group of statements that is carried out entirely or not at all is a **transaction**. It’s written with three words:

- `BEGIN` opens it.
- `COMMIT` closes it and saves all its changes.
- `ROLLBACK` closes it and undoes all its changes.

```sql
BEGIN;
UPDATE sedes SET gubias = gubias - 4 WHERE sede = 'galpon';
UPDATE sedes SET gubias = gubias + 4 WHERE sede = 'plaza';
COMMIT;
```

If you don’t write `BEGIN`, there are transactions all the same: SQLite opens one for each statement and saves it as soon as it finishes. That’s why the first `UPDATE` was saved on its own. PostgreSQL, another database program, does the same.

## A worked case: cutting at each place

What’s left if the program is killed at each point? We always start with shed 20 and square 10.

| It’s cut off after | Without `BEGIN` or `COMMIT` | With `BEGIN` and `COMMIT` |
| --- | --- | --- |
| `BEGIN` | doesn’t apply | 20 and 10 |
| the first `UPDATE` | **16 and 10** | 20 and 10 |
| the second `UPDATE` | 16 and 14 | 20 and 10 |
| `COMMIT` | doesn’t apply | 16 and 14 |

Read the last column from top to bottom. There are only two possible results, what was there before or the whole move, and what separates them is `COMMIT`. In the third row both `UPDATE`s had already run and still nothing was left: running isn’t saving.

When there are no in-between results, the transaction is said to be **atomic**.

And who does the undoing, if the program is no longer there? SQLite. While the transaction is open it can keep, in a file next to the database whose name ends in `-journal`, what it needs to go back. The next time someone opens the database, it uses it if needed. If you see that file after a cut, don’t delete it or separate it from the database.

## A program that opens transactions without telling you

Some tools write `BEGIN` for you. Python’s `sqlite3` module, unless you tell it otherwise, opens a transaction before an `UPDATE`, and then expects the program to close it. If the program ends without doing so, the change is lost even if nothing was cut off.

In the practice that would hide what we want to see. That’s why the program we give you connects with `isolation_level=None`, which asks Python not to open any on its own. Before trusting a tool, look in its documentation for what it does.

> **Source:** the example of the changes that go together and what it means for them to be atomic, adapted from [§3.4 of the PostgreSQL 17 documentation](https://www.postgresql.org/docs/17/tutorial-transactions.html), by The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/); changes: a different case, a summary and the table of cuts. SQLite’s automatic transactions, from §2 of [Transaction](https://www.sqlite.org/lang_transaction.html), and the `-journal` file, from §§3.5 and 4.2 of [Atomic Commit In SQLite](https://www.sqlite.org/atomiccommit.html); both are in the public domain. What the Python module does, from its [documentation](https://docs.python.org/3/library/sqlite3.html), which is only linked. The case is our own, and the numbers are real output from this class’s lab.
