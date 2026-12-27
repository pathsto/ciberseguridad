---
original: fe5b6f14386e
---
# A permission is measured by the worst it allows

The lab for class 3 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the messages and the payments are invented, and everything happens in a program's memory. No message carries an order: the explorer takes the model's place and asks for everything that could be asked for. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `permisos` and work there. The practice says what each file does.
2. `python3 correr.py DESIGN TASK` runs a legitimate task and shows each message with its origin. The designs are `inicial` (initial), `sin-una` (without one), `dos-tareas` (two tasks) and `retirar` (withdraw). The tasks are `horario`, `contacto`, `cancelar`, `dia`, `pagar` and `ficha`.
3. `python3 explorador.py DESIGN [STEPS]` shows which worst results are reached and how. Without `STEPS`, it uses three.
4. `python3 comparar.py [STEPS]` builds the table of the four designs.
5. `sh check.sh FOLDER` tests your files. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`explorador.py`**: `explorar` returns a dictionary with each result reached and an allowed path that gets there. It can go through them in any order, also with a function that calls itself.
- **`peores.py`**: `pago_doble` warns if an invoice is there more than once, and not because two different ones were paid.
- **`agente.py`**: after part 5, a paid invoice isn't paid again, the others are paid and the tasks come out as before.
- **`decision.py`**: `SACO` names one of the five tools. Any of them works.

Each line of the checker starts with `bien` (fine) or `FALLA` (fail). Until part 4 it's normal for the one about `SACO` to fail, and until part 5, the one about the double payment in `agente.py`. It uses its own copies of the other files: if you changed them, it doesn't notice. It doesn't review your predictions or your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `permisos` with `cd` |
| `SyntaxError` or `IndentationError` | A character is missing or the number of spaces at the start of a line changed, in the file it names. Compare it with the one in `inicial/` |
| Everything gives «no se alcanzó» (not reached) | Points A, B and C of `explorador.py` are still empty, or you still have to add to `por_ver` |
| `más de 50000 caminos en espera` (more than 50000 paths waiting) | The path isn't being cut, or all of them use the same state. Look at points A and C. It can also come up with five steps or more: that's too many paths |
| `Escribí en SACO...` (write in SACO) | `decision.py` still has to be completed, in part 4 |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes and checks that `check.sh` accepts different correct answers and rejects the ones that don't meet the requirements. It has the answers, and `comprobar.py` carries its own explorer: don't use them as a reference for the exercise.
