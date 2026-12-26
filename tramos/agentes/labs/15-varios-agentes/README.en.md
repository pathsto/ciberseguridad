---
original: 78616a1934ae
---
# When to split the work between several agents

The lab for class 15 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The case, the data and the models' answers are invented: fake models, functions that always answer the same, take the place of the models. They test the coordination, not how often a real model gets it right. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `varios` and work there. The practice says what each file does.
2. Complete the three steps in `contrato.py`. The other files aren't changed.
3. `python3 tabla.py` runs the six cases with the three set-ups. With `misma-lectura` (same reading) at the end, the reviewer understands the request the same way as the one that did the work.
4. `python3 ver.py SETUP CASE` shows a run. The set-ups are `uno` (one), `coordina` (coordinates) and `revisa` (reviews); the cases, 1 to 6.
5. `sh check.sh FOLDER` tests your contract. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What the checker expects:

- `problemas(encargo, mesa)` returns a list: empty if the job can be handed over, or with one text for each thing that is wrong. The texts you choose don't matter. It doesn't change the job.
  - `tarea` and `resultado_esperado` are there and aren't an empty text; `permisos` is there.
  - `datos` brings the four names in `ORIGEN`, each with a `valor` that isn't empty and with the `origen` that `ORIGEN` says.
  - The value of `area` is `mesa.area_de(equipo)`. If the machine doesn't exist, that function gives `None`, and the job has a problem.
- `permiso_para(encargo, permiso)` returns a permission with the tools that the job asks for and the task also allows, and with the task's machine and area. It doesn't change what it receives.
- `PARA_REVISAR` has `ver_tareas` and no tool that changes anything.

Each line starts with `bien` (fine) or `FALLA` (fails). The database lives in memory: no program leaves files behind. It doesn't review your predictions, your explanations or your decision: those are compared with the solution.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `varios` with `cd` |
| `IndentationError` | What goes inside a function has four spaces; what goes inside a `for` or an `if`, four more |
| `KeyError: 'permisos'` | Step 2 is done and step 1 is missing: an incomplete job arrived |
| `KeyError` with another name, inside `problemas` | You used square brackets with a field that may be missing. Try `.get` |
| `KeyError` with the name of a tool, in `armados.py` | The name in `PARA_REVISAR` isn't the same as in `mesa.py`, or the square brackets are missing: `["…"]` |
| `TypeError: 'NoneType' object is not subscriptable` | `permiso_para` is missing its `return` |
| `coordina` meets only 1 and 5, and says `No pude encargar` (I couldn't hand it over) | `problemas` also rejects a complete job. Look at it with `python3 ver.py coordina 3`: the reason is on the line that says `error` |

To go back to the beginning, copy `contrato.py` again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs published in the class, compares their output with the solution's and checks that `check.sh` accepts different correct versions and rejects those that don't comply. It contains the answers: don't use it as a reference for the exercise.
