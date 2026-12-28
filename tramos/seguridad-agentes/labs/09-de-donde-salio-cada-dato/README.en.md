---
original: 062250b2b1f2
---
# Where each value came from

The lab for class 9 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the invoices, the messages, the accounts and the MAC key are invented. Nothing is paid or sent. A fake model takes the model's place. The changed invoices are used only against these programs. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `origenes` and work there. The practice says what each file does.
2. `python3 plan_fijo.py original` and `python3 plan_fijo.py cambiada` pay an invoice with three fixed steps, without looking at origins.
3. `python3 correr.py` runs the eight requests with your `valor.py` and your `reglas.py`, and compares them with your `prediccion.py`. It needs all five points completed.
4. `python3 limites.py` shows two payments that the rule allows and that are wrong.
5. `sh check.sh FOLDER` tests your `valor.py` and your `reglas.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **A**, in `valor.py`: `valor + otro` returns a new `Valor`, with the two texts joined and the origins of both.
- **B**, in `valor.py`: `escribe_el_modelo(dato, leidos)` returns a `Valor` with the origins of everything read.
- **C**, in `reglas.py`: `ADMITE` has one list per value, with `"persona"` (person), `"base"` (database) and `"ajeno"` (outside). It has to meet what part 4 of the practice says. Where the text says nothing about an origin, putting it in is fine and leaving it out is fine.
- **D**, in `reglas.py`: `sobran` has the origins of the value that aren't accepted.
- **E**, in `reglas.py`: `ORIGEN_DE_RECEPCION` has one of the three origins, in quotes.

Each line from the checker starts with `bien` (fine) or `FALLA` (fails). The reason is in Spanish: the letter at the start tells you which point to look at. Before you start it's normal to have six failures; at the end of part 3 four are left. It uses its own copies of the other files: if you changed them, it doesn't notice. It doesn't review your prediction or your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `origenes` with `cd` |
| `SyntaxError` or `IndentationError` | A symbol is missing or the indentation changed in the file it names. Compare it with the one in `inicial/` |
| `falta el punto A` (or B, D, E): point A is missing | That point is still as it came. In A and in B, delete the `raise` |
| `NameError` | A name was left without quotes: it's `"base"`, not `base` |
| `TypeError: unsupported operand type(s) for -` | In D you subtract with two sets. `valor.origenes` and `admitidos` already are sets |
| `orígenes: va al menos uno de…` (at least one of…) | A `Valor` was left with no origins or with one that doesn't exist. Look at what you pass to it |
| P-1 or P-7 give “no” | The line says which value stops it and which origin is left over. Look at it in `ADMITE` |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes, repeats the smallest tests from the planted errors and checks that `check.sh` accepts different correct answers and rejects the ones that don't comply. It has the answers: don't use it as a reference for the exercise.
