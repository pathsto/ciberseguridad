---
original: d30d2c8aa304
---
# Counting and summarizing by group

A small SQLite database and a short Python program that checks your queries. It opens no connections, needs no administrator permissions and changes nothing outside `trabajo/`. The workshop, the people and the logs are fictional.

You need Python 3.7 or newer. To write queries on the spot, you also need the SQLite console (`sqlite3`). For `preparar.sh` and `check.sh`, Bash.

From the root of your copy of the path:

```sh
cd tramos/datos/labs/05-contar-y-resumir
python3 taller.py preparar
sqlite3 -readonly -box -nullvalue NULL trabajo/taller.db
```

`preparar` creates the database and one file per request in `trabajo/`. With `-readonly`, the console won’t let you change the database. Inside the console, `.tables` shows the tables, `.read trabajo/por-cuenta.sql` runs a file and `.quit` leaves.

| Table | One row is… |
| --- | --- |
| `visitas` | a visit to a tower |
| `repuestos` | a part that was replaced on a visit |
| `intentos` | an attempt to get into the system |
| `permisos` | an area an account can open |
| `rechazos` | one or more rejections of the same card in the same minute; `veces` says how many |
| `turnos` | a shift a person works |

The files keep their Spanish names and comments. This is what each one asks for, with its columns in order:

| File | What it asks for | Columns |
| --- | --- | --- |
| `por-cuenta.sql` | How many failed attempts each account that failed at least once had | `cuenta`, `fallos` |
| `por-hora.sql` | How many failed attempts there were in each hour of each day when any failed. The hour is written with its date: `2026-09-14 09` | `hora`, `fallos` |
| `tres-o-mas.sql` | Which accounts failed three times or more in the same hour of the same day | `cuenta`, `hora`, `fallos` |
| `equipos.sql` | For each account that appears in `intentos`: how many attempts it made, in how many the device was recognized, and from how many different recognized devices it got in or tried to | `cuenta`, `intentos`, `con_equipo`, `equipos` |
| `con-areas.sql` | For each account that failed at least once: how many failed attempts it had and how many areas it can open. If it can’t open any, write 0 | `cuenta`, `fallos`, `areas` |
| `puerta.sql` | How many times the door rejected each card that appears in `rechazos` | `tarjeta`, `veces_rechazada` |

To check one query, or all six:

```sh
python3 taller.py comprobar por-cuenta
bash check.sh
```

The program doesn’t look at how the query is written. It counts the rows with Python, without SQL, and compares the result. It does so with the class data and then with other data, different on each run.

- **`bien`** (fine): both results match. If all six do, it exits with 0.
- **`MAL`** (wrong) with `no tendría que salir` (shouldn’t come out) or `faltan … filas` (… rows are missing): the query runs and answers something else. It exits with 1. If it says that with the class data it’s fine and with other data it isn’t, open `trabajo/otra.db` with the console and look for the row it counts differently.
- **`MAL`** with `SQLite no pudo correr la consulta` (SQLite couldn’t run the query) or `todavía no tiene una consulta` (there’s no query yet): check the file. It exits with 2.

Without the console, write the query in a file and run `python3 taller.py consulta trabajo/prueba.sql`. On Windows the command may be `py` instead of `python3`.

To start again, move `trabajo/` somewhere else and run `preparar` again.

## Maintenance

`bash probar.sh` solves the six requests in a temporary folder, repeats the counts quoted in the readings and the solution, tries other valid queries and checks that each foreseeable mistake gives its message. If there’s a console, it also tests the commands in the practice. It doesn’t touch `trabajo/`.
