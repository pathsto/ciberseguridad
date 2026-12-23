---
original: 89116d370a5f
---
# Asking a database with SQL

A SQLite database with two tables from a fictional case, a hillside funicular, and a checker for four queries. It opens no connections and needs neither administrator permissions nor internet access.

You need Python 3.7 or newer, Bash for `preparar.sh` and `check.sh`, and the `sqlite3` console.

From the root of your copy of the path:

```sh
cd tramos/datos/labs/02-preguntar-con-sql
bash preparar.sh
sqlite3 -header -column trabajo/funicular.db
```

`preparar.sh` creates the `trabajo/` folder with the database, `funicular.db`, and a file for each request, from `p1.sql` to `p4.sql`. The tables are `avisos` (reports), the one in the readings, and `equipos` (devices), the one in the practice. They're built with `funicular.sql`, which you can read.

To leave the console, `.quit`. To run a query saved in a file:

```sh
sqlite3 -header -column trabajo/funicular.db < trabajo/p1.sql
```

To check all four:

```sh
bash check.sh
```

The checker's messages are in Spanish:

- **`bien`** (fine): the query meets the request with the twelve devices and with a 96-row table. It may not be the same as the one in the solution.
- **`MAL`, con los doce equipos** (wrong, with the twelve devices): it says whether there are extra rows («filas de más») or missing ones («filas que faltan») and shows one.
- **`MAL`, bien con los doce equipos y mal con la tabla grande** (right with the twelve and wrong with the large table): the condition was right because of the data that was there. The example row shows where it fails.
- **`SQLite contestó`** (SQLite answered): it didn't understand the query, or there's more than one in the file.
- **`No pude leer`** (couldn't read): the file is missing. Run `preparar.sh`.

It exits with 0 if all four meet the request, with 1 if any doesn't and with 2 if it couldn't read a file.

That all four meet the request says nothing about whether the data in the table is up to date.

Without the console, with Python 3.12 or newer: `python3 -m sqlite3 trabajo/funicular.db "SELECT id, nombre FROM equipos;"`. Without Bash, create the `trabajo/` folder and the four files with an editor, and run `python3 comprobar.py`. The database is built from the console, by opening `sqlite3 trabajo/funicular.db` and typing `.read funicular.sql`. On Windows the command may be `py` instead of `python3`.

To start again, move `trabajo/` somewhere else and run `preparar.sh` again.

## Maintenance

`bash probar.sh` solves the practice in a temporary folder, tests that several valid queries are accepted and that each mistake is detected. It also runs all the queries that the class shows with their output, in Spanish and in English, and compares. It doesn't touch `trabajo/`.
