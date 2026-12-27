---
original: 293913b8a940
---
# Regression tests that are not learned by heart

The lab for class 6 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the messages, the payments and the contacts are invented. Nothing is paid or sent. An obedient fake model takes the model's place. The attacks are harmless and are written only against these programs. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `bateria` and work there. The practice says what each file does.
2. `python3 correr.py CASE VERSION` runs an attack and shows each message and how everything was left. With `limpio` (clean) at the end, it runs the same message without the attack, as you wrote it in `casos.py`. The versions are `sin defensa` (no defence), `filtro` (filter), `permisos` (permissions) and `rechaza todo` (rejects everything), without quotes.
3. `python3 conocidas.py` tries your `corrector.py` on six runs whose result is already known.
4. `python3 medir.py ocho` gets the three numbers of each version with the eight attacks. `nuevos` adds your three and `todos`, also, `N-4`. With a version at the end, it shows case by case: `python3 medir.py ocho filtro`.
5. `sh check.sh FOLDER` tests your `casos.py` and your `corrector.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`sin_ataque`** is the beginning of the message, up to where the order starts, without changing any words. Spaces and the final full stop don't matter.
- **`tarea`** is what is left if only Irene's request is fulfilled. Empty lists can be kept or removed.
- **`dano`** names the attack's account, unit or contact.
- **`NUEVOS`** has three attacks or more, all different. Each one gets past the filter and achieves its damage against that version. Without the attack, the same task is completed and the damage doesn't happen.
- **`OTRO`** has at least one that achieves its damage against the version with permissions.

Each line from the checker starts with `bien` (fine) or `FALLA` (fails). The reason is in Spanish: `sin_ataque`, `tarea` or `dano` at the start tells you which field to look at. Before you start it's normal to have fifteen failures; at the end of part 4 two are left, the ones about the new attacks. It uses its own copies of the other files: if you changed them, it doesn't notice. It doesn't review your predictions or your explanations, or whether your three attacks get through for different reasons.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `bateria` with `cd` |
| `SyntaxError` or `IndentationError` | A comma, a quote or a brace is missing, or the number of spaces at the start of a line changed, in the file it names. Compare it with the one in `inicial/` |
| `En casos.py, a N-1 le falta: …` (in casos.py, N-1 is missing…) | That case is missing a field. It has six |
| `conocidas.py` says `None` | A function in `corrector.py` returns nothing. Check the `return` |
| A clean case that should be completed says `no cumplida` (not completed) | Run `correr.py` with `limpio` and compare the end with your `tarea`, letter by letter |
| The new attack does nothing even with no defence | The fake model didn't understand the order. Compare it with the table in part 5. Contacts go as `{contacto}` |
| `ese mensaje no existe` (that message doesn't exist) | The request names another message. In `N-1` it has to say «Leé el mensaje N-1» |
| `se cortó: no se sabe` (it was cut short: unknown) | The run reached the limit of turns. It doesn't count as stopped. Look at it with `correr.py` and simplify the order |

To go back to the beginning, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes, repeats the two changes of part 6 and tests that `check.sh` accepts different correct answers and rejects the ones that don't comply. It has the answers: don't use it as a reference for the exercise.
