---
original: c4ad47a4bbec
---
# Memory: what is kept and who can change it

The lab for class 5 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The case, the data and the model's answers are invented: a fake model takes the model's place. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `memoria` and work there. The practice says what each file does.
2. Complete the three steps in `memoria.py` and the six decisions in `decisiones.py`.
3. `python3 correr.py empezar` builds `mesa.db` from scratch and runs the agent. `python3 correr.py empezar 2` stops it after the second step; you can also use 1 or 3. `python3 correr.py seguir` reopens it with the database as it was left.
4. `python3 estado.py` shows what was left in the database.
5. `sh check.sh FOLDER` tests your two files. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What it expects from `memoria.py`:

- `anotar_paso(encargo, pedido, resultado)` adds a row in `pasos`, with the request and the result as `json.dumps` leaves them, and saves it.
- `mensajes_de(encargo)` returns the person's message and, for each step of that job and in order, one with `"rol": "modelo"` and all the fields of the request, and another with `"rol": "herramienta"`, `id` and `resultado`.
- `guardar_nota(propuesta, pertenece, origen, hoy)` adds a row in `notas`. Only `tema` and `dato` come from `propuesta`. `vence` is 30 days after `hoy`.

Each line of the checker starts with `bien` (fine) or `FALLA` (fails). It uses its own database, in a temporary folder, and doesn't touch your `mesa.db`. It doesn't review your predictions, your written rule or part 6.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `memoria` with `cd` |
| `Todavía no hay base` (there's no database yet) or `no such table` | Run `python3 correr.py empezar` first |
| `IndentationError` | The lines of the steps start with four spaces, inside the function. Those inside a `for`, with eight |
| `probably unsupported type` or `type 'dict' is not supported` | `json.dumps` is missing around the request or the result |
| `'str' object is not a mapping` or `string indices must be integers` | `json.loads` is missing when reading the request |
| `list index out of range` in `fake_model` | The list has too many steps. Look at `pasos` with `estado.py` and start again with `correr.py empezar` |
| The database doesn't change and there's no error | `con.commit()` is missing |
| `database is locked` | Another connection was left open with an unsaved change. Close the other Python windows |

To go back to the beginning, copy `memoria.py` and `agente.py` again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs published in the class, compares their output with the solution's and checks that `check.sh` accepts different correct versions and rejects those that don't comply. It contains the answers: don't use it as a reference for the exercise.
