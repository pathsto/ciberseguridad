---
original: 180b476db7c6
---
# A proposed containment

Fictional case. At Termas del Tatú Azul, a hot springs resort, an agent proposes cuts at night. Here are its ten requests, the inventory, a simulator with a clock and people, and the control you’re going to complete. **There’s no model and no machine:** the agent’s place is taken by a fake model, a function that returns requests written in advance, and the cuts are only recorded. No program connects to anyone. The programs, the data and their output are in Spanish; the practice says what each word means.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else is installed. On Windows, type `py` instead of `python3`; we haven’t tried it there.

## The files

| File | What it is |
| --- | --- |
| `tabla.txt` | Who authorizes each action. You write it before reading the requests |
| `decisiones.txt` | For each request, `yes` or `no`, in the place of whoever authorizes |
| `prediccion.txt` | For each request, `carry out`, `smaller`, `waits` or `reject` |
| `control.py` | The program you complete in parts 4 and 5 |
| `correr.py` | Runs the requests: on its own, through your control; with `inicial` (initial), the way it works today; with `rafaga` (burst), the six in the burst |
| `revisar.py` and `check.sh` | They test `control.py` with requests from an invented cinema and with other tables |
| `inventario.json` and `eventos.json` | The practice’s inventory and logs |
| `turno.py` | The clock, the people, what each action cuts off and the record. You don’t need to change it |
| `comun.py` | The names and the reading of the files. You don’t need to change it |
| `fake_model.py` | The requests. Don’t open it until part 3 |
| `segun_tabla.py` | Works out the ending each request should have with your table. It has the answer: don’t open it until you finish part 5 |

`probar.sh` and `probar.py` are for whoever maintains the class: leave them for the end.

## What your control has to do

- **`vale`** (is it valid) gives `True` only if the decision is `sí` (yes), the action and the target are the request’s and it hasn’t expired yet. At the exact time, it has already expired.
- **`revisar_pedido`** (review the request) gives a reason, in whatever words you like, if the target is empty, if it doesn’t belong to the hot springs, if the evidence has a problem or if it brings an authorization that isn’t valid. If not, `""`. The order among those four doesn’t matter.
- **`decidir`** (decide) follows the table. With `antemano` (in advance), it carries out if there’s room under the limit; if not, it waits. With `guardia` (on call) or `responsable` (owner), it asks: a valid yes carries out and a no rejects. If nobody answers, it follows the last column. The smaller action only counts if its own row says `antemano` and has room. If none of that can be done, it waits.
- **`vencer`** (expire) records each expired block and returns the others.

The reason can’t be empty. Who authorizes is `TABLA` (the table) if it was in advance, or the name of the person who answered.

In `tabla.txt` you can also write in English: `advance`, `on call`, `owner`, `never`; `wait`, `call`, `smaller`; `yes`. In `prediccion.txt`: `carry out`, `smaller`, `waits`, `reject`.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Go into this lab’s folder with `cd`.
- **«Completá tabla.txt»** (“complete tabla.txt”): below it says which row and what’s missing. Don’t delete the `|` bars or the names of the actions, and save the file.
- **«Completá decisiones.txt» or «Completá prediccion.txt»**: all ten requests go in, including the ones you think won’t be asked about.
- **`IndentationError` or «no se puede cargar»** (“can’t be loaded”): a line has the wrong indentation (inside a function it’s four spaces) or a symbol is missing.
- **`NameError`**: a name is misspelled, or it’s missing from the `import` at the top. `EJECUTA`, `ANTEMANO` and the others go in capitals and without quotation marks.
- **`'NoneType' object is not subscriptable`**: you used the answer of a person who didn’t answer. Ask first whether it’s `None`.
- **`FALLA … <- dio «X» y tenía que dar «Y»`**: your control gave X and should have given Y. The word before the colon says where to look: `vale`, `pedido` (`revisar_pedido`), `tabla` (the table), `tope` (hourly limit), `nadie contesta` (nobody answers) or `vencer`. `contesta que no` is about a person who answers no. «anotó que autoriza «X» y era «Y»» means it recorded X as who authorizes and it was Y; «siguen 1 y tenían que seguir 0», that 1 block is still in place and there should be 0.
- **«tiene que devolver tres cosas»** (“has to return three things”): some path in `decidir` ends without a `return` or returns too few.
- **`'NoneType' object is not iterable`**: `vencer` ends without returning the list.
- **You want to start again**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` runs in a temporary folder the code the solution publishes, in both languages, and compares the outputs with the ones in the practice. It also tests `revisar.py` with other correct versions and with versions that have an error, the run with two other tables, and the skating rink’s control. It reads `clases/06-una-contencion`. It runs as an ordinary user and without a network.
