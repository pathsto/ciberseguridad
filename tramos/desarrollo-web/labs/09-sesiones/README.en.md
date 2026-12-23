---
original: 434c99be393c
---
# Signing in and out of the repairs

Fictional case. A small Flask application for a housing cooperative: a list of repairs and the page of each one, stored in SQLite. It starts out answering anyone. You write the accounts, signing in, signing out and three tests.

You need Python 3.10 or later, a browser and the Internet to install Flask once. SQLite comes with Python. No special permissions or accounts on any site are needed. The server listens only on `127.0.0.1`. The commands say `python3`; on Windows, type `py`. With the environment activated, `python` on every system.

**Use passwords made up for this practice**, which you don’t use anywhere else. The tokens and the accounts are from your own machine: don’t try this on other people’s applications.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The version you start from. Don’t work here, but in the copy that `preparar` leaves. |
| `laboratorio.py` | Builds your copy and checks your application, your tests and your table. |

In your copy, `trabajo`:

| File | What it is |
| --- | --- |
| `app.py` | The application. `POST /entrar` and `POST /salir` are missing, and so is asking who it is. |
| `cuentas.py` | The `crear-cuenta` command, unfinished, and `comprobar`, which already works. |
| `sesiones.py` | `abrir`, `quien` and `cerrar` are missing. |
| `test_sesiones.py` | Two finished tests and three to write. |
| `casos.txt` | Your table of the nine cases. |
| `base.py`, `esquema.sql` | The connection, the `crear-base` command and the three tables. There’s no need to change them. |
| `templates/`, `static/` | The pages and the style sheet. |
| `cargar.py` | Stores three sample repairs. |
| `mirar.py` | Shows the accounts and the sessions in your database. With `vencer`, it puts all the sessions in the past. |
| `pedir.py` | Makes a request and shows the code, the headers and the page. It keeps no cookies. |
| `requirements.txt` | Flask and its packages, with the version and the hashes. |

The database is a file, `arreglos.db`, which appears when you run `crear-base`.

`preparar.sh` and `check.sh` do the same as `laboratorio.py preparar` and `laboratorio.py revisar`, for those who use Bash. `probar.sh` and `mantenimiento.py` are for whoever maintains the class and solve the practice: don’t open them before you finish.

## Using it

From this folder, on Linux or macOS:

```sh
python3 laboratorio.py preparar en
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app crear-base
```

On Windows, the environment is created with `py -m venv .venv` and activated with `.venv\Scripts\activate`.

Once you’ve finished `crear-cuenta`:

```sh
python -m flask --app app crear-cuenta rsolis "Renata Solís"
python cargar.py
python -m flask --app app run --host 127.0.0.1 --port 8091
```

The server is closed with Ctrl-C. In another terminal, in `trabajo` and with the environment activated:

```sh
python pedir.py POST /entrar rsolis
python mirar.py
python -m unittest -v test_sesiones
python ../laboratorio.py revisar
```

`en` leaves the table, the comments and the checker’s messages in English; without it, they come out in Spanish. The application’s pages are in Spanish either way.

## If something fails

- **`No module named flask`** or “This Python doesn’t have Flask”: the environment isn’t activated in that terminal. Activate it again.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating the environment: the system package `python3-venv` is missing. Installing it requires administrator permissions. If you don’t have them, carry on with the practice’s saved output.
- **On Windows, PowerShell won’t run `activate`**: there’s no need to activate it. Type `.venv\Scripts\python` instead of `python` in each command.
- **`pip` says that the packages don’t match the hashes** (`DO NOT MATCH THE HASHES`): the file that arrived isn’t one of those in the list. Don’t install it some other way. Try on another network and, if it happens again, carry on with the saved output.
- **`module 'hashlib' has no attribute 'scrypt'`**: that Python was built without scrypt. Use another one, for example the one from python.org. If you can’t, pass `method="pbkdf2"` to `generate_password_hash` in `crear_cuenta` and in `DE_NADIE`.
- **`NotImplementedError`**: the function the message names isn’t written yet.
- **`Address already in use`**, or on Windows an error accessing the port: another program is using 8091, or an earlier server was left open. Close it, or change the number in the command and add `--puerto 8092` at the end of `pedir.py`.
- **`no such table`**: `crear-base` hasn’t been run in that folder.
- **You type the password and nothing is seen**: that’s how it is. Type it and press Enter.
- **You sign in with the right password and it answers 422**: it may have been mistyped when the account was created. Create another account and try with that one.
- **You sign in, and the list sends you to `/entrar` again**: use `mirar.py` to see whether a row was left. If there’s none, `abrir` didn’t commit the change. If there is, compare what `quien` looks up with what `abrir` stored, and check that the cookie is called `sesion`.
- **You sign out, and the same token goes on getting in**: check whether the row is still there. The `DELETE` may not have been committed.
- **You changed the code and everything is still the same**: close the server and start it again.
- **`500 INTERNAL SERVER ERROR`**: your program stopped. The cause is in the server’s terminal, on the last line of the error.
- **The tests all fail at `Set-Cookie`**: signing in didn’t work. First try `POST /entrar` with `pedir.py`.
- **You want to start the database over**: close the server, delete `arreglos.db` and run `crear-base`, `crear-cuenta` and `cargar.py` again. The data are made up; with real data, you don’t do that without a copy.
- **You want to start everything over**: rename `trabajo` and run `preparar` again. In the new folder you have to create the environment again.

## Maintenance

`bash probar.sh` needs Linux or macOS and the Internet: it builds an environment in a temporary folder, installs what `requirements.txt` says and runs the code the class publishes, in both languages. It tests the checker with valid and invalid versions and compares the practice’s saved output with the run’s. If it finds `chromedriver`, it signs in and out in Chrome, without a window; if not, it says so and carries on. `PUERTO=8095 bash probar.sh` changes the port.

The hashes in `requirements.txt` are the ones PyPI publishes for the files of those versions, without the ones that are only for Python 3.9.
