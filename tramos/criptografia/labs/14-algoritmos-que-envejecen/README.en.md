---
original: fa7d6fce07e0
---
# From version 1 to version 2

Fictional case. A paleontology team signs a record for each find. Version 1 of the format signs with Ed25519, an elliptic curve; version 2, with ML-DSA-65, which is post-quantum. It’s for making the base reject version 1 records once it no longer allows them, and for moving the old archive to the new version without carrying altered records along. Everything happens on your computer and it opens no connections.

You need Python 3.9.2 or later, on Linux, macOS or Windows, and the Internet just once, to install the [cryptography](https://cryptography.io/en/stable/) library. No special permissions or accounts are needed.

The programs and their output are in Spanish. The class explains each line you need.

## The programs

| File | What it does |
| --- | --- |
| `crear_fichas.py` | Creates the test keys and five old records, in `trabajo/`. |
| `recibir.py` | Decides whether the base accepts a record and tries it with six messages. One step is missing: you write it. |
| `convertir.py` | Moves the five records to version 2. One step is missing: you write it. |
| `check.py` and `check.sh` | Test your two programs with new records and say which cases to review. |
| `formato.py` | The two versions of the format and what the others share. You don’t need to change it. |

`probar.sh` is for whoever maintains the class and it solves the practice: don’t open it before you finish.

The format is an example for practising the change of version. Don’t copy it into a real system.

## Installing it

From this folder, one command per line. On Linux and macOS:

```sh
python3 -m venv trabajo/entorno
source trabajo/entorno/bin/activate
python -m pip install --only-binary=:all: "cryptography>=48.0.1"
```

On Windows, with PowerShell:

```powershell
py -m venv trabajo\entorno
trabajo\entorno\Scripts\Activate.ps1
python -m pip install --only-binary=:all: "cryptography>=48.0.1"
```

Version 48.0.1 is the last one with an installer for Intel Macs and it already includes ML-DSA; `pip` picks the right one for your machine by itself. In each new terminal you have to activate the environment again with the second command.

## The private keys

`crear_fichas.py` saves the private keys unencrypted, to keep the lab short. They’re for testing: don’t use them for anything else or upload them anywhere. On Linux and macOS only your user can read them. When you finish, delete the `trabajo` folder.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **On Debian or Ubuntu, the first command says `ensurepip` is not available**: the `python3-venv` package is missing. Install it with `sudo apt install python3-venv`, delete `trabajo/entorno` and try again.
- **PowerShell won’t run `Activate.ps1`**: you don’t need to activate it. Use `trabajo\entorno\Scripts\python` instead of `python` in every command.
- **`pip` says it can’t find a suitable version (`No matching distribution found`)**: look at `python --version`. You need 3.9.2 or later. If the version is enough, there may be no ready-made installer for your machine, or no Internet: carry on with the route without installing.
- **“No encuentro ML-DSA en la biblioteca cryptography”** (ML-DSA not found in the library): the environment isn’t activated, or the library still has to be installed. Check the version with `python -m pip show cryptography`.
- **“Faltan las fichas”** (the records are missing): run `python crear_fichas.py`.
- **“Ya hay fichas en trabajo/”** (there are already records): you’ve already created them. Go on to the next step.
- **“No pude leer recibir.py”** or **“No pude leer convertir.py”** (couldn’t read the file): there’s a typing error. The end of the message says which one and on which line. The `if` line ends in a colon, and what goes inside is indented four more spaces.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It does it twice: with the newest version of the library and with 48.0.1, installed in two virtual environments. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the library and installs nothing.
