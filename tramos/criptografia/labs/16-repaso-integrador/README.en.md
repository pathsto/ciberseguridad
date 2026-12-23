---
original: 000000000000
---
# A channel with good pieces and several flaws

Fictional case. A workshop cuts wooden jigsaw puzzles. The office sends each pattern to `sierra-1`, the agent that runs the machine, through a folder where outsiders write too. Here you write a test table, find the channel's flaws and fix it without adding keys or algorithms. Everything stays on your computer: none of the programs opens connections and no saw moves.

**`entrega/canal.py` has flaws on purpose. Don't use it to protect anything.**

You need Python 3.9.2 or later and a connection to install a library. No special permissions or accounts are needed.

## The programs

| File | What it does |
| --- | --- |
| `entrega/canal.py` | The channel with flaws. You fix it in your copy, `trabajo/canal.py`. |
| `entrega/tabla.txt` | The empty table. You fill it in at `trabajo/tabla.txt`. |
| `ensayar.py` | Runs the eleven rows with your channel and compares them with your table. |
| `comprobar.py` | Tests your channel with new deliveries and reviews your table. `check.sh` calls it for you. |
| `comun.py` | Encrypts, signs and computes fingerprints. You don't need to change it. |

`probar.sh` and `mantenimiento.py` are for whoever maintains the class and they solve the practice. `comprobar.py` says which reasons are valid in each row. Don't open any of the three before you finish.

## Installing

You do this only once, from this folder. On Linux or on a Mac:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv/bin/python -c "import cryptography; print(cryptography.__version__)"
cp -r entrega trabajo
```

On Windows, with PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv\Scripts\python -c "import cryptography; print(cryptography.__version__)"
cp -r entrega trabajo
```

The third command shows the version: it has to be 48.0.1 or later.

## Using it

```sh
.venv/bin/python ensayar.py --ver
.venv/bin/python ensayar.py
.venv/bin/python ensayar.py --reiniciar
.venv/bin/python comprobar.py
```

On Windows type `.venv\Scripts\python` instead of `.venv/bin/python`. The rest is the same. `bash check.sh` does the same as the last command.

`ensayar.py` answers one of three things per row:

- `igual` (same): the result and the reason are the ones you wrote.
- `MOTIVO` (reason): the saw rejected, but for something else.
- `DISTINTO` (different): it accepted what you expected it to reject, or the other way round.

Each run creates new keys in memory and stores none.

## What the checker looks at

- **Your channel:** that it accepts good deliveries and rejects bad ones for a reason that fits. There's more than one way to do it right. It uses `preparar`, `recibir` and the fields `texto`, `firma`, `clave` and `cifrado`: don't rename them. `recibir` has to return a dictionary with `titulo` and `molde`.
- **Your table:** that each row says what corresponds to a well-made channel and matches yours.

The line that starts with `dato` is information and doesn't count as an error.

## If something fails

- **`ensurepip is not available`**: on Debian and Ubuntu a package is missing. Install it with `sudo apt install python3-venv`, delete the `.venv` folder and start again.
- **`No matching distribution found`**: there's no ready-made installer for your Python or your system. Look at `python3 --version`: you need 3.9.2 or later. If it's that or newer, try `.venv/bin/python -m pip install --upgrade pip` and repeat the installation.
- **A connection error**: `pip` downloads the library from the internet. Try another network.
- **`No encuentro HPKE y ML-DSA`** (I can't find HPKE and ML-DSA): you ran the program with another Python, or the library is old. Use the one in `.venv`.
- **`can't open file` or `No such file or directory`**: the terminal is in another folder. Go back to this one with `cd`.
- **`Primero escribí tu predicción`** (first write your prediction): the message names the rows that are empty or have a word that isn't one of the options.
- **`No pude leer canal.py`** (I couldn't read canal.py): there's a typing error. The end of the message says which and on which line.
- **A row says `un error, KeyError: 'vence'`**, or another name: the program looks for that data in a place where it no longer is.
- **Your channel got worse and you don't know why**: copy the original again with `cp entrega/canal.py trabajo/` and redo the fixes one at a time.
- **It couldn't be installed**: do the practice with the saved outputs, which are at the end of the instructions.

## Deleting everything

When you finish, delete the `.venv` folder. The library was in there and nothing is left installed on the system. `trabajo/` is yours: keep it if you want to save your solution.

## Maintenance

`bash probar.sh` installs the library with the same command in a temporary folder, does the practice from start to finish and repeats it with 48.0.1, the oldest version the class allows. It also tries channels and tables solved wrongly or differently. It needs a connection. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the library and installs nothing.
