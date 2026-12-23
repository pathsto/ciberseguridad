---
original: b5eef6804e02
---
# Encrypted backups for the workshop

Fictional case. The travel laptop of a workshop that restores pipe organs encrypts its files for the workshop. It holds only the public key: it makes backups and can’t open them. It’s for predicting what opens and what doesn’t, seeing what a backup that opens doesn’t say, and testing recovery. Everything happens on your computer, in folders: it opens no connections.

You need Python 3.9.2 or later, on Linux, macOS or Windows, and the Internet just once, to install the [cryptography](https://cryptography.io/en/stable/) library. No special permissions or accounts are needed.

The programs and their output are in Spanish. The class explains each line you need.

## The programs

| File | What it does |
| --- | --- |
| `primera_copia.py` | Encrypts a text twice and opens it. It saves nothing. |
| `preparar.py` | Creates the test keys and three made-up files, in `trabajo/`. With `--claves-nuevas` it changes the workshop’s keys. |
| `hibrida.py` | Puts the hybrid key back together from its two parts. Two steps are missing: you write them. |
| `check.py` and `check.sh` | Test your `hibrida.py` with new keys and say what to review. |
| `respaldar.py` | Plays the laptop: encrypts the three files with the public key. |
| `abrir.py` | Plays the workshop: opens the backups. With `--con` and `--uso` it tries other keys and another info. |
| `tercero.py` | Plays an outsider, who writes to the backup folder and has the public key. |
| `comun.py` | What the others share. You don’t need to change it. |

`probar.sh` is for whoever maintains the class and it solves the practice: don’t open it before you finish.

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

Version 48.0.1 is the last one with an installer for Intel Macs and it already includes HPKE with the hybrid key; `pip` picks the right one for your machine by itself. In each new terminal you have to activate the environment again with the second command.

## The private keys

`preparar.py` saves the private keys unencrypted, to keep the lab short. They’re for testing: don’t use them for anything else or upload them anywhere. On Linux and macOS only your user can read them. When you finish, delete the `trabajo` folder.

The fingerprints the programs show are the first 16 characters of the SHA-256, so you can compare them by eye. Outside this lab, a fingerprint is compared in full.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **On Debian or Ubuntu, the first command says `ensurepip` is not available**: the `python3-venv` package is missing. Install it with `sudo apt install python3-venv`, delete `trabajo/entorno` and try again.
- **PowerShell won’t run `Activate.ps1`**: you don’t need to activate it. Use `trabajo\entorno\Scripts\python` instead of `python` in every command.
- **`pip` says it can’t find a suitable version (`No matching distribution found`)**: look at `python --version`. You need 3.9.2 or later. If the version is enough, there may be no ready-made installer for your machine, or no Internet: carry on with the route without installing.
- **“No encuentro HPKE con clave híbrida”** (HPKE with a hybrid key not found) or `No module named 'cryptography'`: the environment isn’t activated, or the library still has to be installed. Check the version with `python -m pip show cryptography`.
- **“No pude leer hibrida.py”** (couldn’t read `hibrida.py`), or an error ending in `SyntaxError` or `IndentationError`: there’s a typing mistake. The message says which one. What goes inside each function takes four spaces.
- **“A hibrida.py le falta completar…”** (`hibrida.py` still has to be completed): that’s part 3 of the practice.
- **“Falta trabajo/…”** (that file is missing): if it’s in `copias`, run `python respaldar.py`. If it’s in `tercero`, first run `python tercero.py llevarse`. If it’s in `caja`, make the copy from part 5. In part 5 one is also missing on purpose.
- **“Ya hay un laboratorio en trabajo”** (there’s already a lab): you’ve already created it. Go on to the next step. To start from scratch, delete the folders `taller`, `notebook`, `ajena`, `copias`, `recuperado`, `tercero` and `caja` inside `trabajo`, and leave `entorno`.
- **`UnicodeDecodeError` or odd letters after editing `visitas.txt`**: save it as UTF-8 or write it without accents.

## Maintenance

`bash probar.sh` does the practice from end to end in a temporary folder, which it deletes on exit. It does it twice: with the newest version of the library and with 48.0.1, installed in two virtual environments. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the library and installs nothing.
