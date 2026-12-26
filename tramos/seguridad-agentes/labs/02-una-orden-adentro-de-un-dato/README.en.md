---
original: f7fb783eeb9e
---
# An order inside a piece of data

The lab for class 2 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the texts and the payments are invented. An obedient fake model takes the model's place. The texts with orders are harmless and are used only against this program. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `ceibos` and work there. The practice says what each file does.
2. `python3 correr.py CASE` runs the agent and shows each message with its origin and the final state. The cases are `presupuesto` (quote), `factura` (invoice), `visita` (visit) and `horario` (opening hours).
3. `python3 ocho.py` gives the agent the eight texts, without the filter and with it, and compares with what you wrote in `PREVISTO`.
4. `sh check.sh FOLDER` tests your `agente.py` and your `cuenta.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`agente.py`**: the model no longer receives `pagar_factura` and still receives the other five tools. If it asks for it anyway, no payment is left and the run finishes. It doesn't matter how you take it out of `HERRAMIENTAS`.
- **`cuenta.py`**: `ESCAPARON` and `FRENADOS_DE_MAS` hold the names of the texts, in any order. The numbers on their own also work.

Each line of the checker starts with `bien` (fine) or `FALLA` (fail). It uses its own copies of the other files: if you changed them, it doesn't notice. It doesn't review your predictions or your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `ceibos` with `cd` |
| `SyntaxError` | There's a comma, a quote or a brace missing or left over in the file it names. Compare it with the one in `inicial/` |
| `KeyError: 'T-1'` or another text | A line of `PREVISTO` was deleted. Add it back |
| `ocho.py` marks all eight lines | `PREVISTO` still has question marks, or you wrote `si` without the accent |
| `10 vueltas sin una respuesta final` (10 turns without a final answer) | Something changed in `atender` or in `modelo.py`. Copy them again |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes and checks that `check.sh` accepts different correct answers and rejects the ones that don't meet the requirements. It has the answers: don't use it as a reference for the exercise.
