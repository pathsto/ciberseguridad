---
original: 98d4cf60af8c
---
# Stored passwords

It checks the `cuentas.py` you write in part 5 of the practice. It uses made-up accounts in the program’s memory: it doesn’t connect to anything, store anything or try anyone’s passwords. No `sudo` is needed.

1. Write your programs in a folder of yours, for example `vitrales07`, with the virtual environment active as the practice explains. Write down which lines you expect to fail.
2. Download this repository: on [its page](https://github.com/pathsto/ciberseguridad), “Code” and then “Download ZIP”. Unzip it inside `vitrales07`.
3. From `vitrales07`, run:

   ```sh
   python ciberseguridad-main/tramos/criptografia/labs/07-contrasenas-guardadas/comprobar.py .
   ```

   The dot at the end is “this folder”: that’s where it looks for `lenta.py` and `cuentas.py`. On macOS and Linux, `sh check.sh` also works, with the folder after it.
4. Each line begins with `bien` (“right”) or `FALLA` (“fails”). It takes less than a minute.

What it expects from `cuentas.py`:

- `alta(tabla, usuario, contrasena, costo)` adds to `tabla` a record with `costo`, `salt` and `resultado`. The last two, in hexadecimal.
- `ingresar(tabla, usuario, contrasena, costo_actual)` returns `True` or `False`, and raises the record’s cost when it should.

A “Todo bien” (“all right”) doesn’t check your predictions or your explanations. Nor does it say the program is ready for a real system.

Maintenance: `sh probar.sh` installs `cryptography` in a temporary environment, runs the published programs on both routes and checks that `check.sh` accepts the solution and rejects eight versions that don’t comply. It needs a connection and has the answers: don’t use it as a reference for the exercise.
