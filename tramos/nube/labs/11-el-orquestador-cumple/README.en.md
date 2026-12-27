---
original: 46c814dda62e
---
# The orchestrator does what is written

The lab for class 11 of Cloud and container security. You need Python 3.9 or later. You don't need a cluster, Docker, `sudo`, a connection, a cloud account or to install anything. The organization and its files are invented, and no program launches a container. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `orquestador` and work there. The practice says what each file does.
2. `python3 simular.py empezar` (start), `vuelta` (pass), `ver` (see), `apagar NAME` (stop) or `cambiar NAME IMAGE` (change) use your `bucle.py`. What is running is kept in `copias.json`, which the program writes.
3. `python3 puede.py FILE ACCOUNT VERB RESOURCE NAMESPACE` says whether the API accepts a request.
4. `python3 mirar.py PATH` runs your `filtro.py` on a Pod, or on all those in a folder.
5. `sh check.sh FOLDER` tests everything. With one more word, `bucle`, `respuestas`, `separado` or `filtro`, it tests only that. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`bucle.py`**: `decidir` returns a list with `"crear"` or `"borrar NAME"`. Which one is deleted is a choice: any of the running ones is valid, without repeating. It doesn't have to look at the image.
- **`respuestas.json`**: `"yes"` or `"no"`. `"sí"` and `"si"` are valid too.
- **`separado.json`**: `publicador` no longer reaches `clave-copias` or `clave-prestamos`, and the five accounts go on with their task. The new namespace can have any name you like. The four secrets and the accounts keep their names.
- **`filtro.py`**: `revisar` returns a list with the names `runAsNonRoot`, `allowPrivilegeEscalation`, `capabilities` and `seccompProfile`. The order doesn't matter, and they can be repeated.

Each line of the checker starts with `bien` (fine) or with `FALLA` (fail), and the one that fails says what to look at. It doesn't review your tables, your predictions or your explanations.

**What was cut down.** `simular.py` isn't Kubernetes: it doesn't use the `selector` labels, it makes one pass at a time and it puts numbers where a cluster puts random letters. `puede.py` looks at roles and bindings, and not at other ways of giving permissions. The filter looks at four controls out of those the Restricted profile has, and only at what counts for each container: the Kubernetes one also rejects a bad value written in the Pod. For `separado.json`, the checker follows what an account reads, what it can mount and the accounts it can use. It doesn't look at what a Pod that reaches the machine would do.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No such file` | The terminal is in another folder, or the name is different. Go into `orquestador` with `cd` |
| `IndentationError` or `expected an indented block` | There is too little or too much indentation on the line it names. An `if` and what goes inside it are separated by four spaces |
| `NameError` with `true` or `false` | In Python they go with a capital letter: `True` and `False` |
| `Expecting...` or `Illegal trailing comma...` | The JSON has a sign missing or one too many. The message gives the line (`line`). It is usually a comma: it goes between two elements, and not after the last one |
| `está en el espacio ..., que no está creado` (it is in the namespace ..., which isn't created) | The `Namespace` line for it is missing, or the name is written differently |
| `nombra el Role ..., que no está en ...` (it names the Role ..., which isn't in ...) | A binding and its Role go in the same namespace. You moved only one |
| `No entiendo la orden` (I don't understand the order) | `decidir` returned another text. There is a space between `borrar` and the name |
| The filter doesn't flag a Pod where the field is missing | You asked about the bad value. Ask whether it is **not** the good one |

To go back to the beginning, copy the file again from `inicial/`.

Maintenance: `bash probar.sh` runs the programs, compares their output with what the class publishes and checks that `check.sh` accepts different correct answers and rejects the ones that don't comply. `probar.py`, `comprobar.py` and `solucion/` have the answers: don't open them before finishing.
