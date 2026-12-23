---
original: 947e7ecce6b5
---
# The repair workshop

Fictional case. A workshop uses a small web application: clients log a repair, technicians take it, coordination assigns it and a simulated agent summarises it. It’s for making its threat model. The people and the data are invented.

You need Python 3.10 or later, on Linux, macOS or Windows, and the internet once only, to install [Flask](https://flask.palletsprojects.com/en/stable/). Everything happens on your computer. If you’d rather not install anything, read the programs and use the saved outputs at the end of the practice.

## The files

| File | What it has |
| --- | --- |
| `app.py` | The application and its routes. It’s the first thing you’ll read. |
| `informes.py` | Office jobs that were added later. |
| `agente.py` | The simulated agent: it puts data together in a summary, with fixed rules and no model. |
| `apoyo.py` | What the routes use: the database, the session, the permissions and the log. |
| `base.sql` | The five tables. |
| `plantillas/` | The pages. |
| `pedir.py` | Makes requests to the application without opening any port and shows what changed. |
| `rutas.py` | Lists the routes the application handles and reviews your requirements. |
| `requisitos.txt` | Where you write yours. |

`check.sh` runs `rutas.py requisitos.txt`. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## What the application offers

| Route | What for |
| --- | --- |
| `/entrar` | Sign in with a name and password |
| `/salir` | Close the session |
| `/recuperar` | Ask for a link to change the password |
| `/restablecer/<token>` | Choose another password with that link |
| `/` | The list of repairs |
| `/reparaciones/nueva` | Log a repair |
| `/reparaciones/<int:numero>` | See a repair and its comments |
| `/reparaciones/<int:numero>/comentar` | Add a comment |
| `/reparaciones/<int:numero>/tomar` | Take a repair nobody has taken |
| `/reparaciones/<int:numero>/asignar` | Decide who repairs it and how much it costs |
| `/reparaciones/<int:numero>/estado` | Mark whether it’s in progress or ready |
| `/reparaciones/<int:numero>/resumir` | Ask the agent for a summary |

## The people

| Name | Role in the code | Who they are |
| --- | --- | --- |
| `ana`, `beto` | `cliente` | They log repairs |
| `tere`, `nico` | `tecnico` | They repair |
| `cora` | `coordinacion` | Assigns and sets the cost |

`ana`’s password is `taller-practica-ana`, and the others follow the same pattern. They are for practice and in plain sight: don’t use one like that for anything of yours.

## Words in the programs

The code and its messages are in Spanish. These are the ones you need:

| Word | Meaning |
| --- | --- |
| `cuentas`, `reparaciones`, `comentarios`, `sesiones`, `restablecimientos` | accounts, repairs, comments, sessions, password resets |
| `titulo`, `detalle`, `estado`, `costo` | title, detail, status, cost |
| `nueva`, `en curso`, `lista` | new, in progress, ready |
| `antes`, `despues` | before, after: what runs around each request |
| `exigir_rol`, `buscar`, `visibles` | require a role, find, the ones they can see |
| `nadie` | nobody: someone who has not signed in |
| `pidio`, `hizo` | who asked, who did it |

## Installing it

**On Linux or macOS**, from this folder, one command per line:

```sh
python3 -m venv trabajo/entorno
source trabajo/entorno/bin/activate
python -m pip install "Flask==3.1.*"
```

**On Windows**, with PowerShell:

```powershell
py -m venv trabajo\entorno
trabajo\entorno\Scripts\Activate.ps1
python -m pip install "Flask==3.1.*"
```

In each new terminal you have to activate the environment again with the second command.

## Seeing it in the browser (optional)

`python app.py` starts the application at `http://127.0.0.1:8018`. That address is your own computer: another one can’t connect. To stop it, `Ctrl+C`. The practice doesn’t need it: `pedir.py` uses no browser and opens no port.

The database is kept in `trabajo/taller.db`. The links to change the password aren’t sent by email: they are written to `trabajo/mensajes.txt`. To start from scratch, stop the application and delete `trabajo/taller.db`.

## If something fails

- **`python3` or `py` is not found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **On Debian or Ubuntu, the first command says `ensurepip` is not available**: install the package with `sudo apt install python3-venv`, delete `trabajo/entorno` and repeat.
- **`pip` says `externally-managed-environment`**: the environment isn’t activated. Repeat the second command.
- **PowerShell won’t run `Activate.ps1`**: you don’t have to activate it. Use `trabajo\entorno\Scripts\python` instead of `python` in every command.
- **`pip` says `No matching distribution found`**: look at `python --version`; you need 3.10 or later. If the version is enough, there may be no internet: carry on with the path without installing.
- **“No encuentro Flask”**: the environment isn’t activated, or Flask still has to be installed.
- **In Git Bash, on Windows, the route comes out changed**: that terminal translates whatever starts with `/`. Use PowerShell.
- **`Address already in use`** when running `app.py`: you already have it open in another terminal.
- **`NameError` or `IndentationError` after editing `informes.py`**: check that the name is in the line `from apoyo import …` and that what goes inside the function has four spaces.
- **You want a file as it came**: unzip the .zip again in another folder and copy it.

## Maintenance

`bash probar.sh` does the practice from end to end in a temporary folder, which it deletes when it exits, with the latest Flask 3.1 and, if it finds Python 3.10, with Flask 3.1.0 too. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has Flask and installs nothing. It also checks that the table of routes in this README is still the one the practice needs.
