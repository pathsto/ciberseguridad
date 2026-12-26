---
original: 80b9e4085b04
---
# The same code, another folder

Fictional case. A housing cooperative’s repairs application already works, with accounts, sessions and a SQLite database, but only on the machine of whoever wrote it: the database, the port and the cookie’s options are fixed in the code. You get it ready for someone else to install: you write the configuration, the start, the status route, a test and the README, and you test it all in a clean folder.

You need Python 3.10 or later, Git, a browser and the Internet to install the packages. There’s no need to use special permissions or to have an account anywhere. **Don’t publish this application on the Internet:** even when solved it lacks HTTPS and a full defence against requests sent by another site (CSRF). The commands say `python3`; on Windows, type `py`. With the environment activated, `python` on every system. It was tested on Ubuntu; on Windows and macOS, it wasn’t.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The version you start from. Don’t work here, but in the copy that `preparar` leaves. |
| `herramientas/` | `pedir.py` makes a request and shows what arrived. `escucha.py` says which addresses a port answers on. |
| `laboratorio.py` | Sets up your copy and checks it. |

`preparar` leaves `trabajo/`, with the two tools, your table, `comprobaciones.txt`, and `cooperativa/`, a Git repository with one commit. In `cooperativa/` you change these:

| File | What it is |
| --- | --- |
| `configuracion.py` | The function `leer`, which returns fixed values today. |
| `app.py` | The application. You change the cookie and `/estado`. |
| `sesiones.py` | The sessions. You change where the minutes come from. |
| `servir.py` | The start with Waitress. Its ending is missing. |
| `test_app.py` | The tests. One still has to be written. |
| `README.md`, `.gitignore` | The application’s instructions and what Git ignores. |

And you use these without changing them: `base.py`, `crear_base.py`, `datos.py`, `esquema.sql`, `requirements.txt`, `templates/` and `static/`.

The accounts are `taller` (maintenance) and `rsolis` (lives there). Both sign in with `solo-para-practicar`, a password that’s in plain sight because it’s only useful on your machine.

`preparar.sh` and `check.sh` do the same as `laboratorio.py preparar` and `laboratorio.py revisar`, for those who use Bash. `probar.sh` and `mantenimiento.py` are for whoever maintains the class and solve the practice: don’t open them before you finish.

## Using it

From this folder, on Linux or macOS:

```sh
python3 laboratorio.py preparar en
cd trabajo/cooperativa
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest
```

On Windows, with PowerShell, the environment is created with `py -m venv .venv` and activated with `.venv\Scripts\Activate.ps1`. At the start one test fails, the one still to be written.

To check what you did, in `trabajo/cooperativa` and with the environment activated:

```sh
python ../../laboratorio.py revisar
```

The checker marks what’s missing in each part: you can run it before you finish. `python3 laboratorio.py preparar`, without `en`, leaves the table and the messages in Spanish.

## If something fails

- **`No module named flask`** or “This Python doesn't have flask”: the environment isn’t activated in that terminal. Activate it again.
- **`No matching distribution found`** when installing: your Python may be older than 3.10. Look with `python --version`. If you have a newer one, delete `.venv` and create the environment with that one; if not, carry on with the practice’s saved output.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating the environment: the system package `python3-venv` is missing. Installing it asks for administrator permissions. If you don’t have them, carry on with the saved output.
- **PowerShell won’t run `Activate.ps1`**: there’s no need to activate it. Type `.venv\Scripts\python` instead of `python` in each command.
- **`DO NOT MATCH THE HASHES`** when installing: the file that arrived isn’t one of those on the list. Don’t install it some other way. Try on another network and, if it happens again, carry on with the saved output.
- **Your program says a variable is missing and you set it**: variables hold in the terminal where they were set. Look at them with `echo "$ARREGLOS_PUERTO"`; in PowerShell, `$env:ARREGLOS_PUERTO`. Also check that the name is spelt right and that you used `export`.
- **`unable to open database file`**: there’s no database at that path. Run `python crear_base.py` with the same variables as the server.
- **`Address already in use`**, or on Windows a port access error: another program is using that port, or an earlier server was left open. Close it, or use another number in `ARREGLOS_PUERTO` and in the commands.
- **You changed a file or a variable and everything stays the same**: close the server with Ctrl-C and start it again.
- **`Working outside of application context`**: `current_app` can only be used while a request is being handled. Use it inside the function, not at the top of the file.
- **`NameError: name 'sqlite3' is not defined`**: `import sqlite3` is missing at the beginning of `app.py`.
- **The browser always goes back to the sign-in page**: check whether `ARREGLOS_COOKIE_SECURE` is set to `true`. Without HTTPS, some browsers don’t send that cookie.
- **`git clone` says the folder already exists**: use another name. Each attempt goes in a new clone.
- **The checker says `git status` isn’t clean**: there are unsaved changes. Run `git status` in `cooperativa` and decide whether each file goes in a commit or in `.gitignore`. On macOS, `.DS_Store` may appear: it’s ignored too.
- **You want to start again**: rename `trabajo` and run `preparar` again. In the new folder you have to create the environment.

## Maintenance

`bash probar.sh` needs Linux or macOS and the Internet: it sets up an environment in a temporary folder, installs what `requirements.txt` says and runs the code the class publishes, in both languages. It follows the initial README and the corrected one in new clones and without variables, starts the two instances, tests the checker with valid and invalid versions, and compares the practice’s saved output with the run’s. If it finds `chromedriver`, it signs in with Chrome, without a window; if not, it says so and carries on. It uses ports 8141, 8142 and 8149. To check what happens without `host`, it starts the server on every address for a moment: run it on a network you trust.

The hashes in `requirements.txt` are the ones PyPI publishes for those versions’ files, without the ones that are only for Python 3.9.
