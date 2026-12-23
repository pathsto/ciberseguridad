---
original: d5a57dcef7f7
---
# Errors and retries without doing the same thing twice

The lab for class 8 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, an API key or to install anything. The case, the data, the failures and the model's answers are invented: a fake model takes the model's place, and the waits aren't waited out, only written down. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `reintentos` and work there. The practice says what each file does.
2. In `mesa.py`, make the database and `crear_tarea` recognize a repeated key. In `agente.py`, complete `clave_del_paso` and rewrite `hacer_paso`.
3. `python3 correr.py CASE` builds the databases from scratch and runs your agent. The cases are `bien`, `ocupada`, `rechaza`, `muda`, `perdida`, `siempre-ocupada`, `siempre-muda`, `tarde`, `dos-iguales` and `corte`. With `--seguir` it resumes without starting from scratch.
4. `python3 estado.py` shows the tasks that were left.
5. `sh check.sh FOLDER` tests your two files. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

`mesa.db` is the desk's database and `agente.db`, the program's. They are separate because they are two systems: neither sees the other's.

Each line of the checker starts with `bien` (fine) or `FALLA` (fails). It works in a temporary folder, with a desk of its own that fails in different ways, and doesn't touch your databases. It looks at what your functions do, not at how they're written. It doesn't review your table, your predictions or the sentence in `derivar`.

What each line checks, in order:

| Line | What it asks for |
| --- | --- |
| `mesa` 1 | The same key twice leaves one task and returns the same number |
| `mesa` 2 | Two keys with the same content leave two tasks |
| `mesa` 3 | The database itself rejects a repeated key (`UNIQUE`) |
| `mesa` 4 | A machine that doesn't exist is still rejected |
| `clave` 1 | The same step has the same key even if the program starts again |
| `clave` 2 | Another step or another run has another key |
| `paso` 1 | If the desk answers well, there's a single attempt, with a key and no wait |
| `paso` 2 | If it's busy for a while, it repeats with the same key until it gets an answer |
| `paso` 3 | It waits before each repetition, longer each time |
| `paso` 4 | A rejection isn't repeated and comes back as an error, with the reason |
| `paso` 5 | If it's still busy, it hands over after four attempts and says it wasn't done |
| `paso` 6 | If the desk creates the task and doesn't answer, a single task is left |
| `paso` 7 | If it never answers, it asks about the state and finds the task |
| `paso` 8 | If it never answers and the task doesn't show up, it hands over and says it isn't known |
| `paso` 9 | A timeout and then busy: it isn't known either |
| `paso` 10 | If it's cut off after sending the request, a single task is left on resuming |
| `todo junto` (all together) | Two identical requests from the model leave two tasks |

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `reintentos` with `cd` |
| `no such table: tareas` | There's no database in that folder yet. Run `correr.py` first |
| `IntegrityError` when running a case | The database already rejects the repeated key, and that error still has to be caught in `crear_tarea` |
| `IndentationError` | Check the spaces: what goes inside `try`, `for` or `if` takes four more |
| `IndexError: list index out of range` on `ESPERAS` | There are three waits for four attempts: there's no wait before the first |
| `got multiple values for keyword argument 'clave'` | The key is also in `argumentos`. Pass it only once |
| `database is locked` | A connection was left open with an unsaved change. Check the `commit()` and the `close()` |
| A case doesn't finish | Press Ctrl and C, and check the cap on attempts |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs published in the class, compares their output with the solution's and checks that `check.sh` accepts different correct versions and rejects those that don't comply. It has the answers: don't use it as a reference for the exercise.
