---
original: 28628dfb495f
---
# Joining two tables and checking the result

Three small SQLite databases and a short Python program that sets them up, runs a query and checks yours. It opens no connections, changes nothing outside this folder and needs neither administrator rights nor internet. The cases are fictional.

You need Python 3.8 or newer. The `sqlite3` shell (3.33 or newer) is optional. For `preparar.sh` and `check.sh`, you also need Bash.

From the root of your copy of the path:

```sh
cd tramos/datos/labs/04-unir-tablas
bash preparar.sh
```

`preparar.sh` creates the `trabajo/` folder:

- `ejemplo.db`: the tables from readings 1 and 2, for the planted error;
- `agrupacion.db`: the ones from parts 2, 3 and 4 of the practice;
- `accesos.db`: the ones from part 5;
- five `.sql` files, one per query. The comment at the start says, in Spanish, which rows and columns are asked for.

To run a query, with the shell or with Python:

```sh
sqlite3 -readonly -box -nullvalue NULL trabajo/agrupacion.db < trabajo/1-con-socio.sql
python3 uniones.py correr trabajo/agrupacion.db trabajo/1-con-socio.sql
```

Both open the database read-only.

To check all five:

```sh
bash check.sh
```

- **`bien`** (correct): the query brings the rows asked for with your tables and with others the program makes up on each run. The order of the rows and the column names don’t matter. It may not be the same query as in the solution.
- **`MAL`** (wrong): it says how many rows are missing (`faltan`) and how many are extra (`sobran`), or why SQLite couldn’t run it. The program exits with 1.
- **“No existe…”** (doesn’t exist): you still have to run `preparar.sh`. It exits with 2.

`check.sh` doesn’t review parts 4 and 5, and it doesn’t know whether you understood why a row is missing.

If you don’t have Bash, run `python3 uniones.py preparar` and `python3 uniones.py comprobar`. On Windows the command may be `py` instead of `python3`.

To start again, move `trabajo/` somewhere else and run `preparar.sh` again.

## Maintenance

`bash probar.sh` solves the practice in a temporary folder, checks the row counts the class states, tries the most common mistakes one at a time and, if `sqlite3` is there, compares its output with the one in the class. It doesn’t touch `trabajo/`.
