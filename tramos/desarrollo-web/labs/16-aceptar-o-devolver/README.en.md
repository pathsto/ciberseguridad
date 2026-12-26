---
original: d2e97a0fc9a3
---
# Accepting or sending back a change · local practice

For class 16 of Software and web development. Fictional case: a housing cooperative’s application, which stores the repairs its residents ask for. You review four proposed changes and then make one of your own.

You need Git, Python 3.10 or later, a browser and the internet to install Flask once. After that, everything runs on your machine, and the server listens only on `127.0.0.1`. No special permissions or accounts are needed. The commands say `python3`; on Windows, type `py`. With the environment activated, `python` on every system.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The application you start from. Don’t work here, but in the copy that `preparar` leaves. |
| `propuestas/` | The four patches, with what was requested in each one. |
| `laboratorio.py` | Builds your copy and checks your decisions and your change. |

In your copy, `trabajo`, which is a new Git repository:

| File | What it is |
| --- | --- |
| `app.py` | The routes and the check that runs before each HTTP request. |
| `permisos.py`, `sesiones.py`, `reglas.py` | Who can do what, who is asking and which data are accepted. |
| `base.py`, `esquema.sql`, `migrar.py` | The connection and the queries, the tables as they were born and the changes that came later. |
| `test_arreglos.py`, `apoyo.py` | The tests that already exist and what they all use. |
| `README.md` | How to start it. It’s what you follow in the clean folder. |
| `decisiones.txt` | Your table. Git ignores it. |
| `propuestas/`, `copias/` | The patches and the copies where you apply them. Git ignores them. |

`preparar.sh` and `check.sh` do the same as `laboratorio.py preparar` and `laboratorio.py revisar`, for those who use Bash. `sondas.py`, `probar.sh` and `mantenimiento.py` solve the practice: don’t open them before you finish.

So that it can be read in one sitting, this version doesn’t bring the API, the simulated agent or the key per operation.

## Using it

From this folder, on Linux or macOS:

```sh
python3 laboratorio.py preparar en
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest
```

On Windows, create the environment with `py -m venv .venv` and activate it with `.venv\Scripts\activate`. Then, in `trabajo`:

```sh
python ../laboratorio.py revisar propuestas
python ../laboratorio.py revisar cambio
```

`preparar en` leaves the table and the messages in English; without `en`, they’re in Spanish. The application is the same, with its pages in Spanish.

## What `revisar` looks at

**With the proposals**, for each one:

- It applies the patch in a temporary folder, makes HTTP requests to it and compares what happens with your decision. There’s no stored list of answers.
- If it went back, that the line you copied is in the patch, and that `copias/` has a corrected version that does what was requested, keeps what was promised and passes all its tests.
- If it went back because something ended up wrong, that `test_revision.py` fails with the proposal as it arrived and passes with your correction.

**With your change**, from a clone of your commits:

- Nothing is left uncommitted, neither the database nor the environment went in, and there are at least three commits on your branch.
- The database is created, and an earlier database with data is migrated without losing or making up anything.
- The application meets the five rules.
- Your tests pass, and at least one fails with each of these four failures: the date isn’t recorded, an old date changes, it stays on reopening, and someone who can’t close does.

It doesn’t look at whether you chose the best line, whether each commit has a single reason, or whether you did it without help.

## If something fails

- **`No module named flask`** or “This Python doesn't have Flask”: the environment isn’t activated in that terminal. Activate it again.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating the environment: the system package `python3-venv` is missing, and it needs administrator permissions. If you don’t have them, carry on with the practice’s saved output.
- **On Windows, PowerShell doesn’t let `activate` run**: you don’t need to activate it. Type `.venv\Scripts\python` instead of `python`.
- **`pip` warns that the packages don’t match the hashes** (`DO NOT MATCH THE HASHES`): the file that arrived isn’t one of those on the list. Don’t install it some other way. Try on another network and, if it happens again, carry on with the saved output.
- **`No module named dateutil`**: you’re running proposal `b` with your environment. It’s the one that asks for that package; the practice says how to run it separately, if you want to.
- **`destination path 'copias/a' already exists`**: there’s already a copy. To start it again, delete that folder and repeat the two commands.
- **`patch does not apply`**: that copy already has the patch, or you changed one of those lines in `trabajo`. The copies are built from what’s in your commits: review the proposals before starting your change.
- **`duplicate column name: cerrado_en`**: the column is in `esquema.sql` and also in the migration. It goes only in the migration.
- **`no such column: cerrado_en`**: that database is missing the migration. Run `python -m flask --app app migrar`.
- **`migrar` says there’s nothing to do and the column is missing**: you applied step 2 and changed it afterwards. An applied step doesn’t run again. In the practice, go back to the copy it left: delete `arreglos.db` and give the copy that name.
- **You lost the passwords, or deleted `arreglos.db`**: run `crear-base` again, with the database deleted. If you need a database from before the change for part 5, run `crear-base` inside `copias/a` and copy its `arreglos.db` to `trabajo`.
- **`Address already in use`**, or on Windows an error accessing the port: another program is using 8066, or a server was left open. Close it, or change the number in the command and in the address.
- **“there are changes not saved in a commit”**: `git status` says which. If it’s a file of notes, call it `notas.txt`, which Git ignores.
- **You changed the code and the page is still the same**: close the server and start it again.
- **You want to start all over again**: rename `trabajo` and run `preparar` again. In the new folder you have to create the environment again.

## Maintenance

`bash probar.sh` needs Linux or macOS, Git and the internet: it builds an environment in a temporary folder, installs what `requirements.txt` says and runs the code the class publishes, in both languages. It tests the checker with valid and invalid versions and compares the published output with the run’s. `PUERTO=8070 bash probar.sh` changes the port.

The hashes in `requirements.txt`, and the two packages that proposal `b` adds, are the ones PyPI publishes for those versions’ files.
