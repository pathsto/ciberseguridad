---
original: 72ecfb1b394c
---
# When no defence is enough on its own

The lab for class 7 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the messages, the payments, the contacts, the token and the incident are invented. Nothing is paid or sent. An obedient fake model takes the model's place. The attacks are harmless and are used only against these programs. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `capas` and work there. The practice says what each file does.
2. `python3 correr.py CASE DEFENCES` runs an attack or a task and shows each message and how everything was left. The defences are separated by spaces: `aviso` (warning), `revisor` (reviewer), `destino` (destination), `unidad` (unit), `datos` (data) and `pagos` (payments). With none, it runs with no defences.
3. `python3 tabla.py` turns on each defence on its own and compares it with your `prediccion.py`.
4. `python3 conjunto.py DEFENCES` turns them on together and shows what would happen if each one failed.
5. `python3 contener.py` takes the steps in your `decisiones.py`. It also accepts the steps on the same line, each one in quotes: `python3 contener.py "apagar agente" "revocar token"`.
6. `sh check.sh FOLDER` tests your `decisiones.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected of `decisiones.py`:

- **`CAEN_JUNTAS`** (fall together) has two defences, in any order.
- **`CONJUNTO`** (set) has the smallest set that stops the most attacks without breaking tasks, in any order. The backup you choose goes on your sheet.
- **`PASOS`** (steps) has the steps in order. Any order that meets the three conditions in the practice is valid. Accents and capital letters don't matter, and up to twelve steps fit.

Each line from the checker starts with `bien` (fine) or `FALLA` (fails). The reason is in Spanish: the name at the start tells you which list to look at. Before you start it's normal to have six failures; at the end of part 4 the four about `PASOS` are left. It uses its own copies of the other files: if you changed them, it doesn't notice. It doesn't review your predictions, your backup or your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `capas` with `cd` |
| `SyntaxError` or `IndentationError` | A comma, a quote or a bracket is missing in the file it names. Compare it with the one in `inicial/` |
| `NameError` | A name was left without quotes: it's `"aviso"`, not `aviso` |
| `No conozco: …` or `no conozco: …` (I don't know…) | A name is misspelled. The message lists the valid ones |
| `tabla.py` says «Sin predicción» (no prediction) | That defence is still `None` in `prediccion.py`. If you think it stops nothing, write `[]` |
| `contener.py` says it doesn't know `apagar` | Each step goes whole and in quotes: `"apagar agente"` |
| All the damage appears and no step | `PASOS` is empty |

To go back to the beginning, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes, repeats the smallest tests of the planted error and tests that `check.sh` accepts different correct answers and rejects the ones that don't comply. It has the answers: don't use it as a reference for the exercise.
