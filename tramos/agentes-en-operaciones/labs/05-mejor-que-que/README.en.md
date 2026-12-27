---
original: 683bc8271f7a
---
# Better than what: four ways of handling the same alerts

Fictional case. At Termas del Tatú Azul, a hot springs resort, they saved what was decided on the same alerts with four ways of working. Here are the data and the counts to complete. **There’s no model:** the decisions, the minutes and the prices are invented and saved in files. No program connects to anyone. The programs, the data and their output are in Spanish; the practice says what each word means.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else is installed. On Windows, type `py` instead of `python3`; we haven’t tried it there.

## The files

| File | What it is |
| --- | --- |
| `criterio.txt` | Your criterion. It’s completed before counting |
| `cuentas.py` | The program you complete, in three places |
| `reparto.txt` | Who decides each type of alert, after the first batch |
| `revisar.py` and `check.sh` | They test your counts with ten alerts from another invented place |
| `correr.py` | Runs a batch through your counts |
| `tanda-1.csv`, `tanda-2.csv` | 200 alerts each, with what was decided. Don’t open them until the practice asks you to |
| `costos.json` | The minutes and the credits of each way, by type of alert |
| `comun.py` | Reads the data, your criterion and your split. No need to change it |

`correr.py` creates `criterio-usado.txt`, with the criterion of the first count. If you change `criterio.txt` afterwards, it reminds you.

`probar.sh` and `probar.py` are for whoever maintains the class: leave them for the end.

## What the counts have to do

- **`contar(alertas, forma)`** returns three numbers, in this order: right, missed and needless. Right is escalating an alert with a problem or closing one without. Missed is a problem that was closed. Needless, an alert without a problem that was escalated.
- **`distintas(alertas, una, otra)`** returns the ids of the alerts on which those two ways decided differently, in any order and without repeating.
- **`costo(alertas, forma, costos)`** returns the total credits: for each alert, its minutes times the price of a minute, plus what the model charges. A needlessly escalated alert adds `minutos_de_mas`. Problems, found or missed, add nothing extra.

## What you can write in the text files

- **`criterio.txt`:** in `perdidos` (missed) and `de más` (needless), a whole number from 0. In `ninguno de` (none from), one or more types separated by commas: `sign-in`, `email`, `program`, `download`; or `all`. The Spanish words work too, singular or plural: `ingreso`, `correo`, `programa`, `descarga`, `todos`.
- **`reparto.txt`:** `agent`, `person` or `more cases` for each type. `agente`, `persona` and `más casos` work too. `more cases` counts as `person`: while you gather them, the agent doesn’t decide.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Use `cd` to go into this lab’s.
- **«Antes de contar, completá criterio.txt»** (complete criterio.txt before counting) or **«completá reparto.txt»**: a line is missing, isn’t understood or you didn’t save the file.
- **`IndentationError` or «no se puede cargar»** (can’t be loaded): a line has the wrong indentation. Inside a function it’s four spaces; inside a `for`, eight.
- **`KeyError`**: a name between square brackets doesn’t exist. Check the quotes, and that `forma` goes without them.
- **«tiene que devolver tres números»** (it has to return three numbers): the `return` takes all three, separated by commas.
- **«No cierra»** (it doesn’t balance): missed plus found doesn’t give the number of problems. Review what counts as missed.
- **You want to start again**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` runs, in a temporary folder, the code published in the solution, in both languages, and compares its outputs with those in the practice. It also tests the counts with other correct versions and with versions that have a mistake, and the text files written in several ways. It reads `clases/05-mejor-que-que`. It runs as a regular user and without a network.
