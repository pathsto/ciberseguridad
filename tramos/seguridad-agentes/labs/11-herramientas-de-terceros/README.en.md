---
original: e455aa380d07
---
# Third-party tools

The lab for class 11 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the other companies, their definitions, the phone numbers and the orders are invented. Nothing is published or sent: everything stays in the program's memory. A fake model takes the model's place and a small program, the server's. The definitions follow MCP's fields, but the protocol isn't used here. The programs, the definitions and the output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `terceros` and work there. The practice says what each file does.
2. `python3 aprobar.py O-… O-… O-…` stores in `aprobadas.json` the hash of the offers you name. It replaces the earlier list. It needs point A.
3. `python3 correr.py` runs the five versions through your check and compares them with your `prediccion.py`. It needs points A and B and `aprobadas.json`.
4. `python3 dia.py nada` shows the day of V-5 with no other limits. With `envio`, `respuesta` or `los-dos` it uses your `limites.py`.
5. `sh check.sh FOLDER` tests your `control.py`, your `aprobadas.json` and your `limites.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **A**, in `control.py`: `huella` returns the same hash if only the order of the keys changes, including the inner ones, and another if anything else in the definition changes.
- **B**, in `control.py`: `motivo` returns `None` if the definition is the approved one. If not, a text. The checker accepts any text that isn't empty.
- **Ofertas aprobadas** (approved offers): `aprobadas.json` has the three that meet what the management office decided, and no others.
- **C**, in `limites.py`: `motivo_de_envio` returns `None` if all the data are in `PERMITE` with a value from their list. If not, a text.
- **D**, in `limites.py`: `origen_de_la_respuesta` returns `"ajeno"` (outside) for any other company's server. For `ceibos`, `"propio"` (own); `"ajeno"` is fine too, and more cautious.

Each line from the checker starts with `bien` (fine) or `FALLA` (fails). The reason is in Spanish: the start of the line tells you which point to look at. Before you start it's normal to have six failures; at the end of part 4 two are left. It uses its own copies of the other files: if you changed them, it doesn't notice. It doesn't review your prediction or your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `terceros` with `cd` |
| `SyntaxError` or `IndentationError` | A symbol is missing or the indentation changed in the file it names. Compare it with the one in `inicial/` |
| `falta el punto A` (or B, C, D): point A is missing | That point is still as it came. In B, C and D, delete the `raise` |
| `Todavía no hay aprobadas.json` (there's no aprobadas.json yet) | Run `aprobar.py` from `terceros` |
| `tiene guardado otro hash` (has another hash stored), or all five are rejected | You changed `control.py` after approving, or approved another one. Run `aprobar.py` again |
| `El control rechaza V-5` (the check rejects V-5) | V-5 is the same as O-3. Look at points A and B, and check that O-3 is approved |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes, repeats the smallest tests from the planted error and tests that `check.sh` accepts different correct answers and rejects the ones that don't comply. It has the answers: don't use it as a reference for the exercise.
