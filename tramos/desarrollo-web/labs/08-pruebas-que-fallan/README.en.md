---
original: 0ddeebda3859
---
# Three tests and six changes · local practice

For class 8 of Software and web development. Fictional case: a housing cooperative’s application, which stores the repairs its residents ask for. The application is already made; you write its tests and check that they warn you.

You need Python 3.10 or later and an internet connection to install Flask once. After that the network isn’t used and no server is started. You don’t need special permissions or an account. The commands say `python3`; on Windows, type `py`. With the environment activated, `python` on every system.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The application you start from. Don’t work here, but in the copy that `preparar` leaves. |
| `laboratorio.py` | Builds your copy, applies the changes and reviews your tests and your table. |
| `cambios.py` | The six changes, as text that goes out and text that comes in. |
| `prestamos/` | The planted error’s program and its tests. It doesn’t need Flask. |

In your copy, `trabajo`:

| File | What it is |
| --- | --- |
| `app.py` | The routes: the list, the form, the submission and each repair’s page. |
| `reglas.py` | What the server accepts. |
| `base.py`, `esquema.sql` | The tables and the connection. |
| `test_arreglos.py` | Your tests. Part of it is already done. |
| `cambios.txt` | Your table. |
| `arreglos.db` | The working database. The tests mustn’t touch it. |
| `copias/` | One folder per change applied. They can be deleted. |

`preparar.sh` and `check.sh` do the same as `laboratorio.py preparar` and `laboratorio.py revisar`, for anyone using Bash. `probar.sh` and `mantenimiento.py` are for whoever maintains the class and solve the practice: don’t open them before you finish.

## Using it

From this folder, on Linux or macOS:

```sh
python3 laboratorio.py preparar en
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, you create the environment with `py -m venv .venv` and activate it with `.venv\Scripts\activate`. Then, in `trabajo`:

```sh
python -m unittest -v
python ../laboratorio.py huella
python ../laboratorio.py cambio 1
python -m unittest discover -s copias/cambio-1
python ../laboratorio.py revisar
```

`cambio` always starts from the initial application and copies **your** tests as they are at that moment. If you edit them, apply it again. Always edit the ones in `trabajo`: whatever you change inside a copy is lost when you apply it again.

`python3 laboratorio.py preparar en` leaves the table, the comments in your tests and the messages in English; without `en`, they’re in Spanish. The application is the same, with its pages in Spanish.

## What `revisar` looks at

- With no changes, your tests pass, all together and each one alone. There have to be at least three.
- With each of the five changes that break something at least one fails, and with the one that changes a name, none.
- One fails if a valid submission answers 200 instead of 303, and one if a rejected one answers 200 instead of 422.
- “At the end”, in your table, is what happens with your current tests. “Expected” and “first time” only have to be complete.
- The working database is the same as the one `preparar` left.

It doesn’t look at how they’re written or at whether you did them without help.

## If something fails

- **`No module named flask`** or “This Python doesn’t have Flask”: the environment isn’t activated in that terminal. Activate it again.
- **`No matching distribution found`** when installing: your Python may be earlier than 3.10. Check with `python --version`.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating the environment: the system package `python3-venv` is missing, and it asks for administrator permissions. If you don’t have them, carry on with the practice’s saved output.
- **On Windows, PowerShell won’t let `activate` run**: you don’t need to activate it. Type `.venv\Scripts\python` instead of `python`.
- **`pip` says the packages don’t match the hashes** (`DO NOT MATCH THE HASHES`): the file that arrived isn’t one of those on the list. Don’t install it any other way. Try on another network and, if it happens again, carry on with the saved output.
- **`Ran 0 tests`**, or one fewer runs than you wrote: the name doesn’t start with `test`, or the function ended up outside the class. It goes with four spaces, like `setUp`.
- **`has no attribute 'cliente'`**: the third line of `setUp` is missing.
- **`no such table`**: the test’s database is missing its tables. Is `crear_base(self.base)` there? Does `create_app` get that same database?
- **`assertIn` can’t find a title that’s on the page**: it may have an apostrophe or a sign like `<` or `&`, which are written differently in HTML. Use a title without those signs.
- **A change isn’t noticed and it should be**: did you apply the change again after editing your tests?
- **The fingerprint changed**: some test wrote to the working database. Check whether `create_app` gets `"BASE"`. To have the database as it was at the start, rename `trabajo`, run `preparar` again and copy your two files there, `test_arreglos.py` and `cambios.txt`. In the new folder you have to create the environment again.

## Maintenance

`bash probar.sh` needs Linux or macOS and an internet connection: it sets up an environment in a temporary folder, installs what `requirements.txt` says and runs the code the class publishes, in both languages. It tests the reviewer with valid and invalid versions and compares the published output with the run’s.

The hashes in `requirements.txt` are the ones PyPI publishes for those versions’ files, without the ones that are only for Python 3.9.
