---
original: 310ef44cca39
---
# Two messages with the same nonce

Fictional case. A group looks after falcon nests and its stations send encrypted messages by radio. These programs show what someone listening can read if a nonce repeats with the same key, and how long one chosen at random takes to repeat. Everything stays on your computer: none of them opens connections.

You need Python 3.9.2 or later. `avisos.py` also needs a library, which is installed with a connection. No special permissions or accounts are needed. The files and messages are in Spanish; the practice has a glossary.

## The programs

| File | What it does | Library |
| --- | --- | --- |
| `capturas/` | Four recordings already made, with the key thrown away | No |
| `recuperar.py` | Reads a capture. It's missing a function, which you'll complete in a copy | No |
| `comprobar.py` | Tests your copy with different messages on each run. `check.sh` calls it for you | No |
| `contar.py` | **Demonstration.** Counts messages until a short random nonce repeats | No |
| `avisos.py` | **Insecure demonstration.** Encrypts two messages of yours repeating the nonce | Yes |

`probar.sh` is for whoever maintains the class and solves the practice: don't open it before you finish.

## Install

It's done only once, from this folder. On Linux or a Mac:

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

The last command shows the version: it has to be 48.0.1 or later. If you aren't going to use `avisos.py`, the first one is enough.

## Use it

```sh
mkdir trabajo
cp recuperar.py trabajo/
.venv/bin/python trabajo/recuperar.py capturas/repetido.txt
.venv/bin/python comprobar.py
.venv/bin/python contar.py
.venv/bin/python contar.py 16 1000
.venv/bin/python avisos.py repetido "nothing new today" "the ladder is in the shed"
.venv/bin/python trabajo/recuperar.py
```

On Windows type `.venv\Scripts\python` instead of `.venv/bin/python`. Everything else is the same. `bash check.sh` does the same as `comprobar.py`.

## If something fails

- **`ensurepip is not available`**: on Debian and Ubuntu a package is missing. Install it with `sudo apt install python3-venv`, delete the `.venv` folder and start again. Or carry on without an environment: type `python3` instead of `.venv/bin/python` and skip `avisos.py`.
- **`No matching distribution found`**: there's no ready-made installer for your Python or your system. Look at `python3 --version`: 3.9.2 or later is needed. If it's that or newer, try `.venv/bin/python -m pip install --upgrade pip` and repeat the installation.
- **A connection error**: `pip` downloads the library from the internet. Try another network.
- **`No module named 'cryptography'`**: the library isn't there, or you ran the program with another Python. Use the one in `.venv`.
- **`No encuentro …` or `can't open file`**: the terminal is in another folder, or `recuperar.py` still has to be copied to `trabajo`. Come back to this one with `cd`.
- **`recuperar devuelve None`**: the function hasn't been completed, or it does the calculation and the `return` is missing.
- **A long error after touching `recuperar.py`**: read the last line, which says what happened, and the line number that appears just before it. If you can't find it, copy `recuperar.py` again and start over.
- **It couldn't be installed**: do the practice with the captures, which don't need the library.

## Delete everything

When you finish, delete the `.venv` folder. The library was in there and nothing stays installed on the system. `trabajo/` is yours: keep it if you want to save your solution.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder: first without the library and then with it, installed with the same command as in the class. It repeats the part that uses it with 48.0.1, the oldest version the class accepts. It also tests three different solutions the checker has to accept and four it has to reject. It needs a network. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the library and installs nothing.

The captures were made with `avisos.py` and messages of our own.
