---
original: f765dcbf9b1a
---
# Testing a key against a sheet

A fictional loan sheet, in an SQL file where you change a single line, and a new round with rows drawn at random. It opens no connections, needs no administrator permissions and leaves nothing outside `trabajo/`.

You need the `sqlite3` shell, version 3.37 or newer. For `preparar.sh` and `check.sh`, you also need Bash and Python 3.7 or newer.

From the root of your copy of the path:

```sh
cd tramos/datos/labs/01-claves
sqlite3 --version
bash preparar.sh
```

`preparar.sh` creates the `trabajo/` folder with three files:

- `prestamos.sql`: the class sheet. Change only the `PRIMARY KEY` line.
- `ronda.sql`: nine loans drawn at random, with the same table.
- `respuestas.txt`: one line per key for you to complete.

To load the sheet into a database that disappears when it finishes:

```sh
sqlite3 :memory: < trabajo/prestamos.sql
```

In PowerShell: `sqlite3 :memory: ".read trabajo/prestamos.sql"`.

A `UNIQUE constraint failed` message says that a row repeats the key’s values. That row didn’t get in, and the shell carried on with the others. If there was any message, `sqlite3` exits with 1. Depending on the version, the message starts with `Runtime error near line`, `Error: near line` or `Error near line`.

To check your answers about the round:

```sh
bash check.sh
```

The program’s messages are in Spanish:

- **`bien`** (fine) on all five keys: it exited with 0. For the receipts, any pair that rules out the key is valid.
- **`MAL`** (wrong): the line says what doesn’t match, without giving the answer: «la cantidad de filas que entran no coincide» (the number of rows that get in doesn’t match), «hay al menos dos filas que la descartan» (there are at least two rows that rule it out) or «esas dos filas no tienen el mismo valor en todas las columnas de la clave» (those two rows don’t have the same value in all the key’s columns). It exited with 1.
- **Any other message**: it couldn’t read a file or a line. It exited with 2.

Matching answers don’t say that a key is good. They say what happens with those nine rows.

`bash preparar.sh 1` builds the round printed in the practice. To start again, move `trabajo/` somewhere else and run `preparar.sh` again.

If you don’t have Bash, copy `prestamos.sql` to another folder and work on the copy. For the round, create the folder with `python3 ronda.py armar` and check it with `python3 ronda.py revisar`. On Windows the command may be `py` instead of `python3`.

## Maintenance

`bash probar.sh` loads the sheet with each key in a temporary folder and checks which rows get in. It also solves thirteen rounds with the database itself, compares the result with `check.sh` and tests that each wrong answer has its message. It doesn’t touch `trabajo/`.
