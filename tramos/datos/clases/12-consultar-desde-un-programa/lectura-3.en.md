---
original: 31208f47cee0
---
# What the program does not delegate

## A name is not a value

Whoever is at the counter wants to choose how the list is ordered: by name or by surname. It looks like a case for another `?`:

```python
con.execute("SELECT apellido FROM socios ORDER BY ?", ("apellido",))
```

It runs without an error and the list comes out unordered. The parameter arrived as what it is, a value: the text `apellido`. The query asks for all the rows to be ordered by a fixed text, the same for all of them, and that puts none before another. In the place of a table it is more visible: `SELECT * FROM ?` gives a syntax error.

The reason is the same one that protects `D'Angelo`. SQLite interprets the query **before** receiving the values, and to do so it has to know which tables and columns it uses. A parameter can only take the place of a value. If it could be a name, the data would once again decide what the query does.

So the program supplies the name, by choosing among queries it has already written. This example orders the equipment:

```python
CONSULTAS_EQUIPOS = {
    "nombre": "SELECT nombre, disponibles FROM equipos ORDER BY nombre",
    "disponibles": "SELECT nombre, disponibles FROM equipos ORDER BY disponibles, nombre",
}

def equipos_ordenados(con, columna):
    if columna not in CONSULTAS_EQUIPOS:
        raise ValueError("columna no permitida")
    return con.execute(CONSULTAS_EQUIPOS[columna]).fetchall()
```

What the person typed is only **looked up** in the dictionary. It never reaches the database.

## A function for an agent

The group wants an agent to answer “what is there to borrow?”. An agent is a program that uses an AI model and can call the functions you give it. It can make mistakes, or follow a text it should not have. It is best for the function to do one single thing, and for not even the function to be able to write.

SQLite allows a file to be opened in **read-only mode**. Instead of the path, you give it an address, a URI, with `mode=ro` (*read-only*):

```python
from pathlib import Path

def abrir_solo_lectura(ruta):
    direccion = Path(ruta).resolve().as_uri() + "?mode=ro"
    return sqlite3.connect(direccion, uri=True)
```

- `from pathlib import Path` brings in a single thing from the `pathlib` module: `Path`, which handles paths. `resolve()` gives the full path and `as_uri()` writes it as an address, for example `file:///home/ana/datos12/agrupacion.db`. It also takes care of spaces and signs such as `#`.
- `uri=True` says that this is an address. If it is missing, depending on how SQLite was compiled, it may be taken as the name of a new file.
- If the file does not exist, it gives an error instead of creating an empty database.

## How to check that it cannot write

By trying to write. But an attempt that fails is not enough: it may have failed for another reason, such as a member who does not exist or a misspelled table. Two things are needed:

1. **A control:** the same statement, with the same values, works on an ordinary connection.
2. **The reason:** on the read-only connection, the error says `attempt to write a readonly database`.

## How far it goes

`mode=ro` limits **that connection**. It does not limit the agent or the file:

- **It reads everything.** The same connection can read the members’ email addresses. What protects the addresses is that the function has a fixed query and does not return them.
- **It depends on the query being fixed.** If the function ran any SQL it was sent, the mode would not be enough: any table could be read. And if the connection stays open, it could also write: the `ATTACH` statement adds another database to the connection, and read-only mode does not apply to it. That is why the function receives a value and never a query.
- **The program chooses it.** If the agent can run its own programs as a user with write permission on the file, it can open it another way.

SQLite has no users or permissions of its own: the file’s are the ones that count. Databases with a server, such as PostgreSQL, do have them, and there the database sets the limit.

## You decide

The agent now has to say whether a member, whose number it is given, has any loans. Before the check, think about what the function would receive, what it would return and what it does not need to return.

## To take with you

- The query is fixed and the values travel separately. That way, no data is read as SQL.
- A parameter replaces a value, never the name of a table or a column. Names come from a list in the program.
- `with con` saves all or nothing if the exception leaves the block. The `try` goes outside.
- An attempt that fails proves a limit only if it failed because of that limit.

> **Source:** that a parameter takes the place of a value, from §4 of [SQL Language Expressions](https://www.sqlite.org/lang_expr.html); `mode=ro`, that it does not carry over to databases added with `ATTACH`, and that addresses are turned off unless requested, from [Uniform Resource Identifiers](https://www.sqlite.org/uri.html); that in SQLite the file’s permissions are the ones that count, from “GRANT and REVOKE” in [SQL Features That SQLite Does Not Implement](https://www.sqlite.org/omitted.html). All three are in the public domain. `uri=True` and the read-only error, from “How to work with SQLite URIs” in the [sqlite3 guide](https://docs.python.org/3/library/sqlite3.html), which is only linked. Giving each access the permissions it needs, from [Acceso Seguro a Bases de Datos](https://devguide.owasp.org/es/04-design/02-web-app-checklist/03-secure-database-access/), by OWASP, in Spanish, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: a summary of one point on the list. The case and the programs are our own.
