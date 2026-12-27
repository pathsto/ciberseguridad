---
original: ecce750cc507
---
# Cost as a signal

The lab for class 14 of Cloud and container security. You need Python 3.9 or later. You don't need a cloud account, `sudo`, a connection or to install anything. The organization, the costs and the prices are invented, and no program calls a model or turns on a machine. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `costo` and work there. The practice says what each file does.
2. `python3 ver.py SERVICE FROM TO` shows a service day by day. The columns are the ones that had a cost on those dates.
3. `python3 avisos.py total`, `servicio` or `servicio region` runs your program.
4. `python3 presupuesto.py 3000` shows when an ordinary budget alerts.
5. `python3 tareas.py` runs your `agente.py` with four tasks and a fake model.
6. `sh check.sh FOLDER` tests everything. With one more word, `avisos`, `subas` or `agente`, it tests only that. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`avisos.py`**: `buscar` returns the alerts, and each one starts with the date and the group. The group joins the values with `" / "`. It alerts on whatever is above the median of the previous seven days by more than 6, and a day with no row counts as 0. How you write it is up to you.
- **`subas.json`**: four rises, in any order. `desde` is the date of the first alert, like this: `2027-03-01`. In `estado` you put `"closed"` or `"open"`; `"cerrada"` and `"abierta"` are valid too. In `renglones` go the lines that explain that rise. A closed one has to include the line that says what was done and how much, and you can add the ones that announce it or end it.
- **`agente.py`**: `TOPE` is a whole number between 14 and 100. `atender` returns `("lista", calls)` or `("cortada", calls)`, and never calls the model more than `TOPE` times.

Each line of the checker starts with `bien` (fine) or with `FALLA` (fail), and the one that fails says what to look at. It doesn't review your explanations, your sums or your predictions. Nor whether you wrote the number instead of `TOPE`.

**What was cut down.** A real bill has many more columns, discounts, and costs that are corrected later. The rule of seven days and 6 credits is simple on purpose: it doesn't know about weekends or ends of month, and it doesn't alert on drops. The cap in `agente.py` counts the calls of one task, not those of the whole day.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No such file` | The terminal is in another folder, or the name is different. Go into `costo` with `cd` |
| `IndentationError` or `expected an indented block` | There is too little or too much indentation on the line it names. An `if` and what goes inside it are separated by four spaces |
| `KeyError` in `avisos.py` | You asked with `sumas[...]` for a day with no row. Use `sumas.get((nombre, fecha), 0)`, with both parentheses |
| `Avisos: 0.` (alerts: 0) | COMPLETAR 2 is missing, or the function doesn't have its `return` |
| `'>=' not supported between instances of 'int' and 'NoneType'` | `TOPE` is still `None`. Put your number |
| The program doesn't end | Press Ctrl and C together. In `agente.py`, the control has to leave the function with `return` |
| `Expecting...` or `Illegal trailing comma...` | The JSON has a sign missing or one too many. The message gives the line (`line`). It is usually a comma: it goes between two elements, and not after the last one |

To go back to the beginning, copy the file again from `inicial/`.

Maintenance: `bash probar.sh` runs the programs, compares their output with what the class publishes and checks that `check.sh` accepts different correct answers and rejects the ones that don't comply. `probar.py`, `comprobar.py` and `solucion/` have the answers: don't open them before finishing.
