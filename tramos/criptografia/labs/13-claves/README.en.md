---
original: 52f1f43b2dba
---
# A store where each file has its own key

Fictional case. A cooperative that looks for truffles keeps, encrypted, where each truffle ground is, the place where they grow, and how much it yielded. These programs build that store, change its keys and show what someone who took a copy can open. Everything stays on your computer: none of them opens connections or reads files outside this folder.

You need Python 3.9.2 or later and a connection to install a library. No special permissions or accounts are needed.

## The programs

| File | What it does |
| --- | --- |
| `claves.py` | The functions that encrypt and open. Three are unfinished: it's the one you'll complete, in a copy. |
| `deposito.py` | Reads and writes the store's files with the functions in your copy. It also simulates a stolen copy. |
| `agente.py` | One errand done in two ways: with the key in hand or asking for each operation. It doesn't use any model. |
| `comprobar.py` | Tests your copy with different keys and texts on each run. `check.sh` calls it for you. |

`probar.sh` and `mantenimiento.py` are for whoever maintains the class and they solve the practice: don't open them before you finish.

`deposito.py` writes to three folders inside `trabajo/`: `deposito`, with the encrypted files; `llavero`, with the master keys; and `afuera`, with what the stolen copy took. **It's a simulation:** the keys in the key ring are unencrypted and right next to the store. Don't keep anything of yours there.

## Installing

You do this only once, from this folder. On Linux or on a Mac:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv/bin/python -c "import cryptography; print(cryptography.__version__)"
```

On Windows, with PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv\Scripts\python -c "import cryptography; print(cryptography.__version__)"
```

The last command shows the version: it has to be 48.0.1 or later. Part 1 of the practice explains each command.

## Using it

```sh
mkdir trabajo
cp claves.py trabajo/
.venv/bin/python deposito.py crear
.venv/bin/python deposito.py ver
.venv/bin/python comprobar.py
```

`crear` only works once you've completed `guardar` in your copy. `.venv/bin/python deposito.py`, with nothing else, shows all the commands. On Windows type `.venv\Scripts\python` instead of `.venv/bin/python`. The rest is the same. `bash check.sh` does the same as the last command.

## If something fails

- **`ensurepip is not available`**: on Debian and Ubuntu a package is missing. Install it with `sudo apt install python3-venv`, delete the `.venv` folder and start again.
- **`No matching distribution found`**: there's no ready-made installer for your Python or your system. Look at `python3 --version`: you need 3.9.2 or later. If it's that or newer, try `.venv/bin/python -m pip install --upgrade pip` and repeat the installation.
- **A connection error**: `pip` downloads the library from the internet. Try another network.
- **`No module named 'cryptography'`**: you ran the program with another Python. Use the one in `.venv`.
- **`can't open file` or `No such file or directory`**: the terminal is in another folder. Go back to this one with `cd`.
- **`Falta completar…`**: that function in your copy still returns `None`, or its `return` is missing.
- **A long error after touching `claves.py`**: read the last line, which says what happened, and the line number that appears just before it. If it ends in `InvalidTag`, a key or a name isn't the one used when encrypting.
- **The store can no longer be opened**: fix your copy, run `comprobar.py` and then `deposito.py crear`, which replaces everything with a new store.
- **It couldn't be installed**: do the practice with the saved output, which is at the end of the instructions.

## Deleting everything

When you finish, delete the `.venv` folder. The library was in there and nothing stays installed on the system. `trabajo/` is yours: keep it if you want to hold on to your solution.

## Maintenance

`bash probar.sh` installs the library with the same command in a temporary folder, does the practice from start to finish and repeats it with 48.0.1, the oldest version the class accepts. It also tests fifteen copies solved badly or differently. It needs a network connection. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the library and installs nothing. `TRABAJO=/another/folder` changes where `deposito.py` writes.
