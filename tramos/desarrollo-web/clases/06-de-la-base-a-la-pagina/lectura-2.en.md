---
original: 804c2f03cc9f
---
# From the query to the page

## The list, in an order someone asked for

The choir wants to see first what was added last. The function asks for the rows and passes them to the template. `agregada_en` is the date each score was added:

```python
@app.get("/partituras")
def ver_partituras():
    filas = conexion().execute(
        "SELECT id, titulo FROM partituras ORDER BY agregada_en DESC, id DESC"
    ).fetchall()
    return render_template("partituras.html", partituras=filas)
```

**Without `ORDER BY`, the order is undefined.** SQLite’s documentation says so: if it isn’t asked for, there’s no promise. What’s misleading is that the rows often come out by number, and it looks as if it will always be like that. It can change without anyone touching the data: for example, if an index is added that suits SQLite to read.

`agregada_en DESC` puts the newest date first. And if two scores were added on the same date? With that column alone, which goes first is undefined again. `id DESC` breaks the tie, and since the `id` is never repeated, no doubt is left.

## When there are no rows

With the table empty, `fetchall()` returns an empty list. It isn’t an error, and the page comes out with 200. But whoever opens it sees a title and nothing else, and doesn’t know whether there are no scores or something broke. The templates’ `for` has a way out for that. The notice says “There are no scores yet”:

```html
<ul>
  {% for partitura in partituras %}
  <li>{{ partitura.titulo }}</li>
  {% else %}
  <li>Todavía no hay partituras.</li>
  {% endfor %}
</ul>
```

What comes after `{% else %}` is written **only if the `for` had no elements**.

Don’t confuse two situations. **Tables with no rows:** the query works and returns zero; the notice goes there. **No tables:** the query fails with `no such table` and the response is 500. The template can’t fix the second one: the database still has to be created.

## One row, or none

In the detail, the number comes in the address and goes into the query with a `?`, apart from the text. That way, the database always receives it as a value.

`fetchone()` returns the row or, if there isn’t one, `None`. And there’s a trap there: if the function passes that `None` to the template, there’s no error at all. `{{ partitura.titulo }}` finds nothing, writes nothing, and out comes a page with blank spaces and code 200. The one who knows the row is missing is the function, and it has to answer 404 before reaching the template.

The template also keeps quiet in another case: when it asks for a column the query didn’t bring. If the `SELECT` says `id, titulo` and the page writes `{{ partitura.voces }}`, it comes out blank. **Look for a gap in the page in the query before the data.**

## To complete

Fictional case: the inventory of a neighbourhood museum. *Piezas* are its pieces and *sala* is the room. `conexion()` is already made, like the choir’s. Think about what goes in each `…` and why. The first reason is written.

```python
@app.get("/piezas/<int:numero>")
def ver_pieza(numero):
    fila = conexion().execute(
        "SELECT id, nombre, sala FROM piezas WHERE id = …", (…)
    ).fetchone()
    if …:
        abort(404, description="Esa pieza no está en el inventario.")
    return render_template("pieza.html", pieza=fila)
```

1. In the first gap goes `?`, because the number was written by someone from outside and mustn’t be part of the query’s text.
2. In the second goes … and don’t forget the comma, because …
3. In the third goes … because, if the piece isn’t there, `fetchone()` …

> **Source:** that without `ORDER BY` the order is undefined, from §4 of [SELECT](https://www.sqlite.org/lang_select.html), by SQLite, in the public domain. `fetchall`, `fetchone` and placeholders, from the [sqlite3 guide](https://docs.python.org/3/library/sqlite3.html), by the Python Software Foundation; only linked. `{% else %}` in a `for`, from “For”, in [Template Designer Documentation](https://jinja.palletsprojects.com/en/stable/templates/#for), by Pallets, [BSD-3-Clause](https://github.com/pallets/jinja/blob/main/LICENSE.txt). Changes: translation, summary and our own examples. The index, the notice and the gaps were checked in the lab’s test.
