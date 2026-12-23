---
original: 83c6de8bef7e
---
# A program that passes its test and doesn't protect

Fictional case. A workshop that casts bells received a program that keeps encrypted backups of its notebook. It comes with one test, which passes, and five flaws of use. Here you write the missing tests and then fix it. Everything stays on your computer: none of the programs opens connections.

**`entrega/copias.py` has flaws on purpose. Don't use it to protect anything.**

You need Python 3.9.2 or later and a connection to install a library. No special permissions or accounts are needed.

## The programs

| File | What it does |
| --- | --- |
| `entrega/copias.py` | The program with flaws. You fix it in your copy, `trabajo/copias.py`. |
| `entrega/pruebas.py` | The only test it comes with. Yours go in `trabajo/pruebas.py`. |
| `entrega/cuaderno.txt` | The made-up notebook. |
| `cambiar_byte.py` | Changes one bit of a backup, without using the key. |
| `crear_clave.py` | Creates `trabajo/clave.txt` with a new key. It doesn't overwrite one that already exists. |
| `publicados.py` | Runs the 81 Wycheproof cases through your program. |
| `comprobar.py` | Tests your tests and your program. `check.sh` calls it for you. |
| `wycheproof/` | The published cases, their license and where they come from. |

`probar.sh` and `mantenimiento.py` are for whoever maintains the class and they solve the practice: don't open them before you finish.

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
.venv/bin/python trabajo/pruebas.py
.venv/bin/python trabajo/copias.py guardar 2026-11-03
.venv/bin/python cambiar_byte.py trabajo/copia-2026-11-03.json
.venv/bin/python trabajo/copias.py restaurar 2026-11-03
.venv/bin/python publicados.py
.venv/bin/python comprobar.py pruebas
.venv/bin/python comprobar.py
```

On Windows type `.venv\Scripts\python` instead of `.venv/bin/python`. The rest is the same. `bash check.sh` does the same as the last command.

With the unfixed program, `restaurar` leaves `trabajo/cuaderno.txt` empty if the backup was altered. It's part of the demonstration: you get it back with `cp entrega/cuaderno.txt trabajo/`.

## What the checker looks at

- **Your tests:** they have to pass with a program without the five flaws, and at least one has to fail with each program in which it left a single one. The `dato` lines are for information and don't count as errors.
- **Your program:** it uses the functions by name, so don't change what they're called, what they receive or the backup's `nonce`, `cifrado` and `salt` fields. `abrir` has to end in an error if something doesn't match, and `leer_clave` has to read `clave.txt`, next to the program.

It works on copies in a temporary folder: it doesn't touch your files or your key.

These are its messages:

| In the checker | Meaning |
| --- | --- |
| `tus pruebas pasan con un programa sin las cinco fallas` | your tests pass with a program without the five flaws |
| `tus pruebas notan…` | your tests notice… |
| `Le puse solo esa falla a un programa bueno y tus pruebas pasan igual` | I put only that flaw into a good program and your tests pass just the same |
| `Primero, tus pruebas tienen que pasar con el programa bueno` | first, your tests have to pass with the good program |
| `cada copia intacta abre` | each intact backup opens |
| `cada cifrado usa un nonce nuevo` | each encryption uses a new nonce |
| `abrir corta con un error si algo no coincide` | `abrir` stops with an error if something doesn't match |
| `restaurar trae de vuelta una copia sana` | `restaurar` brings back a healthy backup |
| `restaurar no toca el cuaderno si la copia fue alterada` | `restaurar` doesn't touch the notebook if the backup was altered |
| `el código no sale de random` | the code doesn't come from `random` |
| `la frase pasa por una función lenta con salt` | the phrase goes through a slow function with a salt |
| `la clave sale de clave.txt y no está en el código` | the key comes from `clave.txt` and isn't in the code |
| `rechaza los 81 casos de Wycheproof y abre sus controles` | rejects the 81 Wycheproof cases and opens their controls |

## If something fails

- **`ensurepip is not available`**: on Debian and Ubuntu a package is missing. Install it with `sudo apt install python3-venv`, delete the `.venv` folder and start again.
- **`No matching distribution found`**: there's no ready-made installer for your Python or your system. Look at `python3 --version`: you need 3.9.2 or later. If it's that or newer, try `.venv/bin/python -m pip install --upgrade pip` and repeat the installation.
- **A connection error**: `pip` downloads the library from the internet. Try another network.
- **`No module named 'cryptography'`**: you ran the program with another Python. Use the one in `.venv`.
- **`can't open file` or `No such file or directory`**: the terminal is in another folder. Go back to this one with `cd`.
- **`KeyError: 'salt'`**: that backup with a phrase was made before the fix, or storing the salt in the backup is missing.
- **`InvalidTag` with a backup nobody touched**: it was made with another key. It happens with the old backups after changing it.
- **A long error after touching a file**: read the last line, which says what happened, and the line number that appears just before it. If you can't find it, copy that file again from `entrega/` and start over.
- **It couldn't be installed**: do the practice with the saved output, which is at the end of the instructions.

## Deleting everything

When you finish, delete the `.venv` folder. The library was in there and nothing stays installed on the system. `trabajo/` is yours: keep it if you want to hold on to your solution.

## Maintenance

`bash probar.sh` installs the library with the same command in a temporary folder, does the practice from start to finish and repeats it with 48.0.1, the oldest version the class accepts. It also tests programs and tests solved badly or differently. It needs a network connection. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the library and installs nothing.
