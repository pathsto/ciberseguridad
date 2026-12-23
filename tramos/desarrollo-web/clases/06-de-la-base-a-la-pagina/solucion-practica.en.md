---
original: 16a2449dcc22
---
# A reference solution

There are many correct solutions. Compare what each request answers, not the lines. The output is from the lab’s test, run in the CI on 23 December 2026 with Python 3.12.3, Flask 3.1.3 and SQLite 3.45.1.

## 1. Read and prepare

- The sentence: “In web applications this connection is typically tied to the request”. The connection is tied to the request.
- The lines are the two that begin with `DROP TABLE IF EXISTS`, one per table. The text describing the command warns about it: “Clear the existing data and create new tables”. For a tutorial that starts from zero it’s fine. For a database with data, it isn’t.
- The order of the list: 13, 12, 9, 15, 7.

## 2. One connection per request

`conexion()`, `cerrar()` and the line that registers `cerrar` were missing. `base.py`, complete:

```python
import sqlite3

import click
from flask import current_app, g


def conexion():
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
        g.base.execute("PRAGMA foreign_keys = ON")
    return g.base


def cerrar(error=None):
    abierta = g.pop("base", None)
    if abierta is not None:
        abierta.close()


@click.command("crear-base")
def crear_base():
    with current_app.open_resource("esquema.sql") as archivo:
        conexion().executescript(archivo.read().decode("utf-8"))
    click.echo("Listo.")


def registrar(app):
    app.cli.add_command(crear_base)
    app.teardown_appcontext(cerrar)
```

- The foreign keys are `arreglos.creado_por` and `sesiones.persona_id`. Both point to `personas`.
- The `PRAGMA` line goes inside the `if`, next to the one that opens: every new connection comes out set up. Putting it in `crear_base` would turn the keys on in a connection that is closed right away.
- In `conexiones.py`, the plain connection gives 0 and the application’s gives 1. It’s the same file: the check isn’t stored there, each connection asks for it. That’s why the application rejects the repair by person 999.

**What this doesn’t prove:** that other programs that open `arreglos.db` have the keys turned on. Each one has to ask for it.

## 3. The list and the detail

`app.py`, complete:

```python
import os

from flask import Flask, abort, render_template

import base


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.path.join(app.root_path, "arreglos.db")
    app.config.update(config or {})
    base.registrar(app)

    @app.get("/arreglos")
    def ver_lista():
        filas = base.conexion().execute(
            "SELECT id, titulo, sector, estado, creado_en FROM arreglos"
            " ORDER BY creado_en DESC, id DESC"
        ).fetchall()
        return render_template("lista.html", arreglos=filas)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        fila = base.conexion().execute(
            "SELECT id, titulo, detalle, sector, estado, creado_en FROM arreglos"
            " WHERE id = ?",
            (numero,),
        ).fetchone()
        if fila is None:
            abort(404, description="Ese arreglo no está en la base.")
        return render_template("detalle.html", arreglo=fila)

    return app
```

In `templates/lista.html` only what’s inside `<tbody>` changes. The notice says “There are no repairs loaded yet”:

```html
        <tbody>
          {% for arreglo in arreglos %}
          <tr>
            <td><a href="/arreglos/{{ arreglo.id }}">{{ arreglo.titulo }}</a></td>
            <td>{{ arreglo.sector }}</td>
            <td>{{ arreglo.estado }}</td>
            <td>{{ arreglo.creado_en }}</td>
          </tr>
          {% else %}
          <tr>
            <td colspan="4">Todavía no hay arreglos cargados.</td>
          </tr>
          {% endfor %}
        </tbody>
```

- Empty, the page gives 200 and shows the notice. After `cargar.py`, reloading is enough: the next request asks again.
- Without `ORDER BY`, in this test the rows came out by number: 7, 9, 12, 13, 15. With `ORDER BY id DESC`, 15 comes first, and it’s one of the oldest. With `creado_en DESC` alone, nobody decides the order between 12 and 13.
- It’s also fine to put the notice with `{% if %}` outside the table, to write the parameter with a name, `:numero`, or to use `fetchall()` in the detail and look at whether anything came.
- The list doesn’t show who asked for the repair or their contact. The query doesn’t bring them either: what isn’t asked for can’t appear by mistake.

