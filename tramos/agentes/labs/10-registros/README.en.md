---
original: 1ed917e589fb
---
# Logs: what the agent said and what happened

The lab for class 10 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The case, the data and the model's answers are invented: a fake model takes the model's place. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `registros` and work there. The practice says what each file does.
2. Complete steps 1 and 2 in `registro.py`, and steps 3 and 4 in `agente.py`.
3. `python3 correr.py SCRIPT` builds `mesa.db` and `registro.jsonl` from scratch, and runs your agent. The scripts are `completa`, `rechazada` and `se-corta`.
4. `python3 ver.py FILE` shows a log in short lines. `python3 estado.py` shows the database.
5. `python3 tocar.py` makes four altered copies of the log of `R-23`, and `python3 revisar.py FILE` looks for gaps.
6. `sh check.sh FOLDER` tests your functions. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What the checker expects:

- `tapar(datos)` returns another dictionary with the same names. The value stays the same if the name is in `SE_ANOTAN`; if not, it's replaced by a text such as `[tapado]`. It doesn't change the one it receives.
- `anotar(corrida, hecho, detalle)` adds one to `corrida["paso"]` and adds at the end of `ARCHIVO` one line of JSON with `corrida`, `paso`, `hora`, `modelo`, `prompt`, `hecho` and everything in `detalle`.
- `atender` records one `decision` per request, before running it, with `pedido`, `herramienta`, `argumentos`, `permitido` and `motivo`. If it was run, it then records a `resultado` with `pedido`, `herramienta`, `resultado` and `ms`.

Each line starts with `bien` (fine) or `FALLA` (fails). It works in a temporary folder, with its own tools: it doesn't touch your `mesa.db` or your log. It doesn't review your timelines, your predictions or your explanations: those are compared with the solution.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `registros` with `cd` |
| `Decime un archivo de registro` (tell me a log file) | The file doesn't exist in that folder. If it's `registro.jsonl`, nothing has been recorded yet: step 2 is missing, or you need to run `correr.py` |
| `no such table` when running `estado.py` | There's no database in that folder yet. Run `correr.py` first |
| `IndentationError` | Step 3 starts with eight spaces; step 4, with twelve, inside the `if` |
| `NameError` | You used a name before storing anything in it |
| `KeyError: 'paso'` or another field, when running `ver.py` | The line is missing that field. Check the dictionary in step 2 |
| `JSONDecodeError` when running `ver.py` | There is a line that isn't JSON, or two lines stuck together: check the `"\n"` in step 2 |

To go back to the beginning, copy `registro.py` and `agente.py` again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs published in the class, compares their output with the solution's, builds the three saved runs again and checks that `check.sh` accepts different correct versions and rejects those that don't comply. `referencia.py` builds those runs. Both contain answers: don't use them as a reference for the exercise.
