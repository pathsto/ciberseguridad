---
original: 2eae1e8aa4d4
---
# Two writes that count together

## One loan is two changes

Lending a telescope changes two tables: a row is added to `prestamos` and one is subtracted in `equipos`. If only the first part is saved, the database says two telescopes are left when there is one.

That is what a **transaction** is for: a group of changes that is saved whole or not saved at all. `COMMIT` saves; `ROLLBACK` undoes. What remains is who chooses between the two when the program is halfway through and something fails.

## What can fail

The database has rules of its own, called **constraints**:

- `CHECK (disponibles >= 0)`: a quantity cannot become negative.
- `REFERENCES socios (id)`: the member on the loan has to exist. It is a **foreign key**.

SQLite does not check foreign keys unless you ask it to, and you have to do it **on every connection**. That is why the program always opens the database with a function of its own:

```python
def abrir(ruta):
    con = sqlite3.connect(ruta)
    con.execute("PRAGMA foreign_keys = ON")
    return con
```

`PRAGMA` is SQLite’s statement for changing its settings. Another program that opens the same file without that line can save a loan for a member who does not exist.

## An error that can be caught

When a rule is not met, `execute` does not return a value: it raises an **exception**. The program stops following the lines in order and looks for someone to handle it. If there is nobody, it stops and shows the error. To handle it:

```python
try:
    numero = registrar_prestamo(con, 99, 1, "de noche")
    print("préstamo", numero)
except sqlite3.IntegrityError as error:
    print("rechazado:", error)
```

```text
rechazado: FOREIGN KEY constraint failed
```

Python tries what is in `try`. At the line that fails, it jumps to `except` and does not do the rest: the first `print` does not run. `sqlite3.IntegrityError` is the exception for constraints. Only that one is caught: a typo in the query is a different one, `OperationalError`, and it should be seen.

## Who saves and who undoes

The connection can be used with `with`, which marks a block and does something on leaving it:

```python
with con:
    ...  # first write
    ...  # second write
```

- If the block ends well, `with con` does a `COMMIT`.
- If an exception **leaves** the block, it does a `ROLLBACK`, and the exception travels on to whoever catches it.

The module opens the transaction by itself, before the first `INSERT`, `UPDATE` or `DELETE`. And `with con` does not close the connection: `con.close()` still does that.

The key word is “leaves”. If you put the `try` **inside** the `with`, the `except` catches the exception before it reaches the edge. As far as `with` can tell, the block ended well: it does a `COMMIT` and saves half. The `try` goes outside, around the call.

## To complete: recording a loan

Five parts are missing. You will complete them in the practice:

```python
def registrar_prestamo(con, socio_id, equipo_id, nota):
    ____:
        cursor = con.execute(
            "INSERT INTO prestamos (socio_id, equipo_id, nota) VALUES (____)",
            ____)
        con.execute(
            "UPDATE equipos SET disponibles = disponibles - 1 WHERE id = ____",
            ____)
    return cursor.lastrowid
```

`execute` returns a **cursor**, the object that carries the result. `cursor.lastrowid` is the `id` of the row just added.

The function catches nothing. It reports a failure by letting the exception out, and whoever calls it decides what to show.

## What no exception reports

An `UPDATE` whose `WHERE` finds no rows **does not fail**: it changes zero rows and carries on. `with con` accepts it. Nothing else is needed here, because equipment that does not exist already stopped the `INSERT` through its foreign key. Where there is no such rule, the program has to look at how many rows it changed, with `cursor.rowcount`, and raise an exception itself if it is not the expected number:

```python
if cursor.rowcount != 1:
    raise ValueError("no existe ese equipo")
```

`raise` raises an exception. `ValueError` is the one Python provides for a value that is no good.

**If you read the Python guide,** you will see that since version 3.12 it recommends opening with `autocommit=False`. This class uses the default mode. Do not mix them without checking: with `autocommit=False` there is always a transaction open, and there the `PRAGMA` in `abrir` has no effect and gives no error.

> **Source:** what `with con` does, when the transaction is opened and what version 3.12 recommends, from “How to use the connection context manager” and “Transaction control” in the [sqlite3 guide](https://docs.python.org/3/library/sqlite3.html); `try`, `except` and `raise`, from [Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html), §§8.3 and 8.4. Both are by the Python Software Foundation and only linked. That foreign keys are turned on per connection and cannot be changed in the middle of a transaction, from §2 of [SQLite Foreign Key Support](https://www.sqlite.org/foreignkeys.html); that a constraint undoes only its own statement, from [ON CONFLICT](https://www.sqlite.org/lang_conflict.html). Both are in the public domain. The case and the programs are our own.
