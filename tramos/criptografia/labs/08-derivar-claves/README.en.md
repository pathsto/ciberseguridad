---
original: 5079d625eab8
---
# One secret, several keys

Fictional case. A steam tourist train keeps two encrypted sheets: the passenger one and the boiler one. These programs show what opens if a key leaks, and what happens when the secret is a PIN. Everything stays on your computer: none of them opens connections or reads other files.

You need Python 3.9.2 or later and a connection to install a library. No special permissions or accounts are needed.

## The programs

| File | What it does |
| --- | --- |
| `caso.py` | The first case in appendix A of RFC 5869, with the values blank. You fill it in, in a copy. |
| `tren.py` | Encrypts the two sheets and tests what someone who took a single thing can open. It's the one you'll fix, in a copy. |
| `pin.py` | **Insecure demonstration.** It gets a key from a PIN that it draws itself, and finds it. |
| `comprobar.py` | Tests your copy of `tren.py` with different secrets on each run. `check.sh` calls it for you. |

`probar.sh` and `mantenimiento.py` are for whoever maintains the class and they solve the practice: don't open them before you finish.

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
cp caso.py tren.py trabajo/
.venv/bin/python trabajo/caso.py
.venv/bin/python trabajo/tren.py
.venv/bin/python trabajo/tren.py filtrar caldera
.venv/bin/python pin.py
.venv/bin/python comprobar.py
```

On Windows type `.venv\Scripts\python` instead of `.venv/bin/python`, and copy the files one at a time: `cp caso.py trabajo/` and `cp tren.py trabajo/`. The rest is the same. `bash check.sh` does the same as the last command.

## If something fails

- **`ensurepip is not available`**: on Debian and Ubuntu a package is missing. Install it with `sudo apt install python3-venv`, delete the `.venv` folder and start again.
- **`No matching distribution found`**: there's no ready-made installer for your Python or your system. Look at `python3 --version`: you need 3.9.2 or later. If it's that or newer, try `.venv/bin/python -m pip install --upgrade pip` and repeat the installation.
- **A connection error**: `pip` downloads the library from the internet. Try another network.
- **`No module named 'cryptography'`**: you ran the program with another Python. Use the one in `.venv`.
- **`can't open file` or `No such file or directory`**: the terminal is in another folder. Go back to this one with `cd`.
- **`Faltan datos` or `ValueError` in `caso.py`**: something is still blank, or a `0x` or a parenthesis from the RFC was left in.
- **`TypeError` in `tren.py`**: the info has to be in bytes. Check whether `.encode()` is missing.
- **A long error after touching `tren.py`**: read the last line, which says what happened, and the line number that appears just before it. If you can't find it, copy `tren.py` again and start over.
- **It couldn't be installed**: do the practice with the saved output, which is at the end of the instructions.

## Deleting everything

When you finish, delete the `.venv` folder. The library was in there and nothing stays installed on the system. `trabajo/` is yours: keep it if you want to hold on to your solution.

## Maintenance

`bash probar.sh` installs the library with the same command in a temporary folder, does the practice from start to finish and repeats it with 48.0.1, the oldest version the class accepts. It also tests fourteen copies solved badly or differently. It needs a network connection. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the library and installs nothing.
