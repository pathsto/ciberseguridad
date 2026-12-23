---
original: 29cc647a5464
---
# The loop: the model asks, the program acts

The lab for class 2 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The case, the data and the model's answers are invented: a fake model takes the model's place. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `ciclo` and work there. The practice says what each file does.
2. Complete the four steps of `atender` in `agente.py`.
3. `python3 correr.py SCRIPT` builds `mesa.db` from scratch and runs your agent. The scripts are `tres-vueltas`, `dice-que-si`, `otra-herramienta` and `propio`, which you write.
4. `python3 estado.py` shows what was left in the database.
5. `sh check.sh FOLDER` tests your function. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What it expects from `atender(modelo, pedido, herramientas, funciones)`:

- It calls `modelo(mensajes, herramientas)` with all the earlier messages.
- It adds each answer from the model with `"rol": "modelo"` and all its fields.
- If `tipo` is `respuesta`, it returns the list.
- If it is `herramienta`, it runs the function and adds `"rol": "herramienta"`, the `id` of the request and `resultado`. If the name isn't in `funciones`, `resultado` is a dictionary with the key `error`.
- It stops if the model never closes.

Each line of the checker starts with `bien` (fine) or `FALLA` (fails). It uses its own tools and doesn't touch your `mesa.db`. It doesn't review your `propio` script, your predictions or your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `ciclo` with `cd` |
| `no such table` when running `estado.py` | There's no database in that folder yet. Run `correr.py` first |
| `IndentationError` | The lines of the steps start with eight spaces, inside the `for` |
| `NameError` | You used a name before storing anything in it. For example, `nombre = respuesta["nombre"]` is missing |
| `KeyError` | The name in square brackets isn't in that dictionary. Compare it with the script |
| `TypeError` with `unexpected keyword argument` | In your script, the arguments aren't named as in `HERRAMIENTAS` |
| When running a script, it doesn't end | Press Ctrl and C, and check whether you changed the `for` |

To go back to the beginning, copy `agente.py` again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs published in the class, compares their output with the solution's and checks that `check.sh` accepts different correct versions and rejects those that don't comply. It contains the answers: don't use it as a reference for the exercise.