## 4. Creating without deleting

- The second time, the command stops with `sqlite3.OperationalError: table personas already exists`. Nothing was lost: the page still shows five.
- With the `DROP` lines in that order, the command answers `Listo.`, just like the first time, and the page shows the notice that there are no repairs. The most dangerous case is the one that gives no error. With `personas` in first place, the foreign keys stop it, because there are repairs pointing there; with the keys turned off, it would delete too.
- The reference solution: `IF NOT EXISTS` in the three tables of `esquema.sql`. The first one ends up like this:

  ```sql
  CREATE TABLE IF NOT EXISTS personas (
  ```

  It gains that it can be run without fear. It doesn’t solve changes: if a column is added to `esquema.sql` tomorrow, the command says `Listo.` and the old table stays the same.
- Other good decisions: ask first whether the tables are there and say “they were already there, I did nothing”; or let it fail, which doesn’t delete either. The second one scares whoever reads the error, and it’s worth explaining it in the README. What doesn’t meet the conditions is looking only at whether the file exists: an empty `arreglos.db` exists and has no tables.

## 5. The cases

| Case | Observed | Why |
| --- | --- | --- |
| 1. Tables with no rows | 200, with the notice | The query works and returns zero rows |
| 2. `/arreglos/99` | 404, with your text | The route matches; the function didn’t find the row |
| 3a. Not committed | `en_curso` | The change exists only for the connection that made it |
| 3b. Committed | `cerrado` | The next request reads what is already stored |
| 4. After restarting | 5 rows | They’re in the file, not in the server’s memory |
| 5. `crear-base` again | 5 rows | The tables were already there and the command doesn’t delete |

After the restart, repair 9 is still `cerrado`. With the Python list it would have gone back to `en_curso`, which is what `datos.py` says.

**What this doesn’t prove:** that there’s a copy of the data. If `arreglos.db` is lost, everything is lost.

## 6. The toy library’s loans

1. **False.** `IF NOT EXISTS` is in `juegos`. The loans have a `DROP TABLE` further down: with a single loan loaded, the command deletes it. The games do stay.
2. **False.** The query has no `ORDER BY`, so nobody promised an order. Example: loan 1 from Monday and loan 2 from Tuesday. In the test, 1 came out first.
3. **False.** `fila` is left as `None`, the template writes the places blank and 200 comes out. Example: requesting `/prestamos/80` with the table empty.
4. **True.** `ver_prestamos` queries in each request and keeps nothing between one and another.
5. **False.** The schema has the rule, but this connection doesn’t turn it on and the value is 0. An `INSERT` with `juego_id` 999 goes in.
6. **True.** The `?` is in the query and the number goes in the tuple.

**The changes:**

```sql
CREATE TABLE IF NOT EXISTS prestamos (
```

instead of the loans’ `DROP` and `CREATE`; and in Python:

```python
def conexion():
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
        g.base.execute("PRAGMA foreign_keys = ON")
    return g.base


@app.get("/prestamos")
def ver_prestamos():
    filas = conexion().execute(
        "SELECT id, salio_en FROM prestamos ORDER BY salio_en DESC, id DESC"
    ).fetchall()
    return render_template("prestamos.html", prestamos=filas)


@app.get("/prestamos/<int:numero>")
def ver_prestamo(numero):
    fila = conexion().execute(
        "SELECT id, salio_en FROM prestamos WHERE id = ?", (numero,)
    ).fetchone()
    if fila is None:
        abort(404, description="Ese préstamo no está.")
    return render_template("prestamo.html", prestamo=fila)
```

**First, the `DROP`.** The other three can be corrected tomorrow without losing anything; a deleted loan doesn’t come back by itself. If you chose another one, look at whether your reason compares what can be recovered.

**The check:** in another folder, with a new database, create the tables, load one made-up game and one made-up loan, run `crear-base` and count. Before the change, one game and no loans are left; afterwards, one and one. Never on the toy library’s file.

> **Source:** the quoted sentences, from “Connect to the Database” and “Create the Tables”, in [Define and Access the Database](https://flask.palletsprojects.com/en/stable/tutorial/database/), by Flask, from Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). The code and the cases are our own.
