---
original: eb3233ea3d15
---
# Who is allowed, on every request

Fictional case. A housing cooperative’s repairs application, with accounts and sessions that already work and no permissions at all: anyone who signs in sees everything and changes everything. You write the permissions table, the function that decides, the check that runs before every request and the tests.

You need Python 3.10 or later, a browser and the Internet to install Flask once. There’s no need to use special permissions or to have an account anywhere. The server listens only on `127.0.0.1`. **Don’t publish this application:** it starts out open on purpose, and even when solved it lacks HTTPS and a full defence against requests sent by another site (CSRF). The commands say `python3`; on Windows, type `py`. With the environment activated, `python` on every system.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The version you start from. Don’t work here, but in the copy that `preparar` leaves. |
| `laboratorio.py` | Sets up your copy and checks it. |

In your copy, `trabajo`, you change these:

| File | What it is |
| --- | --- |
| `tabla.py` | The table, with the last two columns to complete. |
| `permisos.py` | The `puede` function and the list of routes. |
| `app.py` | The application. You change `pedir_arreglo`, `ver_lista` and `controlar`. |
| `pruebas.py` | Your tests, with one as a model. |
| `templates/detalle.html` | A repair’s page. |

And you use these without changing them:

| File | What it is |
| --- | --- |
| `apoyo.py` | The tests’ helpers. Each one builds its own temporary database. |
| `pedir.py` | Signs in with an account, makes one request and shows what arrived. |
| `crear_base.py`, `datos.py`, `esquema.sql` | The database, with the made-up accounts and repairs. |
| `base.py`, `sesiones.py` | The connection to the database and who is making the request. |

The accounts are `rsolis` and `iluna` (they live there), `taller` (maintenance) and `agente`. They all sign in with `solo-para-practicar`, a password that’s in plain view because it only works on your machine.

`preparar.sh` and `check.sh` do the same as `laboratorio.py preparar` and `laboratorio.py revisar`, for those who use Bash. `probar.sh` and `mantenimiento.py` are for whoever maintains the class and solve the practice: don’t open them before you finish.

## Using it

From this folder, on Linux or macOS:

```sh
python3 laboratorio.py preparar en
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python crear_base.py
python -m flask --app app run --host 127.0.0.1 --port 8101
```

On Windows, the environment is created with `py -m venv .venv` and activated with `.venv\Scripts\activate`.

The server is closed with Ctrl-C. In another terminal, in `trabajo` and with the environment activated:

```sh
python pedir.py rsolis GET /arreglos
python pruebas.py
python ../laboratorio.py revisar
```

`en` leaves the checker’s messages in English; without it, they come out in Spanish.

## If something fails

- **`No module named flask`** or “This Python doesn’t have Flask”: the environment isn’t activated in that terminal. Activate it again.
- **`No matching distribution found`** when installing: your Python may be older than 3.10. Check with `python --version`. If you have a newer one, delete `.venv` and create the environment with that one; if not, carry on with the practice’s saved output.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating the environment: the system package `python3-venv` is missing. Installing it requires administrator permissions. If you don’t have them, carry on with the saved output.
- **On Windows, PowerShell won’t run `activate`**: there’s no need to activate it. Type `.venv\Scripts\python` instead of `python` in each command.
- **`DO NOT MATCH THE HASHES`** when installing: the file that arrived isn’t one of those in the list. Don’t install it some other way. Try on another network and, if it happens again, carry on with the saved output.
- **`unable to open database file`**: the database is missing. Run `python crear_base.py` in `trabajo`.
- **`Address already in use`**, or on Windows an error accessing the port: another program is using 8101, or an earlier server was left open. Close it, or start it on another port and tell `pedir.py`: on Linux or macOS, `PUERTO=8102 python pedir.py …`; in PowerShell, `$env:PUERTO=8102` first.
- **You changed a file and everything is still the same**: close the server and start it again. The tests don’t need it.
- **`500 INTERNAL SERVER ERROR`**: your program stopped. The cause is in the server’s terminal, on the last line of the error.
- **`'NoneType' object is not subscriptable`** in `puede`: `None` arrived instead of a person or a repair, and the function looked for a value inside it.
- **A test says `ERROR` and not `FAIL`**: it stopped before comparing. Look at the last line of that message.
- **The pages come out without styles**: the check also runs for `/static/estilos.css`.
- **`IndentationError`**: the routes go inside `create_app` and the tests, inside the `Permisos` class, with four spaces.
- **You want to start over**: rename `trabajo` and run `preparar` again. In the new folder you have to create the environment and the database.

## Maintenance

`bash probar.sh` needs Linux or macOS and the Internet: it builds an environment in a temporary folder, installs what `requirements.txt` says and runs the code the class publishes, in both languages. It counts how many tests fail in each part, tests the checker with valid and invalid versions and compares the practice’s saved output with the run’s. If it finds `chromedriver`, it signs in with Chrome, without a window; if not, it says so and carries on. `PUERTO=8110 bash probar.sh` changes the port.

The hashes in `requirements.txt` are the ones PyPI publishes for the files of those versions, without the ones that are only for Python 3.9.
