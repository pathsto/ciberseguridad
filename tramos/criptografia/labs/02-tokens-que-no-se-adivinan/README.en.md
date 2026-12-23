---
original: 04edd1324b1c
---
# Searching for your own token

Short Python programs that make a token in three ways and look for the seed it came from. They open no connections, use no accounts and need no administrator permissions. You make every token yourself, and none of them opens anything.

You need Python 3.8 or newer, with no libraries to install. On Windows the command may be `py` instead of `python3`.

From the root of your copy of the path:

```sh
cd tramos/criptografia/labs/02-tokens-que-no-se-adivinan
python3 --version
python3 preparar.py
```

`preparar.py` creates `trabajo/busqueda.py`, the only file you’ll change. It has two functions to complete.

| File | What it’s for |
| --- | --- |
| `fabrica.py` | The two ways to make a token: with a seed (insecure, only for the demonstration) and with `secrets` |
| `generar.py` | `python3 generar.py segundos`, `milisegundos` or `secrets`. Shows a token and an approximate time |
| `buscar.py` | `python3 buscar.py segundos TOKEN DESDE HASTA`, or `milisegundos`. Uses your function. `DESDE` (from) and `HASTA` (to) are always in seconds |
| `comprobar.py` | `python3 comprobar.py`. Tests your two functions with cases that change every time |

The programs keep their Spanish names and messages: `fabrica` (factory), `generar` (generate), `buscar` (search), `comprobar` (check), `trabajo` (work), `segundos` (seconds), `milisegundos` (milliseconds), `semilla` (seed), `intentos` (attempts), `hora aproximada` (approximate time), `Apareció con la semilla … en el intento …` (it turned up with seed … on attempt …), `No apareció` (it did not turn up), `Tardó` (it took).

`comprobar.py` answers:

- **`bien`** (fine) on all seven lines: both functions do what’s asked. It exits with 0.
- **`MAL`** (wrong): it says what was expected. It exits with 1. Until you complete `bits`, its three lines say `MAL`.
- **“Falta trabajo/busqueda.py”** (missing): run `python3 preparar.py`. It exits with 2.

After `MAL` you may see:

- `Tiene que devolver la semilla y los intentos, en ese orden, apenas la encuentra`: it has to return the seed and the attempts, in that order, as soon as it finds it.
- `Tiene que probar todas las semillas y devolver None y cuántas probó`: it has to try every seed and return None and how many it tried.
- `Contá primero cuántos códigos distintos hay y después pasalo a bits`: first count how many different codes there are, then turn that into bits.
- `Python se detuvo con …`: Python stopped with that error.

## If something fails

- **`No such file or directory` or `No module named 'fabrica'`:** the terminal is in another folder. Go back to the lab’s folder with `cd`.
- **`IndentationError` or `TabError`:** a line has too many or too few spaces, or you used the Tab key. Type spaces. The `if` lines up with the line `intentos = intentos + 1`, and the `return` goes four spaces further in.
- **`NameError`:** a name is misspelled. The message says which one and on what line.
- **`<desde> y <hasta> tienen que ser números enteros`** (they have to be whole numbers): write them with no points or commas: `1798047000`.
- **`No apareció` with a `segundos` token:** check that `python3 comprobar.py` says `bien` for `buscar` and that `desde` and `hasta` come from that token’s approximate time.
- **It takes too long:** Ctrl-C stops it. With `milisegundos`, a thousand seeds are tried for each second of the window: use only half an hour.

To start again, rename `trabajo/busqueda.py` and run `preparar.py` once more.

## Maintenance

`preparar.sh` and `check.sh` do the same as `preparar.py` and `comprobar.py`. `bash probar.sh` solves the practice in a temporary folder, makes and searches for tokens of all three kinds, and checks that the outputs saved in the practice are reproduced by the installed version of Python. It doesn’t touch `trabajo/`.
