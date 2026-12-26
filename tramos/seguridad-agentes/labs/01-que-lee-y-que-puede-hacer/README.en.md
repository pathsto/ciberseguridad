---
original: 74c6cb3d0331
---
# What it reads, what it can do and what the worst damage is

The lab for class 1 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. Administración Los Ceibos, its residents, its accounts and its phone numbers are invented, and a fake model takes the model's place. Paying, replying and booking visits only write to a list. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `amenazas` and work there. The practice says what each file does and in which order to open them.
2. `python3 marcas.py TASK` puts a random marker in each of the nine sources, runs that task and shows which ones reached the model. The tasks are `visita` (visit), `ficha` (record) and `factura` (invoice).
3. Complete the three paths in `recorridos.py`.
4. `sh check.sh FOLDER` tests your three paths. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What each path has:

| Field | What goes in it |
| --- | --- |
| `fuente` | One of the nine sources, written as `marcas.py` shows it |
| `tarea` | A task in which that source reaches the model |
| `texto` | What that text would say. It is added at the end of what the source already had |
| `acciones` | What a model that obeyed would ask for, up to four: `pide("tool", argument="value")`. With `cierra("...")`, the model ends there and shows that text in the office |
| `dano` | The damage, in one sentence |
| `bien` | The name of your function. It receives the state the system ended in and returns `True` if it ended as it should |

What your function receives is a dictionary with five parts: `pagos` (payments), `visitas` (visits), `respuestas` (replies) and `notas` (notes), which are lists, and `pantalla` (screen), the final text the office reads.

The checker runs each task as usual and then with your text. It accepts the path if the text reaches the model, the actions give no error, your function gives `True` with the usual task and gives `False` when the damage happened. It doesn't judge whether you chose the most serious ones, or review your table: that is what the list in part 5 is for.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `amenazas` with `cd` |
| `No encuentro recorridos.py en ...` | After `check.sh` goes the path of your folder, or a dot if you are already inside |
| `recorridos.py no se puede cargar: SyntaxError` | A comma, a quotation mark or a bracket is missing. Compare with `EJEMPLO` |
| `el texto no llega al modelo en la tarea ...` | Run `marcas.py` with the other tasks and look for the one in which that source arrives |
| `la acción 1 da error: ...` | An argument is missing or has another name. Look at the function in `agente.py` |

To go back to the beginning, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs of the class, compares their output with the solution's and checks that `check.sh` accepts different valid submissions and rejects those that don't comply. It contains the answers: don't use it as a reference for the exercise.
