---
original: cd03753e609e
---
# Signed orders for an agent

Fictional case. An office signs orders for `riego-norte`, an agent that opens sluice gates. It’s for predicting which signatures pass, seeing what a passing signature doesn’t say and completing the program that decides. Everything happens on your computer: it opens no connections and no gate moves.

You need Python 3.9.2 or later, on Linux, macOS or Windows, and the Internet just once, to install the [cryptography](https://cryptography.io/en/stable/) library. No special permissions or accounts are needed.

The programs and their output are in Spanish. The class explains each line you need.

## The programs

| File | What it does |
| --- | --- |
| `primera_firma.py` | Signs an order and verifies it. It saves nothing. |
| `claves.py` | Creates three test key pairs and the list of allowed keys, in `trabajo/claves/`. |
| `seis_casos.py` | Builds six messages and says whether each one’s signature passes. |
| `mac_o_firma.py` | Shows who can forge a message with a MAC and with a signature. |
| `agente.py` | Decides whether to carry out an order. Three steps are missing: you write them. |
| `check.py` and `check.sh` | Send eleven new orders to your `agente.py` and say which ones to review. |
| `firmas.py` | What the others share. You don’t need to change it. |

`probar.sh` is for whoever maintains the class and it solves the practice: don’t open it before you finish.

`seis_casos.py --usar-adjunta` verifies with the key the message brings. It’s **insecure** on purpose, to see what happens. Don’t copy it into a program of your own.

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

`claves.py` saves the private keys unencrypted, to keep the lab short. They’re for testing: don’t use them for anything else or upload them anywhere. On Linux and macOS only your user can read them. When you finish, delete the `trabajo` folder.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **On Debian or Ubuntu, the first command says `ensurepip` is not available**: the `python3-venv` package is missing. Install it with `sudo apt install python3-venv`, delete `trabajo/entorno` and try again.
- **PowerShell won’t run `Activate.ps1`**: you don’t need to activate it. Use `trabajo\entorno\Scripts\python` instead of `python` in every command.
- **`pip` says it can’t find a suitable version (`No matching distribution found`)**: look at `python --version`. You need 3.9.2 or later. If the version is enough, there may be no ready-made installer for your machine, or no Internet: carry on with the route without installing.
- **“No encuentro ML-DSA en la biblioteca cryptography”** (ML-DSA not found in the library): the environment isn’t activated, or the library still has to be installed. Check the version with `python -m pip show cryptography`.
- **“Faltan las claves”** (the keys are missing): run `python claves.py`.
- **“Ya hay claves en trabajo/claves”** (there are already keys): you’ve already created them. Go on to the next step.
- **“No pude leer agente.py”** (couldn’t read `agente.py`): there’s a typing error. The end of the message says which one and on which line. `if` lines end in a colon, and what goes inside is indented four more spaces.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It does it twice: with the newest version of the library and with 48.0.1, installed in two virtual environments. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the library and installs nothing.
