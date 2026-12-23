---
original: e3411cc9f996
---
# The query on one side, the value on the other

## The surname that breaks the search

Fictional case. An amateur astronomy group lends telescopes and binoculars to its members. The data are in an SQLite database. Whoever is at the counter types a surname, and a Python program builds the query by gluing that text into the middle:

```python
consulta = "SELECT id, nombre, apellido FROM socios WHERE apellido = '" + apellido + "' ORDER BY id"
```

The programs in this class keep their names in Spanish: `consulta` is query, `socios` members, `nombre` name, `apellido` surname, `equipos` equipment, `disponibles` available, `prestamos` loans and `nota` note.

With `Luna` it works. With `D'Angelo`, the database receives this:

```text
SELECT id, nombre, apellido FROM socios WHERE apellido = 'D'Angelo' ORDER BY id
```

And the program stops with an error:

```text
sqlite3.OperationalError: near "Angelo": syntax error
```

In SQL, a text goes between single quotes. The database read `'D'` as the whole text and then ran into `Angelo`, which means nothing there. Bruno D’Angelo did nothing odd: that is his surname. The problem is that **part of the data was read as part of the query**.

This time there was a visible error. Another text could produce a query that is valid and different from the one intended. That risk is called **SQL injection**. The cause is the same, and so is the fix.

## A placeholder instead of the value

The query is written complete and fixed, with a `?` where the value goes. The value is handed over separately:

```python
consulta = "SELECT id, nombre, apellido FROM socios WHERE apellido = ? ORDER BY id"
filas = con.execute(consulta, (apellido,)).fetchall()
```

The `?` is a **placeholder**, and the value that takes its place is a **parameter**. SQLite interprets the query without the value: it already knows which table and which column it will look at. Then it receives `D'Angelo` as a text to compare. The apostrophe is one more character of that text, because nobody reads it as SQL again.

Two details:

- The `?` goes **without quotes**. `'?'` is a text that contains a question mark.
- Nothing in the surname needs to be removed or changed. If you changed it, you would be looking for someone else.

## The whole program, line by line

```python
import sqlite3

con = sqlite3.connect("agrupacion.db")
consulta = "SELECT id, nombre, apellido FROM socios WHERE apellido = ? ORDER BY id"
filas = con.execute(consulta, ("Luna",)).fetchall()
for fila in filas:
    print(fila)
con.close()
```

```text
(1, 'Marta', 'Luna')
(3, 'Celia', 'Luna')
```

1. **`import sqlite3`** brings in a **module**: a file with functions somebody already wrote. This one comes with Python and knows how to talk to SQLite. Its functions are used with its name in front: `sqlite3.connect`.
2. **`sqlite3.connect(...)`** opens the database and returns a **connection**. We keep it in `con`. If the file does not exist, it creates an empty one and says nothing: a typo in the name only shows up later, as `no such table: socios`.
3. **`con.execute(consulta, valores)`** asks that connection to run the query. The dot means “of this connection”.
4. **`("Luna",)`** is a **tuple**: a list of values that cannot be modified. It holds one value for each `?`, in the same order. **The comma is required when there is only one value.** Without it, `("Luna")` is a text in parentheses, and the module takes each letter as a value.
5. **`.fetchall()`** brings all the rows in a list. Each row is another tuple, with one column per position: `fila[2]` is the surname.
6. **`con.close()`** closes the connection.

## When there are no rows

If nobody has that surname, `fetchall()` returns `[]`, an empty list. **It is not an error.** Neither is searching for `""`, an empty text: it is a value like any other, and no member has it as a surname.

The program is the one that decides what to do with zero rows. If it carries on and asks for `filas[0]`, it stops there, far from the cause. And when telling the person, it is best to say what is known: “I did not find that surname”. “Not a member” promises more, because comparing with `=` is exact and `luna` is not equal to `Luna`.

> **Source:** placeholders, tuples and connection, from “How to use placeholders to bind values in SQL queries” and from `connect()` and `execute()` in the [sqlite3 guide](https://docs.python.org/3/library/sqlite3.html), by the Python Software Foundation; linked only. The idea of going through a short program line by line, from [Programming with Databases - Python](https://swcarpentry.github.io/sql-novice-survey/10-prog.html), by The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: another case, another program and our own explanations. What a parameter is for SQLite, from §4 of [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), in the public domain. The case and the output are our own.
