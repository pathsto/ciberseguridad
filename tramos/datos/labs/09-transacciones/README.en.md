---
original: 385cd727e400
---
# A move that can be cut off

Fictional case. A workshop that restores carousels has two sites, the shed (`galpon`) and the square (`plaza`), and records in a database how many gouges there are at each. With this lab you cut a move in half, look at what was left and correct the program. Everything happens in files on your machine: it doesn’t use the network.

You need Python 3.8 or later and a SQLite shell. No special permissions or accounts are needed.

## The shell

Either of these two will do:

- **`sqlite3`**. See whether it’s already there with `sqlite3 --version`. On Debian and Ubuntu it’s installed with `sudo apt install sqlite3`; macOS comes with it. For Windows, it’s on the [SQLite download page](https://www.sqlite.org/download.html), among the command-line tools.
- **`python3 -m sqlite3`**, if your Python is 3.12 or later. There’s nothing else to install.

The way results are shown changes: `galpon|20` in `sqlite3`, `('galpon', 20)` in Python’s and a table with borders in the newest versions of `sqlite3`. The start of the error messages changes too. The data is the same.

## The files

| File | What it does |
| --- | --- |
| `taller.py` | Prepares the database, shows it and reviews your program. |
| `mover.py` | The program that moves gouges. It’s copied to `trabajo/`, and that’s where you change it. |
| `check.sh` | Tests your program and says what to review. It’s the same as `python3 taller.py revisar`. |
| `registro.sql` | The file for part 5. |
| `crear.sql`, `crear-caso.sql` | The tables and the starting data. |

`probar.sh` and `solucion.py` are for whoever maintains the class and they solve the practice: don’t open them before you finish.

## Using it

From this folder:

```sh
python3 taller.py nueva
python3 taller.py ver
python3 trabajo/mover.py galpon plaza 4
python3 taller.py ver
bash check.sh
```

`nueva` (new) takes the database back to the start and doesn’t touch your `trabajo/mover.py`; `ver` shows it. To start again with the original program too, delete your copy and run `nueva` again. For `galpon`, `plaza` and the other words, don’t use accents or capital letters.

## If something fails

- **`no such table: sedes`**: the shell or the program opened an empty database. Check that you’re in this folder and run `python3 taller.py nueva`.
- **`database is locked`**: another window has a transaction open. Find it and close it with `ROLLBACK;` or `.quit`.
- **`nueva` can’t delete the database**: close the shell that has it open.
- **`attempt to write a readonly database`**: you ran `nueva` with the shell open, and it stayed attached to the previous database. Exit with `.quit` and open it again.
- **The shell shows `...>` or `...` and waits**: the statement is missing its semicolon. Type it and press Enter.
- **`IndexError: list index out of range`**: `mover.py` is missing some data. It takes three: from, to and how many.
- **A `gubias.db-journal` file**: it belongs to SQLite, for going back. Don’t delete it.
- **`check.sh` shows a `Traceback`**: your program stopped with a Python error. The last line says which.

## Maintenance

`bash probar.sh` goes through every part of the practice with both shells, checks that the given program and the one with only `BEGIN` and `COMMIT` don’t pass, and that two different solutions do. It uses a temporary folder. It needs `sqlite3`, and it also tests Python’s shell if it’s 3.12 or later.

To cut at each point, `revisar` runs the program with its statements in view, through `set_trace_callback`, and ends the process with `os._exit` right before each one.
