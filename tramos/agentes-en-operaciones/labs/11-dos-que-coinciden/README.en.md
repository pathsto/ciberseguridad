---
original: 6e1f97e7ff36
---
# Two that agree are not two proofs

Fictional case. At Termas del Tatú Azul, a hot springs resort, they saved what several automatic reviewers answered about the same 400 sign-ins to email accounts, already investigated: 200 were a problem and 200 weren’t. You’ll count how many problems get past them at once, look for why and decide which second look is worth it. **There’s no model:** the cases and the decisions are invented and stored in a file. No program connects to anyone.

You need Python 3.9 or later. Nothing else is installed. On Windows, type `py` instead of `python3`; we haven’t tested it there.

## The files

| File | What it is |
| --- | --- |
| `cuentas.py` (counts) | The three functions you complete |
| `revisar.py` and `check.sh` | They test your counts with twelve cases from another invented place |
| `correr.py` | Runs the 400 cases through your counts |
| `casos.csv` (cases) | The 400 cases, with what each reviewer answered. Looking at it early gives away the cause |
| `comun.py` | Reads the cases. You don’t need to change it |

`probar.sh` and `probar.py` are for whoever maintains the class: leave them for the end.

## What the counts have to do

`casos` is a list of dictionaries. `revisores` (reviewers) is a list with one or more names.

- **`dejan_pasar(casos, revisores)`** (let through) returns the ids of the cases with a problem that **all** those reviewers closed.
- **`de_mas(casos, revisores)`** (needless) returns the ids of the cases with no problem that **at least one** escalated.
- **`por_separado(casos, revisores)`** (separately) returns a number: the amount of problems multiplied by the share each reviewer lets through. Don’t round it.

The ids go in any order and with no repeats.

## What `correr.py` shows

| Command | What it shows |
| --- | --- |
| `python3 correr.py en` | `r1`, `r2` and `r3`: alone, in pairs and all three |
| `python3 correr.py en compartidos` | The problems all three let through, with the summary they read |
| `python3 correr.py en compartidos registros` | The same ones, with the original records |
| `python3 correr.py en campos` | Which signs those cases have and which the rest have |
| `python3 correr.py en sumar` | `r1` with each second look |
| `python3 correr.py en r1 regla` | The reviewers you name: `r1`, `r2`, `r3`, `r4`, `registros` (records), `regla` (rule) |

Without `en`, the output is in Spanish.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Use `cd` to enter this lab’s folder.
- **“isn't written yet”** or **“it returned nothing”**: the function has no `return`, or you didn’t save the file.
- **`IndentationError` or “cannot be loaded”**: a line has the wrong indentation. Inside a function it’s four spaces, and four more for each `for` or `if`.
- **`KeyError`**: a name in square brackets doesn’t exist. `caso[revisor]` has no quotation marks.
- **“an id is repeated”**: the `append` ended up inside the `for` over the reviewers.
- **“It doesn't add up”**: the ones it lets through plus the ones it finds don’t give 200. Check `dejan_pasar`.
- **The usage message appears**: a name is misspelled or repeated.
- **You want to start again**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` runs the code the solution publishes in a temporary folder, in both languages, and compares the outputs with those in the practice. It also tests the counts with other correct versions and with versions that have a mistake, and checks that the data meet what the class says. It reads `clases/11-dos-que-coinciden`. It runs as a regular user and with no network.
