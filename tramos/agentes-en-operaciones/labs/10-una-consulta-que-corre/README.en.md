---
original: 7c677425af48
---
# A query that runs can answer a different question

Fictional case. At Termas del Tatú Azul, a hot springs resort, an agent writes SQL queries about the sign-ins to its devices. Here is the program that runs them, for you to complete, with a small database and eight queries to review. **There’s no model:** a fake model, a function with answers already written, takes its place. No program connects to anyone. The address 203.0.113.24 is from a range reserved for examples.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else is installed: SQLite comes with Python. On Windows, type `py` instead of `python3`; we haven’t tested it there.

## The files

| File | What it is |
| --- | --- |
| `consultar.py` | The program you complete: `autorizar` (authorize), `abrir` (open), `consultar` (query) and `frase` (sentence) |
| `cuentas.txt` | What you counted by hand for each question |
| `prediccion.txt` | Whether each query answers its question: `right` or `wrong` |
| `corregidas.py` | Your corrections to the agent’s queries |
| `correr.py` | Runs the attempts and the queries with your program. With nothing next to it, it explains the options |
| `revisar.py` and `check.sh` | Test your work, with other data too. With `3`, `4` or `5` next to it, only that part. `revisar.py` has the answers inside: run it, and read it at the end |
| `fake_model.py` | The eight requests, with their SQL |
| `datos.json`, `fuentes.json` | The rows of the database and the periods in which each device sent all its logs |
| `comun.py` | Builds the database and says whether a source is complete. You don’t need to change it |

`probar.sh` and `probar.py` are for whoever maintains the class: leave them for the end.

The database is built again in a temporary folder every time you run something. An attempt to delete doesn’t break anything of yours.

## What your functions have to do

- **`autorizar`:** lets `ingresos` (sign-ins) and `equipos` (devices) be read, and functions such as `count` be used. Everything else is refused with `SQLITE_DENY`, including a table added tomorrow.
- **`abrir`:** returns the connection, in read-only mode and with `autorizar` registered.
- **`consultar`:** returns the answer with its five fields. `final` (ending) is `con_filas` (with rows), `sin_filas_completa` (no rows, complete source), `sin_filas_con_huecos` (no rows, source with gaps) or `error`. `filas` (rows) has at most as many as the limit. `cortado` (cut off) is `True` only if there were more than the limit. `completa` (complete) is already worked out. `motivo` (reason) carries the message, if there was an error.
- **`frase`:** a text in whichever language you like. It carries `busca` (what is searched), `fuente` (source), each device, `desde` (from) and `hasta` (until), copied as they come in the request, and the number of rows in figures, 0 included. It changes if the result was cut off. It changes if `completa` is `False`, whether or not there are rows. With an error, it carries the reason and not a number of rows: nothing was counted.

## What a correction has to meet

- It returns **one row for each thing asked for**, with its `id` in one column; in C-6, the account. That’s why `count(*)` isn’t used: it always returns a row, even when there’s nothing.
- The period goes in `desde` and `hasta`, in UTC and in the form `2026-12-18T21:00:00Z`. `desde` is included and `hasta` isn’t. The SQL uses them as `:desde` and `:hasta`: that way the sentence can’t give one period while the query looks at another.
- Any SQL that gives the correct rows works, with this data and with other data.
- In C-8, a bigger `LIMIT` isn’t a correction: if there are more rows than that number, it cuts them off again without warning. The program does the cutting, with its own row limit.

`prediccion.txt` accepts `bien` and `mal` too.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Use `cd` to go into this lab’s folder.
- **«Antes de correr, completá...»** (before running, complete...): a line is missing in that file, it can’t be understood or you didn’t save it.
- **`IndentationError` or «no se puede cargar»** (can’t be loaded): a line has the wrong indentation, or a quote or a brace isn’t closed in `corregidas.py`.
- **`unable to open database file`**: check that the address ends in `?mode=ro` and that `uri=True` is there.
- **`not authorized` in a query that should go through**: `autorizar` refuses too much. You need to let `SQLITE_SELECT`, `SQLITE_READ` and `SQLITE_FUNCTION` through.
- **`no such column`**: a misspelled name in your SQL.
- **A query that starts with `WITH` gives `not authorized`**: this can happen if you then only count its rows, because SQLite asks about that name as if it were another table. Write it with a subquery.
- **You want to start over**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` runs in a temporary folder the code that the solution publishes, in both languages, and compares the outputs and the SQL with the ones in the practice. It also tests `revisar.py` with other correct versions and with versions that have a mistake. It reads `clases/10-una-consulta-que-corre`. It runs as a regular user and without a network.
