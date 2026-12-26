---
original: 000000000000
---
# A failure that explains itself and a retry that doesn’t duplicate

Fictional case. A small Flask application for a housing cooperative: a page with the repairs, an API and a simulated agent, with no model, that adds one. When something fails it explains nothing, it stores secrets in the log and it duplicates on retrying. You fix all three.

You need Python 3.10 or later, a browser and the Internet to install Flask once. SQLite comes with Python. No special permissions or accounts are needed. The server listens only on `127.0.0.1`. The commands say `python3`; on Windows, type `py`. With the environment activated, `python` on every system.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The version you start from. Don’t work here, but in the copy that `preparar` leaves. |
| `laboratorio.py` | Builds your copy and checks your application, your log, your tests and your agent. |

In your copy, `trabajo`. **You change these:**

| File | What it is |
| --- | --- |
| `registro.py` | Writes the log. `anotar` stores too much. |
| `fallas.py`, `templates/falla.html` | What happens when the program stops. The function and the message are missing. |
| `app.py` | The pages and the `crear-base` command. One function fails on one value. |
| `esquema.sql`, `base.py`, `api.py` | The table, the function that stores and the route that adds. The key is missing. |
| `agente.py` | The program that adds a repair and gives up after 2 seconds. |
| `test_reintento.py`, `casos.txt` | Your tests and your table of the four cases. |

**You use these as they come:**

| File | What it is |
| --- | --- |
| `servir.py` | Starts the server. With `--demora 4`, it stores and takes a while to answer. |
| `buscar.py` | Reads the log: one line per event, or one of them in full. |
| `filas.py` | Shows the repairs in the database. |
| `cuentas.py`, `permisos.py`, `reglas.py` | Who is asking, what they can do and which data is accepted. |
| `prueba.py` | What the tests share. |
| `requirements.txt` | Flask and its packages, with the version and the hashes. |

The application brings only what this class uses: on the pages you can’t add a repair or change its status.

As you use it, `arreglos.db`, `registro.jsonl`, `token-agente.txt` and, from part 4 on, `pendiente.json` appear.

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
python servir.py
```

On Windows, the environment is created with `py -m venv .venv` and activated with `.venv\Scripts\activate`.

The server is closed with Ctrl-C. In another terminal, in `trabajo` and with the environment activated:

```sh
python agente.py
python filas.py
python buscar.py
python -m unittest test_reintento
python ../laboratorio.py revisar
```

`en` leaves the table and the messages in English; without it, they come out in Spanish.

## If something fails

- **`No module named flask`** or “This Python doesn’t have Flask”: the environment isn’t activated in that terminal. Activate it again.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating the environment: the system package `python3-venv` is missing. Installing it requires administrator permissions. If you don’t have them, carry on with the practice’s saved output.
- **On Windows, PowerShell won’t run `activate`**: there’s no need to activate it. Type `.venv\Scripts\python` instead of `python` in each command.
- **`pip` says that the packages don’t match the hashes** (`DO NOT MATCH THE HASHES`): don’t install it some other way. Try on another network and, if it happens again, carry on with the saved output.
- **The port is taken**: another program is using 8121, or an earlier server was left open. Close it.
- **`Ya existe / already exists: arreglos.db`**: `crear-base` doesn’t overwrite a database. Close the server, delete `arreglos.db` and run it again.
- **You don’t remember the password for `vera`**: it can’t be recovered, because the database only stores its hash. Make a new database.
- **`agente.py` answers 401**: the token belongs to another database, or the server is still on the previous one. Make a new database and restart the server.
- **`agente.py` says `Connection refused`**, or on Windows that the connection was refused: the server isn’t running.
- **`table arreglos has no column named clave_operacion`**: you changed `esquema.sql` and are still on the earlier database. Make a new database.
- **`agente.py` answers 422 and says that the key was already used** (*Esa clave ya se usó*): `pendiente.json` was left over from a test with other data. Look at it and, since the data are made up, delete it.
- **The “Internal Server Error” page comes up, without your message**: your function may be failing too. Read the last traceback in the server’s terminal.
- **You changed the code and everything is still the same**: close the server and start it again.
- **You want to start everything over**: rename `trabajo` and run `preparar` again. In the new folder you have to create the environment again.

## Maintenance

`bash probar.sh` needs Linux or macOS and the Internet: it builds an environment in a temporary folder, installs what `requirements.txt` says and runs the code the class publishes, in both languages. It tests the checker with valid and invalid versions and compares the practice’s saved output with the run’s. `PUERTO=8130 bash probar.sh` changes the port.

The hashes in `requirements.txt` are the ones PyPI publishes for the files of those versions, without the ones that are only for Python 3.9.
