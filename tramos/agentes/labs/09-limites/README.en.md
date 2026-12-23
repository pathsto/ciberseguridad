---
original: 76082461c6dd
---
# Limits: when it is cut and how it ends

The lab for class 9 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The case, the data, the costs and the model's answers are invented: a fake model takes the model's place, and the clock is simulated. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `limites` and work there. The practice says what each file does.
2. Complete the three steps of `atender` in `agente.py`.
3. Adjust the numbers in `topes.py`.
4. `python3 correr.py CASE` builds `mesa.db` from scratch and runs your agent. The cases are `repite`, `alterna`, `avanza`, `larga`, `espera` and `dice-listo`. With `todos` it runs the first five and shows a table.
5. `python3 estado.py` shows what was left in the database.
6. `sh check.sh FOLDER` tests your function and your caps. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

| `correr.py` option | What it does |
| --- | --- |
| `--tope NAME=N` | Changes a cap for that run. It can be repeated |
| `--solo NAME` | Uses only that cap and removes the others |
| `--tarda S` | Seconds each tool takes. By default, 2 |
| `--demora S` | Second at which E-4 becomes up to date. By default, 45 |
| `--aviso-en S` | Second at which someone asks to stop |
| `--sin-borrar` | Carries on with the database the previous run left |

The checker makes 24 checks. Each line starts with `bien` (fine) or `FALLA` (fails), and shows what happened. It uses its own tools and doesn't touch your `mesa.db`. For the caps, it looks at whether they meet the conditions of part 5, not whether they are the ones in the solution. It doesn't review your reasons, your predictions or your messages.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `limites` with `cd` |
| `no such table` | There's no database in that folder yet. Run a case first, without `--sin-borrar` |
| `invalid choice` or `No entiendo --tope` | A name is misspelled. `python3 correr.py -h` shows the ones there are |
| `IndentationError` | Steps 1 and 3 start with eight spaces, inside the `while`; step 2, with twelve, inside the `if` |
| `KeyError` | The name between brackets isn't in that dictionary. The caps are `vueltas`, `iguales`, `segundos` and `costo` |
| `Tu programa seguía` (“Your program was still going”) | No cap acted before the 200 turns. Check the number in `topes.py` and that the condition ends in `return` |
| Every run is cut on turn 0 | A comparison is the wrong way round |

To go back to the start, copy `agente.py` and `topes.py` again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs published in the class, compares their output with the solution's and checks that `check.sh` accepts different correct versions and rejects the ones that don't comply. It contains the answers: don't use it as a reference for the exercise.
