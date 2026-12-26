---
original: 390ddbac79e2
---
# Changing the repairs database without losing what’s there

Fictional case. A housing cooperative records in an application the repairs that need doing, and the database already has 300. You write the migration that adds a priority to them, cut it halfway, retry it and count what’s lost if you have to go back to the copy.

You need Python 3.10 or later. SQLite comes with Python. For part 4, Flask is installed, once and over the Internet. No special permissions or accounts are needed, and no server is started. The commands say `python3`; on Windows, type `py`. With the environment activated, `python` on every system.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The version you start from. Don’t work here, but in the copy that `preparar` leaves. |
| `laboratorio.py` | Builds your copy and reviews your migration and your table of counts. |

In your copy, `trabajo`:

| File | What it is |
| --- | --- |
| `migrar.py` | The migration. Its main function is missing: you write it. |
| `esquema.sql`, `crear.py` | The tables at version 0, and the program that creates `arreglos.db` with 300 made-up repairs. |
| `consultar.py` | Runs SQL on an in-memory copy. It doesn’t change any file. |
| `cortar.py` | Runs your migration and kills the process between its two changes. |
| `app_vieja.py`, `app_nueva.py`, `templates/` | The application before and after the priority, cut down to two routes. |
| `probar_codigo.py` | Tests both versions of the code with both databases, without a server and on copies. |
| `despues.py` | Does what people did in the days after the migration. |
| `cuentas.txt` | Your table of what you expected and what you observed. |
| `requirements.txt` | Flask and its packages, with the version and the hashes. |

The `sesiones` and `tokens` tables and the `clave_operacion` column belong to other parts of the application. They aren’t used here, and the migration has to leave them as they are.

`preparar.sh` and `check.sh` do the same as `laboratorio.py preparar` and `laboratorio.py revisar`, for those who use Bash. `probar.sh` and `mantenimiento.py` are for whoever maintains the class and they solve the practice: don’t open them before finishing.

## Using it

From this folder:

```sh
python3 laboratorio.py preparar en
cd trabajo
python3 crear.py arreglos.db
python3 consultar.py arreglos.db "PRAGMA user_version"
```

Once you’ve written `migrar.py`, without leaving `trabajo`:

```sh
python3 cortar.py arreglos.db
python3 migrar.py arreglos.db
python3 ../laboratorio.py revisar
```

`preparar en` leaves the table, the comments in `migrar.py` and the messages in English. Without `en`, they’re in Spanish.

## If something fails

- **`arreglos.db already exists`**: `crear.py` doesn’t overwrite a database. If you want to start again, delete `arreglos.db`, its `-journal` if it was left and the `antes-de-1*.db` copies. They’re made-up data; with real data, that isn’t done.
- **`output file already exists`**: there’s already a copy with that name. It’s what’s solved in part 3. If it appears when running `cortar.py`, a copy from an earlier attempt was left: delete it and repeat.
- **`duplicate column name: prioridad`**: the column is there and the number isn’t. An earlier attempt left half of it. Look at who opens your transaction, create the database again and repeat the cut.
- **`cannot VACUUM from within a transaction`**: the copy ended up after the `BEGIN`. It goes before.
- **`cannot start a transaction within a transaction`**: there’s one `BEGIN` too many, or the previous one still has to be closed.
- **`migrar.py finished and there was no cut`**: the database had already been migrated, or your migration doesn’t make the two changes separately.
- **`database is locked`**: another program has the database open with an uncommitted change. Close it and repeat.
- **`unable to open database file`** in `consultar.py`: there’s no file with that name in the folder.
- **`First the version 0 database`** in `probar_codigo.py`: the order is the copy and then the migrated one.
- **`No module named 'flask'`**: the environment isn’t activated in that terminal. Activate it again.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating the environment: the `python3-venv` system package is missing. Installing it asks for administrator permissions. If you don’t have them, follow part 4 with the practice’s saved output.
- **On Windows, PowerShell won’t run `activate`**: there’s no need to activate it. Type `.venv\Scripts\python` instead of `python`.
- **`pip` warns that the packages don’t match the hashes** (`DO NOT MATCH THE HASHES`): the file that arrived isn’t one of those on the list. Don’t install it any other way. Try another network and, if it happens again, go on with the saved output.
- **`This already happened: I'm not repeating it`** in `despues.py`: you’ve already run it. Go on with the queries.
- **You want to start everything again**: rename `trabajo` and run `preparar en` again.

## Maintenance

`bash probar.sh` needs Linux or macOS and the Internet: it builds an environment in a temporary folder, installs what `requirements.txt` says and runs the code the class publishes, in both languages. It tests the reviewer with valid and invalid versions and compares the practice’s saved output with that of the run; for the date and time of each copy it compares only the form.

The hashes in `requirements.txt` are the ones PyPI publishes for the files of those versions, without those that are only for Python 3.9.
