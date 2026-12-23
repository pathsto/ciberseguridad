---
original: 5b899cdbcb76
---
# An error in the middle closes nothing

## The database says no

At the square there are 10 gouges and 15 hooks. The table has a **constraint**, a rule that the database enforces on each row: there can’t be more gouges than hooks. It’s called `entran_en_el_tablero` (they fit on the board).

Someone wants to send 6. 16 don’t fit, so the database will reject the second `UPDATE`. This is the shell, just as it looks in SQLite 3.51:

```text
sqlite> BEGIN;
sqlite> UPDATE sedes SET gubias = gubias - 6 WHERE sede = 'galpon';
sqlite> UPDATE sedes SET gubias = gubias + 6 WHERE sede = 'plaza';
Runtime error: CHECK constraint failed: entran_en_el_tablero (19)
sqlite> SELECT sede, gubias FROM sedes;
galpon|14
plaza|10
```

It’s easy to think that the error cancelled everything, because we were inside a transaction. Look at the shed: it says 14. SQLite undid **only the statement that failed**. The subtraction is still there and the transaction is still open, waiting for someone to say how it ends.

## Seeing it isn’t having it saved

That 14 is seen by the connection that changed it. A **connection** is each program or window that has the database open. If another connection asks at that moment, it sees 20: the change isn’t saved yet.

How do you know whether the transaction is still open? A short test is to try to open another one:

```text
sqlite> BEGIN;
Runtime error: cannot start a transaction within a transaction
```

That error says there’s already one. And if you type `COMMIT` when there isn’t any, the error is `cannot commit - no transaction is active`.

## The two endings

From there, there are two ways to close:

```text
sqlite> COMMIT;                          sqlite> ROLLBACK;
sqlite> SELECT sede, gubias FROM sedes;  sqlite> SELECT sede, gubias FROM sedes;
galpon|14                                galpon|20
plaza|10                                 plaza|10
```

`COMMIT` saves whatever there is, and what there is is half a move. It doesn’t review whether the previous statements worked. `ROLLBACK` goes back to what was there before `BEGIN`.

Closing the shell without typing either of them also undoes the changes. It’s useful to know, but it’s better for the program to say it: that way it’s clear what it meant to do.

## Not every database does the same

In PostgreSQL, an error leaves the transaction **aborted**: you can’t go on as if nothing had happened, and to get control back you have to roll back. In SQLite you can keep typing statements, and `COMMIT` saves them. The same script can protect the data in one and leave it half done in the other.

There’s a rule that works in both: **if something failed, `ROLLBACK`**.

## To complete

We always start with shed 20 and square 10, inside a `BEGIN`, in SQLite. The first row is solved. Complete the other three:

| What happens | What’s saved | Why |
| --- | --- | --- |
| 6 are sent, the second `UPDATE` fails, `ROLLBACK` | 20 and 10 | `ROLLBACK` undoes the subtraction too |
| 6 are sent, the second `UPDATE` fails, `COMMIT` | … | … |
| 6 are sent, the second `UPDATE` fails, the window is closed | … | … |
| 5 are sent, both `UPDATE`s work, `ROLLBACK` | … | … |

Then say in which of the four the sum stops being 30.

> **Source:** that by default a constraint that fails undoes only its statement and leaves the transaction open, from “ABORT” in [The ON CONFLICT Clause](https://www.sqlite.org/lang_conflict.html); that closing the database undoes the transaction and that one can’t be opened inside another, from §2 of [Transaction](https://www.sqlite.org/lang_transaction.html), and that another connection doesn’t see unsaved changes, from §3.6 of [Atomic Commit In SQLite](https://www.sqlite.org/atomiccommit.html); all three, by the SQLite project, in the public domain. The aborted state, from [§3.4 of the PostgreSQL 17 documentation](https://www.postgresql.org/docs/17/tutorial-transactions.html), under the [PostgreSQL License](https://www.postgresql.org/about/licence/). The case, the table and the shell output are our own; the two endings were placed side by side.
