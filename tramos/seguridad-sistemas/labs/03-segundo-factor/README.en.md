---
original: 5e37811eb647
---
# The second factor: codes and passkeys

Fictional case. A bird-ringing centre has a panel where records are entered. It’s for computing temporary codes and comparing them with those in RFC 6238, and for completing what the server does when it receives a code or a passkey response. Everything happens on your computer: it opens no connections, doesn’t use your phone and creates no accounts.

You need Python 3.9.2 or later, on Linux, macOS or Windows. Parts 1 and 3 use nothing else. Parts 4, 5 and 6 also use the [cryptography](https://cryptography.io/en/stable/) library, because Python’s standard library doesn’t verify ES384 signatures.

The programs and their output are in Spanish. The class explains each line you need.

## The programs

| File | What it does |
| --- | --- |
| `totp.py` | Computes temporary codes. One line is missing: you write it. |
| `apendice_b.py` | Compares `totp.py` with the 18 values in Appendix B of RFC 6238. |
| `codigos.py` | Decides whether to accept a code. Two things are missing: you write them. |
| `diez_respuestas.py` | Builds ten passkey responses and shows them. |
| `decidir.py` | Decides whether to accept a passkey response. Seven steps are missing: you write them. |
| `sitio_falso.py` | Tries the same deception against your two checks. |
| `check.py` and `check.sh` | Send new cases to your programs and say which ones to review. |
| `passkeys.py` | What the others share, with the function that verifies the signature. You don’t need to change it. |

`probar.sh` is for whoever maintains the class and it solves the practice: don’t open it before you finish.

**Don’t use it on a real site.** `passkeys.py` simulates the device and leaves out checks that a maintained library does perform. It’s there to understand what gets checked.

## Installing it

Parts 1 and 3 don’t need this step. For the others, choose one option.

**On Debian 13**, the library comes as a package:

```sh
sudo apt install python3-cryptography
```

Then use `python3` wherever the class says `python`.

**On any system**, in a virtual environment: a folder with its own Python, where libraries are installed without touching the rest. From this folder, one command per line. On Linux and macOS:

```sh
python3 -m venv trabajo/entorno
source trabajo/entorno/bin/activate
python -m pip install --only-binary=:all: "cryptography>=43.0.0"
```

On Windows, with PowerShell:

```powershell
py -m venv trabajo\entorno
trabajo\entorno\Scripts\Activate.ps1
python -m pip install --only-binary=:all: "cryptography>=43.0.0"
```

In every new terminal you have to activate the environment again with the second command. When you finish the class, delete the `trabajo` folder.

## If something fails

- **`python` isn’t found**: before activating an environment, on Linux and macOS you type `python3`, and on Windows, `py`. If that isn’t there either, Python is missing: download it from [python.org](https://www.python.org/downloads/).
- **On Debian or Ubuntu, the first command says `ensurepip` is not available**: the `python3-venv` package is missing. Install it with `sudo apt install python3-venv`, delete `trabajo/entorno` and repeat. On Debian 13 you can also use the first option.
- **PowerShell won’t run `Activate.ps1`**: you don’t need to activate it. Use `trabajo\entorno\Scripts\python` instead of `python` in every command.
- **`pip` says `No matching distribution found`**: look at `python --version`. If it’s 3.9.2 or later, your machine may not have a ready-made installer, or there may be no Internet. Carry on with the route without installing.
- **“No encuentro la biblioteca cryptography”** (I can’t find the cryptography library): the environment isn’t activated, or the library hasn’t been installed.
- **“No pude leer uno de tus programas”** (I couldn’t read one of your programs): there’s a typing mistake. The end of the message says which one and on what line. `if` lines end in a colon, and what goes inside is indented four more spaces.
- **You broke a program and don’t know how to go back**: download the original file again and start over with just that one.

## Maintenance

`bash probar.sh` does the practice end to end in a temporary folder, which it deletes on exit. It tries several solutions that are valid and several that aren’t. It does the passkey part twice, in virtual environments: with cryptography 43.0.0, the version Debian 13’s package is based on, and with the newest one. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the library and installs nothing.
