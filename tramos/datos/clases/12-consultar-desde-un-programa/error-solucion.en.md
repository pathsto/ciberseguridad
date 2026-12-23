---
original: 6335a3a5accf
---
# Solution: the notes on the loans program

The wrong ones are **4**, **6** and **8**.

## The three wrong ones

**4. Inside the `with`, the `try` causes half to be saved.** Both programs write “rechazado” (rejected) and carry on, which is why they look the same. The difference is in the database: `with con` undoes only if the exception **leaves** the block. **Evidence:** `estado.py` after `a_medias.py`, with two loans of the only tripod. **Minimal test:** on a new database, run `a_medias.py` and then `estado.py`; you expect one loan too many and the same number of units. **What it took to notice:** looking at what was saved, not at what was shown.

**6. A `?` carries a value, not the name of a column.** The query runs and orders by a fixed text, the same for all the rows. **Evidence:** the second line of `columna.py`: the surnames do not come out ordered. **Minimal test:** ask for the order by surname with `ORDER BY ?` and with the column written in the query, and compare. With other data they could match by chance; `SELECT ?` always shows it, because it repeats the text `apellido` in every row. **What it took:** not taking “it gave no error” for “it did what I wanted”.

**8. The attempt failed for another reason.** `FOREIGN KEY constraint failed` says that member 99 does not exist. What is more, it shows that the database got as far as checking the loan. On a read-only connection, the error is `attempt to write a readonly database`. With that message, the likely thing is that the connection from `abrir` was used. **Evidence:** the message from `lectura.py`. **Minimal test:** the same `INSERT` with a member and equipment that exist, on an ordinary connection, where it has to work, and on the agent’s, where it has to give the read-only error. **What it took:** reading the reason for the rejection, not just that there was one.

## The correct ones that look like them

- **1** and **2** are both correct: zero rows is a result, and an empty text is a value that is compared like any other.
- **3** is about the same block as 4 and has what the other lacks: the exception leaves.
- **5** is correct. The rule is written in the table, but SQLite checks it on the connections that turn it on. It says “could”, because it depends on how that other program opens the file.
- **7** is correct. The comma is what makes the tuple.
- **9** is correct and separates two limits: the mode prevents changes, and the fixed query decides what is seen.
