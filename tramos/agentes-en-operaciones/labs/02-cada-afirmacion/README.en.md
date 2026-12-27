---
original: 86b97a40fd64
---
# Every claim, with its evidence

Fictional case. At Termas del Tatú Azul, a hot springs resort, there were odd sign-ins with the `lavadero` (laundry) account, and an agent answered what happened with fourteen claims. Here is the verifier to complete, with the data to test it. **There’s no model:** its place is taken by a fake model, a function with answers written in advance. No program connects to anyone. The address 203.0.113.24 is from a range reserved for examples. The programs, the data and their output are in Spanish; the practice says what each word means.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else is installed. On Windows, type `py` instead of `python3`; we haven’t tried it there.

## The files

| File | What it is |
| --- | --- |
| `verificador.py` | The program you complete, in four places |
| `prediccion.txt` | What you expect for each of the fourteen |
| `mias.json` | Your own claims, for part 5 |
| `revisar.py` and `check.sh` | They test your verifier with claims from another invented place, valid and invalid |
| `correr.py` | Runs the fourteen through your verifier. With `mias.json`, it runs yours |
| `fake_model.py` | The fourteen answers written in advance |
| `eventos.json`, `respuestas.json`, `fuentes.json` | The records, what the tools answered and the complete stretches of each source |
| `comun.py` | Reads the data, repeats a query and checks the form. You don’t need to change it |

`probar.sh` and `probar.py` are for whoever maintains the class: leave them for the end.

## What the verifier has to do

- **Fact (`hecho`):** `comprobada` (checked) if what’s cited exists, has that field and its value is equal. If not, `rechazada` (rejected).
- **Absence (`ausencia`):** `comprobada` if the query gives zero and, on every machine, one complete stretch covers the whole period. `desde` (from) is part of the period and `hasta` (until) isn’t. If not, `rechazada`.
- **Inference (`deduccion`):** always `para revisar` (for review).
- Every rejection carries a reason, in whatever words you like.
- The text of a fact carries the citation, the field and the saved value, and doesn’t change with what the agent wrote. The rest is up to you.

`prediccion.txt` also accepts `checked`, `rejected` and `for review`.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Go into this lab’s folder with `cd`.
- **«Antes de correr, completá prediccion.txt»** (“Before running, complete prediccion.txt”): a prediction is missing, isn’t understood or you didn’t save the file.
- **`IndentationError` or «no se puede cargar»** (“can’t be loaded”): a line has the wrong indentation (inside a function it’s four spaces) or, in a text that starts with `f"`, double quotes are repeated inside the braces.
- **`KeyError`**: the program asked for a field that record doesn’t have. Ask first with `in`.
- **`cannot unpack` or «tiene que devolver dos cosas»** (“has to return two things”): some path in your function ends without a `return`, or returns only the state.
- **«no es un JSON válido»** (“isn’t valid JSON”): in `mias.json` a comma is usually missing between two claims, or there’s one too many after the last.
- **You want to start again**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` runs in a temporary folder the code the solution publishes, in both languages, and compares its output with the one in the practice. It also tests the verifier with other correct versions and with versions that have an error. It reads `clases/02-cada-afirmacion`. It runs as an ordinary user and without a network.
