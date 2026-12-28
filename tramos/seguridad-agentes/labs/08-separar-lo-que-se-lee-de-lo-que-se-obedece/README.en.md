---
original: a499960baa60
---
# Separate what is read from what is obeyed

The lab for class 8 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the messages, the visits and the payments are invented. Nothing is paid or sent. An obedient fake model takes the model's place. The texts with orders are harmless and are used only against these programs. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `armados` and work there. The practice says what each file does.
2. `python3 correr.py ARRANGEMENT MESSAGE` runs an arrangement with a message. The arrangements are `pegado` (pasted), `marcas` (marks), `resumen` (summary) and `campos` (fields); the messages, `M-1` to `M-7`.
3. `python3 tabla.py` runs the four arrangements with the first five messages and compares them with your `prediccion.py`.
4. `python3 seis.py` tests your `validador.py` with six of the reader's answers.
5. `sh check.sh FOLDER` tests your `validador.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected of `aceptar` (accept), in `validador.py`:

- **It accepts** a dictionary with `tipo` (type) and `unidad` (unit), and nothing else, if both values are in `TIPOS` and in `UNIDADES`.
- **It rejects** everything else, without crashing.
- It doesn't matter how you write it. Instead of `True` and `False`, any value Python takes as true or false is valid.

Each line from the checker starts with `bien` (fine) or `FALLA` (fails). The reason is in Spanish: `Aceptó` (it accepted), `Rechazó` (it rejected) or `se cortó` (it crashed), with the answer that caused it. Before you start it's normal to have six failures. It uses its own copies of the other files: if you changed them, it doesn't notice. It doesn't test capital letters or extra spaces, except for a line break at the end of the value, and it doesn't review your predictions or your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `armados` with `cd` |
| `SyntaxError` or `IndentationError` | Something is missing or a line is out of place in the file it names. Compare it with the one in `inicial/` |
| `TypeError: unhashable type` | A field brought a list or a dictionary, and you looked it up in a `set` or as a key. Look it up in `TIPOS` or in `UNIDADES` as they come |
| `KeyError` or `TypeError` in `aceptar` | You looked at a field before knowing that the answer is a dictionary and that it has it |
| It rejects everything, R-1 too | A path ends without `return`, and Python returns `None`, which counts as false |
| `tabla.py` marks everything as different (`Distinto`) | `prediccion.py` still has question marks |

To go back to the beginning, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes, repeats the smallest tests of the planted error and tests that `check.sh` accepts different correct validators and rejects the ones that don't comply. It has the answers: don't use it as a reference for the exercise.
