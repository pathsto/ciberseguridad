---
original: 020011d4b71a
---
# Changing data and comparing it with the original · local practice

For class 6 of Data and databases. Fictional case: a company’s props and puppets, and a museum’s radios. Everything happens in files on your computer: there’s no server, no network, no accounts and no `sudo`.

You need Python 3.9 or newer and the `sqlite3` shell, version 3.35 or newer, which is the one that added `RETURNING`. Check with `sqlite3 --version`.

## What’s here

| File | What it does |
| --- | --- |
| `preparar.sh` | Builds `trabajo/` with the databases and `cuentas.txt`. It doesn’t overwrite a folder you’ve started. |
| `comparar.sql` | Compares the open copy with the original. You run it from the shell, with `.read comparar.sql`. |
| `titeres.py copiar SOURCE DESTINATION` | Copies a database nobody has open. It doesn’t overwrite files. |
| `check.sh pedidos` | Says which row of `trabajo/copia.db` or which number in `trabajo/cuentas.txt` to review. |
| `check.sh caso` | The same with `trabajo/caso-corregido.db`, part 5. |
| `datos/` | The tables, in SQL. |

`probar.sh` is for whoever maintains the class and it solves the practice: don’t open it before you finish.

| Database in `trabajo/` | What for | Is it changed? |
| --- | --- | --- |
| `ejemplo.db` | The props from the readings and the planted error | Better a copy |
| `original.db` | The puppets, as at the start | No: read-only |
| `copia.db` | The puppets, to carry out the five requests | Yes |
| `caso-antes.db` and `caso-despues.db` | The radios, before and after the report’s changes | No: read-only |

## Using it

From this folder:

```sh
bash preparar.sh
sqlite3 trabajo/copia.db
```

Once in the shell:

```text
.mode column
.nullvalue NULL
SELECT * FROM titeres;
.read comparar.sql
.quit
```

The first command aligns the columns and the second writes `NULL` where there’s no value. You have to give them every time you open the shell.

## If something fails

- **I don’t have `sqlite3`.** On Debian and Ubuntu it’s in the `sqlite3` package. macOS ships with it. For Windows, there’s a `.zip` with `sqlite3.exe` at [sqlite.org/download.html](https://www.sqlite.org/download.html).
- **I can’t install anything.** Python 3.12 and newer versions come with a simple shell: `python3 -m sqlite3 trabajo/copia.db`. It shows each row in parentheses, without the column names, and writes `None` for NULL. It doesn’t understand `.mode`, `.nullvalue` or `.read`: paste the three statements in `comparar.sql`, one at a time. Check that its SQLite version, which it states when it opens, is 3.35 or newer.
- **I don’t have Bash.** Use `python3 titeres.py preparar`, `python3 titeres.py revisar pedidos` and `python3 titeres.py revisar caso`. On Windows, the command may be called `py`.
- **`no such table`.** The shell opened a file that didn’t exist and created an empty one. Leave, delete that empty file and check the path.
- **`database original is already in use`.** A comparison was left half done. Run `DETACH original;` and repeat it.
- **`attempt to write a readonly database`.** You’re changing one of the read-only databases. Leave and open the copy.
- **`database is locked`.** There’s another shell with an unfinished change. Close it.
- **I want to start again.** Rename `trabajo/` and prepare it once more.

## Maintenance

`bash probar.sh` works in a temporary folder: it runs the examples from the readings, solves the five requests and the museum case, and checks that `check.sh` rejects wrong changes. The expected rows and counts are stored as hashes in `titeres.py`: they’re enough to compare and they keep you from reading the answer by accident; they don’t hide it from anyone who looks for it.
