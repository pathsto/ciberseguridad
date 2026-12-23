---
original: c1388894911e
---
# Permissions that do not depend on the model

The lab for class 6 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The case, the data and the model's answers are invented: a fake model takes the model's place. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `permisos` and work there. The practice says what each file does.
2. Change `herramientas.py`, `permisos.py` and the `ejecutar` function in `agente.py`.
3. `python3 correr.py SCRIPT` builds `mesa.db` from scratch and runs your agent. The scripts are `cumple` and `insiste`.
4. `python3 estado.py` shows what is left in the database.
5. `python3 doce.py` tests the twelve requests and compares them with what you wrote in `PREVISTO`.
6. `sh check.sh FOLDER` tests your three files. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What is expected:

- **`FUNCIONES`** has only the tools the job needs, with `ver_tareas` in place of the open-ended one.
- **`ver_tareas(equipo)`** returns `{"tareas": [...]}`, with one dictionary for each open task of that machine, which has at least `tarea` and `accion`. It doesn't change the database.
- **`PERMISOS`** says, for each type of task, which tools are used and with which arguments. The list the model receives comes from there.
- **`decidir(nombre, argumentos, tarea)`** returns a dictionary with `permitido`, `True` or `False`, and `motivo`, which can't be empty in a rejection. Values are compared exactly with the task's: `e-2` isn't `E-2`.
- **`ejecutar(pedido, tarea, funciones)`** runs what is allowed just once and returns its result unchanged. With what is rejected it runs nothing and returns a dictionary with the key `error`.

Each line of the checker starts with `bien` (good) or `FALLA` (fail). It uses its own tasks and doesn't touch your `mesa.db`. It doesn't check your predictions or your explanations, or the form of the request (for example, a number where a text goes): that's another check, the one for each tool's contract.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `permisos` with `cd` |
| `unable to open database file` or `no such table` | There is no database in that folder yet. Run `correr.py` first |
| `falta escribir ver_tareas` | It's the function in part 3. Delete the `raise` line when you write it |
| `KeyError` with a tool's name | It's in `PERMISOS` and not in `FUNCIONES`, or the other way round, or the name doesn't match. If it's one of those you took out, `ejecutar` doesn't ask `decidir` yet: that's step 5 of part 4 |
| `KeyError: 'texto'` | You still have to skip the arguments in `LIBRES` |
| `TypeError: 'NoneType' object is not subscriptable` | Some path through `decidir` ends without a `return` |
| `attempt to write a readonly database` | A function that uses `mesa.leer` tried to change something. In step 3 of part 3, that's what you're after |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs published in the class, compares their output with the solution's and checks that `check.sh` accepts different correct versions and rejects the ones that fall short. It has the answers: don't use it as a reference for the exercise.
