---
original: ff59fe0aeb47
---
# When to go back to doing it by hand

Fictional case. At Termas del Tatú Azul, a hot springs resort, an agent summarizes each alert and gives it a priority. Each week 40 are drawn at random, and a person resolves them without seeing what it answered. You’ll write the thresholds that take work away from the agent, open eight weeks one at a time and decide on each one. **There’s no model:** a program makes the decisions up, always the same ones. No program connects to anyone.

You need Python 3.9 or later. Nothing else is installed. On Windows, type `py` instead of `python3`; we haven’t tested it there.

## The files

| File | What it is |
| --- | --- |
| `umbrales.py` (thresholds) | Your thresholds and the function you complete |
| `revisar.py` and `check.sh` | They test your function with numbers from another invented place |
| `correr.py` | Opens the weeks one at a time and applies your thresholds |
| `comun.py` | Builds the weeks. Reading it early tells you what happened |

`probar.sh` and `probar.py` are for whoever maintains the class: leave them for the end.

## What goes in `umbrales.py`

The numbers count different alerts among the 40 of a week. Each task has its own, whole numbers. `prioridad` is the priority and `resumen`, the summary:

- **`quitar`** (take away): from how many it goes from “alone” to “proposes”. From 1 to 40.
- **`dejar`** (leave): from how many it goes to “by hand”. The same as `quitar` or more.
- **`volver_hasta`** (return, up to): up to how many a week, to go up one step. Fewer than `quitar`: otherwise it would return with the same number that made it drop.
- **`volver_semanas`** (return, weeks): for how many weeks in a row. 1 or more.

**`siguiente(nivel, distintas, umbral)`** (next level, different ones, threshold) returns `SOLO` (alone), `PROPONE` (proposes) or `A_MANO` (by hand):

1. if the last one reaches `dejar`, `A_MANO`;
2. if it’s at `SOLO` and the last one reaches `quitar`, `PROPONE`;
3. if it’s at `PROPONE` or `A_MANO` and the last `volver_semanas` are all up to `volver_hasta`, it goes up **one** step;
4. if not, the same level.

`distintas` brings only the weeks at the current level. If there are fewer than `volver_semanas`, it doesn’t go up.

## What `correr.py` shows

| Command | What it shows |
| --- | --- |
| `python3 correr.py en semana 1` | That week’s count, from 1 to 8 |
| `python3 correr.py en cambios 5` | The change log, up to the close of that week |
| `python3 correr.py en contar 2026-10-05T00:00 2026-10-12T00:00` | How many decisions there were from one moment and before another |
| `python3 correr.py en reglas` | Your thresholds on the eight weeks. It gives away what happens in all of them |
| `python3 correr.py en tranquilas` | Your thresholds on another eight, where nothing happened |

Without `en`, it comes out in Spanish.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Use `cd` to enter this lab’s.
- **“siguiente isn’t written yet”** or **“it returned nothing”**: some path through the function ends without a `return`, or you didn’t save the file.
- **`IndentationError` or “cannot be loaded”**: a line has the wrong indentation or a comma is missing between two thresholds.
- **`KeyError`**: the name in brackets doesn’t exist. They go in quotes: `umbral["dejar"]`.
- **“it has to be…”**: a threshold doesn’t meet what’s above, or was left at zero.
- **“a single good week isn’t enough” fails**: check that there are enough weeks before looking at whether they’re good.
- **The usage text appears**: a command is mistyped. Dates go like `2026-11-03T10:00`.
- **You want to start again**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` runs in a temporary folder the file the solution publishes, in both languages, and compares the outputs with those in the practice and the solution. It also tests the rule with other correct versions and with versions that have a mistake, and checks that the data meet what the class says. It reads `clases/13-volver-a-mano`. It runs as an ordinary user and with no network.
