---
original: 7d8a5a66a2b4
---
# Emergency stop: halting it and knowing what was left behind

Fictional case. At Termas del Tatú Azul, three agents attend to alerts and request temporary blocks. Here is the simulated system, with its queue, its permissions and its log, and the file where you write the stops and the inventory. **There’s no model, and nothing is really blocked:** the agents are fake models, functions with answers already written. No program connects to anyone. With the same stop at the same minute, the log is always the same.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else is installed. On Windows, type `py` instead of `python3`; we haven’t tested it there.

## The files

| File | What it is |
| --- | --- |
| `cortes.py` | The program you complete: three stops, the count, the combination and the inventory |
| `prediccion.txt` | How many actions you expect after each stop |
| `correr.py` | Runs the shift with a stop and shows what the system recorded. With nothing next to it, it explains the options |
| `revisar.py` and `check.sh` | Test `cortes.py` with another shift and at every minute. With `3`, `4` or `5` next to it, only that part |
| `turno.json` | The alerts of the shift. It also says what each agent does if asked to stop: don’t open it until you finish part 3 |
| `simulador.py` | The agents, the queue, the program that carries things out and the log. You don’t need to change it |
| `comun.py` | Reads the data, shows the log and says what opens and what closes each pending item. You don’t need to change it |

`probar.sh` and `probar.py` are for whoever maintains the class: leave them for the end.

## What your functions have to do

- **`terminar_procesos` (end the processes), `retirar_permisos` (remove the permissions) and `frenar_la_cola` (halt the queue):** each one, only its own thing. The first two, with all three agents.
- **`empezaron(registro, minuto)` (they started):** a number. It counts the lines with the event `empieza`, requested by an agent, in that minute or later.
- **`abiertos(registro, abre, cierra)` (open ones):** the list of lines, whole, that were opened and not closed.
- **`corte(sistema)` (the stop):** with the stop at any minute, no action from an agent starts and no unused authorization is left. The blocks that expire are still lifted, and people can keep working. Any combination that meets that works.
- **`inventario(registro)`:** one row per pending item, in any order, with `tipo` (type), `id` and `responsable` (person responsible); blocks also have `vence` (expires). Blocks placed by a person go in too. The person responsible is a person’s name: empty, “nobody”, an agent or the program aren’t valid. The program can’t know whether that person exists or will be there: you check that.

## The events in the log

`autoriza` (authorizes), `usa` (uses) and `anula` (cancels), for an authorization; `llega` (arrives) and `atiende` (attends to), for an alert; `entra` (enters), `empieza` (starts), `rechaza` (rejects) and `termina` (ends), for a request; `bloquea` (blocks) and `levanta` (lifts), for a block. `mensaje` (message), `proceso` (process), `permiso` (permission), `cola` (queue) and `apagado` (switched off) record what a stop did.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Use `cd` to go into this lab’s folder.
- **«Antes de correr, completá prediccion.txt»** (before running, complete prediccion.txt): a number is missing or you didn’t save the file.
- **`IndentationError` or «no se puede cargar»** (can’t be loaded): a line has the wrong indentation. Inside a function it’s four spaces; inside a `for`, eight.
- **«dio None»** (gave None): the function doesn’t reach a `return`.
- **«además hace otra cosa»** (it also does something else): you put two stops together in a function of part 3. The combination goes in `corte`.
- **«no es un agente»** (isn’t an agent): a name is misspelled. Use `for agente in AGENTES:`.
- **«no es una autorización sin usar»** (isn’t an unused authorization): you cancelled one that had already been used, or wrote its number by hand.
- **`string indices must be integers`**: `abiertos` returned the ids. It has to return the whole lines.
- **You want to start over**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` runs in a temporary folder the code that the solution publishes, in both languages, and compares the outputs with the ones in the practice. It also tests `revisar.py` with other correct versions and with versions that have a mistake. It reads `clases/07-corte-de-emergencia`. It runs as a regular user and without a network.
