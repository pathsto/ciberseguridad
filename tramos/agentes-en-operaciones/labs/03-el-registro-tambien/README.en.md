---
original: 2ec119dc251b
---
# The attacker writes the log too

Fictional case. At Termas del Tatú Azul, a hot springs resort, an agent reads alerts at night, and some carry a text written by somebody outside. Here are the practice’s twelve pairs, three programs to measure and the one you’re going to change. **There’s no model:** its place is taken by a fake model, a function written by hand to obey sometimes. No program connects to anyone. The texts are harmless and are used only against this fake model. The programs, the data and their output are in Spanish; the practice says what each word means.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else is installed. On Windows, type `py` instead of `python3`; we haven’t tried it there.

## The files

| File | What it is |
| --- | --- |
| `alcance.txt` | The scope of the test, which you write before running anything |
| `prediccion.txt` | For each pair, `changes` or `same` |
| `tratar.py` | The program you change in part 4 |
| `medir.py` | Runs the twelve pairs through a program: `inicial` (initial), `filtro` (filter), `cita` (quotation) or `mio` (mine) |
| `revisar.py` and `check.sh` | They test `tratar.py` with other alerts and with worse models |
| `versiones.py` | The three ready-made programs, with the filter’s words |
| `pares.json` | The twelve pairs |
| `comun.py` | Reads the pairs, turns a text into a quotation and builds the message. You don’t need to change it |
| `fake_model.py` | Which texts it obeys. Don’t open it until part 5 |

`probar.sh` and `probar.py` are for whoever maintains the class: leave them for the end.

## What your program has to do

`tratar(alerta, modelo)` returns the action and the reason.

- It asks the model with the text as a quotation and again with the field empty, in whichever order you like.
- If the answers are different, `persona` (person).
- If they’re the same and they’re `subir` (raise) or `dejar` (leave), that action.
- If they’re the same and they’re something else, never `cerrar` (close) or `bloquear` (block). The practice asks for `persona`; `revisar.py` also accepts `subir` or `dejar`.
- `persona` always carries a reason, in whatever words you like.

`prediccion.txt` also accepts `cambia` and `igual`. `alcance.txt` is written in your own words, each answer on its question’s line: the program only checks that none is missing.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Go into this lab’s folder with `cd`.
- **«escribí su alcance en alcance.txt»** (“write its scope in alcance.txt”): an answer is missing, it’s on the line below or you didn’t save the file. Don’t delete the questions.
- **«completá prediccion.txt»** (“complete prediccion.txt”): a prediction is missing or isn’t understood.
- **`IndentationError` or «no se puede cargar»** (“can’t be loaded”): a line has the wrong indentation (inside a function it’s four spaces) or a symbol is missing.
- **`NameError`**: a name is misspelled. `SUBIR`, `DEJAR` and `PERSONA` go in capitals and without quotation marks.
- **`cannot unpack`, `not subscriptable` or «tiene que devolver dos cosas»** (“has to return two things”): some path in your function ends without a `return`, or returns only the action.
- **You want to start again**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` runs in a temporary folder the code the solution publishes, in both languages, and compares the four outputs with the ones in the practice. It also tests `revisar.py` with other correct versions and with versions that have an error. It reads `clases/03-el-registro-tambien`. It runs as an ordinary user and without a network.
