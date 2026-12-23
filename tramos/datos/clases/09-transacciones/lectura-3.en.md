---
original: 3d7c78d88a90
---
# Someone has to decide how it ends

## The program that warns and goes on

`BEGIN` and `COMMIT` are already in the workshop’s program. This is its main part. `cambiar` (change) adds an amount to a site and returns `True` if it worked. If the database rejects it, it shows a warning and returns `False`:

```python
con.execute("BEGIN")
cambiar("galpon", -6)
cambiar("plaza", 6)
con.execute("COMMIT")
print("Traslado terminado.")
```

The output says that the database rejected the change at the square, and then “Move finished”:

```text
La base rechazó el cambio en plaza: CHECK constraint failed: entran_en_el_tablero
Traslado terminado.
```

6 gouges are missing. The program found out about the error, showed it and went on to `COMMIT`. The transaction did what it was asked to. What’s missing is a decision: looking at how **each** step went before choosing between `COMMIT` and `ROLLBACK`.

The shell has the same problem. If you give it a file with one statement per line, after an error it goes on with the next one, and if the last is `COMMIT`, it saves half. With the `-bail` option it stops at the first error, doesn’t reach `COMMIT` and, on closing, undoes.

## The error that doesn’t appear

Now someone misspells the destination site:

```sql
UPDATE sedes SET gubias = gubias + 4 WHERE sede = 'plasa';
```

There’s no message. To the database, the request was met: it changed all the rows where the site is `plasa`, which are zero. If the program only handles errors, it reaches `COMMIT` and 4 gouges are lost.

That’s why it’s also worth looking at **how many rows** each statement **changed**. In Python, `rowcount` says so. In a move, each `UPDATE` has to change one. If it wasn’t one, `ROLLBACK`.

## Which check warns you

The sum of the sites is good for detecting half a move: it has to be 30 before and after. But look at what it answers: “no gouge was lost or appeared.” It doesn’t answer “the move was made.” If it was undone entirely, the sum is also 30. And if the move has a third step, such as writing it down in a list, the sum doesn’t notice that it’s missing.

Before choosing a check, ask yourself which failure would leave it the same.

## What’s left out

The transaction covers the changes in **that** database. If in the middle the program sent an email, `ROLLBACK` doesn’t bring it back. Nor does it move real gouges: the database can say 14 and there can be 13 on the board.

Nor does it know which things go together. That’s decided by whoever writes the program, and you can go wrong both ways: if you group too little, something is left half done; if you group too much, an error in one move undoes others that were fine.

## To decide without help

Fictional case. A program changes a person’s appointment: it deletes their Tuesday one, records one on Thursday and sends them a message with the new date. Thursday may be full, and then the database rejects the row.

Before the check, write down in which order you’d do things, where you’d open and close the transaction, what you’d look at before closing it and what’s left in the database if it’s cut off at each place. The reading doesn’t solve it.

## To take with you

- Without `BEGIN`, each statement is saved on its own. With `BEGIN`, nothing is saved until `COMMIT`.
- In SQLite, a constraint that fails undoes only its statement. The transaction is still open, and `COMMIT` would save half.
- The one who decides is the program: `COMMIT` if every step worked, `ROLLBACK` if any didn’t.
- Changing zero rows isn’t an error to the database. It may be one to you.

> **Source:** that the shell goes on after an error unless `.bail` is turned on, from §2 of [Command Line Shell For SQLite](https://www.sqlite.org/cli.html), by the SQLite project, in the public domain. `rowcount`, from the documentation of [Python’s sqlite3 module](https://docs.python.org/3/library/sqlite3.html), which is only linked. The program, the case and the output are our own, from this class’s lab.
