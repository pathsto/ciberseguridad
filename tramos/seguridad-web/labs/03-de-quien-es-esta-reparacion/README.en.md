---
original: 0f8751f475e9
---
# Whose repair is this?

Fictional case. A repair shop has an application where each client sees only their own repairs. Alma and Bruno are two invented clients. Repair 4 is Bruno’s, and Alma reaches it through several paths. It’s for finding them, closing them in a single place and leaving tests that warn you if one opens again.

Everything happens on your computer, with invented data. The tests use Flask’s test client, which opens no port. There’s no sign-in page: each test says which account it gets in with.

You need Python 3.10 or later, on Linux, macOS or Windows, and the Internet just once, to install [Flask](https://flask.palletsprojects.com/en/stable/).

The programs and their output are in Spanish. The class explains each line you need.

## The programs

| File | What it does |
| --- | --- |
| `taller.py` | The application. Its paths are open and it has a single place still to be written: `reparaciones_de`. You fix it. |
| `pruebas.py` | Your tests. It comes with two complete ones, to use as models. |
| `recorrer.py` | Goes through eight paths to repair 4, from both accounts, and shows what each one receives. |
| `enlaces.py` | A small copy, without the fix, that swaps the numbers for random texts. |
| `check.py` and `check.sh` | Test your `taller.py` with new accounts and then test your tests. |
| `datos.py` | Creates the test database. No need to change it. |
| `sin_arreglo.py` | The original copy of `taller.py`. Don’t change it: `check.py` uses it. |

`probar.sh` is for whoever maintains the class and does the practice: don’t open it before you finish.

## Installing it

On Linux or macOS, from this folder, one command per line:

```sh
python3 -m venv trabajo/entorno
source trabajo/entorno/bin/activate
python -m pip install "Flask==3.1.*"
```

On Windows, with PowerShell:

```powershell
py -m venv trabajo\entorno
trabajo\entorno\Scripts\Activate.ps1
python -m pip install "Flask==3.1.*"
```

In each new terminal you have to activate the environment again with the second command.

## What it leaves out

- Technicians and coordination staff need to see repairs that belong to others. That goes through another rule, which this copy doesn’t include.
- The session is Flask’s signed cookie, and the tests write it directly. It’s enough for this practice. Don’t publish this application or put it on a network.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. It’s downloaded from [python.org](https://www.python.org/downloads/).
- **On Debian or Ubuntu, the first command says that `ensurepip` isn’t available**: install the package with `sudo apt install python3-venv`, delete `trabajo/entorno` and repeat.
- **`pip` says `externally-managed-environment`**, or **`No module named 'flask'`**: the environment isn’t activated. Repeat the second command.
- **PowerShell won’t run `Activate.ps1`**: there’s no need to activate it. Use `trabajo\entorno\Scripts\python` instead of `python` in every command.
- **`pip` says `No matching distribution found`**: look at `python --version`; it takes 3.10 or later. If the version is enough, there may be no Internet: continue with the route without installing.
- **`NotImplementedError: Falta escribir reparaciones_de`**: a route already uses the single place and you haven’t written it yet.
- **`Incorrect number of bindings supplied`**: the number of “?” doesn’t match the number of values. Remember that the account is a value too, and that a single one goes like this: `(numero,)`.
- **`SyntaxError` or `IndentationError`**: there’s a typing error. The message says on which line.
- **You want to start `taller.py` again**: copy `sin_arreglo.py` with the name `taller.py`.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It does it twice at the same time, in two virtual environments: with the newest version of Flask 3.1 and with 3.1.0. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has Flask and installs nothing.
