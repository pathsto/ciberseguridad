---
original: 15454d7d84fe
---
# Three accounts to book the kiln

**Help allowed: documentation** in parts 1 to 4: the class texts, the [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) and the [hashlib documentation](https://docs.python.org/3/library/hashlib.html). It’s for looking up how something is used, not for being given the finished program. In parts 5 and 6, **no help**. Everything is free and needs no account.

The accounts and passwords are made up. **Don’t put in one of yours or try anyone else’s**: no step needs it.

**Before checking,** write down what you expect to see. **Afterwards,** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

The essential part of the practice is parts 2 to 6, and adds up to 160 minutes. Part 1 is **optional** and adds 25. You can do the rest of the class in full without it. You can stop at the end of any of them and go on another day with what you kept under “To pick up again”.

## 1. Optional: what the guide says (25 min)

**This part is optional.** If you skip it, you don’t compare the class’s values with the ones the guide has today. The ones you need are in the second reading and in part 6: go to part 2.

In the [OWASP password guide](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), read “Salting”, “Using Work Factors” (with “Upgrading the Work Factor”) and “Argon2id”. Answer in your own words and copy the short sentence you rely on:

1. What does the salt help against? Look for three things.
2. Why isn’t the highest cost the machine can take a good idea? What general rule does it give for the time?
3. Of the five Argon2id combinations, which has the least memory? What does it ask for in exchange?
4. When is it recalculated with the new cost? What happens with someone who doesn’t sign in again?
5. Compare the guide’s values with the ones in reading 2. If they changed, write down the new ones and the date. Do the practice with the class’s values anyway, so that the control in part 2 matches.

If the page doesn’t open, answer with the readings and write down that you didn’t check them against it.

**To pick up again:** keep the five answers.

## 2. Measure on your machine (35 min)

**Prepare the folder.** You’re going to type commands in a **terminal**: the Terminal application on macOS and Linux, or “Command Prompt” on Windows. Each line is a command: type it and press Enter. You need Python 3.10 or later; `python3 --version` (on Windows, `py --version`) tells you which one you have. If there’s none, or it’s older, download it for free from [python.org](https://www.python.org/downloads/).

On macOS or Linux:

```sh
mkdir vitrales07
cd vitrales07
python3 -m venv entorno
source entorno/bin/activate
```

On Windows:

```bat
mkdir vitrales07
cd vitrales07
py -m venv entorno
entorno\Scripts\activate.bat
```

The first two create a folder and go into it. The third creates a **virtual environment**: a copy of Python just for this folder, so that what you install doesn’t mix with the rest of your machine. The fourth activates it: the line now begins with `(entorno)`, and from there the command is `python` on any system. If you close the terminal, go back to the folder with `cd` and repeat only the fourth.

**Choose a route.** Either works for the whole practice.

- **Route A, Argon2id.** It installs the `cryptography` library, once and with a connection:

  ```sh
  python -m pip install --only-binary=:all: "cryptography>=48.0.1"
  ```

- **Route B, scrypt.** It installs nothing. Check that your Python has it with `python -c "import hashlib; print(hashlib.scrypt)"`. If it answers with an `AttributeError`, it doesn’t, as happens with the 3.9 that comes with macOS: use route A with a newer Python.

**Write the programs.** Use a text editor, such as Notepad, or TextEdit after choosing “Make Plain Text”. Save each one in `vitrales07`, with the name shown on its first line. You can copy these. The names and messages are in Spanish: `lenta` is “slow”, `costo viejo` and `costo guía` are the old cost and the guide’s, `calcular` is “calculate”, `contrasena` is “password”, and `memoria`, `pasadas` and `carriles` are memory, passes and lanes. First `lenta.py`, **only the one for your route**:

```python
# lenta.py, ruta A
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id

FUNCION = "argon2id"
COSTO_VIEJO = {"memoria": 9216, "pasadas": 2, "carriles": 1}
COSTO_GUIA = {"memoria": 19456, "pasadas": 2, "carriles": 1}


def calcular(contrasena, salt, costo):
    funcion = Argon2id(salt=salt, length=32, memory_cost=costo["memoria"],
                       iterations=costo["pasadas"], lanes=costo["carriles"])
    return funcion.derive(contrasena.encode())
```

```python
# lenta.py, ruta B
import hashlib

FUNCION = "scrypt"
COSTO_VIEJO = {"n": 2**14, "r": 8, "p": 1}
COSTO_GUIA = {"n": 2**17, "r": 8, "p": 1}


def calcular(contrasena, salt, costo):
    return hashlib.scrypt(contrasena.encode(), salt=salt, dklen=32,
                          n=costo["n"], r=costo["r"], p=costo["p"],
                          maxmem=256 * 1024 * 1024)
```

In scrypt, `n` and `r` decide the memory: 16 MiB in the old cost and 128 MiB in the guide’s. `maxmem` is the permission to use it; without it, Python stops with `memory limit exceeded`.

Then `medir.py` (“measure”), the same for both routes. `por segundo` is “per second”:

```python
# medir.py
import hashlib
import secrets
import time

from lenta import COSTO_GUIA, FUNCION, calcular

print("control:", calcular("prueba", bytes(16), COSTO_GUIA).hex()[:16])
salt = secrets.token_bytes(16)

inicio = time.perf_counter()
for i in range(1000000):
    hashlib.sha256(salt + str(i).encode()).digest()
tardo = time.perf_counter() - inicio
print("sha256:", round(1000000 / tardo), "por segundo")

inicio = time.perf_counter()
for i in range(50):
    calcular(str(i), salt, COSTO_GUIA)
tardo = time.perf_counter() - inicio
print(FUNCION + ":", round(50 / tardo, 1), "por segundo")
```

What you may not have seen:

- `import` brings in something already written: from Python (`hashlib`), from an installed library or from **another file of yours** (`from lenta import calcular`).
- These functions work with **bytes**, numbers from 0 to 255, not with text. `.encode()` turns a text into bytes. `.hex()` shows bytes as letters and digits, two per byte, and `[:16]` keeps the first 16.
- `secrets.token_bytes(16)` gives 16 random bytes. `bytes(16)` gives 16 zeros: it’s only for the control.
- `time.perf_counter()` is a stopwatch: you look at it before and after, and subtract.

The program calculates the hashes of `0`, `1`, `2`… It doesn’t compare them with any account.

**Measure.**

1. **Prediction.** Write down how many calculations per second you expect from each function and how many times faster one will be.
2. Run `python medir.py` three times and copy the outputs. It can take a few seconds each time.
3. Look at the control: it has to say `32ca1f2411258461` on route A or `6751890f9a82faac` on route B. It’s the known result of a fixed case. If it doesn’t match, check `lenta.py` before going on.
4. Did the three runs give the same? What can change between one and another?
5. How long does **one** slow calculation take on your machine? Does it meet the general rule in the second reading?

**If something fails, don’t go on to the next step.** Write down the command and the message.

- `ModuleNotFoundError: No module named 'cryptography'`: the environment isn’t active or the installation is missing. See whether the line begins with `(entorno)`.
- `No module named 'lenta'`: `lenta.py` isn’t in the same folder or has another name, such as `lenta.py.txt`.
- `python3 -m venv` fails on Debian or Ubuntu because a package is missing: go on with route B, without the environment, and type `python3` where it says `python`.
- `pip` can’t find an installer for your system: go on with route B.
- **If you can’t run Python,** write the programs and the predictions anyway, and use the saved outputs in the solution. Write “read”, not “run”.

**To pick up again:** keep the three outputs, the route and the name of your folder.

## 3. How long the list takes (20 min)

From your three runs, take each function’s middle value: neither the highest nor the lowest. With a calculator, complete the table. The seconds come from dividing calculations by speed; the hours, from dividing the seconds by 3,600.

| Task | How many calculations | SHA-256 | Your slow function |
| --- | --- | --- | --- |
| Ten million candidates against one account | … | … | … |
| The same list against three accounts, each with its own salt | … | … | … |
| The same list against three accounts without a salt | … | … | … |
| A password in position 500 of the list, against one account | … | … | … |

Then answer:

1. Which row changes because of the salt? Which column changes because of the slow function?
2. What would you tell someone whose password is in position 500?
3. Someone reads your table and writes: “whoever takes our table is going to need this long”. Correct the sentence.

**To pick up again:** keep the table and the three answers.

## 4. Sign-up and sign-in (45 min)

The table is a dictionary: the key is the name of the account and the value, another dictionary with the record. `for usuario in tabla` goes through the keys, one per turn. In this program, `tabla` is “table”, `usuario` is “user”, `registro` is “record”, `resultado` is “result”, `mostrar` is “show”, `alta` is “sign-up” and `ingresar`, “sign in”. This is `cuentas.py` (“accounts”), to complete:

```python
# cuentas.py, para completar
import hmac
import secrets

from lenta import FUNCION, calcular


def mostrar(tabla):
    for usuario in tabla:
        registro = tabla[usuario]
        print(usuario, registro["costo"], registro["salt"][:8], registro["resultado"][:8])


def alta(tabla, usuario, contrasena, costo):
    salt = ____
    resultado = calcular(____, ____, ____)
    tabla[usuario] = {"funcion": FUNCION, "costo": ____,
                      "salt": salt.hex(), "resultado": resultado.hex()}


def ingresar(tabla, usuario, contrasena, costo_actual):
    # Si la cuenta no está en la tabla, devolver False.
    # Buscar el registro. bytes.fromhex(...) convierte el salt guardado en bytes.
    # Calcular con lo que se escribió, y con el salt y el costo del registro.
    # Comparar con hmac.compare_digest(uno, otro), que da True o False. Devolver eso.
    # costo_actual todavía no se usa: es para la parte 5.
```

The comments in `ingresar` say:

- If the account isn’t in the table, return `False`.
- Look up the record. `bytes.fromhex(...)` turns the stored salt into bytes.
- Calculate with what was typed, and with the record’s salt and cost.
- Compare with `hmac.compare_digest(one, other)`, which gives `True` or `False`. Return that.
- `costo_actual` (“current cost”) isn’t used yet: it’s for part 5.

`hmac.compare_digest` compares like `==`, but without the time it takes giving hints about where the two values differ. It’s always used for checking a secret.

And this is `taller.py` (“workshop”), to copy. Its messages say “the correct one”, “a wrong one”, “tobias’s” and “no account”:

```python
# taller.py
from cuentas import alta, ingresar, mostrar
from lenta import COSTO_VIEJO

tabla = {}
alta(tabla, "irma", "vidrio azul 24", COSTO_VIEJO)
alta(tabla, "tobias", "plomo y soldadura", COSTO_VIEJO)
alta(tabla, "lena", "vidrio azul 24", COSTO_VIEJO)
mostrar(tabla)
print("irma, la correcta:", ingresar(tabla, "irma", "vidrio azul 24", COSTO_VIEJO))
print("irma, una errada:", ingresar(tabla, "irma", "vidrio rojo 24", COSTO_VIEJO))
print("irma, la de tobias:", ingresar(tabla, "irma", "plomo y soldadura", COSTO_VIEJO))
print("sin cuenta:", ingresar(tabla, "olga", "vidrio azul 24", COSTO_VIEJO))
```

1. Write `cuentas.py`: fill in the `____` in `alta` and write `ingresar` following the comments.
2. Copy `taller.py`.
3. **Prediction.** Which columns will be the same between `irma` and `lena`? What will each of the four sign-ins say? What changes if you run it again?
4. Run `python taller.py` twice and compare.
5. **A test that has to go wrong.** In `alta`, change the salt line to `salt = bytes(16)`. Write down what you expect and run it again. Do the sign-ins still come out right? What was lost? Put the random salt back.
6. With what you saw in step 5, correct this sentence: “the sign-ins work, so the passwords are stored properly”.

**To pick up again:** keep `cuentas.py`, the outputs and the corrected sentence.

## 5. No help: raise the cost (30 min)

The workshop started with `COSTO_VIEJO` and moves to `COSTO_GUIA`. Change `ingresar` so that it raises the cost of an old record without asking the person for anything. `alta` doesn’t change. This is `subir.py` (“raise”), to copy. `otra vez` is “again”:

```python
# subir.py
from cuentas import alta, ingresar, mostrar
from lenta import COSTO_GUIA, COSTO_VIEJO

tabla = {}
alta(tabla, "irma", "vidrio azul 24", COSTO_VIEJO)
alta(tabla, "tobias", "plomo y soldadura", COSTO_VIEJO)
alta(tabla, "lena", "vidrio azul 24", COSTO_VIEJO)
mostrar(tabla)
print("irma, una errada:", ingresar(tabla, "irma", "vidrio rojo 24", COSTO_GUIA))
mostrar(tabla)
print("irma, la correcta:", ingresar(tabla, "irma", "vidrio azul 24", COSTO_GUIA))
mostrar(tabla)
print("irma, otra vez la correcta:", ingresar(tabla, "irma", "vidrio azul 24", COSTO_GUIA))
print("irma, otra vez una errada:", ingresar(tabla, "irma", "vidrio rojo 24", COSTO_GUIA))
mostrar(tabla)
```

1. Copy `subir.py` and read it without running it.
2. **Prediction.** The table is shown four times. For each one, write down what changes compared with the previous one: in which account and in which data.
3. Write the change, run `python subir.py` and compare.
4. Run the checker. On the [repository’s page](https://github.com/pathsto/ciberseguridad), choose “Code” and “Download ZIP”, and unzip it inside `vitrales07`. Then:

   ```sh
   python ciberseguridad-main/tramos/criptografia/labs/07-contrasenas-guardadas/comprobar.py .
   ```

   It says `bien` (“right”) or `FALLA` (“fails”) on each line. What follows says which part it checks: `alta` is the sign-up, `ingreso` the sign-in and `subir` raising the cost; `la correcta` is the right password and `una errada`, a wrong one. If you can’t download it, `subir.py` gives you the main part: see that the wrong one changes nothing and the correct one changes a single account.
5. What happens to the record of `tobias`, who didn’t come back? Choose one of the two ways out in reading 3 and write what he’s going to notice.

**To pick up again:** keep `cuentas.py`, the output of `subir.py` and the checker’s.

## 6. No help: the watchmaker’s table (30 min)

On paper. Fictional case, with made-up values. A watchmaker’s shop keeps accounts so its customers can follow each repair. Where two beginnings match, so do the complete values. All the costs use one lane.

| Account | Function and cost | Salt | Result | Last sign-in |
| --- | --- | --- | --- | --- |
| abril | sha256 | `5e1c…` | `90ab…` | yesterday |
| bruno | argon2id, 19456 KiB, 2 passes | `77d0…` | `c41f…` | yesterday |
| carla | argon2id, 19456 KiB, 2 passes | `77d0…` | `c41f…` | a month ago |
| dario | argon2id, 9216 KiB, 2 passes | `0b93…` | `2e68…` | two years ago |
| elsa | argon2id, 47104 KiB, 1 pass | `e2a7…` | `71b5…` | yesterday |

On the shop’s machine, 2,000,000 SHA-256 per second were measured, and 50 of Argon2id with 19456 KiB and 2 passes.

On December 23, 2026, the OWASP guide gave these Argon2id minimums as equivalent, with one lane: 47104 KiB and 1 pass; 19456 and 2; 12288 and 3; 9216 and 4; 7168 and 5.

Hand in:

1. For each account: whether it’s stored properly, which piece of data in the row decides it, and what you’d do and when.
2. How long a list of ten million would take, on that machine, against `abril`. And against `bruno` and `carla` together.
3. **The news.** On 10 May the program was corrected, and that day `abril` signed in and their record moved to Argon2id with a new salt. On 3 June a copy of the table **from 1 May** turns up in a public folder. The owner notes: “abril’s case is already solved”. Write an assessment of that note, whom you’d ask to do something, in what order and why.
4. What you can’t know with this data.

**To pick up again:** keep your assessment before opening the solution.
