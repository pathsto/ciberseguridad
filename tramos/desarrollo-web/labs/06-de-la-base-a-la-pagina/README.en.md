---
original: a3bdcd9dff2b
---
# The cooperative’s repairs, in a database

Fictional case. A small Flask application for a housing cooperative: a list of repairs and the page of each one. It starts with the data in a Python list. You write what’s missing for them to come from a SQLite database and still be there after restarting.

You need Python 3.10 or later, a browser and the Internet to install Flask once. SQLite comes with Python. No special permissions or accounts are needed. The server listens only on `127.0.0.1`. The commands say `python3`; on Windows, type `py`. With the environment activated, `python` on every system.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The version you start from. Don’t work here, but in the copy that `preparar` leaves. |
| `laboratorio.py` | Builds your copy and checks your application and your table. |

In your copy, `trabajo`:

| File | What it is |
| --- | --- |
| `app.py` | The application, with two routes that read from a list. You change them. |
| `base.py` | The connection and the `crear-base` command. Parts of it are missing. |
| `esquema.sql` | The three tables: `personas`, `arreglos` and `sesiones`. |
| `datos.py` | Made-up people and repairs. There’s no need to change it. |
| `templates/`, `static/` | The two pages and the style sheet. |
| `cargar.py` | Stores what’s in `datos.py` in the database. |
| `conexiones.py` | Shows how your application uses its connections. It stores nothing. |
| `cambiar.py` | Changes a repair’s state from another connection, and waits before committing. |
| `pedir.py` | Makes a request and shows the code and the HTML that arrived. |
| `casos.txt` | Your table of the five cases. |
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
python -m flask --app app run --host 127.0.0.1 --port 8061
```

On Windows, the environment is created with `py -m venv .venv` and activated with `.venv\Scripts\activate`.

The server is closed with Ctrl-C. Once you’ve written `conexion()`, in another terminal, in `trabajo` and with the environment activated:

```sh
python -m flask --app app crear-base
python cargar.py
python pedir.py GET /arreglos
python ../laboratorio.py revisar
```

`en` leaves the table, the comments in `base.py` and the messages in English; without it, they come out in Spanish.

## If something fails

- **`No module named flask`** or “This Python doesn’t have Flask”: the environment isn’t activated in that terminal. Activate it again.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating the environment: the system package `python3-venv` is missing. Installing it requires administrator permissions. If you don’t have them, carry on with the practice’s saved output.
- **On Windows, PowerShell won’t run `activate`**: there’s no need to activate it. Type `.venv\Scripts\python` instead of `python` in each command.
- **`pip` says that the packages don’t match the hashes** (`DO NOT MATCH THE HASHES`): the file that arrived isn’t one of those in the list. Don’t install it some other way. Try on another network and, if it happens again, carry on with the saved output.
- **`Address already in use`**, or on Windows an error accessing the port: another program is using 8061, or an earlier server was left open. Close it, or change the number in the command and add it at the end of `pedir.py`, for example `python pedir.py GET /arreglos 8062`.
- **`no such table: arreglos`**: the file that was opened doesn’t have the tables. Run `crear-base` and check whether the path comes from `current_app.config["DATABASE"]`.
- **`table personas already exists`**: the tables were already there. Nothing was lost; it’s what gets solved in part 4.
- **`unable to open database file`** in `cargar.py` or `cambiar.py`: there’s no `arreglos.db` yet. Run `crear-base`.
- **`database is locked`**: another program left a change uncommitted. Check whether `cambiar.py` is still waiting for an Enter.
- **`Working outside of application context`**: `conexion()` was called on starting, outside a route or a command. The call goes inside the function that handles the request.
- **You changed the code and the page is still the same**: close the server and start it again. With the data there’s no need.
- **`500 INTERNAL SERVER ERROR`**: your program stopped. The cause is in the server’s terminal, on the last line of the error.
- **You want to start the database over**: close the server, delete `arreglos.db` and run `crear-base` and `cargar.py`. The data are made up; with real data, you don’t do that without a copy.
- **You want to start everything over**: rename `trabajo` and run `preparar` again. In the new folder you have to create the environment again.

## Maintenance

`bash probar.sh` needs Linux or macOS and the Internet: it builds an environment in a temporary folder, installs what `requirements.txt` says and runs the code the class publishes, in both languages. It tests the checker with valid and invalid versions and compares the practice’s saved output with the run’s. If it finds `chromedriver`, it opens the list in Chrome, without a window; if not, it says so and carries on. `PUERTO=8070 bash probar.sh` changes the port.

The hashes in `requirements.txt` are the ones PyPI publishes for the files of those versions, without the ones that are only for Python 3.9.
