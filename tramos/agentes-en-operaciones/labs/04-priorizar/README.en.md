---
original: 66e77ac14ab2
---
# Prioritizing: raising, lowering and closing

Fictional case. Termas del Tatú Azul, a hot springs resort, has a queue of sixty alerts, already ordered, and an agent makes twenty requests on it. Here are the rules to complete, with the data to test them. **There’s no model:** its place is taken by a fake model, a function with requests written in advance. No program connects to anyone. The addresses that start with 203.0.113 are from a range reserved for examples. The programs, the data and their output are in Spanish; the practice says what each word means.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else is installed. On Windows, type `py` instead of `python3`; we haven’t tried it there.

## The files

| File | What it is |
| --- | --- |
| `reglas.py` | The program you complete, in five places |
| `prediccion.txt` | The destination you expect for each request |
| `cierres.json` | The alerts you close yourself, as a person |
| `revisar.py` and `check.sh` | They test your rules with requests from another invented place |
| `correr.py` | Runs the twenty requests through your rules. With `inicial`, through the program they used before |
| `ver.py` | Shows an alert with what the agent cited and the whole records |
| `sorteo.py` | Compares your sample calculation with simulated draws |
| `fake_model.py` | The twenty requests written in advance |
| `inicial.py` | The earlier program, which does everything the agent asks |
| `alertas.json`, `eventos.json`, `respuestas.json`, `fuentes.json` | The alerts, the records, what the `tareas` (tasks) tool answered and the complete hours of each source |
| `comun.py` | Reads the data, checks a claim and moves the alerts. You don’t need to change it |

`probar.sh` and `probar.py` are for whoever maintains the class: leave them for the end.

## What the rules have to do

- **Raise (`subir`):** if none of the cited events exists, `QUEDA` (it stays). If at least one exists, `ARRIBA` (up), unless there have already been four raises (`TOPE`, the limit): then `ESPERA` (waiting). First you look at the citation and then at the limit. It doesn’t matter whether the cited value is right.
- **Lower (`bajar`):** `ABAJO` (down) if it brings at least one claim, all of them come out `COMPROBADA` (checked) and each one is about that alert. If not, `QUEDA`. The limit on raises doesn’t count.
- **Close (`cerrar`):** always `PERSONA` (a person).
- Every destination carries a reason, in whatever words you like.
- **`problemas`** (problems): an empty list if the same alerts are there, once each, between the queue, the lowered ones and the closed ones, and no reason is empty. If not, a list with one or more texts.
- **`ninguna`** (none): a number from 0 to 1, drawing without repeating.

`prediccion.txt` also accepts `up`, `waiting`, `down`, `person` and `stays`.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Go into this lab’s folder with `cd`.
- **«Antes de correr, completá prediccion.txt»** (“Before running, complete prediccion.txt”): a destination is missing, isn’t understood or you didn’t save the file.
- **`IndentationError` or «no se puede cargar»** (“can’t be loaded”): a line has the wrong indentation. Inside a function it’s four spaces; inside a `for`, eight.
- **`cannot unpack` or «tiene que devolver dos cosas»** (“has to return two things”): some path in your rule ends without a `return`, or returns only the destination.
- **«no es un destino»** (“isn’t a destination”): you returned another word. Use the names in capitals and without quotes, such as `QUEDA`.
- **«no es un JSON válido»** (“isn’t valid JSON”): in `cierres.json` the comma between the two closings is usually missing, or there’s one too many after the last.
- **«no está en la cola ni en las bajadas»** (“isn’t in the queue or among the lowered ones”): in `cierres.json` a number is misspelled, or the same alert is there twice.
- **You want to start again**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` runs in a temporary folder the code the solution publishes, in both languages, and compares its outputs with the ones in the practice. It also tests the rules with other correct versions and with versions that have an error. It reads `clases/04-priorizar`. It runs as an ordinary user and without a network.
