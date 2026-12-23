---
original: d3f01f042661
---
# A secret agreed on in plain sight

Fictional case. A whale-watching boat and its base on the coast talk over a radio anyone can listen to, which goes through a relay owned by someone else. These programs show how they agree on a secret and what happens if the relay changes what travels. All three parties are inside each program: none of them opens connections or reads other files.

You need Python 3.9.2 or later. Only `encapsular.py` needs a library installed, and that takes a connection. No special permissions or accounts are needed.

## The programs

| File | What it does | Does it need the library? |
| --- | --- | --- |
| `numeros.py` | **Insecure demonstration.** A Diffie–Hellman exchange with the numbers you give it. | No |
| `adivinar.py` | Recovers the secret of its own exchange by trying every value. | No |
| `encapsular.py` | Agrees on a secret with ML-KEM-768 and, if you want, alters what travels. | Yes |
| `camino.py` | **Insecure demonstration.** The relay replaces the public keys. It's the one you'll complete, in a copy. | No |
| `comprobar.py` | Tests your copy with different numbers on each run. `check.sh` calls it for you. | No |

`probar.sh` and `mantenimiento.py` are for whoever maintains the class and they solve the practice: don't open them before you finish.

## Using the ones that need no installing

From this folder:

```sh
python3 numeros.py 29 2 5 8
python3 adivinar.py 4
mkdir trabajo
cp camino.py trabajo/
python3 trabajo/camino.py
python3 comprobar.py
```

On Windows type `py` instead of `python3`. Everything else is the same. `bash check.sh` does the same as the last command.

## Installing the library

You do this only once, from this folder. On Linux or on a Mac:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv/bin/python encapsular.py
```

On Windows, with PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv\Scripts\python encapsular.py
```

Part 3 of the practice explains each command.

## If something fails

- **`command not found: python3`**, or on Windows `py` isn't recognized: Python is missing. Download it from [python.org](https://www.python.org/downloads/), install it and open a new terminal.
- **`can't open file` or `No such file or directory`**: the terminal is in another folder. Go back to this one with `cd`.
- **`ensurepip is not available`**: on Debian and Ubuntu a package is missing. Install it with `sudo apt install python3-venv`, delete the `.venv` folder and start again.
- **`No matching distribution found`**: there's no ready-made installer for your Python or your system. Look at `python3 --version`: it has to be 3.9.2 or later. If it's that one or newer, try `.venv/bin/python -m pip install --upgrade pip` and repeat the installation.
- **A connection error**: `pip` downloads the library from the internet. Try another network.
- **`No module named 'cryptography'`**: you ran `encapsular.py` with another Python. Use the one in `.venv`.
- **`IndentationError` or `TabError`** in your copy: a line has too many or too few spaces, or you used the Tab key. Inside a function there are four spaces.
- **Another long error**: read the last line, which says what happened, and the line number that appears just before it. If you can't find it, copy `camino.py` again and start over.
- **It couldn't be installed**: do part 3 with the saved output, which is at the end of the instructions. The other parts don't need the library.

## Deleting everything

When you finish, delete the `.venv` folder. The library was in there and nothing is left installed on the system. `trabajo/` is yours: keep it if you want to save your solution.

## Maintenance

`bash probar.sh` does the practice from start to finish. The parts without the library run with the system's Python. Then it installs `cryptography` with the same command in a temporary folder, runs `encapsular.py` and repeats it with 48.0.1, the oldest version the class accepts. It also tests the checker with four correct copies and eleven wrong or half-finished ones. It needs a network. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the library and installs nothing.
