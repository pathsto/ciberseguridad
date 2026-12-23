---
original: 8fbe2f4d7b4d
---
# A borrowed permission

Fictional case. At Vivero Quintral, a plant nursery, Irupé asks an agent to put together the draft of the watering shifts. Between the agent and the files there’s a gate that decides each action. It’s for writing that gate, testing what it rejects and comparing two logs. Everything happens on your computer: no program opens a connection, none uses a model and no account is needed.

You need Python 3.9.2 or later, on Linux, macOS or Windows, and the Internet just once, to install [PyJWT](https://pyjwt.readthedocs.io/en/stable/) and [cryptography](https://cryptography.io/en/stable/).

The programs and their output are in Spanish. The class explains each line you need.

## The programs

| File | What it does |
| --- | --- |
| `emisor.py` | Creates a test key and delivers four signed permissions. It leaves them in `trabajo/` and shows what each one says. |
| `puerta.py` | Decides each action. Five steps are missing: you write them. |
| `agente.py` | A simulated agent, which always tries the same ten actions. In between, Irupé does two. |
| `pedir.py` | Makes a single request to your gate. |
| `check.py` and `check.sh` | Make twenty-one new requests to your `puerta.py` and say which ones to review. |
| `comun.py` | What the others share. You don’t need to change it. |

`probar.sh` is for whoever maintains the class and it solves the practice: don’t open it before you finish. The `Dockerfile` is only for that too.

`agente.py` writes and deletes invented files, only inside `trabajo/archivos`. It sets them up again on each run.

## Installing it

**On Debian 13**, with the system’s packages:

```sh
sudo apt install python3-jwt python3-cryptography
```

Where the class says `python`, type `python3`.

**On another Linux or on macOS**, from this folder, one command per line:

```sh
python3 -m venv trabajo/entorno
source trabajo/entorno/bin/activate
python -m pip install --only-binary=:all: "PyJWT[crypto]>=2.10.1"
```

**On Windows**, with PowerShell:

```powershell
py -m venv trabajo\entorno
trabajo\entorno\Scripts\Activate.ps1
python -m pip install --only-binary=:all: "PyJWT[crypto]>=2.10.1"
```

In each new terminal you have to activate the environment again with the second command. Version 2.10.1 is the one in Debian 13.

## The clock and the keys

In the lab it’s always 18 December 2026, between 10:00 and 10:15. The time of each action is written in `agente.py`: that way you see a permission expire without waiting, and the output is the same on every computer.

`emisor.py` doesn’t save the private key: it signs the four permissions and forgets it. The key uses P-384 for now; it isn’t post-quantum. The permissions lack `client_id`, which the standard requires in an access token: here it would repeat a name. They don’t work in any system. When you finish, delete the `trabajo` folder.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **On Debian or Ubuntu, the environment’s first command says `ensurepip` isn’t available**: the `python3-venv` package is missing. Install it with `sudo apt install python3-venv`, delete `trabajo/entorno` and repeat.
- **`pip` says `externally-managed-environment`**: the environment isn’t activated. Repeat the second command.
- **PowerShell won’t run `Activate.ps1`**: you don’t need to activate it. Use `trabajo\entorno\Scripts\python` instead of `python` in every command.
- **`pip` says `No matching distribution found`**: look at `python --version`; it takes 3.9.2 or later. If the version is enough, there may be no Internet or no ready-made installer for your computer: go on with the route without installing.
- **“No encuentro PyJWT”** (can’t find PyJWT): the environment isn’t activated, or the installation is missing. On Debian 13, use `python3`.
- **“Faltan los permisos”** (the permissions are missing): run `python emisor.py`.
- **“Ya hay permisos en trabajo/”** (there are already permissions in trabajo/): you’ve already issued them. Go on to the next step.
- **“No pude leer puerta.py”** (couldn’t read puerta.py), `SyntaxError` or `IndentationError`: there’s a typing mistake. The end of the message says which. The `if` lines end in a colon, and what’s inside goes four spaces further in.
- **`KeyError: 'act'` or `KeyError: 'scope'`**: your program used square brackets to read a field that permission doesn’t have. Use `campos.get(…)`.
- **You want to start `puerta.py` again**: unzip the .zip again in another folder and copy the original.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It does it twice at the same time, in two virtual environments: with the newest versions and with the ones in Debian 13. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the libraries and installs nothing. The `Dockerfile` runs it on Debian 13 with its packages and no network.
