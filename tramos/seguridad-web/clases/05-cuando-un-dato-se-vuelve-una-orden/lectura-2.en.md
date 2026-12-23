---
original: 0f585ee8f837
---
# What cannot go as a parameter

## Sorting by a chosen column

The screen lets you choose the order of the list: by date, by title or by cost. The program receives that word and pastes it:

```python
"SELECT ... WHERE cliente_id = ? ORDER BY " + orden
```

The three questions give the same answers as before: the database reads it, the word comes from outside and it is pasted. The screen offering only three does not help, because the request can be built without the screen. With `id LIMIT 1`, the list shows a single repair.

It looks as if another `?` would be enough. It is not:

```python
con.execute("SELECT nombre FROM repuestos ORDER BY ?", ("precio",))
```

It gives no error, and it does not sort either. A parameter is always a **value**. The database understands “sort by the text `precio`”, which is the same in every row, instead of “sort by the column `precio`” (the price). The names of tables and columns, `ASC` and `DESC` are part of the command: they cannot travel separately.

## Choosing from a list of your own

If one part of the command has to change, your program writes it. The data that arrives is used only to choose:

```python
COLUMNAS = {"nombre": "nombre", "precio": "precio"}


def catalogo(con, orden):
    if orden not in COLUMNAS:
        raise ValueError("Ese orden no está en el menú.")
    return con.execute(
        "SELECT nombre, precio FROM repuestos WHERE visible = 1 ORDER BY " + ____).fetchall()
```

It is an **allowlist**: it says what gets in, and everything else stays out without being named. The message says that the order is not on the menu. Think about what goes in the gap. More than one answer works, and one makes it clearer where the pasted text came from.

Notice that there is still a `+`. **Pasting is not the flaw.** The flaw is pasting something someone else wrote. You wrote `COLUMNAS`.

Nor is the list “every column that exists”. The `repuestos` table has `costo_compra`, the purchase cost, which the page does not show. If you can sort by it, the order tells you something about those costs. Only what the screen offers goes in.

## The data that was already inside

Ana can save a filter: a text to look for in the titles. The program saves it well:

```python
con.execute("INSERT INTO filtros (cuenta_id, texto) VALUES (?, ?)", (cuenta_id, texto))
```

The text stays in the database exactly as it was typed, doing nothing. Another day, another function reads it and builds the query:

```python
"... AND titulo LIKE '%" + filtro["texto"] + "%' ORDER BY id"
```

That is where it becomes a command. The `INSERT` was fine and the flaw is in another file, weeks later. It is usually called *second-order injection*.

Two conclusions:

- **Data coming from your database does not make it yours.** The same person wrote it. The second question is who wrote it, not where you read it from.
- **The fix goes where it is used.** Cleaning when saving leaves out the filters that were already there, and changes data that could be correct.

`LIKE` compares with a text pattern, where `%` means “anything”. With a parameter, the `%` signs go inside the value: `"%" + texto + "%"`. Between quotes, as in `'%?%'`, the `?` stops being a placeholder.

## A parameter does not make the data right

`costo < ?` with the value `barato` (“cheap”) does not change the command. It makes no sense either. The parameter answers “can it be read as a command?”, and validating answers “is it any use for this?”. Sometimes you need both.

> **Source:** which parts of a query do not accept parameters, the list of your own values and treating stored data the same way, adapted from “Primary Defenses” and “Introduction” in the [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary, translation and our own examples. The name *second-order injection*, from [SQL injection](https://portswigger.net/web-security/sql-injection), by PortSwigger; link only. The case and the programs are our own. That `ORDER BY ?` does not sort and that `'%?%'` gives an error is checked by the lab’s automatic test, with SQLite.
