---
original: e4e5ace9ec33
---
# Joining by time

Fictional case. The Biblioteca Rodante Amancay, a travelling library, keeps the sign-ins to its machines and to its catalogue database. With those records you practise looking for five failed sign-ins and then a successful one, by the same identity, within ten minutes. The program reads files and uses SQLite: it opens no connections, needs no special permissions and writes nothing outside `trabajo/`.

You need Python 3.9 or later, which already comes with SQLite. Nothing gets installed and no accounts are needed. On Windows the command may be `py` instead of `python3`.

The program and its messages are in Spanish.

## The files

| File | What it is |
| --- | --- |
| `datos/veinte.csv` | Twenty sign-ins from the morning of 17 November 2026. That morning’s signals are complete and were taken out so that it fits on one page. |
| `datos/bordes.csv` | The whole of 18 November, with the signals from these two sources, and the backups from the six previous nights. |
| `datos/identidades.csv` | Whose each account name is in each source, from when and until when. |
| `taller.py` | Prepares the databases, shows the sign-ins, runs your queries and checks them. |
| `preparar.sh` and `check.sh` | Bash shortcuts for `taller.py preparar` and `taller.py comprobar`. |

`revisar.py` has the count used for checking: open it after part 5. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before finishing.

Both databases have two tables, `eventos` (events) and `identidades` (identities), and a view, `ingresos` (sign-ins). A view is a saved query that you use like a table. This one has only the sign-ins, each with its `identidad`. Times are in UTC.

## Using it

From this folder:

```sh
python3 taller.py preparar
python3 taller.py mostrar
python3 taller.py mostrar --base bordes
bash check.sh a-mano
python3 taller.py correr trabajo/regla.sql
python3 taller.py correr trabajo/regla.sql --base bordes
python3 taller.py correr trabajo/a-tal-hora.sql --base bordes --corte 2026-11-18T14:40:00Z
bash check.sh regla
bash check.sh
```

`bash check.sh`, on its own, checks the four parts: `a-mano` (by hand), `por-hora` (by hour), `regla` (rule) and `a-tal-hora` (at such a time). For the queries it doesn’t look at how they’re written: it does the same count in Python, event by event, and compares. It uses the two databases from the class and twelve more, made at random on each run.

In the queries you can add columns, and the order of the rows doesn’t matter. Rows with the verdict `no` are also fine. In `a-mano.txt`, `alert` and `doubtful` are accepted too.

To start again, rename `trabajo/` and run `preparar` once more.

## If something fails

- **`No such file or directory`** or **“Falta la base”**: you’re not in the lab folder, or you still have to run `preparar`.
- **“todavía no tiene una consulta”** (it has no query yet): the file only has the comments at the start. Write below them and save.
- **“Falta la columna”** (a column is missing): the names have to be the ones the file asks for. You set them with `AS`.
- **`no such column`**: check the name, and that texts go between single quotes, like `'fallo'`.
- **`misuse of window function`** or **`misuse of aliased window function`**: you used the result of a window in the `WHERE` of the same query. Give that query a name with `WITH` and filter outside.
- **`near "PARTITION": syntax error`** or **`RANGE with offset PRECEDING/FOLLOWING requires one ORDER BY expression`**: check the brackets and the order: `PARTITION BY`, `ORDER BY` with a single term, `RANGE`. The message from `preparar` gives your SQLite version, which has to be 3.28.0 or later.
- **“no tendría que salir”** (it shouldn’t come out) or **“falta”** (missing): look for that sign-in with `mostrar` and count by hand. If it says it fails with other records, they’re in `trabajo/otra.db`: use `--base otra`.
- **A case of exactly 600 seconds doesn’t come out**: it may be the conversion. `julianday` returns fractions of a day and decimals get lost when you subtract; with `strftime('%s', …)` they’re whole seconds.
- **`(0 filas)` (0 rows) and no error**: check that `'éxito'` has its accent and `'señal'` its ñ, because `'exito'` is a different text. If they do, check that the seconds are numbers: `strftime` returns text, so you need the `CAST`.

## Maintenance

`bash probar.sh` does the practice in a temporary folder: it solves the four parts, accepts other ways of writing the rule, rejects the most likely mistakes and compares the outputs published in the class with the ones that come out. It doesn’t touch `trabajo/`.

The records are written by hand. The people, the accounts and the addresses are made up.
