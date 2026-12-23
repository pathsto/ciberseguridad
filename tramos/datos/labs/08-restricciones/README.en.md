---
original: a504c965b3cf
---
# A clinic’s rules

A short Python program that builds a SQLite database with your tables and tests rows against it: which ones go in, which ones don’t and which constraint stops them. It opens no network connections, needs no administrator permissions and writes only in `trabajo/`. The clinic, the people and the documents are made up.

You need:

- **Python 3.9 or newer**, with SQLite 3.37 or newer inside. The program tells you if it’s older.
- **The `sqlite3` console**, 3.37 or newer, for the part about connections. On Debian and Ubuntu it’s installed with `sudo apt install sqlite3`. macOS already has it. For Windows it’s on the [download page](https://www.sqlite.org/download.html), in the `sqlite-tools` package.
- **Bash**, for `preparar.sh` and `check.sh`.

From the root of your copy of the path:

```sh
cd tramos/datos/labs/08-restricciones
bash preparar.sh
```

`preparar.sh` creates `trabajo/reglas.sql`, with the tables to complete, and `trabajo/filas.sql`, with the test rows. `base.sql` is the data the clinic already has and `ejemplo.sql`, the piano database from the readings. The comments in these files are in Spanish; the practice text says the same in English.

| Command | What it does |
| --- | --- |
| `python3 turnos.py reglas` | Tests rules 1 to 9 with random rows |
| `python3 turnos.py filas` | Tests your rows, each in a freshly built database |
| `python3 turnos.py crear` | Leaves the database in `trabajo/consultorio.db`. If it was already there, it builds it again |
| `bash check.sh` | The first two together, with three valid rows and ten that aren’t |

`reglas` and `filas` accept other files: `python3 turnos.py filas trabajo/reglas-2.sql trabajo/filas-2.sql`.

The program’s messages are in Spanish. For each row, «esperabas» is what you expected and «pasó», what happened:

- **«todas dieron lo previsto»** (all turned out as intended): it exited with 0. It may not be the same as the solution: there’s more than one way to write a rule.
- **«Regla 3: entró…»** (rule 3: it went in) or **«no entró…»** (it didn’t go in): that rule stops too little or too much. It exited with 1.
- **`<- ENTRÓ`** (it went in) or **`<- NO ENTRÓ`** (it didn’t go in): your row did the opposite of what its letter says. It exited with 1. In part 5 of the practice it may be just what you were looking for.
- **Any other message:** it couldn’t read a file, or the database didn’t understand something. It exited with 2 and says where.

The program always turns on foreign keys. Something failing here doesn’t mean it fails in another connection.

**Without the `sqlite3` console:** since Python 3.12, `python3 -m sqlite3 trabajo/consultorio.db` opens a similar one. It shows rows in parentheses, `(0,)` instead of `0`, and errors with a different beginning. It also works for `trabajo/pianos.db`: create that file by pasting the contents of `ejemplo.sql`.

**Without Bash:** create the `trabajo` folder, copy into it `reglas-inicio.sql` as `reglas.sql` and `filas-inicio.sql` as `filas.sql`, and use `python3 turnos.py completo` instead of `check.sh`. On Windows the command may be `py`.

If you pass the command to `sqlite3` on the same line, instead of typing it inside the console, the error begins differently. The rest is the same.

To start again, move `trabajo/` somewhere else and run `preparar.sh` again.

## Maintenance

`bash probar.sh` solves the practice in a temporary folder, removes each constraint separately to see that it reports that rule and no other, and repeats the test of the connections. If the console is there, it also checks the messages the readings quote. It doesn’t touch `trabajo/`.
