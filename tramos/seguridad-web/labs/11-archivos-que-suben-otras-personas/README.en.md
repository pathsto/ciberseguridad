---
original: 82bb6bd12f49
---
# Files other people upload

Fictional case. A repair shop has an application where each client can add photos and quotes to their own repairs. Alma and Bruno are two invented clients. The application saves each file under the name it comes with and returns it with the type it says it is. It’s for seeing what goes wrong, fixing it and leaving tests that warn you if it happens again.

Everything happens on your computer, with invented data. A program generates the test files, and they’re harmless. There’s no sign-in page: each test says which account it gets in with.

You need Python 3.10 or later, on Linux, macOS or Windows, and the Internet just once, to install [Flask](https://flask.palletsprojects.com/en/stable/).

The programs and their output are in Spanish. The class explains each line you need.

## The programs

| File | What it does |
| --- | --- |
| `taller.py` | The application, with its faults. You fix it |
| `pruebas.py` | Your tests. It comes with two complete ones, to use as models |
| `generar.py` | Writes the practice’s ten files in `trabajo/archivos` |
| `recorrer.py` | Uploads the ten files and shows where each one is kept and how it comes back |
| `rutas.py` | Shows where a name lands when it’s joined to a folder. It doesn’t need Flask |
| `mirar.py` | Opens the shop in your browser, at `http://127.0.0.1:8018` |
| `check.py` and `check.sh` | Test your `taller.py` with new files and then test your tests |
| `datos.py` | Creates the database and the folders. No need to change it |
| `sin_arreglo.py` | The original copy of `taller.py`. Don’t change it: other programs use it |

`probar.sh` and `navegador.py` are for whoever maintains the class, and `probar.sh` does the practice: don’t open it before you finish.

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

- Technicians and coordination staff also need to see the files. That goes through another rule, which this copy doesn’t include.
- `mirar.py` signs in by itself, with Alma’s account, so that you can look. A real application doesn’t do that.
- It doesn’t include the defense against requests the person didn’t mean to make (CSRF), which an upload form also needs.
- It doesn’t open the photos to write them out again, and it doesn’t run an antivirus.
- The quota is checked before saving. Two requests at the same instant can go over it by one file.

Don’t publish this application or put it on a network.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. It’s downloaded from [python.org](https://www.python.org/downloads/).
- **On Debian or Ubuntu, the first command says that `ensurepip` isn’t available**: install the package with `sudo apt install python3-venv`, delete `trabajo/entorno` and repeat.
- **`pip` says `externally-managed-environment`**, or **`No module named 'flask'`**: the environment isn’t activated. Repeat the second command.
- **PowerShell won’t run `Activate.ps1`**: there’s no need to activate it. Use `trabajo\entorno\Scripts\python` instead of `python` in every command.
- **`pip` says `No matching distribution found`**: look at `python --version`; it takes 3.10 or later. If the version is enough, there may be no Internet: continue with the route without installing.
- **`NotImplementedError: Falta escribir tipo_permitido`**: `subir` already uses it and you haven’t written it yet.
- **`Address already in use`, when running `mirar.py`**: another program is using port 8018, perhaps another terminal with `mirar.py`. Stop it with Ctrl+C.
- **`FileNotFoundError` when uploading**: the folder where you want to save doesn’t exist. The one that’s already created is `archivos/`.
- **`SyntaxError` or `IndentationError`**: there’s a typing mistake. The message says on which line.
- **You want to start `taller.py` again**: copy `sin_arreglo.py` under the name `taller.py`.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It does it twice at the same time, in two virtual environments: with the latest version of Flask 3.1 and with 3.1.0. It also opens the files in Chrome and Firefox with `navegador.py`, which needs `chromedriver` and `geckodriver`. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has Flask and installs nothing.
